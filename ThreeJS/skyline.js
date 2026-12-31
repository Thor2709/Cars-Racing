
// Fan-zone observation wheel. The visitor guide gives the site, heights and the
// number of cabins are estimates from the straight-facing operator photographs.
import * as T from 'three';
import {Builder} from './construct';
import {ALLOY,NEON,GLASS,FRAME} from './facades';
import {frame} from './coords';
const steel=0xb3b8bb,blue=0x111c4b,white=0xe2e3dc;
export function wheel(scene,m){
 const V=T.Vector3;
 const z=new V(),f=frame(0).right,r=new V(f.z,0,-f.x);
 const base=new V(183.37,8.876,985.34);
 const axis={base:z,front:f,right:r};
 const platform=new Builder({base,front:f,right:r},"Ferris wheel · base");
 const center=base.clone();center.y+=22.74;
 for(let sign of [-1,1]){
   for(let q of [-1,1]){
      platform.beam([sign*8.03,-2.25,q*5.01],[0,22.74,q*2.15],.562,.62,white);
      platform.beam([sign*8.03,2.26,q*5.01],[0,2.94,3.41*q],.33,.49,steel);
   }
 }
 platform.box(0,.937,0,21.,3.65,10.4,blue);
 platform.box(0,2.65,-2.46,20.1,.426,6.27,steel,ALLOY);
 platform.box(0,22.74,0,1.,1.,6.87,white,ALLOY);
 let b=new Builder(axis,"Ferris wheel · moving rim");
 let n=34,radius=19.15;
 let at=(j,d,x)=>[d*Math.cos(2*Math.PI*j/n),d*Math.sin(2*Math.PI*j/n),x];
 for(let j=0;j<n;j++){
    for(let k of [-1,1]){
       let a=at(j,radius,1.32*k);
       b.beam(a,at(j+1,radius,k*1.32),.185,.18,white,ALLOY);
       b.beam(a,at(j+.5,radius-1.61,k*1.32),.059,.079,white,ALLOY);
       b.beam(at(j+.5,radius-1.61,1.32*k),at(j+1,radius,1.32*k),.059,.079,white,ALLOY);
       b.beam(at(j+.5,radius-1.61,k*1.32),at(j+1.5,radius-1.61,k*1.32),.101,.099,white,ALLOY);
       b.beam([0,0,1.31*k],a,.061,.048,white);
       b.box(...at(j,radius,1.461*k),.17,.17,.174,j%3?0x8fddff:0xff9819,NEON,8);
    }
    b.beam(at(j,radius,-1.32),at(j,radius,1.32),.108,.082,white);
 }
 const hub=b.finish(scene,m,false,false);
 const deck=platform.finish(scene,m,false,true);
 const car=new Builder(axis,"Cabins");
 car.box(0,-1.18,0,1.97,.631,2.067,blue);
 car.box(0,-.584,0,1.936,.683,2.024,0x5b8098,GLASS,3);
 car.box(0,-.17,0,2.055,.164,2.248,white);
 car.box(0,-1.402,0,1.941,.081,2.102,0xffcd92,NEON,3.);
 const temp=car.finish(new T.Group(),m,false,true);
 const cabins=new T.InstancedMesh(temp.geometry,m,n);
 cabins.name="Fan zone · cabins";cabins.frustumCulled=false;
 scene.add(cabins);
 const local=new T.Matrix4();
 return(cam,high,t)=>{
   let d=cam.position.distanceTo(base);
   cabins.visible=deck.visible=hub.visible=d<(high?705:381);
   if(!hub.visible)return;
   let spin=.054*t;
   hub.matrix.makeRotationAxis(r,-spin).setPosition(center);hub.matrixWorldNeedsUpdate=true;
   for(let k=0;k<n;k++){
     let angle=spin+k*Math.PI*2/n;
     const p=z.copy(center).addScaledVector(f,radius*Math.cos(angle));
     p.y+=radius*Math.sin(angle);
     cabins.setMatrixAt(k,local.makeTranslation(p.x,p.y,p.z));
   }
   cabins.instanceMatrix.needsUpdate=true;
 };
}

