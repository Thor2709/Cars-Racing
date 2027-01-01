import * as T from "three";
import {frame} from "./coords";
import {add} from "./tiles";
const V=T.Vector3;
const v=p=>new V(...p);
const LUT=new Map();
function color(rgb){
 if(!LUT.has(rgb))LUT.set(rgb,new T.Color(rgb));
 return LUT.get(rgb);
}
export function axes(s=0,delta=0,angle=0,height=0){
 const fr=frame(s);
 const base=fr.p.clone().addScaledVector(fr.right,delta);base.y=height;
 const normal=fr.right.clone().applyAxisAngle(new V(0,1,0),-angle);
 return {base,front:new V(normal.z,0,-normal.x),right:normal};
}
// Local axes are [longitudinal distance along the tangent, elevation, transverse offset].
// This also works at a fixed world-space landmark, without bending a building to the course.
export class Builder {
 constructor(basis=axes(),name="Circuit"){
   this.name=name;
   this.basis=basis;
   this.pt=[];this.faces=[];this.active=true;
 }
 at(s,h,x){
   const {base,front,right}=this.basis;
   return [base.x+s*front.x+x*right.x,base.y+h,base.z+s*front.z+x*right.z];
 }
 plane(a,b,c,d,paint=0xffffff,mode=0,extra=0,flip=false){
   const id=this.pt.length/10,C=color(paint);
   for(let [p,u,t] of [[a,0,0],[b,1,0],[c,1,1],[d,0,1]]){
     this.pt.push(...this.at(...p),C.r,C.g,C.b,flip?1-u:u,t,mode,extra);
   }
   this.faces.push(id,id+1,id+2,id,id+2,id+3);
 }
 face(p,q,r,t,rgb,m=0,aux=0,flip=false){this.plane(p,q,r,t,rgb,m,aux,flip);}
 // Vertical section on a side wall, or transverse fascia facing approaching cars.
 side(s0,s1,y0,y1,x,rgb,m=0,aux=0,reverse=false){
   this.plane([s0,y0,x],[s1,y0,x],[s1,y1,x],[s0,y1,x],rgb,m,aux,reverse);
 }
 across(s,x0,x1,y0,y1,rgb,m=0,aux=0,reverse=false){
   this.plane([s,y0,x0],[s,y0,x1],[s,y1,x1],[s,y1,x0],rgb,m,aux,reverse);
 }
 // The bottom line can be tilted across the width, as on a roof or a terrace.
 slab(a,b,x0,x1,h0,h1,rgb,m=0,aux=0,reverse=false){
   this.plane([a,h0,x0],[b,h0,x0],[b,h1,x1],[a,h1,x1],rgb,m,aux,reverse);
 }
 box(s,y,x,ds,dy,dx,rgb,m=0,aux=0){
   const a=s-ds*.5,b=s+ds*.5,u=y-dy*.5,t=y+dy*.5,l=x-dx*.5,r=x+dx*.5;
   this.across(a,l,r,u,t,rgb,m,aux);
   this.across(b,r,l,u,t,rgb,m,aux);
   this.side(a,b,u,t,r,rgb,m,aux);
   this.side(b,a,u,t,l,rgb,m,aux);
   this.slab(a,b,r,l,t,t,rgb,m,aux);
   this.slab(a,b,l,r,u,u,rgb,m,aux);
 }
 beam(a,b,width,depth,rgb,m=2,closed=false){
   const n=v(b).sub(v(a));
   if(n.lengthSq()<1e-9)return;
   n.normalize();
   const r=new V(0,1,0);
   if(Math.abs(n.y)>.985)r.set(1,0,0);
   const u=new V().crossVectors(r,n).normalize();
   const w=new V().crossVectors(n,u);
   const ring=p=>[[1,-1],[1,1],[-1,1],[-1,-1]].map(([i,j])=>
      v(p).addScaledVector(u,i*width*.5).addScaledVector(w,j*depth*.5).toArray());
   const P=ring(a),Q=ring(b);
   for(let j=0;j<4;j++){
     const k=(j+1)&3;
     this.plane(P[j],P[k],Q[k],Q[j],rgb,m);
   }
   if(closed){
     this.plane(...P.slice().reverse(),rgb,m);
     this.plane(...Q,rgb,m);
   }
 }
 truss(a,b,rise,step,width,steel,m=2){
   const h=new V(0,rise,0),n=Math.max(1,Math.round(v(b).distanceTo(v(a))/step));
   this.beam(a,b,width,width,steel,m);
   this.beam(v(a).add(h).toArray(),v(b).add(h).toArray(),width,width,steel,m);
   let prev=a;
   for(let j=1;j<=n;j++){
     let q=v(a).lerp(v(b),j/n).addScaledVector(h,j%2).toArray();
     this.beam(prev,q,width*.58,width*.58,steel,m);prev=q;
   }
 }
 finish(scene,mat,cast=true,receive=true){
   if(!this.faces.length)return;
   const g=new T.BufferGeometry(),buffer=new T.InterleavedBuffer(Float32Array.from(this.pt),10);
   for(let [name,count,k] of [['position',3,0],['color',3,3],['uv',2,6],['style',2,8]])
     g.setAttribute(name,new T.InterleavedBufferAttribute(buffer,count,k));
   g.setIndex(this.faces);
   g.computeVertexNormals();
   this.pt=[];this.faces=[];
   return add(scene,g,mat,cast,receive,this.name);
 }
}
export function collection(scene){
 const pieces=[];
 function save(builder,m,limit=580,cast=true){
   const mesh=builder.finish(scene,m,cast);
   if(mesh)pieces.push({mesh,limit,cast});
   return mesh;
 }
 const update=(cam,p,high)=>{
  for(let {mesh,limit,cast} of pieces){
    const sphere=mesh.geometry.boundingSphere;
    let distance=cam.position.distanceTo(sphere.center)-sphere.radius;
    const aerial=limit>=310?Math.max(cam.position.y-41.,0.)*3.93:0.;
    mesh.visible=distance<limit*(high?1:.614)+aerial;
    mesh.castShadow=cast&&distance<116;
  }
 };
 return {pieces,save,update};
}
