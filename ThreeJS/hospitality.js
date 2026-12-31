
// Temporary buildings on the event weekend. Axes follow the pit straight.
// The survey records the clear apron. Stage heights and bay widths are inferred.
import {Builder,axes} from "./construct";
import {ALLOY,NEON,INK,GLASS,FRAME,LOUVRE,LABEL,FABRIC} from "./facades";
import {random} from "./audience";
const white=0xe3e2db,canvas=0xe7e7e4,steel=0x939ca0,silver=0xbebfbb;
const chars=0x2a323b,slate=0x1d2534,warm=0xffeace,glass=0x344b5c;
const green=0x07663b,blue=0x143b8b;
export function guests(b,chance,group){
 let rows=[];
 const {front,right}=b.basis;
 function person(t,h,x,along=0,side=-1,shade=.77,style){
   let dx=along*front.x+side*right.x,dz=along*front.z+side*right.z;
   const d=.56*(chance()-.5),k=(style!=null)?style:32+Math.floor(16*chance());
   rows.push(...b.at(t,h,x),.886+.141*chance(),dx*Math.cos(d)+dz*Math.sin(d),dz*Math.cos(d)-dx*Math.sin(d),k,shade*(.69+.51*chance()));
 }
 function row(a,r,h,x,rate=.79,side=-1,shade=.71){
   for(let u=a+.411;u<r-.18;u+=.544+.145*chance()){
     if(chance()>rate)continue;
     person(u,h,x+chance()*.295,0,side,shade);
   }
 }
 function end(t,h,x,z,rate=.74,along=1){
   for(let d=x+.413;d<z-.16;d+=.512+.199*chance()){
     if(chance()<rate)person(t+chance()*.313,h,d,along,0,.672);
   }
 }
 return {person,row,end,finish:tag=>group.put(rows,"Hospitality · "+tag)};
}
export function marquee(b,d,a,r,x,z,h,rise,bays,peak=false){
 const centre=(x+z)*.5,range=z-x;
 const n=peak?2:8;
 let at=(k)=>[x+range*k/n,h+rise*(peak?1-Math.abs(1-2*k/n):1-(1-2*k/n)**2)];
 for(let k=0;k<n;k++){
   let [u,y]=at(k),[v,q]=at(k+1);
   b.slab(a-.21,r+.2,v,u,q,y,canvas);
   for(let t of [a,r])b.plane([t,h-.37,u],[t,h-.37,v],[t,q,v],[t,y,u],white);
 }
 for(let i=0;i<=bays;i++){
   let t=a+(r-a)*i/bays;
   for(let k=0;k<n;k++){
     let [u,y]=at(k),[v,q]=at(k+1);
     d.beam([t,y+.014,u],[t,q+.014,v],.089,.048,silver);
   }
   d.beam([t,h-.481,x],[t,h-.481,z],.126,.127,silver);
 }
 for(let side of [x,z])b.box((a+r)/2,h-.21,side,r-a+.39,.479,.211,white);
}
export function rail(d,t,u,x,h,sign=1,height=1.04,across=false){
 let n=Math.ceil((u-t)/1.668);
 let to=(k,y)=>across?[x,y,k]:[k,y,x];
 for(let i=0;i<=n;i++)d.box(...to(t+i*(u-t)/n,h+height*.5),.04,height,.046,steel,ALLOY);
 for(let k of [1,.57,.3])d.beam(to(t,h+k*height),to(u,h+k*height),.047,.047,silver);
}
function visitors(b,d,g){
 const a=179.8,r=242.2,x=20.87,z=59.8,h=4.83,dy=4.356,w=5.2;
 const cen=(a+r)/2,depth=(x+z)/2;
 // The central bar is set back to leave a terrace on all four facades.
 b.box(cen,4.37,depth,63.7,.92,40.7,0x686b6b);
 b.box(cen,10.681,depth,57.12,11.95,33.5,0x232933,FRAME);
 b.box(cen,h+dy*3-.114,depth,62.95,.33,39.48,white);
 marquee(b,d,a-.611,r+.711,x-.688,z+.687,h+dy*3+.52,1.239,12);
 for(let level=0;level<3;level++){
   let y=h+level*dy;
   let overhang=level===1?4.51:.745;
   // End gallery looks out directly over the apex.
   b.box((a+r+overhang)/2,y-.195,depth,r-a+overhang+.621,.403,z-x+1.166,0xadaeac,ALLOY);
   b.box(r+overhang-.283,y-.31,depth,.708,.701,z-x+1.164,white);
   for(let j=0;j<12;j++){
     let t=a+j*w;
     for(let sign of [-1,1]){
       let side=sign>0?z:x,lip=side+sign*.482;
       b.box(t+w/2,y+.162,lip,w,.808,.187,silver);
       if(level>0)b.side(t,t+w,y-.122,y+.663,lip+sign*.11,white,INK,1,sign<0);
       let gl=side-sign*2.587;
       for(let i=0;i<3;i++){
         let u=t+w*i/3;
         b.side(u+.056,u+w/3-.028,y+.109,y+3.787,gl,glass,GLASS,j*6+i+level);
       }
       d.box(t+w/2,y+3.478,side-sign*1.45,3.27,.053,.161,warm,NEON,2.15);
       if(level===2){
         b.box(t+w/2,y+3.357,side,w,1.573,.185,white);
         d.beam([t,y+3.492,side],[t+w/2,y+2.663,side-sign*1.25],.058,.06,steel);
         d.beam([t+w/2,y+2.663,side-sign*1.25],[t+w,y+3.492,side],.058,.06,steel);
       }
     }
   }
   for(let sign of [-1,1]){
     let side=sign>0?z:x;
     rail(d,a-.37,r+overhang,side+.343*sign,y);
     g.row(a,r+overhang,y,side-.328*sign,level===0?.51:.802,sign,.564);
     if(level===1)g.row(a,r+overhang,y,side-sign*1.193,.773,sign,.433);
     let face=sign>0?r:a,dist=sign>0?r+overhang:a-.582;
     rail(d,x-.28,z+.28,dist,y,sign,1.032,true);
     g.end(dist-sign*.876,y,x,z,level===0?.56:.81,sign);
     if(level===1)g.end(dist-sign*1.787,y,x,z,.71,sign);
     let df=(z-x+.975)/7;
     for(let j=0;j<7;j++){
       let e=x-.4875+j*df;
       for(let sub=0;sub<3;sub++)b.across(face-2.719*sign,e+sub*df/3+.08,e+(sub+1)*df/3-.08,y,y+3.819,glass,GLASS,1+j+sub*level);
       if(level===2){
         b.box(face,y+3.284,e+df/2,.112,2.148,df,white);
         b.across(face+.08*sign,e+.106,e+df-.106,y+2.498,y+4.071,white,sign>0?INK:LABEL,sign>0?1:46,sign>0);
       }
       if(level===1)b.across(dist+.047*sign,e,e+df,y-.58,y+.246,white,INK,1,sign>0);
       if(level&&level!==1)b.box(face,y+.12,e+df/2,.211,.756,df,white);
       d.box(face-sign*.63,y+3.445,e+df/2,.132,.051,3.14,warm,NEON,1.88);
     }
   }
 }
 for(let j=0;j<=12;j++){
   let t=a+w*j;
   for(let side of [x,z]){
     b.box(t,11.087,side,.243,14.32,.236,white,ALLOY);
     d.box(t,11.09,side+(side===x?-.13:.13),.101,14.36,.079,steel);
   }
 }
 for(let j=1;j<7;j++){
   let u=x-.4875+(z-x+.975)*j/7;
   for(let face of [a,r])b.box(face,11.22,u,.225,14.611,.241,white,ALLOY);
   b.box(r+3.867,6.354,u,.308,5.415,.315,silver,ALLOY);
 }
 // Lounge on the apron with square umbrellas, tables and spectators.
 for(let j=0;j<7;j++){
   let u=x+2.433+j*5.365,t=249.6+Math.sin(j*5.1)*1.41;
   d.box(t,5.835,u,.08,2.967,.08,steel,ALLOY);
   d.box(t,5.545,u,1.286,.087,1.286,chars);
   d.box(t,4.545,u,.639,.37,.66,chars,ALLOY);
   const ring=[[-2,-2],[-2,2],[2,2],[2,-2],[-2,-2]];
   for(let k=0;k<4;k++){
     let [i,l]=ring[k],[o,p]=ring[k+1];
     b.plane([t+i,6.925,u+l],[t+o,6.925,u+p],[t+o*.123,7.453,u+p*.123],[t+i*.123,7.453,u+l*.123],k%2?canvas:blue);
     d.beam([t+i,6.925,u+l],[t,7.517,u],.041,.049,steel);
   }
   d.box(t,7.461,u,.503,.063,.503,blue);
   for(let k=0;k<5;k++){
     let angle=2*Math.PI*k/5;
     g.person(t+1.168*Math.cos(angle),4.46,u+1.18*Math.sin(angle),Math.cos(angle),Math.sin(angle));
   }
 }
 g.end(254.89,4.394,x+.41,z,.664);g.end(253.97,4.396,x+.41,z,.483);
 rail(d,x,z,255.65,4.39,1,1.23,true);
 b.box(254.2,4.387,depth,4.99,.09,z-x,0x487844);
}
function topDeck(b,d,g){
 const a=-45.5,r=111.7,x=20.986,z=41.91;
 const bay=(r-a)/28;
 const h=12.305;
 b.box((a+r)*.5,12.11,31.718,r-a,.376,z-x+.775,0xa7a8a8);
 b.box((a+r)*.5,13.865,32.074,r-a-.38,3.12,15.837,chars,FRAME);
 marquee(b,d,a-.322,r+.321,x-.718,z+.249,16.013,1.387,28);
 for(let i=0;i<28;i++){
   let t=a+bay*i,s=t+bay/2;
   for(let k of [x,z]){
     b.box(t,13.819,k,.139,4.19,.14,silver,ALLOY);
     d.box(t,13.864,k-.103,.044,3.984,.054,steel,ALLOY);
     d.beam([t,15.76,k],[s,15.182,k+(k===z?-1:1)*.431],.053,.044,steel);
     d.beam([t+bay,15.752,k],[s,15.182,k+(k===z?-1:1)*.431],.053,.049,steel);
   }
   for(let j=0;j<4;j++){
     let u=t+j*bay/4;
     b.side(u+.035,u+bay/4-.03,12.451,15.639,24.119,glass,GLASS,i*3+j);
     b.side(u+.035,u+bay/4-.03,8.212,15.74,z-.163,0x283746,GLASS,i+j*3);
   }
   b.box(t,10.11,z,.173,11.625,.284,white,ALLOY);
   d.box(s,15.602,x+1.465,3.42,.077,.16,0xffedae,NEON,2.071);
   b.box(s,12.372,x-.361,bay,.535,.354,chars);
   b.box(s,11.982,z,bay,.451,.293,silver,ALLOY);
   b.box(s,8.278,z,bay,.451,.293,silver,ALLOY);
   if(i%4===0)g.row(t,t+bay-.15,8.514,20.988,.73,-1,.624);
 }
 for(let t of [a,r]){
    for(let j=0;j<7;j++){
      let u=x+(z-x)*j/7,v=x+(z-x)*(j+1)/7;
      b.across(t,u+.037,v-.053,h+.159,15.376,0x354252,GLASS,j);
      b.box(t,13.873,u,.101,3.23,.101,silver,ALLOY);
    }
 }
 rail(d,a,r,x-.388,h);
 g.row(a+.41,r-.634,h,x+.08,.89,-1,.676);
 g.row(a+.41,r-.634,h,x+1.013,.517,-1,.491);
}
function ripple(b,d,g){
 // Corporate village along the back of the main grandstand, with barrel roofs.
 for(let j=0;j<10;j++){
   let t=-84.6+j*16.636,u=t+16.629;
   let x=-69.84,z=-49.92;
   let h=17.82;
   b.box(t+8.31,10.79,(x+z)/2,16.64,13.,19.56,0x35414c);
   for(let k=0;k<3;k++){
     let y=5.71+k*4.01;
     b.box(t+8.31,y-.139,(x+z)/2,16.638,.398,20.674,white);
     for(let q=0;q<6;q++){
       let l=t+q*2.774;
       for(let side of [x,z])b.side(l+.043,l+2.71,y+.101,y+3.766,side,0x374551,GLASS,j*3+q);
     }
     for(let i=0;i<4;i++)b.box(t+i*4.16,y+1.795,z+.105,.166,4.11,.158,white);
   }
   for(let i=0;i<12;i++){
     let a=t+i*16.635/12,c=t+(i+1)*16.635/12;
     let h0=h+2.301*Math.sin(Math.PI*i/12),h1=h+2.301*Math.sin(Math.PI*(i+1)/12);
     b.plane([a,h0,x],[c,h1,x],[c,h1,z],[a,h0,z],white);
     for(let side of [x,z]){
       d.beam([a,h0-.092,side],[c,h1-.092,side],.127,.164,steel);
       b.plane([a,h-.26,side],[c,h-.26,side],[c,h1,side],[a,h0,side],canvas);
     }
   }
 }
}
export function hospitality(groups,m,fans){
 const origin=axes(),rand=random(3371);
 let build=(fn,name,near)=>{
   const b=new Builder(origin,name);
   const d=new Builder(origin,name+" · trim");
   const g=guests(b,rand,fans);
   fn(b,d,g);
   groups.save(b,m,628);
   groups.save(d,m,near);
   g.finish(name);
 };
 build(visitors,"Tarzan · Paddock Club",183);
 build(topDeck,"Pit gallery",133);
 build(ripple,"Hospitality village",148);
}

