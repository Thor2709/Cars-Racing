// Coast out to 3.2 km from the centre. PDOK plus an exact shared edge with
// the lidar ground. All horizontal distances are in RD metres, +Z south.
import * as T from 'three';
import field from './env/coast.bin';
import orthophoto from './env/horizon.webp';
import houses from './env/town.bin';
import waterline from './env/shore.bin';
import {texture,add} from './tiles';
import observation from "./env/ephemeris.json";
import rays from './env/sun.json';

const attr=(g,k,a,n,norm=false)=>g.setAttribute(k,new T.BufferAttribute(a,n,norm));
const edge=new Int16Array(waterline.buffer,waterline.byteOffset,3200);
export function beach(x,z){
  const u=T.MathUtils.clamp((z+2399)*.5,.0,3198.99),j=Math.floor(u);
  return x-.1*T.MathUtils.lerp(edge[j],edge[j+1],u-j);
}
// Offshore, the first classified point previously extended like a shelf into the water.
export function seabed(x,y,z){
  if(x>1220.)return y;
  const d=beach(x,z);
  if(d<.01)return Math.max(-1.3,d*.027)-.08;
  if(d<58.)return T.MathUtils.lerp(Math.min(d*.027,y),y,T.MathUtils.smoothstep(d,4.,58.));
  return y;
}
export const landTone=/*glsl*/`
 vec3 district(vec2 uv){
  vec3 rgb=texture2D(ortho,(uv+2400.)/6400.).rgb;
  float value=dot(rgb,vec3(.233,.66,.107));
  vec3 matte=max(vec3(.009),rgb*1.16-value*.16);
  float canopy=smoothstep(.003,.051,rgb.g-rgb.b)*(1.-smoothstep(.16,.36,value));
  return matte*mix(vec3(.944,.923,.919),vec3(.643,.521,.357),canopy);
 }
`;
function fields(scene,ortho){
 const data=new DataView(field.buffer,field.byteOffset,field.byteLength);
 let n=data.getUint32(0,true),b=data.getUint32(4,true),count=data.getUint32(8,true);
 const g=new T.BufferGeometry(),xyz=new Float32Array(n*3),normals=new Int8Array(n*3),extras=new Float32Array(n*2);
 let offset=12+b*12;
 for(let j=0;j<n;j++){
   let k=offset+j*12,exact=12+j*12;
   const x=j<b?data.getFloat32(exact,true):data.getUint16(k,true)*.1-2400;
   const y=j<b?data.getFloat32(exact+4,true):data.getUint16(k+2,true)*.01-10;
   const z=j<b?data.getFloat32(exact+8,true):data.getUint16(k+4,true)*.1-2400;
   xyz[j*3]=x;xyz[j*3+1]=seabed(x,y,z);xyz[j*3+2]=z;
   normals[j*3]=data.getInt8(k+8);normals[j*3+1]=data.getInt8(k+9);normals[j*3+2]=data.getInt8(k+10);
   extras[j*2]=data.getInt16(k+6,true)*.04;extras[j*2+1]=data.getUint8(k+11)/16;
 }
 attr(g,'position',xyz,3);attr(g,'normal',normals,3,true);attr(g,'shore',extras,2);
 g.setIndex(new T.BufferAttribute(new Uint16Array(data.buffer,data.byteOffset+offset+12*n,count),1));
 const m=new T.MeshStandardMaterial({roughness:.944,color:0xffffff});
 m.name='Dune reserve and beach fringe';m.customProgramCacheKey=()=>'coastland';
 m.onBeforeCompile=s=>{
   s.uniforms.ortho={value:ortho};
   s.vertexShader='varying vec4 domain; attribute vec2 shore;\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
    domain=vec4(position.xz,shore);`);
   s.fragmentShader='varying vec4 domain;uniform sampler2D ortho;\n'+landTone+s.fragmentShader.replace('#include <map_fragment>',`
     vec3 rural=district(domain.xy);
     vec3 sand=mix(vec3(.302,.236,.163),vec3(.543,.457,.339),smoothstep(-5.,76.,domain.z));
     float wet=1.-smoothstep(22.,126.,domain.z);
     diffuseColor.rgb=mix(rural,sand,wet*(.75+.22*(1.-smoothstep(6.,116.,domain.z))));
     diffuseColor.rgb*=1.-.058*smoothstep(.15,6.5,domain.w);
   `);
 };
 return add(scene,g,m,false,false,"Horizon · coastal terrain");
}
function coastalTown(scene,u){
 const townMaterial=new T.ShaderMaterial({
   side:T.DoubleSide,fog:true,uniforms:u,name:"Zandvoort aan Zee",
   vertexShader:`
    #include <fog_pars_vertex>
    attribute vec3 colour;
    attribute vec2 lot;
    varying vec3 wallTint;
    varying vec4 level;
    varying float facing;
    uniform vec4 skyGrade;
    void main(){
      vec4 mvPosition=modelViewMatrix*vec4(position,1.);
      gl_Position=projectionMatrix*mvPosition;
      wallTint=colour*colour;
      facing=dot(normal,skyGrade.xyz);
      float d=normal.x*position.z-normal.z*position.x;
      level=vec4(d*.337,lot.x*.125,lot.y,normal.y);
      #include <fog_vertex>
    }`,
   fragmentShader:`
    #include <fog_pars_fragment>
    varying vec3 wallTint;
    varying vec4 level;
    varying float facing;
    uniform vec4 skyGrade;
    void main(){
      float timeSlot=skyGrade.w;
      float pulse=fract(level.z*7.35);
      float curtain=smoothstep(.75,1.,timeSlot);
      vec3 diffuse=mix(vec3(.497,.537,.584),vec3(.121,.132,.224),timeSlot);
      vec3 lit=mix(vec3(.938,.814,.719),vec3(.127,.136,.217),timeSlot)*max(facing,0.);
      vec3 outRGB=wallTint*(diffuse+lit);
      vec2 uv=level.xy;
      vec2 cell=floor(uv);
      vec2 aa=clamp(fwidth(uv),.015,.45);
      vec2 gate=1.-smoothstep(vec2(.29)-aa,vec2(.29)+aa,abs(fract(uv)-.5));
      float glint=fract(sin(dot(cell,vec2(2.714,11.47))+level.z)*437.211);
      float pane=gate.x*gate.y*(1.-step(.5,level.w));
      float res=smoothstep(.466,1.63,length(fwidth(uv)));
      pane=mix(pane,.31*(1.-step(.5,level.w)),res);
      outRGB*=1.-pane*(.54+.2*pulse-.187*glint);
      outRGB+=pane*mix(step(.693,glint),.208,res)*curtain*vec3(.92,.659,.293);
      gl_FragColor=vec4(outRGB,1.);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
      #include <fog_fragment>
    }`
 });
 const q=new DataView(houses.buffer,houses.byteOffset,houses.byteLength);
 let j=0;const list=[];
 while(j<q.byteLength){
    const n=q.getUint32(j,true);j+=4;
    const g=new T.BufferGeometry(),xyz=new Float32Array(n*3),rgb=new Uint8Array(n*3),normal=new Int8Array(n*3),level=new Uint8Array(n*2);
    for(let i=0;i<n;i++,j+=14){
      xyz[i*3]=q.getUint16(j,true)*.1-2400;
      xyz[i*3+1]=q.getUint16(j+2,true)*.01-10;
      xyz[i*3+2]=q.getUint16(j+4,true)*.1-2400;
      for(let k=0;k<3;k++){normal[i*3+k]=q.getInt8(j+6+k);rgb[i*3+k]=q.getUint8(j+9+k);}
      level[i*2]=q.getUint8(j+12);level[i*2+1]=q.getUint8(j+13);
    }
    attr(g,'position',xyz,3);attr(g,'normal',normal,3,true);attr(g,'colour',rgb,3,true);attr(g,'lot',level,2);
    list.push(add(scene,g,townMaterial,false,false,'Beachfront · '+list.length));
 }
 return list;
}
function sea(scene,u){
 // The shore itself follows the measured MSL contour. Run-up is illustrative.
 const g=new T.PlaneGeometry(6070,8240);g.rotateX(-Math.PI/2);g.translate(-1830,.024,800);
 const m=new T.ShaderMaterial({name:"North Sea",uniforms:u,fog:true,
   vertexShader:`
     #include <fog_pars_vertex>
     varying vec3 seaPoint;
     void main(){seaPoint=position;vec4 mvPosition=viewMatrix*vec4(position,1.);gl_Position=projectionMatrix*mvPosition;
     #include <fog_vertex>
     }`,
   fragmentShader:`
     #include <fog_pars_fragment>
     varying vec3 seaPoint;
     uniform float tick;
     uniform vec4 skyGrade;
     float hash(vec2 p) {
        vec3 q=fract(p.xyx*vec3(.10813,.12312,.19877));
        q+=dot(q,q.yzx+19.2);return fract((q.y+q.x)*q.z);
     }
     float band(vec2 p){
       vec2 k=floor(p),f=fract(p);f=f*f*(3.-2.*f);
       return mix(mix(hash(k),hash(k+vec2(1.,0.)),f.x),mix(hash(k+vec2(0.,1.)),hash(k+vec2(1.)),f.x),f.y);
     }
     void main(){
       vec2 p=seaPoint.xz;
       vec3 look=normalize(cameraPosition-seaPoint);
       float d=length(cameraPosition-seaPoint);
       vec2 slosh=vec2(.93*p.x+.361*p.y,.93*p.y-.361*p.x);
       vec2 motion=vec2(tick*.914,tick*.54);
       float sw=band(slosh*vec2(.172,.041)-motion*.28);
       float ripple=band(slosh*vec2(.421,.194)+motion*.482);
       float deep=band(slosh*.009);
       vec3 n=normalize(vec3(.086*(sw-.5),1.,.11*(ripple-.5)));
       float sun=dot(skyGrade.xyz,reflect(-look,n));
       float highlight=pow(max(0.,sun),301.);
       float f=pow(1.-clamp(look.y,0.,1.),5.);
       vec3 a=mix(vec3(.021,.054,.091),vec3(.044,.134,.133),.26*sw+.64*deep);
       float highSea=(1.-smoothstep(.0,.32,skyGrade.w))*smoothstep(28.,217.,cameraPosition.y);
       vec3 atlantic=mix(vec3(.032,.088,.247),vec3(.033,.132,.348),smoothstep(2410.,4310.,d));
       atlantic*=.92+.16*band(slosh*vec2(.01,.00068))+.064*deep;
       a=mix(mix(a,vec3(.342,.471,.572),.43*f),atlantic,highSea);
       vec3 tint=mix(vec3(1.),vec3(.262,.237,.363),skyGrade.w);
       vec3 colour=(a*(.821+.439*ripple)+vec3(4.21,2.35,1.235)*highlight)*tint;
       gl_FragColor=vec4(colour,1.);
       #include <tonemapping_fragment>
       #include <colorspace_fragment>
       vec3 unfogged=gl_FragColor.rgb;
       #include <fog_fragment>
       gl_FragColor.rgb=mix(gl_FragColor.rgb,unfogged,highSea*.72);
     }`});
 return add(scene,g,m,false,false,"North Sea · swell");
}
export const outerPhoto=()=>texture(orthophoto,false,2,true);
export function coast(scene,ortho){
 const u={...T.UniformsUtils.clone(T.UniformsLib.fog),skyGrade:{value:new T.Vector4()},tick:{value:0}};
 const terrain=fields(scene,ortho),town=coastalTown(scene,u),seaMesh=sea(scene,u);
 const lit=[...rays,observation.moon.direction];
 return (cam,detail,dark,time)=>{
   let ray=lit[dark<.2?0:dark>.8?3:dark<.38?2:1];u.skyGrade.value.set(...ray,dark);u.tick.value=time;
   const on=detail||cam.position.y>23.;
   const cut=dark>.76&&cam.position.y<32.;
   terrain.visible=on;seaMesh.visible=on&&!cut;
   for(const b of town){
     let box=b.geometry.boundingSphere;
     b.visible=on&&cam.position.distanceTo(box.center)-box.radius<(cut?665:2020+Math.max(cam.position.y-39,0)*1.6);
   }
 };
}
