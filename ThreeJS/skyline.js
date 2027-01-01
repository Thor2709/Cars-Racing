// Event-day observation wheel. Sight line from the Tarzan media platform,
// checked against the 2022 and 2025 reverse-straight photographs. Temporary
// equipment is a photographic estimate. See track/perspective.py.
import * as T from 'three';
import {Builder} from './construct';
import {ALLOY,NEON,GLASS,FRAME} from './facades';

const steel=0xb3b8bb,blue=0x111c4b,white=0xf2f1ec;
export const fair={x:95.22,y:7.43,z:1420.77,axis:18.24,radius:14.96,cabins:28};
export function wheel(scene,m){
 const V=T.Vector3;
 const z=new V(),f=new V(.995,0,-.102).normalize(),r=new V(f.z,0,-f.x);
 const base=new V(fair.x,fair.y,fair.z);
 const axis={base:z,front:f,right:r};
 const platform=new Builder({base,front:f,right:r},"Ferris wheel · base");
 const {axis:H,cabins:n,radius}=fair;
 const center=base.clone();center.y+=H;
 for(let sign of [-1,1]){
   for(let q of [-1,1]){
      platform.beam([sign*8.03,-1.66,q*4.61],[0,H,q*2.42],.457,.46,white);
      platform.beam([sign*8.03,1.388,q*4.61],[0,1.388,3.41*q],.33,.49,steel);
      platform.beam([sign*7.17,1.51,q*4.61],[0,H,q*2.14],.247,.226,steel);
   }
 }
 platform.box(0,.46,0,21.,2.597,10.09,blue);
 platform.box(0,1.713,0,21.18,.165,10.26,steel,ALLOY);
 platform.box(0,H,0,1.,1.,6.87,white,ALLOY);
 for(let k of [-1,1]){
   platform.box(k*8,1.714,0,4.9,.148,10.282,white,ALLOY);
   for(let i=0;i<10;i++)
     platform.box(k*8,1.568-i*.169,5.282+i*.333,4.6,.189,.349,steel);
   for(let i=0;i<=12;i++)
     platform.box(i-6,2.203,5.029*k,.068,1.07,.071,white);
   platform.box(0,2.719,5.029*k,12.21,.075,.079,white);
 }
 let b=new Builder(axis,"Ferris wheel · moving rim");
 let at=(j,d,x)=>[d*Math.cos(2*Math.PI*j/n),d*Math.sin(2*Math.PI*j/n),x];
 // Opaque circular fabric screen, spokes proud of both faces. Construct
 // each sector as a quad so the radial crease has a well-defined normal.
 for(let j=0;j<n;j++){
    for(let k of [-1,1]){
       const depth=.85*k;
       const tone=[0x16265b,0x1c3981,0x213b71,0x12306d][j%4];
       b.plane(at(j,.269,depth),at(j,9.84,depth),at(j+1,9.84,depth),at(j+1,.269,depth),tone,FRAME);
       b.plane(at(j,9.84,depth),at(j,10.33,depth),at(j+1,10.33,depth),at(j+1,9.84,depth),white);
       if(j%4===1){
         b.plane(at(j-1,9.27,.992*k),at(j,5.97,.992*k),at(j+1,9.27,.992*k),at(j,8.91,.992*k),white);
         b.plane(at(j-1,9.27,.993*k),at(j,9.6,.993*k),at(j+1,9.27,.993*k),at(j,8.91,.993*k),white);
       }
       let a=at(j,radius,1.32*k);
       b.beam(a,at(j+1,radius,k*1.32),.162,.166,white,ALLOY);
       b.beam(a,at(j+.5,radius-1.074,k*1.32),.059,.079,white,ALLOY);
       b.beam(at(j+.5,radius-1.074,1.32*k),at(j+1,radius,1.32*k),.059,.079,white,ALLOY);
       b.beam(at(j+.5,radius-1.074,k*1.32),at(j+1.5,radius-1.074,k*1.32),.101,.099,white,ALLOY);
       b.beam([0,0,1.31*k],a,.107,.108,white);
       b.beam([0,0,1.381*k],at(j,radius*.93,1.38*k),.035,.056,0x78bbff,NEON,4.);
       b.box(...at(j,radius,1.461*k),.19,.19,.174,j%3?0x8fddff:0xff9819,NEON,8);
    }
    b.beam(at(j,radius,-1.32),at(j,radius,1.32),.108,.082,white);
 }
 const hub=b.finish(scene,m,false,false);
 const deck=platform.finish(scene,m,true,true);
 const car=new Builder(axis,"Cabins");
 car.box(0,-1.18,0,1.78,.631,1.869,blue);
 car.box(0,-.584,0,1.76,.683,1.864,0x5b8098,GLASS,3);
 car.box(0,-.17,0,1.86,.164,2.041,white);
 car.box(0,-1.402,0,1.89,.081,1.976,0xffcd92,NEON,3.);
 const temp=car.finish(new T.Group(),m,false,true);
 const cabins=new T.InstancedMesh(temp.geometry,m,n);
 // The moving wheel is excluded from the static light tracing.
 for(let obj of [hub,deck,cabins]){
   const g=obj.geometry;
   g.setAttribute('skyReach',new T.BufferAttribute(new Uint8Array(g.attributes.position.count*4).fill(255),4,true));
 }
 cabins.name="Fan zone · cabins";cabins.frustumCulled=false;
 cabins.receiveShadow=true;hub.receiveShadow=true;
 scene.add(cabins);
 const local=new T.Matrix4();
 return(cam,high,t)=>{
   let d=cam.position.distanceTo(base);
   cabins.visible=deck.visible=hub.visible=d<(high?1360:1065);
   hub.castShadow=cabins.castShadow=high&&d<113;
   deck.castShadow=d<120;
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
