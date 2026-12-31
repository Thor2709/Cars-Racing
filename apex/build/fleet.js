// Event vehicles in a garage-centred frame. The van noses face positive x.
// Dimensions here are typical EU service vehicles, not measurements of a team truck.
import {ALLOY,FRAME,GLASS,LOUVRE,LABEL,NEON,HUB} from './facades';
const black=0x16191e,rubber=0x202127,haze=0x37495c,frame=0x313640,bright=0xcccfcf,lamp=0xdfe9ed;
export function hub(b,t,y,x,r,side,rad=10){
 // tyre tread, a solid side wall and inset wheel on the outside
 const dx=r*.342;
 for(let k=0;k<rad;k++){
   const u=k*2*Math.PI/rad,v=(k+1)*2*Math.PI/rad;
   const a=[0,y+r*Math.sin(u),x+r*Math.cos(u)],c=[0,y+r*Math.sin(v),x+r*Math.cos(v)];
   const p=(q,h)=>[t+dx*h,q[1],q[2]];
   b.plane(p(a,-1),p(a,1),p(c,1),p(c,-1),rubber);
 }
 b.across(t+side*dx,x-r,x+r,y-r,y+r,0x25262a,HUB,side);
}
export function van(b,d,t,y,x,col,n,work=true){
 const h=work?2.62:1.85,cap=work?.768:.352;
 const back=work?2.975:2.311,front=work?2.5:2.11,w=work?.984:.914;
 const bottom=y+.468,top=y+h;
 b.box(t,y+.512,x+(front-back)*.5,1.881,.482,front+back-.179,black,FRAME);
 b.box(t,y+.931,x+(front-back)*.5,2*w,.888,front+back,col);
 b.box(t,y+(h+1.245)/2,x-(back-front+1.127)*.5,2*w-.051,h-1.193,front+back-1.187,col,ALLOY);
 const hood=x+front+.016,tail=x-back-.01;
 const screenTop=top-.09,roof=hood-1.197;
 b.plane([t-w+.062,y+1.235,hood-.571],[t+w-.062,y+1.235,hood-.571],[t+w-.085,screenTop,roof],[t-w+.085,screenTop,roof],haze,GLASS,n*2+1);
 b.side(t-.571,t+.571,y+.683,y+1.024,hood,black,LOUVRE,5);
 d.side(t-.235,t+.235,y+.515,y+.653,hood+.026,0xfada2e);
 b.side(t-w+.144,t+w-.144,y+1.25,top-.073,tail,haze,GLASS,n*2,true);
 d.side(t-.262,t+.262,y+.858,y+.982,tail-.024,0xffbe27);
 d.box(t,(top+bottom)*.5,tail,.021,h-.485,.018,frame);
 for(let sign of [-1,1]){
   const i=t+w*sign;
   b.plane([i,y+1.32,hood-1.848],[i,y+1.32,hood-.652],[i,screenTop,roof-.113],[i,screenTop,hood-1.846],haze,GLASS,n*2+5);
   if(!work)b.across(i,hood-3.814,hood-1.937,y+1.32,screenTop,haze,GLASS,n);
   else{
    d.across(i+.02*sign,tail+.132,hood-2.011,y+.873,y+1.188,0x464b54,FRAME);
    d.box(i+.016*sign,y+(h+1.292)*.5,hood-2.095,.018,h-1.263,.036,frame);
    d.box(i+.016*sign,y+(h+1.292)*.5,tail+.259,.018,h-1.263,.032,frame);
   }
   d.box(i+sign*.086,y+1.502,hood-.734,.259,.221,.203,black);
   d.box(i,y+1.13,hood-1.682,.06,.05,.189,black);
   d.box(t+sign*.744,y+1.035,hood,.321,.173,.055,lamp,NEON,.48);
   d.box(t+sign*.857,y+1.073,tail,.146,.448,.086,0xc72c1c);
   for(let q of [hood-.926,tail+.953])hub(d,i-.052*sign,y+.345,q,.362,sign);
 }
 if(work){
   d.box(t+.03,y+h+.124,x-.76,.763,.206,.86,bright,LOUVRE,5);
   d.box(t,y+h+.075,x+.834,1.23,.144,.281,0xee680a,NEON,1.2);
 }
}
export function transporter(b,d,t,y,x,n,color,primary,hitched=true){
 const w=1.273,r=x+13.629;
 const roof=y+4.133;
 const pitch=-.013;
 let z=h=>y+pitch*(h-x);
 const lighten=n%4!==0?primary:0xbcc3c5;
 b.box(t,y+2.437,x+6.81,w*2,3.211,13.63,primary);
 b.box(t,y+.938,x+6.82,w*2-.098,.449,13.682,black,FRAME);
 b.box(t,y+4.018,x+6.81,w*2+.068,.14,13.727,bright,ALLOY);
 b.box(t,y+4.17,x+10.73,1.06,.265,1.34,0x9a9e9d,LOUVRE,6);
 b.box(t,y+4.154,x+3.54,.611,.217,.91,0x787f84,LOUVRE,3);
 b.box(t,y+2.474,x-.026,2.473,3.05,.133,0x4f535a,LOUVRE,24);
 b.box(t,y+2.668,r+.026,2.379,2.553,.121,lighten,ALLOY);
 for(let sign of [-1,1]){
   let u=t+sign*w;
   b.across(u+sign*.008,x+.02,r-.02,y+.939,y+1.668,color,FRAME);
   b.across(u+sign*.014,x+2.665,x+10.903,y+2.015,y+3.571,0xf9f8f6,LABEL,n,sign>0);
   d.box(u,y+2.539,x+.26,.094,3.062,.069,bright,ALLOY);
   d.box(u,y+2.539,r-.212,.094,3.062,.069,bright,ALLOY);
   d.box(u,y+3.874,x+6.794,.061,.089,13.538,color);
   d.box(u,y+1.733,x+6.794,.055,.066,13.54,bright,ALLOY);
   for(let j=0;j<6;j++){
     d.box(u,y+1.098,x+1.039+j*2.28,.051,.042,.274,0xfeab06,NEON,.514);
     d.box(u,y+1.034,x+.578+j*2.28,.046,.672,.029,0x343a44);
   }
   for(let k=0;k<3;k++){
     const xx=x+1.22+k*1.111;
     hub(d,u-sign*.093,z(xx)+.447,xx,.489,sign);
   }
   d.box(u-sign*.296,y+.516,r-3.483,.184,.959,.187,frame,ALLOY);
   d.box(u-sign*.297,y+.045,r-3.483,.36,.074,.34,frame);
 }
 if(hitched){
   const cab=r+1.412;
   const a=cab+1.14;
   b.box(t,y+.728,r-.27,2.273,.514,5.175,black,FRAME);
   b.box(t,y+1.601,cab,2.471,1.287,2.246,lighten);
   b.box(t,y+2.669,cab-.179,2.376,2.247,1.979,lighten,ALLOY);
   b.box(t,y+3.82,cab-.149,2.391,.256,1.977,lighten);
   b.plane([t-1.173,y+1.99,a],[t+1.173,y+1.99,a],[t+1.162,y+3.18,a-.324],[t-1.162,y+3.18,a-.324],haze,GLASS,n);
   b.side(t-.841,t+.841,y+.596,y+1.864,a+.021,0x181d21,LOUVRE,9);
   b.side(t-1.143,t+1.143,y+3.156,y+3.674,a-.285,0xf8f8f8,LABEL,n,true);
   d.box(t,y+1.201,a+.037,.19,.228,.035,bright,ALLOY);
   d.box(t,y+.458,a,.445,.13,.057,0xffdc24);
   for(let sign of [-1,1]){
      let u=t+sign*1.214;
      b.across(u,cab-.628,cab+.832,y+2.19,y+3.165,haze,GLASS,n+1);
      d.box(u+sign*.132,y+2.569,cab+.811,.163,.525,.287,frame,ALLOY);
      d.box(u,y+1.748,cab-.538,.094,.113,.12,black);
      d.box(u-sign*.197,y+.966,a,.337,.298,.097,lamp,NEON,.495);
      for(let xx of [cab,r-1.998,r-.947])hub(d,u-sign*.061,z(xx)+.47,xx,.536,sign);
   }
 }
}
