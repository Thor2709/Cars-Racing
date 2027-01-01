
// GP event interpretation. Anchors are placed against the local wall tangent, except
// the signs directed towards approaching drivers. Dimensions here are in metres.
import * as T from "three";
import fixtures from "./env/event.json";
import {Builder} from "./construct";
import {frame} from "./coords";
import {ALLOY,NEON,FRAME,GLASS,INK,LABEL,DIODE,SIGNAL,DISPLAY,LENS,LOUVRE} from "./facades";
const V=T.Vector3;
const steel=0x8a8e92,coal=0x20242d,dark=0x11131a,white=0xebebe6,orange=0xee601b,red=0xb41f23;
function basis(d,r=d.r){
 let ax=new V(r[0],0,r[1]).normalize();
 return {base:new V(...d.xyz),front:new V(ax.z,0,-ax.x),right:ax};
}
function panel(b,t,d){
 let s=d.sign,x=-s*.95,y=d.id===1?5.64:4.72;
 b.box(.26,y*.5,0,.169,y+.876,.162,steel,ALLOY);
 b.box(.26,y+.33,x/2,.11,.145,1.21,steel,ALLOY);
 b.beam([.26,y-.55,0],[.26,y+.36,x],.052,.073,steel);
 b.box(.113,y,x,.242,1.11,1.336,coal,FRAME);
 b.across(-.023,x-.582,x+.582,y-.482,y+.482,white,SIGNAL,d.id-1);
 t.box(-.08,y+.52,x,.295,.049,1.418,coal);
 for(let j of [-1,1]){
   t.box(-.069,y,x+j*.644,.184,1.087,.044,coal);
   t.box(.271,y-.741,.0,.298,.241,.22,0x7a7d7b,ALLOY);
 }
 t.box(.011,1.21,0,.427,.551,.394,0x676975);
}
// The distance boards and the small repeater panels are different items.
// The latter face the TV cameras. Their base follows the actual verge elevation.
function repeater(cell,d){
 if(d.t<54||d.t>215||d.sign!==-1)return;
 const f=frame(d.t),x=-f.half-1.826;
 const base=f.at(x,.013);
 const a=new Builder({base,front:new V(f.right.z,0,-f.right.x),right:f.right});
 // Low, foam-faced chevron with a narrow foot. Preserve at least 1 m
 // clearance to the asphalt, including the two feet.
 const half=.687;
 a.box(0,.331,0,.217,.653,half*2,0x086441,FRAME);
 for(let side of [-1,1]){
   a.across(side*.113,-half,half,.123,.558,white,INK,17,side>0);
   a.box(0,.024,side*.462,.553,.052,.137,0x0c2e27);
 }
 combine(a,cell);
}
function board(b,t,d){
 let drs=d.id==="DRS",high=drs?2.246:2.516,x=-.772*d.sign;
 let width=drs?1.53:1.257;
 let y=high+.187;
 b.box(.071,high*.5,0,.072,high+.562,.072,steel,ALLOY);
 b.box(.05,y+.018,x,.138,.85,width,0x252831);
 b.across(-.027,x-width*.48,x+width*.48,y-.391,y+.391,white,LABEL,({150:40,100:41,50:42,DRS:43,200:44})[d.id]);
 if(d.t===556||d.t===506){
   // Painted backs facing the exit camera. Retain the distance label on approach.
   b.box(.131,y,x,.02,.848,width,0xffcc04);
   b.across(.146,x-width*.497,x+width*.497,y-.196,y+.196,0xffffff,INK,3,true);
   t.box(.152,y-.275,x,.024,.186,.428,0x5c6063,ALLOY);
   t.beam([.1,y+.467,.0],[.1,y+.467,x*1.65],.043,.046,steel);
   t.beam([.1,y+.467,x*1.65],[.1,y+.338,x*1.65],.043,.046,steel);
 }
 t.beam([.092,high-1.13,0],[.094,high-.215,x*1.48],.058,.063,steel);
 t.box(.144,high-.217,x,.037,.05,width*.94,steel,ALLOY);
}
function post(b,t,d,people){
 const s=d.sign,deck=d.id==="0"?1.63:.373;
 // Platform, corrugated skirt and rails. The ledge beside the opening carries the flag rolls.
 b.box(0,deck-.49,0,3.036,1.03,1.92,0x30333c,LOUVRE,15);
 b.box(0,deck+.018,0,3.217,.098,2.041,0x999f9f,ALLOY);
 b.box(0,deck+1.24,.858*s,3.079,2.432,.105,0xd8d9d6,FRAME);
 b.box(0,deck+.463,-.92*s,3.071,.89,.083,0x293444);
 b.box(0,deck+2.443,0,3.474,.136,2.492,white,ALLOY);
 b.box(0,deck+2.332,-1.128*s,3.399,.133,.087,orange,ALLOY);
 for(let a of [-1.469,1.469]){
   for(let x of [-.891,.879]){
     b.box(a,deck+1.237,x,.094,2.422,.089,steel,ALLOY);
   }
   t.box(a,deck+.57,0,.039,.071,1.79,steel,ALLOY);
   t.box(a,deck+1.021,0,.041,.068,1.79,steel,ALLOY);
   t.box(a,deck+1.66,.619*s,.087,1.2,.524,0x767d82,ALLOY);
 }
 b.side(-1.478,1.478,deck+.218,deck+.864,-.975*s,white,INK,10,s===1);
 t.box(.888,deck+2.274,0,.946,.062,.128,white,NEON,3.4);
 for(let j=0;j<5;j++){
   let x=.86+j*.086;
   t.beam([x,deck+.954,-s*.817],[x+.172,deck+1.728,-s*.786],.042,.071,[0xe83220,0xffdd18,0x0ebe4a,0x004adb,0xf16411][j],1);
 }
 t.box(-1.28,deck+.452,-s*1.176,.248,.876,.24,red);
 t.box(-1.28,deck+.919,-s*1.176,.194,.087,.093,0x292a2d,ALLOY);
 // Move the pole and the amber work lamp above the fence line.
 b.box(1.38,deck+3.094,.67,.062,1.494,.062,steel,ALLOY);
 b.box(1.38,deck+3.785,.67,.222,.157,.213,0xffb31c,NEON,2.01);
 const params=[];
 for(let j=0;j<3;j++){
   const p=b.at((j-1)*.791,deck+.072,j===1?.136:-s*.402);
   const v=b.basis.right.clone().multiplyScalar(-s).addScaledVector(b.basis.front,j===0?-.54:.42).normalize();
   params.push(...p,1.+.052*Math.sin(5.32*d.t+j),v.x,v.z,48+((d.t*10+j)&3),.861);
 }
 people.put(params,"Officials · post "+d.id);
}
function monitor(b,t,d){
 let s=d.sign,f=d.h,w=8.76,h=w*9/16;
 // Mobile LED walls face generally towards the opposite spectator bank.
 b.box(0,.535,0,6.621,1.357,2.134,0x30333d,ALLOY);
 b.box(0,f-.159,0,w+.46,h+.722,.619,0x151923,FRAME);
 b.side(-w/2,w/2,f-h/2,f+h/2,-s*.337,white,DISPLAY,d.id,s>0);
 b.side(-w/2,w/2,f-h/2-.631,f-h/2-.042,-s*.346,white,INK,d.id%2===1?2:9,s>0);
 for(let k of [-1.,1.]){
   let a=k*2.147;
   b.box(a,f*.37,0,.296,f*.74,.276,steel,ALLOY);
   t.beam([a,.601,0],[-a,f-h*.5,0],.106,.115,steel);
   for(let j=0;j<13;j++)t.box(a,1.306+.392*j,0,.847,.122,.171,steel,ALLOY);
 }
 t.box(0,f+.13,s*.419,w-.361,h-.116,.157,coal,LOUVRE,26);
 t.box(-w*.46,f+h*.5+.233,0,.142,.134,.164,0xff2804,NEON,4.14);
}
function lift(b,t,d){
 // Telescopic TV platforms and their outriggers. Move the boom a little towards the circuit.
 const k=d.sign,H=d.h,z=-k*(.105*H),x=(d.id%2?1:-1)*H*.364;
 const paint=[0xa52227,0xed7810,0x153566,0xeaa01a][d.id%4];
 b.box(0,.688,0,5.2,1.873,2.76,0x303541,ALLOY);
 b.box(1.21,1.74,0,1.918,1.42,1.963,paint,ALLOY);
 b.box(1.343,1.972,0,1.69,.659,2.031,0x173e5c,GLASS,1);
 b.box(-.39,1.948,0,2.22,1.415,2.355,paint);
 for(let j of [-1,1]){
   for(let m of [-1,1]){
    t.beam([2.152*j,.797,0],[2.152*j,.241,m*2.325],.194,.236,steel);
    t.box(2.152*j,.078,m*2.325,.68,.315,.68,dark);
   }
 }
 for(let n=0;n<5;n++){
   let p=n*.2,q=p+.205,span=.543-.066*n;
   let at=u=>[-.48+u*x,2.+(H-2.)*u,z*u];
   b.beam(at(p),at(q),span,span,n===4?steel:paint,ALLOY);
   let a=at(q);
   t.box(...a,span+.091,.182,span+.105,dark,ALLOY);
   t.beam([a[0],a[1],a[2]+span*.45],[a[0],a[1],a[2]+span*.87],.113,.104,white);
 }
 b.box(x,H,z,2.457,.317,1.729,coal,ALLOY);
 b.box(x,H+.487,z,2.313,.801,1.697,paint);
 for(let a of [-1,1]){
   t.box(x+1.03*a,H+.774,z,.061,.727,1.712,steel,ALLOY);
   t.box(x,H+1.192,z+.797*a,2.27,.049,.049,steel,ALLOY);
 }
 b.box(x,H+1.796,z,.589,.417,.653,coal);
 b.box(x,H+1.51,z,.063,1.111,.153,coal);
 b.box(x,H+1.806,z-.523*k,.372,.257,.464,dark);
 b.box(x-1.067,H+1.325,z,.15,.162,.167,0xff3014,NEON,5.);
}
function mast(b,t,d){
 let k=d.sign,H=d.h;
 let mid=H*.51;
 b.box(0,.371,0,1.74,1.049,1.101,0x252a2b);
 b.box(0,mid-.06,0,.139,H,.142,0x7e8589,ALLOY);
 b.box(0,H-.642,0,2.04,.163,.159,steel,ALLOY);
 t.beam([0,H-1.447,0],[.875,H-.648,0],.058,.063,steel);
 t.beam([0,H-1.447,0],[-.875,H-.648,0],.058,.063,steel);
 for(let j=0;j<3;j++){
   let x=(j-1)*.646;
   b.box(x,H-.337,0,.589,.615,.177,0x282b30,ALLOY);
   b.plane([x-.271,H-.578,-k*.137],[x+.271,H-.578,-k*.137],[x+.271,H-.049,-k*.351],[x-.271,H-.049,-k*.351],0xe2eefe,LENS,19.);
 }
}
// Combine compatible geometry before upload. Keep spatial culling at approximately half a straight.
function combine(b,target){
 let start=target.pt.length/10;
 for(let v of b.pt)target.pt.push(v);
 for(let f of b.faces)target.faces.push(start+f);
}
export function officials(collection,m,fans){
 let cells=new Map();
 for(const d of fixtures.items){
   const sign=(d.type==="LED"||d.type==="board");
   const evening=d.type==="tower";
   const k=Math.floor((d.t+103)/172)*2+(evening?1:0);
   const label=evening?"Night · track lighting":"Marshal posts and event equipment";
   if(!cells.has(k))cells.set(k,[new Builder(undefined,label),new Builder(undefined,"Hardware · "+label)]);
   const cell=cells.get(k);
   const pos=basis(d,sign?d.look:d.r);
   const b=new Builder(pos),t=new Builder(pos);
   ({LED:panel,board,post,crane:lift,screen:monitor,tower:mast})[d.type](b,t,d,fans);
   combine(b,cell[0]);combine(t,cell[1]);
   if(d.type==="board")repeater(cell[0],d);
 }
 const lamps=[];
 for(let [k,[b,t]] of cells){
    const night=(k&1)===1;
    const a=collection.save(b,m,night?396:426,!night);
    const c=collection.save(t,m,148,false);
    if(night)lamps.push(a,c);
 }
 return (dark)=>{if(dark<.37)for(let o of lamps)if(o)o.visible=false;};
}
