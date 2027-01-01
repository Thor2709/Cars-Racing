import {wetRoad} from "./surface";
import * as T from "three";
// Illuminate the actual banked road in each car's reference frame. This keeps the
// footprint attached to the wheels through Hugenholtz and Arie Luyendyk.
const shader=/*glsl*/ `
varying vec3 contactP;
uniform mat4 carSpace[8];
uniform vec4 circuits[8];
uniform vec4 accents[8];
uniform vec4 bulbs[8];
uniform vec4 axles[8],ends[8],ports[8];
uniform int carCount;
uniform float wetGlare;
float pulse(vec2 a){return exp(-dot(a,a));}
vec4 footprint(){
 vec3 scatter=vec3(0.);
 float shade=1.;
 for(int j=0;j<8;++j){
    if(j>=carCount)break;
    vec3 local=(carSpace[j]*vec4(contactP,1.)).xyz;
    if(local.z<-(bulbs[j].w>1.5?64.:32.) || local.z>6. || abs(local.y)>3.1 || abs(local.x)>9.7)continue;
    vec4 lamp=circuits[j];
    vec2 port=vec2(abs(local.x),local.z);
    vec2 t=abs(port);
    vec4 edges=ends[j];
    if(t.y<5.4 && t.x<5.7){
      vec4 wheel=axles[j];
      float halfLength=.5*(wheel.y-wheel.w);
      float zBody=port.y-.5*(wheel.y+wheel.w);
      float width=(wheel.x+wheel.z)*.5;
      vec2 footprintUV=vec2(t.x,abs(zBody));
      vec2 chassis=max(footprintUV-vec2(width-.29,halfLength-.052),0.);
      float occlusion=.67*pulse(chassis*vec2(1.64,1.39))+.236*pulse(t*vec2(.72,.36));
      occlusion+=.69*pulse((port-wheel.xy)*vec2(4.87,3.57));
      occlusion+=.69*pulse((port-wheel.zw)*vec2(4.87,3.57));
      shade*=max(.065,1.-occlusion);
      if(lamp.x>.0){
        vec2 ledge=max(footprintUV-vec2(width-.175,halfLength+.179),0.);
        float rim=pulse(ledge*vec2(1.16,1.36));
        float tube=pulse(vec2((t.x-width-.13)*3.09,max(abs(zBody)-halfLength+.54,0.)*2.33));
        float bumper=pulse(vec2(max(t.x-.52,0.)*2.12,(local.z-edges.w-.095)*3.31));
        bumper+=pulse(vec2(max(t.x-.467,0.)*2.24,(local.z-edges.y+.141)*3.48));
        float overhang=clamp(.167+shade*1.24,.29,1.);
        scatter+=accents[j].rgb*(.331*rim+.59*tube+.485*bumper)*lamp.x*overhang;
      }
      if(lamp.z>.01)scatter+=vec3(.65,.013,.003)*lamp.z*pulse((port-vec2(edges.z,edges.w+.37))*vec2(1.96,1.62));
      if(ports[j].w>.5){
        vec2 q=port-vec2(edges.z,edges.w+.62);
        scatter+=bulbs[j].rgb*(.115*pulse(q*vec2(1.72,.97)));
      }
      if(lamp.w>.01){
        bool side=accents[j].w>0.;
        vec4 source=ports[j];
        vec2 box=vec2(source.z>.5?local.x:t.x,local.z);
        vec2 spot=(box-source.xy)*(side?vec2(1.63,1.81):vec2(2.04,1.42));
        vec3 plasma=mix(accents[j].rgb,vec3(1.,.27,.018),float(side));
        scatter+=plasma*pulse(spot)*lamp.w*(.5+.23*source.z+.11*float(side));
      }
    }
    if(wetGlare>.0 && local.z>edges.w && lamp.z>.0){
       vec3 eye=(carSpace[j]*vec4(cameraPosition,1.)).xyz;
       float l=local.z-edges.w;
       // Reflected tail-light streaks point towards the viewer. Limit
       // the lobe along the local road normal to protect distant glints.
       float facing=smoothstep(.1,2.4,eye.z-local.z);
       float along=clamp(l/max(eye.z-edges.w,.2),0.,1.);
       float a=abs(local.x-eye.x*along)-edges.z*(1.-along);
       float spread=.135+.049*l;
       float glint=exp(-a*a/(spread*spread)-.31*l);
       scatter+=vec3(.838,.036,.008)*wetGlare*lamp.z*facing*glint;
    }
    float z=edges.y-local.z;
    if(lamp.y>.001 && z>0.){
       // A soft asymmetric dipped pattern for right-hand traffic. Both
       // patches are evaluated in chassis space on the banked road surface.
       float wide=step(1.5,bulbs[j].w);
       float right=smoothstep(-1.5,1.5,local.x);
       float reach=mix(18.+10.*right,57.,wide);
       float spread=.279+mix(.181,.106,wide)*z;
       float x=(t.x-edges.x-z*.038)/spread;
       float cone=exp(-x*x*.938)*smoothstep(.25,2.9,z)*exp(-z*mix(.098,.056,wide));
       float fade=1.-smoothstep(.61*reach,reach,z);
       float close=pulse(vec2(t.x*.74,(z-1.9)*.72))*.11;
       if(bulbs[j].w<.5)close+=.176*pulse(vec2((t.x-.96)*.55,(z-3.32)*.49));
       float glint=wetGlare*.26*exp(-abs(t.x-edges.x)*2.4-z*.134);
       scatter+=bulbs[j].rgb*lamp.y*(cone*(.37+.123*wide)*fade+close+glint);
    }
 }
 return vec4(scatter,shade);
}
`;
export function contact(scene){
 const carSpace=Array.from({length:8},()=>new T.Matrix4());
 const vectors=()=>Array.from({length:8},()=>new T.Vector4());
 const circuits=vectors(),accents=vectors(),bulbs=vectors();
 const axles=vectors(),ends=vectors(),ports=vectors();
 const carCount={value:0};
 const visited=new Set();
 scene.traverse(o=>{
    const m=o.material;
    if(!m?.isMeshStandardMaterial||!m.userData.road||visited.has(m))return;
    visited.add(m);
    const compile=m.onBeforeCompile.bind(m),oldKey=m.customProgramCacheKey();
    m.customProgramCacheKey=()=>oldKey+"-contact";
    m.onBeforeCompile=(s,r)=>{
      compile(s,r);
      Object.assign(s.uniforms,{wetGlare:wetRoad,carSpace:{value:carSpace},circuits:{value:circuits},accents:{value:accents},bulbs:{value:bulbs},axles:{value:axles},ends:{value:ends},ports:{value:ports},carCount});
      s.vertexShader="varying vec3 contactP;\n"+s.vertexShader.replace("#include <project_vertex>","#include <project_vertex>\ncontactP=(modelMatrix*vec4(transformed,1.)).xyz;");
      s.fragmentShader=shader+s.fragmentShader.replace("#include <opaque_fragment>",`
        vec4 localLight=footprint();
        outgoingLight=outgoingLight*localLight.a+localLight.rgb*clamp(diffuseColor.rgb*4.53+.26,vec3(.295),vec3(1.25));
        #include <opaque_fragment>`);
    };
 });
 return (cars,dark)=>{
    carCount.value=cars.length;
    cars.forEach((car,j)=>{
      const {trim,amp,lampColor,rig}=car.driver;
      const [front,rear]=car.wheels,fp=front.wh.position,rp=rear.wh.position;
      axles[j].set(Math.abs(rp.x),rp.z,Math.abs(fp.x),fp.z);
      const head=rig.lamps[0],tail=rig.stops[0],tailpipe=rig.jets[0];
      const hx=head?Math.abs(head[0]):.62,hz=head?head[2]:fp.z-.792;
      const tx=tail?Math.abs(tail[0]):.66,tz=tail?tail[2]:rp.z+.781;
      ends[j].set(hx,hz,tx,tz);
      if(tailpipe){
        const single=rig.jets.length===1;
        const dx=car.id===3?.316:0,dz=car.id===3?-.171:.52;
        ports[j].set(single?tailpipe[0]:Math.abs(tailpipe[0])+dx,tailpipe[2]+dz,+single,0);
      }
      ports[j].w=+car.driver.reverse;
      carSpace[j].copy(car.root.matrixWorld).invert();
      circuits[j].copy(amp);
      circuits[j].x*=.25+.79*dark;
      circuits[j].y*=.25+.88*dark;
      circuits[j].z*=.41+.51*dark;
      accents[j].set(trim.r,trim.g,trim.b,car.id===3?1:0);
      bulbs[j].set(lampColor.r,lampColor.g,lampColor.b,car.driver.full?2:car.driver.fog?0:1);
    });
 };
}
