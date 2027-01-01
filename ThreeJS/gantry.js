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
 let panels=start?1:Math.max(1,Math.round(span/(h*5.17)));
 for(let j=0;j<panels;j++){
   let a=left-.387+j*(span+.774)/panels,bx=a+(span+.774)/panels;
   b.across(-thick,a,bx,lower+.059,lower+h-.024,cream,INK,start?20:identity);
   b.across(thick,bx,a,lower+.059,lower+h-.024,cream,INK,start?20:identity);
 }
 if(start){
   // The advertising bridge continues over the fast lane at race weekends.
   const stop=18.085,base=right+.44,centre=(stop+base)/2;
   b.box(0,lower+.5*h,centre,depth-.019,h-.02,stop-base,0x03452c,ALLOY);
   for(let q of [-1,1]){
    b.across(q*thick,base,stop,lower+.044,lower+h-.043,cream,INK,17,q>0);
    minor.box(q*(thick-.062),lower+.014,centre,.108,.089,stop-base,steel);
   }
   b.box(0,lower-.092,centre,depth+.064,.172,stop-base,0x2a3e39,ALLOY);
   b.box(0,(lower-.427)*.5,stop,1.05,lower+.431,.73,0x05432f,ALLOY);
   b.box(0,.919,left,depth+.051,3.019,1.205,0x164878);
   b.box(0,3.645,left,depth+.044,3.441,.892,0x0d3986);
   b.box(0,3.469,right,depth+.041,3.246,1.013,0x085537);
   // Double stacks of red start lamps and two upper rows in individual black visors.
   // Hang the signal box below the centreline of the artwork. The backs of
   // the lights and the bracket remain visible from the reverse camera.
   let lo=lower-1.437;
   for(let x of [-1.658,.697]){
     minor.box(-thick-.074,lower+.181,x,.102,1.198,.096,0x1e222b,ALLOY);
     minor.beam([-thick-.281,lower+.238,x],[-thick-.016,lower+.658,x],.070,.089,steel);
   }
   b.box(depth*.5+.04,lower-.685,-.48,.124,1.356,3.544,0x181a22,ALLOY);
   b.across(depth*.5+.115,1.23,-2.19,lower-1.287,lower-.14,0xffffff,LABEL,58);
   // The two pale lattice towers along the timing line carry cameras and aerials.
   for(const [x,height,dx] of [[9.877,20.83,.784],[10.974,18.35,.461]]){
      const y=lower+h+.089;
      const slim=height-y;
      const w=dx*.5;
      for(let side of [-1,1]){
        for(let end of [-1,1])
          b.box(w*end,y+slim*.5,x+w*side,.069,slim,.068,steel,ALLOY);
        let N=Math.round(slim/.976);
        for(let j=0;j<N;j++){
          let a=y+j*slim/N,c=a+slim/N,r=(j%2===0?-w:w);
          b.beam([w*side,a,x-r],[w*side,c,x+r],.038,.036,steel);
          minor.beam([-r,a,x+w*side],[r,c,x+w*side],.037,.036,steel);
          if(j%2)minor.box(w*side,c,x,.04,.044,dx,steel,ALLOY);
        }
      }
      b.box(0,height,x,dx,.144,dx,steel,ALLOY);
      minor.box(0,height+.204,x,.096,.347,.096,0xec592e,NEON,.94);
   }
   b.box(-thick-.19,lo+.828,-.48,.336,1.713,2.78,0x0d1017);
   minor.box(-thick-.187,lo+1.76,-.48,.67,.083,2.932,black,ALLOY);
   for(let i=0;i<5;i++)for(let j=0;j<4;j++){
     let x=-1.567+i*.544,y=lo+.239+j*.408;
     minor.box(-thick-.424,y+.195,x,.364,.034,.454,0x050608);
     minor.box(-thick-.371,y,x,.074,.407,.478,0x242732,ALLOY);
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
// The GP clock spans the fast lane. The reverse face is visible from the Tarzan camera.
function timeGate(group,m){
 const b=new Builder(axes(),"Pit exit · clock and signal");
 const d=new Builder(b.basis,"Pit exit · clock housing and repeaters");
 const t=129.55,x=7.871,z=13.718,y=10.192;
 const green=0x06432f, gold=0x967533;
 // Cantilever is on the pit wall side. The other end is free.
 b.box(t,8.284,x,1.11,7.037,.69,green,ALLOY);
 b.box(t,11.009,(x+z)/2-.071,1.325,1.941,z-x+.551,green,ALLOY);
 for(let q of [-1,1]){
    b.across(t+q*.673,x-.289,z+.18,10.073,11.957,0xf1f5ee,INK,18,q>0);
    d.box(t+q*.682,10.304,(x+z)/2,.018,.024,z-x+.408,gold);
    d.box(t+q*.69,10.037,(x+z)/2,.041,.09,z-x+.41,black);
    d.box(t+q*.65,11.959,(x+z)/2,.065,.045,z-x+.525,green,ALLOY);
    for(let k=0;k<2;k++){
      let u=k?x+.664:x+1.465;
      d.box(t+q*.168,10.019,u,.39,.28,.272,black);
      d.box(t+q*.168,9.856,u,.477,.044,.31,0xfff8da,NEON,1.21);
    }
 }
 for(let j=0;j<3;j++){
    let h=6.204+j*.373;
    b.box(t-1.204,h,x,.241,.384,.469,black,ALLOY);
    d.box(t-1.429,h+.179,x,.547,.052,.442,black,ALLOY);
    for(let side of [-1,1])d.box(t-1.387,h+.087,x+.21*side,.482,.18,.024,black,ALLOY);
    b.across(t-1.338,x-.162,x+.162,h-.162,h+.162,j===0?0x00ff53:0x29090b,DIODE,j===0?-1:8);
    b.across(t+1.338,x+.162,x-.162,h-.162,h+.162,j===0?0x00f884:0x32090b,DIODE,j===0?-1:8);
 }
 d.box(t,6.6,x,2.55,.146,.127,steel,ALLOY);
 b.box(t+1.198,6.602,x,.244,1.201,.468,black,ALLOY);
 d.box(t+.838,6.242,x+.42,1.45,.094,.557,steel,ALLOY);
 d.box(t+.471,8.258,x+.38,.614,2.176,.181,green,ALLOY);
 group.save(b,m,589);
 group.save(d,m,287);
}
export function gantries(group,m){
 // Scan detects the full-width beam at these 3 stations. The outer spans carry seasonal event graphics.
 span(group,m,31.09,-14.141,8.117,5.79,1.608,-1,"Start signals",1.48);
 span(group,m,1876.86,-14.86,15.24,5.362,1.529,5,"Gantry at the Masters approach");
 span(group,m,2779.83,-13.89,14.46,5.572,1.472,7,"Back straight gantry");
 // Temporary sponsors' spans, positions estimated from event photographs.
 timeGate(group,m);
 span(group,m,979.3,-15.01,13.694,5.651,2.075,6,"Hunserug bridge",1.117);
 span(group,m,3321.2,-15.291,13.686,5.726,1.856,3,"Arena bridge",1.875);
 span(group,m,4052.5,-15.17,13.53,5.828,2.31,1,"Final bridge",2.31);
}
