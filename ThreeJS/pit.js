// The pit apron lies at roughly 4.8 m NAP. Stations on this straight are signed from the start stripe.
import {Builder,axes} from "./construct";
import {ALLOY,GLASS,NEON,INK,DOOR,LABEL,FRAME,LOUVRE,SCREEN,FABRIC,squad} from "./facades";
const ink=0x1f2735,blue=0x324762,steel=0x87919b,white=0xe6e9e9,ivory=0xcfcfc7;
function control(b,trim){
 const a=-57.35,r=-45.86;
 b.box(-51.56,7.814,24.23,11.58,6.67,8.95,ink);
 b.box(-51.64,11.27,22.37,11.66,7.64,8.26,ink);
 // Continuous blue glazing at the timing tower next to the control line.
 for(let k=0;k<2;k++){
  const y=8.17+k*3.39;
  b.box(-51.64,y-.25,22.34,11.84,.41,8.91,0x171e29,ALLOY);
  for(let j=0;j<7;j++){
    const x=18.76+j*1.022;
    b.across(a-.124,x,x+.956,y,y+2.79,0x186bac,GLASS,j+k*23);
    trim.box(a-.15,y+1.4,x,0.107,2.81,.055,ink,ALLOY);
  }
  for(let j=0;j<9;j++){
    const s=r-.84-j*1.15;
    b.side(s-1.075,s,y,y+2.79,17.941,0x164772,GLASS,12+j+k*11,true);
    trim.box(s+.029,y+1.39,17.91,.062,2.876,.16,0x17202d,ALLOY);
  }
 }
 // The control room face leans forward over the upper windows.
 b.box(-51.63,14.913,22.17,11.91,.612,9.602,ink,ALLOY);
 b.box(-51.72,11.33,17.826,11.99,.75,1.28,0x2c3543,FRAME);
 b.plane([a,11.08,17.66],[r,11.08,17.66],[r,14.89,16.92],[a,14.89,16.92],0x293340,FRAME);
 for(let j=0;j<7;j++){
   const i=a+.336+j*1.586;
   b.plane([i,11.63,17.475],[i+1.474,11.63,17.475],[i+1.474,13.92,16.978],[i,13.92,16.978],0x24557a,GLASS,j+5);
 }
 b.side(-56.82,-46.33,14.05,14.88,16.86,white,LABEL,37,true);
 for(let x of [17.92,26.18]){
   for(let j=0;j<11;j++)trim.box(-57.23+j*1.096,15.567,x,.049,.986,.051,steel,ALLOY);
   trim.box(-51.71,16.043,x,11.29,.052,.052,steel,ALLOY);
 }
 b.box(-50.04,15.676,23.3,4.4,1.02,3.6,steel,LOUVRE,8);
 b.box(-46.971,16.373,23.61,2.23,2.41,2.48,ink,LOUVRE,15);
 for(let j=0;j<5;j++){
   let h=3.33+(j%3)*1.34;
   trim.box(-57.047+j*2.75,15.17+h/2,25.12,.048,h,.048,steel,ALLOY);
 }
 trim.truss([-57.81,16.321,22.65],[-45.57,16.321,22.65],.558,.69,.061,steel);
 trim.box(-56.5,15.988,22.65,.11,1.82,.11,steel,ALLOY);
 trim.box(-48.8,15.988,22.65,.11,1.82,.11,steel,ALLOY);
 b.box(-52.31,9.421,30.49,9.88,9.16,8.193,0x3a424c,LOUVRE,51);
 b.box(-52.16,13.99,30.46,10.23,.26,8.36,ivory);
 b.across(-57.261,26.719,33.76,9.431,11.53,0x386588,GLASS,19);
}
function garages(b,trim){
 // 00 and 0, garage 01 through 32. A break in the row near garage 26 gives access to the paddock.
 const start=-45.75,bay=5.64;
 const site=(j)=>start+j*bay+(j>=28?6.31:0);
 for(let j=0;j<34;j++){
   const t=site(j),s=t+bay*.5,[,tint]=squad(j);
   const x=21.6;
   b.box(s,6.361,33.06,bay+.019,3.891,21.97,0x8c908e,1);
   b.across(t,21.58,22.25,4.56,8.36,ivory,1);
   b.side(t+.16,t+bay-.16,4.805,7.817,x, tint,DOOR,j,true);
   b.box(t,6.561,x,.269,3.819,.585,ivory,1);
   b.box(s,8.044,x,bay,.633,.575,ink);
   b.side(t+.132,t+bay-.132,7.762,8.329,x-.296,white,LABEL,j,true);
   trim.box(s,7.665,x-.057,bay-.48,.034,.067,0xf4fafa,NEON,1.92);
   for(let k of [-1,1])trim.box(s+k*2.588,6.22,x-.047,.078,2.94,.103,steel,ALLOY);
   trim.box(s,4.861,x-.131,bay-.521,.083,.393,0x777675,ALLOY);
   trim.box(s,7.52,x-.21,bay-.38,.104,.39,tint,FRAME);
   // Upper gallery, projecting floor, glass ribbons and numbered fascia panels.
   if(j<28||j>28){
    let ext=j>28;
    let top=ext?13.21:11.917;
    b.box(s,(8.28+top)/2,28.112,bay+.02,top-8.28,13.03,ink);
    b.box(s,top,27.901,bay+.01,.215,14.47,0x9c9d9d,ALLOY);
    b.box(s,8.407,21.321,bay,.214,2.025,0x828990,ALLOY);
    for(let f=0;f<4;f++){
      let l=t+f*bay/4;
      b.side(l+.035,l+bay/4-.022,8.827,top-.207,21.431,ext?0x23506a:0x3e5564,GLASS,j*4+f,true);
      trim.box(l,10.061,21.308,.054,3.29,.211,0x818a90,ALLOY);
    }
    b.box(s,top-.121,20.601,bay+.011,.946,.24,0x282c37,ALLOY);
    b.side(t+.055,t+bay-.055,top-.494,top+.216,20.471,white,INK,[1,6,1,2][Math.floor(j/3)%4],true);
    trim.box(s,top+.343,20.687,bay,.106,.482,0xcbd1d3,ALLOY);
    for(let z=0;z<5;z++)trim.box(t+z*1.128,9.145,20.352,.038,1.32,.05,steel,ALLOY);
    trim.box(s,9.758,20.355,bay,.041,.056,steel,ALLOY);
    if(j%2===1&&j>28){
      trim.box(s,14.289,21.38,.057,4.761,.057,ivory,ALLOY);
      const color=[0xfd5919,0xdf2938,0xfbf8f3,0x084c9b][Math.floor(j/2)%4];
      trim.side(s,s+1.47,15.52,16.56,21.37,color,FABRIC,0);
    }
   }
   // Service equipment just outside each open door.
   if(j>1&&j!==15){
     trim.box(s-1.98,5.452,20.787,.708,1.279,.587,0x242831,ALLOY);
     for(let d=0;d<4;d++)trim.box(s-1.98,5.16+d*.214,20.476,.595,.132,.032,tint);
     trim.box(s-2.02,6.193,20.783,.79,.086,.729,ivory,ALLOY);
   }
 }
 b.box(site(28)-3.155,6.499,30.074,6.31,3.827,16.7,0x41434a,LOUVRE,6);
 for(let i=0;i<5;i++){
   let s=-14.9+i*40.35;
   b.box(s,8.167,36.18,3.87,7.83,4.12,0x94999b,LOUVRE,32);
   trim.box(s,12.113,36.18,4.185,.233,4.699,ivory);
 }
 // Media building extending beyond the original 3DBAG footprint.
 b.box(157.939,6.41,30.883,11.745,3.717,18.055,0x636c75,LOUVRE,28);
 b.box(137.342,11.39,34.77,27.95,5.36,5.4,0x334456,LOUVRE,21);
 b.box(128.62,14.94,34.31,5.48,5.36,4.43,0x626e76,LOUVRE,19);
 b.side(126.5,148.95,12.64,13.93,32.,white,LABEL,38,true);
 b.box(99.05,12.982,30.49,6.76,2.112,4.33,0x8f9596,LOUVRE,9);
}
function consoles(b){
 for(let j=0;j<10;j++){
   let s=-34.3+j*16.4+(j>=8?5.7:0);
   let [,color]=squad(j*3+2+(j>3));
   const x=8.21;
   b.box(s,5.35,x,5.66,.8,1.071,ink,FRAME);
   b.box(s,6.254,x,5.49,1.02,.336,0x272c36,FRAME);
   for(let z=0;z<7;z++){
     const k=s+z*.737-2.196;
     b.side(k-.316,k+.316,5.932,6.453,8.02,color,SCREEN,1);
     b.box(k,6.038,x+.76,.482,.709,.43,0x25282e);
   }
   b.box(s,7.218,x,5.866,.135,2.002,ink,2);
   b.box(s,7.401,x,5.74,.329,1.941,color,FRAME);
   b.side(s-2.73,s+2.73,7.262,7.564,7.226,white,LABEL,j*3+2+(j>3),true);
   for(let z of [-2.64,2.64])b.box(s+z,6.21,7.491,.106,2.71,.11,steel,2);
 }
}
export function pit(group,m){
 const basis=axes(),box=new Builder(basis,"Pit building and control tower");
 const detail=new Builder(basis,"Windows, bay furniture and flagpoles");
 const stands=new Builder(basis,"Timing stations");
 control(box,detail);garages(box,detail);consoles(stands);
 group.save(box,m,690);
 group.save(detail,m,199);
 group.save(stands,m,276);
}

