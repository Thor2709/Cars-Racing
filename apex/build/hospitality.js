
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
   rows.push(...b.at(t,h,x),.849+.188*chance(),dx*Math.cos(d)+dz*Math.sin(d),dz*Math.cos(d)-dx*Math.sin(d),k,shade*(.69+.51*chance()));
 }
 function row(a,r,h,x,rate=.79,side=-1,shade=.71){
   for(let u=a+.411;u<r-.18;u+=.494+.112*chance()){
     if(chance()>rate)continue;
     person(u,h,x+chance()*.295,0,side,shade);
   }
 }
 function end(t,h,x,z,rate=.74,along=1){
   for(let d=x+.413;d<z-.16;d+=.497+.123*chance()){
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
// Calibrated against the reverse straight photo and two transverse views.
// The overhung end bay, taper of the voile and footprint of the open terraces
// are deliberately separate. Dimensions are for the guest structure in event trim.
function visitors(b,d,g){
 const a=178.44,r=252.28,x=22.415,z=58.49,h=4.843;
 const wall=x+6.348, end=r+4.85, cen=(a+r)*.5,mid=(wall+z)*.5;
 const boards=[h,9.75,15.0,20.482];
 const n=14,w=(r-a)/n,nb=6,p=(z-wall)/nb;
 const enamel=0xd6dadb,graphite=0x1b2226,deep=0x242626;
 b.box(cen,4.224,(z+x)*.5,r-a+.46,1.214,z-x+1.54,0x393e42,FRAME);
 // Backlit glass dining rooms are recessed behind the main line of columns.
 b.box(cen,12.196,mid,r-a-5.27,15.26,z-wall-5.41,0x23252b,FRAME);
 function cornerPost(t,u,top){
    let H=top-h+.51;
    b.box(t,h-.51+H/2,u,.243,H,.245,enamel,ALLOY);
    d.box(t+.104,h-.51+H/2,u-.129,.112,H,.074,0x97a2a8,ALLOY);
    for(let y of boards.slice(1,3)){
      d.box(t+.139,y+.131,u,.08,.635,.291,silver,ALLOY);
      for(let k of [0,.309])d.box(t+.192,y-.031+k,u,.026,.05,.055,graphite);
    }
 }
 // Group silhouettes in depth. Rows along the two balustrades face different directions.
 function people(a,r,h,x,z,light,extras=0){
   g.row(a+.243,r-.315,h,x+.304,.945,-1,light);
   g.row(a+.381,r-.523,h,x+.976,.813,-1,light*.871);
   g.end(r-.966,h,x+1.36,z-.832,.91);
   g.end(r-1.611,h,x+1.36,z-.671,.783);
   if(extras){
      g.row(a+1.11,r-.963,h,x+1.671,.712,-1,light*.779);
      g.end(r-2.496,h,x+1.634,z-1.56,.67);
   }
 }
 for(let i=0;i<3;i++){
   const y=boards[i],next=boards[i+1];
   const t=i===1?end:r+.147;
   // The middle deck extends a full bay around the north and track faces.
   b.box((t+a)*.5,y-.227,(z+x)*.5,t-a+.249,.433,z-x+.248,0xb6bdc0,ALLOY);
   b.box((t+a)*.5,y-.12,x-.086,t-a+.393,.42,.112,white,ALLOY);
   b.box(t+.095,y-.143,(x+z)*.5,.142,.389,z-x+.433,white,ALLOY);
   if(i>0)b.box((t+a)*.5,y-.473,x+3.093,t-a,.071,6.066,0x474951,FRAME);
   if(i>0){
      // Continuous sill boards have independent repeats on the two faces.
      const count=i===1?10:11;
      for(let j=0;j<count;j++){
        let u=a+(t-a)*j/count;
        b.side(u,u+(t-a)/count,y-.028,y+.785,x-.15,white,INK,17,true);
      }
      if(i===1){
       for(let j=0;j<5;j++){
         let u=x+(z-x)*j/5;
         b.across(t+.187,u,u+(z-x)/5,y-.077,y+.85,white,INK,17,true);
       }
      }
      b.box(cen,y+.207,z+.055,r-a,.744,.185,white);
      b.box(a-.065,y+.205,(x+z)/2,.164,.683,z-x,white);
   }
   // Clear glass around the stepped corner. The leading stainless handrail picks up the sun.
   rail(d,a,t,x-.026,y,1,1.13);
   rail(d,x,z,t,y,1,1.113,true);
   rail(d,x,z,a,y,-1,1.143,true);
   d.box((a+t)/2,y+1.135,x-.01,t-a,.081,.054,0xbfc2bd,ALLOY);
   if(i===2){
     // Club guests only have the trackside section at this level.
     g.row(a+.45,r-.36,y,x+.248,.935,-1,.49);
     g.row(a+.66,r-.27,y,x+.994,.751,-1,.368);
     g.end(r-.781,y,x+1.62,wall-.267,.961);
     g.end(r-1.357,y,x+1.92,wall-.267,.836);
     g.row(a+1.24,r-.61,y,x+1.727,.881,-1,.296);
     for(let j=0;j<11;j++){
       let u=x+.0365+j*.528;
       b.across(r+.144,u,u+.524,y+.117,y+.751,0x63798b,GLASS,j+6);
     }
   }else people(a,t,y,x,z,i===1?.66:.458,i===1);
   for(let j=0;j<n;j++){
     let t0=a+j*w,s=t0+w/2;
     for(let side of [wall,z-.235]){
       let loc=side===wall?wall:z-2.663;
       for(let k=0;k<3;k++){
         let dist=t0+k*w/3;
         b.side(dist+.053,dist+w/3-.032,y+.052,next-.763,loc,glass,GLASS,j*7+i+k*4);
         d.box(dist,y+(next-y)*.5,loc-.048,.068,next-y,.098,steel,ALLOY);
       }
       b.box(s,next-.77,loc,w,1.38,.244,white,FRAME);
     }
     d.box(s,next-.61,x+2.801,2.923,.065,.201,warm,NEON,1.04);
     if(i===1){
       // Square canopy loudspeakers hang in pairs above the crowd.
       d.box(s,next-.655,x+1.25,.308,.558,.416,0x141617,FRAME);
       d.box(s,next-.328,x+1.25,.059,.42,.064,0x181b21,ALLOY);
       d.beam([s-.13,next-.403,x+1.32],[s+.172,next-.947,x+1.129],.07,.066,graphite);
     }
   }
   for(let j=0;j<nb;j++){
     let u=wall+j*p;
     for(let face of [a,r]){
       let at=face===r?r-1.59:a+1.59;
       for(let k=0;k<4;k++){
         let l=u+k*p/4;
         b.across(at,l+.038,l+p/4-.035,y+.128,next-.749,glass,GLASS,j*2+i+k*4);
         d.box(at+.01,(y+next)*.5,l,.177,next-y,.059,silver,ALLOY);
       }
       const upper=next-(i===2?3.071:1.372);
       b.box(face,(upper+next)/2,u+p/2,.181,next-upper,p-.088,white);
       if(i===2)d.box(face+.105,upper+.133,u+p/2,.061,.043,p-.084,silver,ALLOY);
       if(i===1)b.across(face+.128,u+.015,u+p-.015,y+.199,y+1.313,white,INK,17,true);
       d.box(face-.414,next-1.2,u+.157,.301,.57,.268,0x141820,FRAME);
     }
   }
 }
 // Bay divisions continue up into a higher white advertising screen.
 const top=22.621;
 for(let j=0;j<=nb;j++){
   let u=wall+j*p;
   for(let t of [a,r])cornerPost(t,u,top+.247);
   cornerPost(end,u,10.089);
   if(j<nb){
     for(let t of [a,r]){
       b.box(t,21.183,u+p/2,.212,3.106,p-.069,white,ALLOY);
       b.across(t+.119,u+.093,u+p-.098,19.806,22.477,white,INK,1,true);
       d.box(t+.14,19.66,u+p/2,.092,.074,p,steel,ALLOY);
     }
   }
 }
 b.box(cen,20.376,mid,r-a,.189,z-wall,white);
 marquee(b,d,a+.084,r-.148,wall-.177,z+.268,21.203,1.216,n);
 for(let j=0;j<=n;j++){
   let t=a+w*j;
   cornerPost(t,z,21.444);
   cornerPost(t,wall,21.22);
   // Triangulated brackets under the deep rain canopy.
   let tip=x+.361+1.379*(1-j/n);
   b.beam([t,21.295,wall],[t,21.65,tip],.125,.137,white,ALLOY);
   b.beam([t,19.29,wall],[t,21.605,tip],.136,.179,0x637282,ALLOY);
   b.beam([t,19.42,wall],[t,21.532,tip+2.381],.079,.091,steel,ALLOY);
   d.beam([t,21.31,wall-.622],[t,20.46,tip+3.529],.064,.086,steel,ALLOY);
   if(j===n)continue;
   b.slab(t,t+w,wall+.086,tip,21.501,21.834,canvas);
   // Cast side of the awning, including the aluminium end cap.
   b.slab(t,t+w,wall+.079,tip,21.37,21.716,0x777b83,FRAME);
   b.side(t,t+w,21.691,21.831,tip,0xa1a8ad,ALLOY);
   b.side(t,t+w,17.334,18.614,wall-.088,0x676969,FRAME);
   d.box(t+w/2,21.58,tip,w,.218,.219,silver,ALLOY);
   b.box(t+w/2,19.921,wall-.041,w,2.798,.18,white,ALLOY);
   b.box(t+w/2,17.613,wall-.211,w,.073,.095,white);
   for(let col of [x+.346,z-.237]){
     cornerPost(t,col,14.885);
     d.beam([t+.164,9.277,col],[t+1.248,8.832,col],.079,.128,silver,ALLOY);
   }
 }
 for(let [t,u] of [[r,x+.345],[end,x+.345],[end,z]])cornerPost(t,u,t===r?14.935:9.942);
 // Close the cutaway at the first-floor overhang with beam faces and visible fasteners.
 b.box(end+.112,9.254,(x+z)/2,.36,.389,z-x,0xa9b0ba,ALLOY);
 for(let j=0;j<=23;j++){
   let u=x+.434+j*(z-x-.81)/23;
   d.box(end+.317,9.269,u,.071,.083,.079,0x374245,ALLOY);
 }
 // Guest terrace between the face and the apex. Safety clearance follows the inner loop.
 // Repeating camera power strips and warning panels along the service walk.
 for(let j=0;j<7;j++){
   const t=155.7+j*13.391,u=16.24+.011*(t-155.7);
   b.box(t,5.78,u,.076,2.41,.085,steel,ALLOY);
   b.box(t,6.246,u+.049,.85,1.851,.098,0xa91b28,FRAME);
   for(let j=0;j<2;j++)d.side(t-.347,t+.347,5.699+j*.651,6.27+j*.651,u-.015,white,INK,7);
   d.box(t,4.966,u,.45,.23,.41,0x787270);
 }
 const lane0=258.29,lane1=266.7,pool0=22.228,pool1=56.812;
 b.box(261.07,4.306,39.55,11.35,1.37,35.47,0x6f7073);
 b.box(261.14,5.014,39.55,11.4,.056,35.56,0x57585b);
 b.box(265.539,5.063,39.55,2.635,.079,35.49,0x27562c);
 rail(d,pool0,pool1,lane1,5.108,1,1.155,true);
 rail(d,lane0-1.12,lane1,pool0,5.108);
 g.end(lane1-.874,5.111,pool0+.088,pool1,.98);
 g.end(lane1-1.458,5.099,pool0+.193,pool1,.837);
 g.end(lane1-2.107,5.096,pool0+.093,pool1,.732);
 g.row(lane0,lane1,5.074,pool0+.222,.845,-1,.636);
 const ring=[[-1.69,-1.69],[-1.69,1.69],[1.69,1.69],[1.69,-1.69],[-1.69,-1.69]];
 for(let j=0;j<6;j++){
    let u=pool0+3.011+j*5.677,t=261.184+.781*Math.sin(2.07*j);
    b.box(t,6.641,u,.064,3.295,.066,steel,ALLOY);
    for(let k=0;k<4;k++){
      let [i,l]=ring[k],[o,p]=ring[k+1];
      b.plane([t+i,7.567,u+l],[t+o,7.567,u+p],[t+o*.084,8.32,u+p*.084],[t+i*.084,8.32,u+l*.084],(k+j)%2?canvas:blue);
      d.beam([t+i,7.566,u+l],[t,8.342,u],.043,.043,steel);
      d.beam([t+i*.633,7.834,u+l*.633],[t,7.365,u],.028,.019,steel);
    }
    b.box(t,8.33,u,.277,.043,.288,blue);
    for(let e of [0,2.17]){
      let h=u+e,s=t-e*.884;
      d.box(s,5.593,h,.119,1.098,.107,steel,ALLOY);
      d.box(s,6.138,h,.918,.097,.952,0xb1a486);
      d.box(s,5.092,h,.62,.085,.621,steel,ALLOY);
      for(let i=0;i<5;i++){
        let a=1.257*i+.508*e;
        g.person(s+.937*Math.cos(a),5.055,h+.928*Math.sin(a),Math.cos(a),Math.sin(a),.671);
      }
    }
 }
}
function topDeck(b,d,g){
 const a=-26.38,r=128.27,x=22.83,z=43.76;
 const bay=(r-a)/28;
 const h=12.305;
 b.box((a+r)*.5,12.11,33.315,r-a,.376,z-x+.775,0xa7a8a8);
 b.box((a+r)*.5,13.865,33.91,r-a-.38,3.12,15.837,chars,FRAME);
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
     b.side(u+.035,u+bay/4-.03,12.451,15.639,25.114,glass,GLASS,i*3+j);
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
