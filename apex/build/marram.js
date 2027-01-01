// A separate seeded group immediately below the Slotemaker club, visible
// from the long TV lens at the apex and the track 30 m below the terrace.
// Height comes from the same WebAssembly profile used by the suspension.
import * as T from 'three';
import {frame} from './coords';
export function marramRoots(){
 let state=0xd50e13a3;
 const next=()=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return (state>>>8)*5.960464477539063e-8;};
 const packed=[];
 function put(q,edge,height,tint,type,width){
   const p=q.at(edge+q.half);
   packed.push(Math.round(p.x*40),Math.round(p.y*1000)-16,Math.round(p.z*40),Math.round(height*1000),type+256*Math.round(width*100),Math.round(255*tint)+256*(107+Math.round(next()*49)));
 }
 for(let line=0;line<305;line++){
   const s=1016.12+line*.305+next()*.317,q=frame(s);
   let min=9.54+.338*Math.sin(s*.371);
   let max=14.23+.653*Math.sin(.26*s)+.448*Math.cos(s*.52);
   // Pull the shoulder back around the break at the marshal opening.
   if(s>1101.)max-=Math.min(4.,.584*(s-1101.));
   for(let edge=min+next()*.229;edge<max;edge+=.165+.384*next()){
     const d=(edge-min)/(max-min);
     const cover=.45+.18*Math.cos(s*.516+d*4.02)+.251*Math.sin(s*.287+d*6.04);
     const brown=next()*.239+.531+.184*Math.sin(s*.171+d);
     if(next()>cover+.236)continue;
     const small=next()>.837;
     let h=(.292+.429*next())*(.644+cover*.846)*(.796+.2*d);
     const kind=small?15:17+Math.floor(8*next());
     put(q,edge,h,brown,kind,.74+.685*next());
   }
 }
 return new Uint16Array(packed);
}
export function marram(scene,source,plane){
 const raw=marramRoots();
 const g=new T.InstancedBufferGeometry().copy(plane);
 const points=new T.InstancedInterleavedBuffer(raw,6,1);
 g.setAttribute('seed',new T.InterleavedBufferAttribute(points,4,0,false));
 g.setAttribute('info',new T.InterleavedBufferAttribute(points,2,4,false));
 g.instanceCount=raw.length/6;
 const box=new T.Box3(),q=new T.Vector3();
 for(let i=0;i<raw.length;i+=6)box.expandByPoint(q.set(raw[i]*.025,raw[i+1]*.001,raw[i+2]*.025));
 box.expandByScalar(2.24);g.boundingSphere=box.getBoundingSphere(new T.Sphere());
 const m=new T.ShaderMaterial({
   uniforms:{...source.uniforms,viewRadius:{value:343}},
   vertexShader:source.vertexShader,
   fragmentShader:source.fragmentShader,fog:true,side:T.DoubleSide,alphaToCoverage:true
 });
 m.name="Marram on the club slope";
 const mesh=new T.Mesh(g,m);
 mesh.matrixAutoUpdate=false;mesh.name=m.name;
 scene.add(mesh);
 return (camera,detail)=>{
   const radius=detail?343:88;
   mesh.visible=box.distanceToPoint(camera.position)<radius;
   m.uniforms.viewRadius.value=radius;
 };
}
