
// Alpha-tested, camera-oriented plant clusters on the surveyed ground. Drawing of each
// tile is independent so short grass is never processed around the rest of the lap.
import * as T from 'three';
import {MeshoptDecoder} from 'meshoptimizer';
import {texture} from './tiles';
import {marram} from "./marram";
import {fescue} from "./fescue";
import atlas from './env/canopy.webp';
import plants from './env/plants.bin';
import shapes from './env/clumps.json';

export async function foliage(scene){
 const [leaves]=await Promise.all([texture(atlas,false,2,true,true),MeshoptDecoder.ready]);
 const shade={value:new T.Vector3()},sun={value:new T.Vector3()},beat={value:0};
 const form=shapes.map(([w,h,u])=>new T.Vector2(w,u));
 const maxD=[682,167,26],minD=[338,78,0];
 const low=fescue(shade,sun,beat);
 let batches=[],materials=[];
 const plane=new T.PlaneGeometry(1,1);
 for(let n=0;n<2;n++){
  materials.push(new T.ShaderMaterial({
    name:["Willow · thorn","Dune grass","Mown verge"][n],
    uniforms:{...T.UniformsUtils.clone(T.UniformsLib.fog),shade,sun,beat,
      viewRadius:{value:maxD[n]},leaf:{value:leaves},form:{value:form}},
    fog:true,side:T.DoubleSide,alphaToCoverage:true,
    vertexShader:/*glsl*/`
     #include <fog_pars_vertex>
     attribute vec4 seed;
     attribute vec2 info;
     varying vec2 coord;
     varying vec3 light;
     varying float cutoff;
     varying vec3 sward;
     uniform vec3 sun,shade;
     uniform vec2 form[25];
     uniform float viewRadius,beat;
     void main(){
      vec3 base=seed.xyz*vec3(.025,.001,.025);
      vec3 toward=cameraPosition-base;
      float z=length(toward);
      float fade=1.-smoothstep(0.731*viewRadius,viewRadius,z);
      vec2 dq=base.xz-vec2(408.71,796.778);
      vec2 gate=vec2(dot(dq,vec2(.391785,-.920057)),dot(dq,vec2(.920057,.391785)));
      if(gate.x>134. && gate.x<266. && gate.y>13.35 && gate.y<66.)fade=0.;
      if(fade<=0.){
        gl_Position=vec4(0.,0.,2.,1.);
        return;
      }
      toward/=max(.001,z);
      vec2 front=normalize(toward.xz+vec2(.00001,.0));
      vec2 lat=vec2(front.y,-front.x);
      float k=mod(info.x,256.);
      vec2 meta=form[int(k)];
      float tint=mod(info.y,256.)*.003921569;
      float size=.001*seed.w;
      float value=floor(info.y/256.)/164.;
      float width=meta.x*floor(info.x/256.)*.01*mix(.752,1.,1.-step(5.,k));
      float phase=dot(base,vec3(153.841,8.4,78.73));
      float var=fract(phase);
      vec2 u=uv;
      u.x=mix(u.x,1.-u.x,step(.5,var));
      coord=(vec2(mod(k,5.),4.-floor(k*.2))+u*.993+.0035)*.2;
      // Less vertical when looking down. Ground contact stays fixed as the camera rotates.
      float level=clamp(uv.y-meta.y*mix(.76,.94,step(5.,k)),-.18,1.);
      float along=level*size;
      float bend=smoothstep(.1,.93,uv.y)*(.031*sin(.7*base.x+.17*base.z+beat*1.98)+.018*sin(2.15*beat+phase));
      vec3 v=base;
      v.y+=along-size*.013;
      v.xz+=lat*((uv.x-.5)*size*width);
      v.xz+=vec2(.7,.3)*bend*size*clamp(1./size,.107,1.);
      v.xz-=front*(uv.y-.412)*size*smoothstep(.37,.976,toward.y)*.715;
      vec4 mvPosition=modelViewMatrix*vec4(v,1.);
      gl_Position=projectionMatrix*mvPosition;
      float tree=1.-step(5.,k);
      float straw=step(16.5,k);
      float bush=1.-step(9.5,k);
      float gold=step(9.5,k)*(1.-step(14.5,k));
      float herb=step(14.5,k)*(1.-step(16.5,k));
      vec3 tintA=mix(vec3(.774,1.13,.681),vec3(1.135,1.11,.814),tint);
      vec3 tintB=mix(vec3(.761,1.068,.568),vec3(1.116,1.177,.984),tint);
      vec3 strawColor=mix(vec3(.672,1.062,.585),vec3(1.373,1.241,.836),tint);
      vec3 soft=mix(tintB,tintA,bush);
      soft=mix(soft,strawColor,straw);
      soft=mix(soft,vec3(.918,1.57,.944),gold*.73);
      soft*=1.+.172*tree+.287*(bush-tree)+.367*gold-.26*herb;
      // Rounded crown normal approximates the broad lighting across each clump.
      vec3 normal=normalize(vec3(lat.x*(uv.x-.5)*1.86+.39*front.x,.07+level*1.13,lat.y*(uv.x-.5)*1.86+.39*front.y));
      float lit=.61+.64*max(dot(normal,sun),0.)+.22*max(dot(-toward,sun),0.);
      float shadow=mix(.421,1.093,smoothstep(.023,.81,uv.y));
      float clipped=1.-smoothstep(.104,.323,size);
      float distanceSoft=smoothstep(.014,.267,z*.001/max(.002,size));
      float dry=step(9.5,k);
      vec3 dryColor=mix(vec3(.072,.103,.029),vec3(.207,.151,.064),tint);
      vec3 living=mix(vec3(.046,.062,.021),vec3(.106,.123,.058),tint);
      vec3 velvet=mix(vec3(.066,.103,.027),vec3(.116,.137,.047),tint);
      sward=mix(mix(living,dryColor,dry),velvet,clipped);
      sward*=mix(.26,.82,clipped)*mix(.48,1.,uv.y);
      // Converge to the underlying grass albedo as the leaves become sub-pixel.
      float attenuation=1.-(.44*clipped+.18*dry+.23*distanceSoft);
      light=shade*mix(soft,vec3(1.),clipped*.9)*mix(value,1.,.71*clipped);
      light*=mix(lit*shadow,1.,clipped*.8);
      sward*=light;
      light*=attenuation*mix(vec3(1.),vec3(.61,.452,.293),smoothstep(22.,163.,cameraPosition.y));
      cutoff=.436-mix(.014,.18,distanceSoft)+.043*clipped;
      cutoff=mix(.94,cutoff,fade);
      #include <fog_vertex>
     }`,
    fragmentShader:/*glsl*/`
     #include <fog_pars_fragment>
     varying vec2 coord;
     varying vec3 light;
     varying float cutoff;
     varying vec3 sward;
     uniform sampler2D leaf;
     void main(){
       vec4 g=texture2D(leaf,coord);
       if(g.a<=cutoff*.72)discard;
       float alpha=smoothstep(cutoff*.72,cutoff*1.42,g.a);
       gl_FragColor=vec4(g.rgb*light+sward,alpha);
       #include <tonemapping_fragment>
       #include <colorspace_fragment>
       #include <fog_fragment>
     }`
  }));
 }
 const hill=marram(scene,materials[1],plane);
 materials.push(low.material);
 const view=new DataView(plants.buffer,plants.byteOffset,plants.byteLength);
 let o=0;
 const num=()=>{const x=view.getUint32(o,true);o+=4;return x;};
 while(o<plants.length){
   const bytes=num(),layer=num(),count=num();
   const v=()=>new T.Vector3(num()*.025,num()*.001,num()*.025);
   const box=new T.Box3(v(),v()),size=num()*.001;
   const raw=new Uint16Array(count*6);
   MeshoptDecoder.decodeGltfBuffer(new Uint8Array(raw.buffer),count,12,plants.subarray(o,o+bytes),'ATTRIBUTES');
   o+=bytes;
   const g=new T.InstancedBufferGeometry().copy(layer===2?low.geometry:plane);
   const points=new T.InstancedInterleavedBuffer(raw,6,1);
   g.setAttribute('seed',new T.InterleavedBufferAttribute(points,4,0,false));
   g.setAttribute('info',new T.InterleavedBufferAttribute(points,2,4,false));
   g.instanceCount=count;
   const obj=new T.Mesh(g,materials[layer]);
   obj.matrixAutoUpdate=false;
   obj.name=materials[layer].name;
   box.expandByScalar(size*1.72);
   g.boundingSphere=box.getBoundingSphere(new T.Sphere());
   obj.visible=false;scene.add(obj);
   batches.push({box,obj,layer});
 }
 const cast=[new T.Vector3(1.45,1.43,1.39),new T.Vector3(1.614,.92,.689),new T.Vector3(.139,.159,.304)];
 const dirs=[new T.Vector3(.627,.742,.238),new T.Vector3(-.958,.081,.276),new T.Vector3(.54,.573,.61)];
 return (camera,point,detail,dark,time)=>{
   const slot=dark<.2?0:dark>.8?2:1;
   beat.value=time;shade.value.copy(cast[slot]);sun.value.copy(dirs[slot]);
   hill(camera,detail);
   const radii=detail?[Math.min(1660,maxD[0]+Math.max(0,camera.position.y-33)*2.34),maxD[1],maxD[2]]:minD;
   for(const [n,m] of materials.entries())m.uniforms.viewRadius.value=radii[n];
   for(const {box,obj,layer} of batches){
      obj.visible=radii[layer]>0&&box.distanceToPoint(camera.position)<radii[layer];
   }
 };
}
