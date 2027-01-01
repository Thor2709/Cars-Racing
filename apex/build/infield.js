// Gerlachbocht. The verge signs sit on grade. The removable canopy is behind
// the barrier. Distances are estimates from the operator's long-lens image.
import * as T from "three";
import {Builder} from "./construct";
import {frame} from "./coords";
import {ALLOY,FRAME,INK} from "./facades";
const silver=0xb2b6b5;
function footing(s,offset,item){
 const f=frame(s),base=f.at(-f.half-offset,.012);
 return new Builder({base,front:new T.Vector3(f.right.z,0,-f.right.x),right:f.right},"Gerlach · "+item);
}
function marker(blocks,m,s,d,width,height){
 const h=width/2;
 const a=footing(s,d,"verge board");
 a.box(0,height/2,0,.218,height,width,0xffcf11,FRAME);
 for(let k of [-1,1]){
   a.across(k*.114,-h,h,height*.18,height*.826,0xffffff,INK,3,k>0);
   a.box(0,.017,h*k*.75,.466,.049,.113,0x423e2a);
   a.box(.119,.083,k*(h-.055),.02,.02,.02,silver,ALLOY);
   a.box(.119,height-.082,k*(h-.055),.02,.02,.02,silver,ALLOY);
 }
 blocks.save(a,m,283);
}
function shelter(blocks,m){
 const a=footing(492.23,7.97,"equipment shelter");
 const blue=[0x235ebc,0x214ec4,0x1c51b8,0x1758bf];
 for(let k of [-1,1]){
   a.beam([-1.497,2.118,k*1.127],[1.497,2.118,k*1.127],.041,.057,silver);
   a.beam([k*1.497,2.118,-1.127],[k*1.497,2.118,1.127],.041,.057,silver);
   for(let j of [-1,1]){
     a.box(k*1.497,.937,j*1.127,.047,2.51,.047,silver,ALLOY);
     a.box(k*1.497,.118,j*1.127,.258,.42,.232,0x4a4d51);
     a.beam([k*1.497,1.666,j*1.127],[k*1.044,2.118,j*1.127],.021,.028,silver);
     a.beam([k*1.497,2.118,j*1.127],[k*1.497,2.66,0],.04,.038,silver);
   }
   for(let i=0;i<14;i++){
     const x=i*.226-1.582,y=x+.226;
     const w=i%2===0?0:.027;
     a.plane([x,2.162+w,k*1.24],[y,2.189-w,k*1.24],[y,2.704,0],[x,2.704,0],blue[i%4]);
     a.plane([x,1.96+w,k*1.24],[y,1.987-w,k*1.24],[y,2.189-w,k*1.24],[x,2.162+w,k*1.24],blue[(i+1)%4]);
   }
 }
 a.beam([-1.531,2.661,0],[1.531,2.661,0],.049,.044,silver);
 a.box(-.837,.37,-.22,1.08,1.031,.74,0x292b2e,FRAME);
 a.box(-.837,.914,-.22,1.122,.054,.782,silver,ALLOY);
 a.box(.64,.45,-.34,.682,1.006,.471,0x383a3e);
 for(let i=0;i<3;i++)a.box(.64,.31*i+.36,-.09,.686,.018,.029,silver,ALLOY);
 blocks.save(a,m,339);
}
export function infield(blocks,m){
 marker(blocks,m,540.25,3.07,1.444,.672);
 marker(blocks,m,585.29,3.26,1.389,.634);
 shelter(blocks,m);
}
