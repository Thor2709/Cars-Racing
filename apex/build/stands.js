import * as T from "three";
import {Builder} from "./construct";
import {ALLOY,NEON,INK,LABEL,SEAT,FRAME,FABRIC} from "./facades";
import seats from "./env/stands.json";
const steel=0x8d96a3,light=0xc1c7c8,ink=0x181e29;
function fixed(b,trim,d){
 const half=d.width*.5;
 // AHN6 roof stations for the cantilever. Its crown is 23.8 m NAP and the underside is cobalt blue.
 const roof=[[-20.71,20.46],[-17.10,21.16],[-13.41,21.85],[-8.9,22.45],[-4.7,22.88],[-.19,23.26],[3.92,23.461]];
 for(let j=0;j<roof.length-1;j++){
   const [x0,y0]=roof[j],[x1,y1]=roof[j+1];
   b.slab(-half-.65,half+.65,x0,x1,y0+.384,y1+.384,0xb3b7bd,ALLOY);
   b.slab(-half-.6,half+.6,x0,x1,y0,y1,0x0c2054,FRAME);
   for(let a of [-half-.568,half+.568]){
     b.plane([a,y0-.247,x0],[a,y1-.22,x1],[a,y1+.37,x1],[a,y0+.39,x0],0x14478a,ALLOY);
     b.beam([a,y0+.393,x0],[a,y1+.393,x1],.106,.246,0xe84229);
   }
 }
 // Printed soffit and paired roof-edge trims.
 b.slab(-23,23,-15.9,-5.67,21.13,22.56,0xffffff,LABEL,58);
 b.box(0,23.61,3.94,d.width+1.4,.383,.28,0x174489,ALLOY);
 b.box(0,23.884,3.92,d.width+1.4,.093,.324,0xf04725);
 b.box(0,21.0,-20.737,d.width+1.324,1.277,.283,0x133878,ALLOY);
 for(let j=0;j<=13;j++){
   let at=-half+j*d.width/13;
   b.box(at,12.57,-17.27,.37,16.19,.531,0x9c9a93,1);
   b.beam([at,8.0,.36],[at,16.3,-17.6],.491,.719,0x999896,1);
   b.beam([at,13.1,-17.39],[at,20.445,-20.255],.329,.394,0x1d487b,ALLOY);
   b.box(at,6.679,-.21,.326,4.515,.386,0xb8b4a8,1);
   for(let k=0;k<roof.length-1;k++){
     let [x0,y0]=roof[k],[x1,y1]=roof[k+1];
     trim.beam([at,y0-.127,x0],[at,y1-.127,x1],.183,.289,0x112a58,ALLOY);
   }
   if(j%2===1)trim.box(at,23.014,2.831,2.997,.062,.207,0xe6f0ff,NEON,4.7);
 }
 b.side(-half,half,16.41,20.93,-17.897,0x173a6c,FRAME);
 b.side(-half,half,4.0,8.451,-4.462,0x343841,FRAME);
 b.box(0,8.647,.021,d.width,.431,.412,0xc6c5bf,1);
}
function terrace(group,m,crowd,d){
 const {name,r,base,height:y,rows,pitch,rake,width,side}=d;
 const basis={base:new T.Vector3(base[0],0,base[1]),front:new T.Vector3(r[1],0,-r[0]),right:new T.Vector3(r[0],0,r[1])};
 const stand=new Builder(basis,name+" · terraces"),detail=new Builder(basis,name+" · supports");
 const top=y+(rows-1)*rake;
 const z=side*rows*pitch,a=-width/2,b=width/2,permanent=name==="Main";
 const bays=Math.round(width/11.7),gap=width/bays;
 // Concrete rakers under the permanent grandstand. Modular scaffold for the grand-prix seating.
 if(permanent)fixed(stand,detail,d);
 else{
   stand.side(a,b,y-1.02,top+.91,z,0x394350,FRAME);
   stand.side(a,b,y-2.465,y-.228,z*.127,0x343844,1);
   for(let j=0;j<2*bays+1;j++){
    const at=a+j*gap*.5;
    stand.beam([at,y-.282,0],[at,top-.23,z],.173,.267,steel,ALLOY);
    for(let k=0;k<=3;k++){
      const above=y+(top-y)*k/3;
      detail.box(at,(above+y-5.56)*.5,z*k/3,.126,above-y+5.45,.128,steel,ALLOY);
      if(k>0){
        detail.beam([at,above-.276,z*k/3],[at,y-3.821,z*(k-1)/3],.086,.086,steel,ALLOY);
        if(j<2*bays)detail.beam([at,y-3.271,z*k/3],[at+gap*.5,above-.165,z*k/3],.076,.076,steel,ALLOY);
      }
    }
   }
   for(let t of [a,b]){
     stand.plane([t,y-1.18,0],[t,y-1.18,z],[t,top-.15,z],[t,y-.16,0],0x243042,FRAME);
     stand.beam([t,y+1.12,0],[t,top+1.12,z],.085,.085,steel,ALLOY);
     for(let k=0;k<rows;k+=4)detail.box(t,y+k*rake+.431,k*side*pitch,.065,1.434,.054,steel,ALLOY);
   }
   stand.side(a,b,y-1.32,y-.107,0,0x202d43);
   for(let j=0;j<bays;j++){
     let t=a+j*gap;
     stand.side(t,t+gap,y-1.243,y-.194,-side*.0559,0xffffff,INK,j%2?2:10,side>0);
   }
   const pit=name==="Pit"||name==="Tarzan";
   const count=pit?Math.round(width/3.763):bays;
   for(let j=0;j<=count;j++){
     let t=a+j*width/count;
     const cap=pit?5.237:4.922;
     const w=pit?2.248:2.005;
     stand.box(t,top+cap*.47,z,.081,cap*1.081,.081,light,ALLOY);
     stand.box(t,top+cap+.129,z,.114,.122,.114,steel,ALLOY);
     let shade=pit?0xe9e9e4:[0xff5e13,0xf46715,0xff761c,0x14285d,0xf6f4e8][j%5];
     stand.side(t,t+w,top+cap-1.24,top+cap,z,shade,FABRIC,pit?(j%11<7?13:10):j%4===0?10:0);
   }
 }
 for(let j=0;j<rows;j++){
   const h=y+j*rake;
   let x0=j*side*pitch,x1=(j+1)*side*pitch;
   stand.side(a,b,h-rake,h,x0,permanent?0x60646b:0x354150,FRAME);
   stand.slab(a,b,x0,x1,h,h,permanent?0x9d9e9b:0x545962,1);
   stand.side(a,b,h+.04,h+.432,x0+side*.351,permanent?0xbdbfba:name==="Ben Pon"?0x306bab:name==="Pit"?0xbfc0b7:0x303640,SEAT);
 }
 for(let j=0;j<=bays;j++){
   let s=a+gap*j;
   detail.slab(s-.461,s+.461,0,z,y+.081,top+.23,0xadb0ab,1);
   detail.beam([s,y+1.101,0],[s,top+1.141,z],.074,.081,light,ALLOY);
   for(let k=0;k<rows;k+=6)detail.box(s,y+k*rake+.526,k*pitch*side,.064,1.301,.064,light,ALLOY);
   if(j<bays){
    detail.box(s+gap*.5,y+1.025,-.09*side,gap,.081,.067,light,ALLOY);
    for(let k=0;k<5;k++){
       detail.box(s+gap*k*.2,y+.472,-.09*side,.061,1.23,.061,light,ALLOY);
    }
   }
 }
 group.save(stand,m,857);
 group.save(detail,m,184);
 crowd.stand(basis,d);
}
export function stands(g,m,people){for(let d of seats)terrace(g,m,people,d);}

