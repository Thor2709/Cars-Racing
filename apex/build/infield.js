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
   a.across(k*.114,-h,h,height*.289,height*.721,0xffffff,INK,3,k>0);
   a.box(0,.017,h*k*.75,.466,.049,.113,0x423e2a);
   a.box(.119,.083,k*(h-.055),.02,.02,.02,silver,ALLOY);
   a.box(.119,height-.082,k*(h-.055),.02,.02,.02,silver,ALLOY);
 }
 blocks.save(a,m,283);
}
function shelter(blocks,m){
 const a=footing(492.41,7.671,"equipment shelter");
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
// Steel frame visible just clear of the uprights in e005. The back of the
// gantry-side monitor faces the camera. No racing signal is installed here.
function overhead(blocks,m){
 const a=footing(580.12,4.274,"trackside monitor and conduit");
 const y=1.89,ink=0x191c22,wire=0x36343a;
 a.box(0,y,0,.168,.778,.923,ink,FRAME);
 a.box(.096,y-.027,0,.029,.594,.801,0xffcf20);
 a.across(.117,-.399,.399,y-.092,y+.103,0xffffff,INK,3,true);
 a.box(.119,y-.194,0,.013,.117,.274,0x484950);
 a.box(.05,y+.316,0,.267,.086,.858,0x999c9b,ALLOY);
 for(let k of [-1,1]){
   a.box(.067,y+.316,.269*k,.287,.109,.066,0x525358,ALLOY);
   a.box(-.095,y,.39*k,.036,.733,.042,0x212229,FRAME);
   a.beam([-.114,y-.245,k*.21],[-.114,y+.24,k*.21],.027,.037,silver);
   for(let j=-1;j<=1;j++)a.box(.131,y+j*.09,.38*k,.012,.016,.012,silver,ALLOY);
 }
 // Swept cable and the elbow into the support.
 const cx=-.585,cy=y+.211,r=.148;
 a.beam([0,-.32,cx-r],[0,cy,cx-r],.081,.079,silver);
 for(let i=0;i<6;i++){
  let p=i=>[0,cy+r*Math.sin(i*Math.PI/12),cx-r*Math.cos(i*Math.PI/12)];
  a.beam(p(i),p(i+1),.086,.086,silver);
 }
 a.beam([0,cy+r,cx],[0,cy+r,.319],.082,.082,silver);
 for(let i=0;i<8;i++){
   let p=k=>[.038,y+.374+.144*Math.sin(k*.393),-.748+.096*k];
   a.beam(p(i),p(i+1),.016,.016,wire,0);
 }
 blocks.save(a,m,274);
}
function marshalEquipment(blocks,m,people){
 const a=footing(515.25,7.01,"camera pad and ballasts");
 const dark=0x302e33,galv=0x666d79,rope=0x49474a;
 a.box(0,.073,0,1.858,.426,1.686,dark,FRAME);
 a.box(.22,3.846,.07,.231,7.6,.228,0x282d34,ALLOY);
 for(let j of [-1,1]){
  for(let k=0;k<4;k++){
   a.box(.166,.392+.194*k,j*.519,.864,.188,.536,0xe9e6da,FRAME);
   a.box(.166,.496+.194*k,j*.519,.306,.038,.154,0xc3bfb6);
  }
  a.beam([-.41,.27,j*.514],[.224,1.857,.083],.053,.052,galv);
  a.box(.226,7.359,.524*j,.136,.173,.97,galv,ALLOY);
  a.box(.226,7.621,.827*j,.746,.522,.663,dark,ALLOY);
  a.box(.226,7.655,.827*j+.372,.689,.405,.051,0xabab9b,ALLOY);
 }
 // Power cabinet, vents, padlocks and warning housing.
 a.box(-1.59,.613,-.18,.724,1.423,.876,0x9c9994,FRAME);
 a.box(-1.59,1.314,-.18,.817,.108,.962,galv,ALLOY);
 a.box(-1.292,.813,.272,.082,.201,.042,0x292b2f,ALLOY);
 for(let i=0;i<6;i++)a.box(-1.622,.344+.039*i,.281,.451,.016,.042,dark,ALLOY);
 blocks.save(a,m,272);
 const c=footing(503.87,6.33,"fence loudspeakers");
 c.box(0,2.151,0,.056,4.424,.056,0x7c7d74,ALLOY);
 for(let i=0;i<2;i++){
   const y=2.316+i*.872;
   c.beam([.0,y,.0],[.0,y,.31],.055,.057,galv);
   const start=[-.13,y,.253];
   let edge=(k,x,r)=>[start[0]+x,y+r*Math.cos(k*Math.PI/6)-x*.173,.253+r*Math.sin(k*Math.PI/6)];
   for(let j=0;j<12;j++){
    c.plane(edge(j,0,.087),edge(j+1,0,.087),edge(j+1,.428,.232),edge(j,.428,.232),0x6b737b,ALLOY);
    c.plane(edge(j,.402,.22),edge(j+1,.402,.22),edge(j+1,.113,.086),edge(j,.113,.086),0x353942,FRAME);
   }
   c.box(-.204,y,.253,.143,.138,.118,dark,ALLOY);
 }
 // Loop of dark power cable on the inside of the post.
 for(let j=0;j<12;j++){
   const p=k=>[.21*Math.cos(k*Math.PI/6),1.46+.229*Math.sin(k*Math.PI/6),-.065];
   c.beam(p(j),p(j+1),.024,.026,rope,0);
 }
 blocks.save(c,m,218);
 const s=footing(492.41,7.671,"staff");
 const chars=[];
 for(let j=0;j<2;j++){
  let p=s.at(-.66+1.21*j,.07,j===0?.48:.78);
  const r=s.basis.right.clone().addScaledVector(s.basis.front,j===0?.39:-.53).normalize();
  chars.push(...p,1.02-.052*j,r.x,r.z,48+j,.923);
 }
 people.put(chars,"Officials · Gerlach shelter");
}
export function infield(blocks,m,people){
 overhead(blocks,m);
 marshalEquipment(blocks,m,people);
 marker(blocks,m,541.68,3.078,1.216,.574);
 marker(blocks,m,584.59,3.391,1.249,.654);
 shelter(blocks,m);
}
