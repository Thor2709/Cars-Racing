import {Builder,axes} from './construct';
import {ALLOY,NEON,LOUVRE,GLASS,FRAME,LABEL,squad} from './facades';
import {guests,marquee,rail} from './hospitality';
import {random} from './audience';
import {van,transporter} from './fleet';
const white=0xdcdedf,silver=0xb1b3b4,steel=0x818c91,dark=0x33383f,black=0x15191f;
function backWall(b,d,g){
 // Rear elevation, extending from the control tower to the access gap.
 // Upper glazing in four bands, barrel roof, steel platform and stairs.
 let a=-45.62,bay=5.623;
 b.box(33.01,10.117,41.748,157.31,3.506,.316,black);
 b.box(-45.339,10.022,35.756,.244,3.686,12.57,black);
 for(let row=0;row<3;row++){
   let y=8.533+row*1.125;
   for(let i=0;i<8;i++){
     let x=26.6+1.901*i;
     b.across(a-.085,x+.045,x+1.863,y,y+1.079,0x253644,GLASS,i*2);
     if(!row)d.box(a-.179,y+1.61,x,.168,3.454,.07,silver,ALLOY);
   }
   b.box(a-.17,y-.03,34.23,.181,.084,15.17,silver,ALLOY);
 }
 for(let i=0;i<28;i++){
   let t=a+i*bay,c=t+bay*.5;
   let [,color]=squad(i);
   b.box(c,6.487,44.086,bay-.501,3.228,.086,0x38434a,LOUVRE,21);
   b.box(t,6.431,44.13,.218,3.447,.207,0x555f62);
   b.box(c,8.338,43.158,bay,.315,2.474,0x5a6063,ALLOY);
   b.box(c,8.117,44.41,bay,.531,.132,dark);
   d.side(t+.296,t+bay-.312,7.895,8.275,44.494,white,LABEL,i);
   d.box(c,7.791,44.238,3.256,.056,.17,white,NEON,1.51);
   for(let j=0;j<3;j++){
     b.box(t+j*bay/3,12.199,42.013,.079,7.749,.102,silver,ALLOY);
     if(i%4===1&&j===2)b.side(t+3.816,t+5.438,11.193,11.61,42.019,color,NEON,1.014);
   }
 }
 for(let t of [9.501,10.697,13.248,14.53,15.778])b.box(50.99,t,43.645,154.62,.084,.18,silver,ALLOY);
 rail(d,a,111.63,44.315,8.473,1,1.102);
 g.row(-44.36,108.624,8.498,42.867,.184,1,.69);
 b.box(-48.845,8.233,39.07,6.073,.388,9.211,steel,ALLOY);
 b.box(-48.813,6.49,35.884,5.353,3.57,2.861,0x40454d,FRAME);
 for(let u of [-44.231,-38.674]){
   b.box(u,6.758,44.363,.18,3.956,.185,steel,ALLOY);
   b.beam([u,4.669,50.002],[u,8.314,44.363],.169,.216,steel);
   d.beam([u,5.801,49.989],[u,9.513,44.374],.057,.061,silver);
   for(let i=0;i<6;i++)d.box(u,5.31+i*.713,49.964-i*1.112,.056,1.164,.052,silver);
 }
 for(let i=0;i<21;i++){
   let x=49.862-i*.264,y=4.883+i*.174;
   d.box(-41.448,y,x,5.725,.128,.287,steel,ALLOY);
   d.box(-41.448,y+.062,x+.131,5.724,.053,.021,white,ALLOY);
 }
 rail(d,35.861,43.423,-51.723,8.387,1,1.09,true);
 b.box(-52.006,7.571,31.732,8.811,6.051,6.294,0x2d343f,FRAME);
 b.box(-51.216,10.913,29.346,9.255,3.219,5.489,0x383f49);
 d.box(-51.482,8.552,34.917,8.935,.162,.291,silver,ALLOY);
 for(let j=0;j<3;j++)d.side(-55.937+j*2.94,-53.238+j*2.94,5.215,7.167,34.915,0x273846,GLASS,j);
 for(let t of [119.17,128.92,138.71,148.155,156.745]){
   let x=40.378;
   b.box(t,8.663,x,2.977,.646,2.59,steel,LOUVRE,4);
   d.box(t,9.037,x,3.16,.104,2.846,silver,ALLOY);
 }
}
function administration(b,d,g){
 // Roof plant, enclosed stair heads, blue control room and paired white
 // peaked awnings. Reconstructed against the operator's Gerlach aerial.
 let a=-49.811,r=-26.327,x=28.577,z=43.896;
 const white=0xe8e5db,enamel=0xadb2b4,surf=0x383c40,wall=0x313336,roof=0x23292e;
 b.box((a+r)/2,8.414,(x+z)/2,r-a,7.535,z-x,wall,FRAME);
 b.box((a+r)*.5,12.363,(x+z)/2,r-a+.061,.481,z-x+.147,roof,ALLOY);
 for(let t of [a,r]){
   b.box(t,12.891,(x+z)/2,.151,1.538,z-x+.24,black);
   d.box(t,13.67,(x+z)/2,.185,.066,z-x+.44,silver,ALLOY);
 }
 for(let u of [x,z]){
   b.box((a+r)*.5,13.013,u,r-a+.109,1.306,.19,black);
   b.box((a+r)*.5,11.84,u,r-a+.079,.211,.248,0x657078,ALLOY);
   d.box((a+r)*.5,13.697,u,r-a+.242,.077,.258,silver,ALLOY);
   for(let i=0;i<6;i++){
      let t=a+(i+.5)*(r-a)/6;
      b.side(t-.896,t+.896,9.376,10.57,u+.113,0x1c232c,GLASS,i+17);
      d.box(t,10.533,u+.16,1.904,.065,.157,black,ALLOY);
      d.box(t,9.949,u+.155,.052,1.173,.093,silver,ALLOY);
      if(i%2===0)b.side(t-1.512,t-.519,5.121,7.342,u+.126,0x151e27,GLASS,2*i);
   }
 }
 b.box(-42.051,14.214,39.22,4.342,3.761,4.891,0x333e46,LOUVRE,25);
 d.box(-42.048,16.119,39.217,4.719,.126,5.11,0x68717a,ALLOY);
 for(let t of [-43.242,-41.053]){
    d.box(t,16.521,38.144,1.294,.753,1.439,0xb1aca1,LOUVRE,7);
    d.box(t,16.957,38.144,1.13,.093,1.11,0x262631);
 }
 for(let s of [-45.56,-39.8]){
    d.box(s,13.747,30.884,4.07,2.32,4.253,0x52585e,LOUVRE,21);
    d.box(s,14.962,30.887,4.15,.103,4.42,enamel,ALLOY);
 }
 b.box(-33.577,13.544,38.03,8.829,1.987,8.61,0xdad9d1,FRAME);
 marquee(b,d,-38.026,-29.187,33.677,42.371,14.669,1.347,3,true);
 rail(d,-46.291,-30.44,43.738,12.705,-1);
 // Camera platform and small balcony on the paddock side of the media office.
 b.box(-39.671,8.372,45.54,9.913,.213,3.412,0x1c2127,ALLOY);
 rail(d,-44.615,-34.774,47.212,8.445,1,1.172);
 rail(d,43.83,47.19,-44.583,8.445,1,1.172,true);
 rail(d,43.83,47.19,-34.79,8.445,-1,1.172,true);
 for(let t of [-44.38,-35.044])b.box(t,6.511,47.087,.196,4.141,.193,steel,ALLOY);
 for(let h of [8.61,11.477])for(let k=0;k<2;k++){
   let u=33.012+k*2.198;
   b.across(a-.105,u,u+2.096,h,h+1.135,0x203035,GLASS,k*3);
 }
 // Control-line canopies outside the tower. Narrow flap and frame at each peak.
 for(let s of [-72.346,-65.068]){
    b.box(s,6.353,22.071,7.181,3.103,7.103,0xdedcd4,FRAME);
    marquee(b,d,s-3.553,s+3.563,18.56,25.578,7.975,1.331,2,true);
    d.box(s,6.566,25.688,.095,3.16,.059,steel,ALLOY);
    d.box(s,5.24,25.693,7.233,.088,.077,steel,ALLOY);
 }
 for(let j=0;j<2;j++)g.row(-43.953,-35.566,8.438,45.651+j*.896,.42,1,.521);
 g.row(-71.42,-61.77,4.65,26.274,.437,1,.673);
}
function casebox(b,t,y,x,w,depth,color,detail){
 let h=w*.82;
 b.box(t,y+h*.5,x,w,h,depth,color,FRAME);
 b.box(t,y+h,x,w+.046,.053,depth+.03,steel,ALLOY);
 if(detail){
  b.box(t,y+.119,x,w+.046,.058,depth+.04,black,ALLOY);
  for(let r of [-1,1])b.box(t+r*(w/2-.016),y+h/2,x+depth*.5,.041,h,.063,steel,ALLOY);
  b.box(t,y+h*.675,x+depth*.5,w*.177,.126,.043,black,ALLOY);
 }
}
function leanTo(b,d,t,y,x,w,deep,top,color,id){
 const u=t+w,x1=x+deep;
 b.slab(t,u,x,x1,y+top+.173,y+top,0xd3d5d3);
 b.side(t,u,y+top-.333,y+top,x1,color,FRAME);
 d.side(t+.084,u-.084,y+top-.322,y+top-.014,x1+.026,white,LABEL,id);
 for(let s of [t,u]){
    d.box(s,y+top/2,x1,.084,top,.077,steel,ALLOY);
    d.beam([s,y+top-.032,x1],[s,y+top+.163,x],.117,.123,steel);
    d.beam([s,y+top-.714,x1],[s,y+top-.036,x1-1.38],.061,.062,silver);
 }
 d.box((t+u)*.5,y+top-.137,x1-1.32,w*.9,.045,.156,white,NEON,1.959);
}
function loadingBay(b,d,g,rand){
 // PDOK summer photo shows lines of trailers normal to the pit bays.
 // The exact allocation changes with each event.
 for(let i=0;i<8;i++){
   const j=2+i*3+(i>=4),t=-26.1+i*17.014;
   let [,color]=squad(j);
   let base=[0x333943,0x961724,0x1f2e45,0x384045,0x0c523d,0x1d2d4d,0xedede7,0x1a2961][i];
   let x=46.771+rand()*.47,y=4.791;
   if(i===0)y=4.812;
   transporter(b,d,t,y,x,j,color,base,i!==6);
   if(i!==2&&i!==5){
     transporter(b,d,t+6.63,y,x+.327,j+1,color,base,i%3===0);
     leanTo(b,d,t+1.287,y,x+1.233,4.04,9.873,3.781,base,j);
   }else{
     van(b,d,t+6.53,4.672,56.481,i===2?white:0x374553,i,true);
     van(b,d,t+10.43,4.726,52.643,0xa4a9af,i,false);
   }
   if(i<7){
     leanTo(b,d,t+8.22,4.78,44.412,5.974,4.083,3.418,base,j);
     for(let k=0;k<4;k++)casebox(d,t+8.982+1.473*k,4.837,47.57,1.007,.806,rand()>.41?dark:color,true);
     for(let k=0;k<4;k++){
       let s=t+9.551+5.427*rand(),z=49.575+rand()*8.33;
       if((i===2||i===5)&&s<t+12.245)continue;
       g.person(s,4.782-(z-49)*.016,z,-.5,.9,.742,52+(i*3+k)%4);
     }
   }
   for(let k=0;k<3;k++)g.person(t+2.189+k,4.616,61.273+rand()*.8,.197,-1,.866,52+(i%4));
 }
 van(b,d,-31.607,4.714,54.109,0xebeae5,7);
 van(b,d,-35.206,4.757,51.561,0x39435b,4,false);
 for(let i=0;i<5;i++)van(b,d,117.05+3.427*i,4.74-i*.024,49.109,[0x242f4c,0xf4f3ef,0x323a43,0x986a42,white][i],i,i%3!==1);
 for(let i=0;i<2;i++){
    let a=135.71+i*10.27;
    marquee(b,d,a,a+10.25,45.191,55.177,7.785,1.725,2,true);
    b.box(a+5.07,6.16,45.45,10.26,3.33,.102,white);
    b.box(a+.079,6.16,50.053,.091,3.35,10.029,white);
    d.box(a+10.118,6.16,55.106,.103,3.361,.11,silver,ALLOY);
    d.box(a+5.134,6.16,55.104,.09,3.361,.093,silver,ALLOY);
    d.box(a+5.134,7.549,54.185,7.79,.063,.188,0xf4f1db,NEON,1.997);
    d.box(a+5.142,5.326,53.21,7.739,1.561,.749,dark);
    b.side(a+.344,a+9.893,5.332,5.839,53.62,0xfcfcf9,LABEL,i===0?38:39);
    g.row(a+1.02,a+8.896,4.571,53.977,.45,-1);
 }
 for(let j=0;j<6;j++){
   for(let k=0;k<(j%2?1:3);k++)casebox(d,8.456+j*1.311,4.691+.84*k,83.71,1.001,.971,0xac865d,true);
 }
 // A group of parked service vans clear of the banked bend.
 for(let i=0;i<10;i++){
    let s=-10.357+5.759*i;
    if(i===4||i===8)continue;
    const x=77.639+(i%3)*1.418;
    let y=4.635;
    van(b,d,s,y,x,[0xd6d7d5,0x343b47,0x4b677f,white,0x555d61,0xee6824][i%6],i,i%3===0);
 }
 for(let i=0;i<2;i++){
   let t=49.12+i*8.011;
   b.box(t,5.87,78.428,7.18,2.43,2.815,i?0x172e56:0x395b56);
   b.box(t,7.112,78.428,7.278,.127,2.931,silver,ALLOY);
   for(let j=0;j<22;j++)d.box(t-3.375+j*.317,5.963,79.882,.073,2.192,.09,i?0x1c3153:0x385455);
 }
}
function bridge(b,d,g){
 // Temporary transfer walkway over the access path next to the media centre.
 b.box(169.615,8.613,34.56,22.18,.423,5.571,0x8f9396,ALLOY);
 b.box(169.615,10.18,34.559,22.283,2.869,5.271,0x39424a,FRAME);
 marquee(b,d,158.428,180.811,31.801,37.282,11.74,.824,5,true);
 for(let sign of [-1,1]){
  const x=34.543+sign*2.696;
  for(let i=0;i<9;i++)b.side(158.48+2.478*i,160.86+2.478*i,9.719,11.232,x,0x263340,GLASS,i);
  d.truss([158.32,8.795,x+.087*sign],[180.741,8.795,x+.087*sign],.737,.843,.099,silver);
  for(let s of [163.16,177.873]){
    b.box(s,6.123,x,.419,4.788,.431,silver,ALLOY);
    d.box(s,4.767,x,.638,.769,.623,0xe2a522);
  }
 }
 g.row(165.121,176.346,4.431,53.048,.361,-1);
}
export function paddock(groups,m,fans){
 let rand=random(74178);
 // The persisted daylight index includes these identifiers. Minifying a
 // function's JavaScript name must never change its entry in that index.
 for(const [key,fn] of Object.entries({backWall,administration,loadingBay,bridge})){
   const basis=axes();
   const b=new Builder(basis,"Paddock · "+key);
   const d=new Builder(basis,b.name+" · fixtures");
   const g=guests(b,rand,fans);
   fn(b,d,g,rand);
   groups.save(b,m,512);
   groups.save(d,m,148);
   g.finish(key);
 }
}
