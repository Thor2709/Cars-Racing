// Instanced, orientation-correct views of the parametric people in track/spectators.py.
import * as T from "three";
import people from "./env/supporters.webp";
import {texture,add} from "./tiles";
export function random(seed=8307){
 let n=seed;
 return ()=>{n=Math.imul(16807,n)>>>0;return (n&0x7fffffff)/2147483648;};
}
export async function supporters(scene,session){
 const atlas=await texture(people,false,2,true,true);
 const mat=new T.ShaderMaterial({
  name:"Supporters",side:T.DoubleSide,fog:true,
  uniforms:{...T.UniformsUtils.clone(T.UniformsLib.fog),film:{value:atlas},session},
  vertexShader:/*glsl*/`
   uniform vec4 session;
   attribute vec4 skyReach;
   attribute vec4 seat;
   attribute vec4 heading;
   varying vec2 coord;
   varying vec3 tint;
   varying float lod;
   varying vec2 clothing;
   #include <fog_pars_vertex>
   void main(){
     vec2 toward=cameraPosition.xz-seat.xz;
     float d=max(length(toward),.01);
     toward/=d;
     vec2 side=vec2(toward.y,-toward.x);
     float angle=acos(clamp(dot(toward,heading.xy),-1.,1.));
     float pick=floor(angle*.95493+.5);
     float card=4.*mod(heading.z,64.)+pick;
     clothing=vec2(fract(sin(dot(seat.xz,vec2(22.913,85.799)))*9281.53),step(63.5,heading.z));
     vec2 lookUV=uv;
     if(dot(side,heading.xy)<0.)lookUV.x=1.-lookUV.x;
     coord=(vec2(mod(card,16.),15.-floor(card/16.))+lookUV*.988+.006)/vec2(16.,16.);
     float phase=seat.x*7.11+seat.z*.631+seat.y*.53;
     float upper=smoothstep(.315,.85,uv.y);
     float cheer=sin(4.92*session.x+phase)*.027;
     float live=sin(1.73*session.x+phase*.19)*.019;
     vec3 p=seat.xyz;
     p.xz+=side*((uv.x-.5)*seat.w+upper*(live+cheer));
     p.y+=uv.y*2.*seat.w+upper*cheer;
     vec4 mvPosition=modelViewMatrix*vec4(p,1.);
     gl_Position=projectionMatrix*mvPosition;
     tint=mix(vec3(1.09,1.054,1.),vec3(.29,.346,.493),session.y)*heading.w;
     float natural=session.y<.16?skyReach.g:session.y<.39?skyReach.a:session.y<.78?skyReach.b:1.;
     float diffuse=mix(.446+.554*skyReach.x,1.,.78*smoothstep(.7,1.,session.y));
     float shade=1.-natural;
     // Individual samples replace a single guessed shadow for a whole terrace.
     tint*=diffuse*(1.18-.59*shade)*mix(vec3(1.),vec3(.826,.91,1.014),shade);
     tint*=.46+.59*smoothstep(.093,.556,uv.y);
     lod=smoothstep(50.,238.,d);
     #include <fog_vertex>
   }
  `,
  fragmentShader:/*glsl*/`
   varying vec2 coord;
   varying vec3 tint;
   varying float lod;
   varying vec2 clothing;
   uniform sampler2D film;
   #include <fog_pars_fragment>
   void main(){
      vec4 body=texture2D(film,coord);
      if(body.a<mix(.423,.215,lod))discard;
      // Hospitality and public grandstands have different dress mixes.
      // Keep the faces, caps, arms, and shoes from the selected person.
      float h=fract(coord.y*16.);
      float torso=smoothstep(.229,.372,h)*(1.-smoothstep(.653,.737,h));
      float select=1.-step(mix(.494,.96,clothing.y),clothing.x);
      float hue=fract(clothing.x*3.791);
      float light=dot(body.rgb,vec3(.415,.433,.152));
      float hit=smoothstep(.037,.172,body.r-body.g)*smoothstep(.073,.298,body.r-body.b);
      vec3 cloth=hue<.264?vec3(.04,.049,.08):hue<.481?vec3(.046,.091,.261):
                 hue<.781?vec3(1.66,1.647,1.567):hue<.869?vec3(.139,.446,.357):
                 hue<.943?vec3(.881,.086,.082):vec3(.479,.487,.598);
      body.rgb=mix(body.rgb,cloth*light,torso*hit*select);
      body.rgb=mix(body.rgb,vec3(dot(body.rgb,vec3(.233,.601,.166))),.028+.042*lod);
      // Match the orange/neutral balance in the stands. Avoid turning the
      // hospitality terraces into a continuous block of orange uniforms.
      body.rgb*=mix(vec3(1.023,.981,.992),vec3(.947,1.023,1.164),clothing.y);
      gl_FragColor=vec4(tint*body.rgb,1.);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
      #include <fog_fragment>
   }
  `
 });
 return population(scene,mat);
}
export function population(scene,mat){
 const rows=[];
 const plane=new T.PlaneGeometry(1,1);
 function put(entries,label){
   if(!entries.length)return;
   const g=new T.InstancedBufferGeometry().copy(plane);
   if(label.startsWith("Hospitality"))for(let j=6;j<entries.length;j+=8)if(entries[j]<48)entries[j]+=64;
   g.instanceCount=entries.length/8;
   const seats=new T.InstancedInterleavedBuffer(new Float32Array(entries),8,1);
   g.setAttribute('seat',new T.InterleavedBufferAttribute(seats,4,0));
   g.setAttribute('heading',new T.InterleavedBufferAttribute(seats,4,4));
   const mesh=add(scene,g,mat,false,false,label);
   let box=new T.Box3(),v=new T.Vector3();
   for(let i=0;i<entries.length;i+=8)box.expandByPoint(v.fromArray(entries,i));
   box.expandByScalar(2.07);
   g.boundingSphere=box.getBoundingSphere(new T.Sphere());
   rows.push(mesh);
 }
 let rand=random();
 function stand(basis,config){
   const {side,rows,height,width,rake,pitch,name}=config;
   const {base,right,front}=basis;
   const bays=Math.round(width/11.7),gap=width/bays;
   const seatCount=Math.max(9,Math.floor((gap-1.22)/.515));
   const roof=name==="Main",main=roof||name==="Pit";
   const pose=new T.Vector3();
   let list=[];
   for(let i=0;i<rows;i++){
     for(let j=0;j<bays;j++){
       const start=j*gap-width*.5+.61;
       let level=height+rake*i;
       for(let k=0;k<seatCount;k++){
         if(rand()<(main?.048:.051))continue;
         let along=start+(gap-1.22)*(k+.5)/seatCount+(rand()-.5)*.093;
         let d=side*(i+.569)*pitch;
         let t=-side,tilt=rand()*.716-.358;
         let dx=t*right.x*Math.cos(tilt)+front.x*Math.sin(tilt),dz=t*right.z*Math.cos(tilt)+front.z*Math.sin(tilt);
         let standing=rand()<(i>rows-3?.806:i===0?.46:.328);
         let view=standing?32+Math.floor(16*rand()):Math.floor(32*rand());
         if(rand()<.051)view=standing?39:29;
         pose.copy(base).addScaledVector(front,along).addScaledVector(right,d);
         const edge=T.MathUtils.smoothstep(i/rows,0,.9);
         let shade=(roof?.743-.174*edge:.831)*(.613+.796*rand());
         if(main)shade*=.891+.109*Math.sin(j*7.742+i*.712);
         list.push(pose.x,level+(standing?0:.03),pose.z,.839+.218*rand(),dx,dz,view,shade);
       }
     }
   }
   put(list,"Crowd · "+name);
 }
 function update(cam,p,high){
  for(const mesh of rows){
    const b=mesh.geometry.boundingSphere;
    mesh.visible=b.center.distanceTo(cam.position)-b.radius<(high?476:286);
  }
 }
 return {put,stand,update,rows};
}
