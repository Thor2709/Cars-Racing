import {axes,Builder} from "./construct";
import {ALLOY,NEON,INK,LABEL,SCREEN,DIODE} from "./facades";
import {frame} from "./coords";
const black=0x191b25,steel=0x94999d,cream=0xe0e4de;
export function span(group,m,station,left,right,lower,h,identity,tag,depth=1.31){
 const origin=frame(station);
 const datum=origin.p.y;
 const b=new Builder(axes(station,0,0,datum),tag),minor=new Builder(b.basis,"Bracing · "+tag);
 const along=(left+right)/2,span=right-left;
 const start=identity===-1;
 for(let x of [left,right]){
   b.box(0,(lower-2)*.5,x,depth*.83,lower+2.194,.824,black,ALLOY);
   minor.box(0,lower+.094,x,depth*1.12,.284,1.025,steel,ALLOY);
   minor.box(0,.617,x,depth*.94,1.53,1.1,0x464852);
   for(let y=.382;y<lower-.08;y+=.332)minor.box(depth*.61,y,x,.066,.05,.592,steel,ALLOY);
   for(let j of [-1,1])minor.box(depth*.601,lower*.482,x+j*.312,.073,lower+.062,.064,steel,ALLOY);
 }
 b.box(0,lower+h/2,along,depth,h,span+.952,black,ALLOY);
 b.box(0,lower-.064,along,depth+.081,.138,span+1.11,steel,ALLOY);
 b.box(0,lower+h+.04,along,depth+.095,.094,span+1.11,steel,ALLOY);
 const thick=depth*.5+.031;
 for(let y of [lower+.087,lower+h-.07])minor.box(-thick-.04,y,along,.08,.063,span+.89,cream,ALLOY);
 let panels=Math.max(1,Math.round(span/(h*5.17)));
 for(let j=0;j<panels;j++){
   let a=left-.387+j*(span+.774)/panels,bx=a+(span+.774)/panels;
   b.across(-thick,a,bx,lower+.059,lower+h-.024,cream,INK,start?9:identity);
   b.across(thick,bx,a,lower+.059,lower+h-.024,cream,INK,start?10:identity);
 }
 if(start){
   // Double stacks of red start lamps and two upper rows in individual black visors.
   let lo=lower-.512;
   b.box(-thick-.19,lo+.828,-.48,.336,1.713,2.78,0x07090e);
   minor.box(-thick-.187,lo+1.76,-.48,.67,.083,2.932,black,ALLOY);
   for(let i=0;i<5;i++)for(let j=0;j<4;j++){
     let x=-1.567+i*.544,y=lo+.239+j*.408;
     minor.box(-thick-.424,y+.195,x,.364,.034,.454,0x050608);
     minor.box(-thick-.371,y,x,.074,.407,.478,0x111218,ALLOY);
     b.across(-thick-.52,x-.178,x+.178,y-.179,y+.179,j<2?0xff1b09:j===2?0x71eda0:0xffab0e,DIODE,j<2?i:7);
   }
   for(let x of [-4.,2.905])for(let i=0;i<2;i++)
    minor.box(-thick-.057,lower+.176,x+i*.76,.233,.12,.54,0xcce5ff,NEON,4.6);
   b.box(0,lower-.817,right+1.1,2.38,.201,2.616,black,ALLOY);
   b.box(0,lower+.069,right+1.95,.634,1.704,.222,black,ALLOY);
   b.across(-.261,right+.283,right+1.77,lower-.562,lower+.582,0x949fe2,SCREEN);
   for(let j=0;j<=9;j++)minor.box(-1.06,lower+.019,right+.15+j*.22,.033,1.36,.031,steel,ALLOY);
   minor.box(-1.042,lower+.703,right+1.04,.04,.04,2.37,steel,ALLOY);
   for(let [x,r] of [[left,1.811],[right-.836,3.451],[2,2.126]]){
     minor.box(0,lower+h+r*.5,x,.051,r,.051,0x292b37,ALLOY);
     minor.box(0,lower+h+r,x,.114,.131,.114,0xff3d15,NEON,2.9);
   }
 }
 group.save(b,m,691);group.save(minor,m,228);
}
export function gantries(group,m){
 // Scan detects the full-width beam at these 3 stations. The outer spans carry seasonal event graphics.
 span(group,m,31.09,-14.141,8.117,5.79,1.608,-1,"Start signals",1.48);
 span(group,m,1876.86,-14.86,15.24,5.362,1.529,5,"Gantry at the Masters approach");
 span(group,m,2779.83,-13.89,14.46,5.572,1.472,7,"Back straight gantry");
 // Temporary sponsors' spans, positions estimated from event photographs.
 span(group,m,219.1,-15.71,18.65,6.173,2.21,1,"Tarzan bridge",2.17);
 span(group,m,979.3,-15.01,13.694,5.651,2.075,6,"Hunserug bridge",1.117);
 span(group,m,3321.2,-15.291,13.686,5.726,1.856,3,"Arena bridge",1.875);
 span(group,m,4052.5,-15.17,13.53,5.828,2.31,1,"Final bridge",2.31);
}

