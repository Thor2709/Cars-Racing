// The visitor terrace on the right after Hunserug. A 3DBAG shell remains in
// city.bin. Its stepped eastern walls carry these season-specific finishes.
// In the building frame, u increases towards the back straight. Track frontage
// is to the right in the reverse long lens. The platform's datum is NAP 10.61 m.
import {Vector3} from "three";
import {Builder,axes} from "./construct";
import {ALLOY,FRAME,INK,GLASS,NEON} from "./facades";
import {random} from "./audience";
import {guests,rail} from "./hospitality";
import {frame} from "./coords";
const zinc=0x99a2a1,silver=0xc4c4b7,black=0x212226,wood=0xc79262;
const wall=0x41444b,coal=0x282632,cream=0xf5e6c9,deck=0x8b7864;
const makeFrame=()=>{
 const front=new Vector3(.11781,0,.99304).normalize();
 const right=new Vector3(-front.z,0,front.x);
 return {base:new Vector3(678.76,10.61,940.38),front,right};
};
function cafe(b,d,guests,rng){
 // Surveyed steps. Sills, zinc flashes, kick plates and the blinds under the eaves.
 const faces=[
   [-13.09,-9.65,17.49,3.79,3],[-9.65,-4.84,13.602,3.81,4],
   [-4.84,-.49,4.761,3.88,4],[-.49,12.02,-.072,3.948,10],
   [12.02,17.32,-1.967,3.985,5],[17.32,29.331,-.09,4.015,11],
   [29.331,34.133,4.737,3.99,4],[34.133,36.521,11.932,3.946,2]
 ];
 for(let [start,end,z,h,n] of faces){
   const centre=(start+end)/2,w=end-start;
   b.box(centre,.234,z,w,1.134,.15,black,FRAME);
   b.box(centre,h-.361,z-.034,w+.057,.918,.168,wall,FRAME);
   b.box(centre,h+.047,z-.108,w+.109,.154,.23,0xb9b2a0,ALLOY);
   const gap=w/n;
   for(let k=0;k<n;k++){
     let u=start+k*gap,blind=k%4===1?.8:k%5===0?.38:.167;
     b.side(u,u+gap,.645,h-.796,z-.097,0x25363e,GLASS,1+k);
     b.side(u+.049,u+gap-.04,h-.814-blind,h-.789,z-.109,0x48423f,FRAME);
     d.box(u,(h+.132)*.5,z-.156,.061,h+.033,.087,zinc,ALLOY);
     d.box(u+.5*gap,1.016,z-.158,gap,.046,.083,0x71736d,ALLOY);
     if(k%5===1){
       d.box(u+.177,1.313,z-.217,.034,.57,.03,silver,ALLOY);
       d.box(u+.156,1.589,z-.207,.082,.032,.063,silver,ALLOY);
     }
   }
   d.box(centre,h-.866,z-.162,w,.041,.076,silver,ALLOY);
   d.box(centre,h-.915,z-.158,w,.029,.036,cream,NEON,.94);
 }
 // Side returns over the outdoor serving window and the terrace.
 for(let [u,x,z,h,j] of [
   [-13.16,17.47,61.49,3.82,24],[-9.721,13.594,17.46,3.841,3],
   [-4.964,4.776,13.589,3.935,7],[-.575,-.05,4.79,3.936,4],
   [29.411,-.045,4.9,4.027,4],[34.185,4.776,12.,4.012,6]]){
    const sign=u<0?1:-1;
    b.box(u,h-.448,(x+z)/2,.111,1.062,z-x,0x36373b,FRAME);
    b.box(u,.173,(x+z)/2,.107,1.197,z-x,0x3d393b,FRAME);
    for(let i=0;i<j;i++){
      let l=x+(z-x)*i/j,r=x+(z-x)*(i+1)/j;
      b.across(u-sign*.046,l,r,.592,h-.922,i%6===0?0x293134:0x425662,GLASS,i);
      d.box(u-sign*.095,h*.491,l,.068,h,.055,zinc,ALLOY);
    }
    d.box(u-sign*.133,h-.79,(x+z)/2,.268,.115,z-x,0xbbbfb5,ALLOY);
 }
 // Upper pair of charcoal shutters within a honey-coloured timber frame.
 const soffit=22.847;
 for(let j=0;j<2;j++){
   const lo=-7.445+j*5.446;
   b.box(lo+2.717,5.382,soffit,5.424,3.326,.32,wood);
   b.side(lo+.232,lo+5.246,3.806,6.749,soffit-.173,0x251f1e);
   for(let i=0;i<32;i++){
     const u=lo+.261+i*.156;
     d.box(u,5.31,soffit-.199,.06,2.84,.046,i%4===1?0x39302a:0x2d2420);
   }
   d.beam([lo+.23,4.24,soffit-.22],[lo+5.22,6.7,soffit-.22],.019,.019,0x908479);
   for(let k=0;k<11;k++)d.box(lo+.236+k*.475,6.84,soffit-.166,.023,.023,.027,0x604431);
 }
 b.box(-1.964,7.016,26.23,11.038,.083,6.812,0x55524c,ALLOY);
 for(let u of [-7.453,3.512])b.box(u,5.357,26.178,.174,3.307,6.572,0x6e5c4e,FRAME);
 // A real top floor outlined by a rail and glass balustrade.
 b.box(-8.129,3.885,19.294,9.858,.239,5.686,0x8c8072);
 rail(d,-13.044,-3.266,16.494,3.999,1,1.056);
 rail(d,16.456,22.045,-13.041,3.999,-1,1.056,true);
 for(let j=0;j<6;j++){
  let u=-13.043+1.63*j;
  b.side(u,u+1.614,4.012,4.726,16.543,0x446073,GLASS,j+3);
 }
 for(let u of [-13.062,-3.274])b.box(u,4.516,16.473,.213,1.242,.219,wood);
 for(let j=0;j<7;j++)guests.person(-12.614+1.1*j,4.016,16.887+.81*rng(),-.22,-1,.943);
 parasol(d,-9.589,4.016,18.103,1.071,0x9b8060);
}
function parasol(d,u,h,v,size,color){
 d.box(u,h+1.168,v,.044,2.339,.044,zinc,ALLOY);
 d.box(u,h+.065,v,.423,.132,.437,0x32353c);
 const at=(i,r)=>[u+r*size*Math.cos(i*Math.PI/4),h+2.383-.347*r,v+r*size*Math.sin(i*Math.PI/4)];
 for(let j=0;j<8;j++){
   d.plane(at(j,.022),at(j,1),at(j+1,1),at(j+1,.022),j%2?0x726655:color);
   d.beam([u,h+1.798,v],at(j,.74),.016,.018,silver);
 }
}
function dining(b,d,g,rng){
 // The cantilevered timber deck and its short return, over the winter pavement.
 b.box(15.52,-.109,-6.157,30.55,.587,8.148,deck,FRAME);
 b.box(11.305,-.128,-12.137,22.118,.567,3.859,0x6d6356,FRAME);
 for(let j=0;j<36;j++)d.box(.292+j*.632,.185,-10.66,.009,.014,6.715,0x4a3932);
 // The peaks and the front and rear wires are separate, with double curvature
 // across a sewn panel. Span breaks coincide with the steel poles in e008.
 const ends=[.499,5.46,10.074,15.049,19.742,24.74,29.644];
 const low=-10.148,high=-2.256;
 const shade=[0xd3351d,0xcc331c,0xce311d,0xd1311b];
 const knot=(i,j)=>{
   let a=ends[i],x=j===0?low:high;
   let h=j===0?[3.171,3.469,3.044,3.344,3.169,3.368,3.104][i]:3.223+.112*Math.cos(i*3.21);
   return [a,h,x];
 };
 for(let k=0;k<ends.length;k++){
   const u=ends[k];
   for(let j=0;j<2;j++){
     let p=knot(k,j);
     d.box(p[0],p[1]/2,p[2],.065,p[1]+.161,.06,zinc,ALLOY);
     d.box(u,.302,p[2],.18,.356,.182,black);
     let anchor=[u+.102,.188,p[2]+(j===0?-.81:.148)];
     d.beam(p,anchor,.014,.014,0x70645a);
     if(k>0)d.beam(knot(k-1,j),p,.029,.031,0x8e311d);
   }
 }
 for(let i=0;i<3;i++){
   const k=i*2;
   const sample=(r,t)=>{
     let u=ends[k]+r*(ends[k+2]-ends[k]);
     const q=r*2,l=Math.min(1,Math.floor(q));
     const edge=j=>(1-q+l)*knot(k+l,j)[1]+(q-l)*knot(k+l+1,j)[1];
     const x=low+(high-low)*t;
     const dr=(r-.54)*1.92,dt=(t-.4)*2.04;
     const d=Math.sqrt(dr*dr+dt*dt+.014);
     // Broader fabric radius leaves less of a gap behind each peak.
     const lifted=1.728*Math.max(0,1.144-d)**1.39;
     const rise=lifted-.382*Math.sin(2*Math.PI*r)**2-.139*Math.sin(Math.PI*t);
     return [u,(1-t)*edge(0)+t*edge(1)+rise,x];
   };
   const front=sample(.54,.4);
   d.box(front[0],(front[1]-.12)/2,front[2],.087,front[1]-.243,.081,0x594037);
   d.box(...front,.206,.093,.192,0x992310);
   for(let j=0;j<16;j++)for(let n=0;n<12;n++){
     let p=sample(j/16,n/12),q=sample((j+1)/16,n/12);
     b.plane(p,q,sample((j+1)/16,(n+1)/12),sample(j/16,(n+1)/12),shade[(i+(j>>2))%4]);
     if(n===0){
       d.beam(p,q,.039,.047,0x741b11);
       const hem=([x,y,z])=>[x,y-.157,z+.034];
       b.plane(p,q,hem(q),hem(p),shade[i]);
       d.beam(hem(p),hem(q),.021,.031,0x8f2314);
     }
   }
 }
 // Seats, low sofas, wicker backs, terrace lamps and tables.
 for(let j=0;j<9;j++){
   const x=2.202+j*3.177,y=.189,z=-8.317;
   d.box(x,y+.427,z,.128,.889,.126,black,ALLOY);
   d.box(x,y+.878,z,1.289,.096,.738,0xaa8355);
   for(let k of [-1,1]){
     d.box(x+k*.943,y+.228,z,.531,.47,.696,0x6b4b28);
     d.box(x+k*.943,y+.494,z,.573,.134,.688,0xc9aa7c);
     d.box(x+k*1.205,y+.574,z,.087,.79,.713,0x77512a);
     for(let r=0;r<4;r++)d.box(x+k*1.206,y+.711+r*.055,z,.1,.023,.72,0xb58e51);
   }
   d.box(x+.32,y+1.034,z,.087,.225,.082,0xe8d3af,NEON,.43);
   if(j<7)d.box(x-.08,.428,-12.121,1.964,.602,.913,0x745241);
   if(j%2===1)g.person(x-.02,y,-9.354,1,-.41,.663);
 }
 g.row(.946,28.574,.183,-5.068,.46,-1,.62);
 g.row(1.076,21.629,.177,-12.936,.29,-1,.78);
}
function trees(d,rng){
 // The two small trees in e008 stand in separate boxes in front of the cladding.
 // Stagger leaf planes in three dimensions so they keep their shape from above.
 for(let [u,z,h] of [[-1.784,1.77,2.793],[-5.653,9.761,2.588]]){
   d.box(u,.328,z,1.056,.917,1.143,0x514238,FRAME);
   d.box(u,.769,z,1.082,.093,1.17,0x796251);
   d.beam([u,.757,z],[u+.016,h,z-.031],.095,.092,0x443827,0);
   for(let n=0;n<9;n++){
     const a=6.28*rng(),r=.42+.225*rng();
     d.beam([u,1.45+.7*rng(),z],[u+r*Math.cos(a),h+.78*rng()-.29,z+r*Math.sin(a)],.032,.028,0x564634,0);
   }
   for(let k=0;k<456;k++){
     const phi=6.283*rng(),lambda=Math.acos(2*rng()-1),r=.377+.524*Math.cbrt(rng());
     const x=u+r*Math.cos(phi)*Math.sin(lambda);
     const y=h+1.168*r*Math.cos(lambda),v=z+r*Math.sin(phi)*Math.sin(lambda);
     const a=rng()*6.283,du=.149*Math.sin(a),dv=.15*Math.cos(a),s=.036+.129*rng();
     const shade=(y>h?.37:.1)+.57*rng();
     let colour=[0x23301a,0x374222,0x556029,0x7c7834][Math.floor(shade*4)];
     d.plane([x-du,y,v-dv],[x-dv*.6,y+s,v+du*.65],[x+du,y+s*.35,v+dv],[x+dv*.75,y-s,v-du*.74],colour);
   }
 }
}
function outside(b,d){
 // A row of storage boxes and a folded line of sand-coloured parasols on the crest.
 for(let i=0;i<5;i++){
   let z=15.3+1.29*i;
   d.box(-14.062,.472,z,.743,.608,.904,0x302c2a);
   d.box(-14.062,1.615,z,.049,2.744,.047,silver,ALLOY);
   for(let j=0;j<7;j++){
     const a=2*Math.PI*j/7;
     const p=(phi,h,r)=>[-14.062+r*Math.sin(phi),h,z+r*Math.cos(phi)];
     for(let [h,w,q,r] of [[.88,.087,2.387,.211],[2.387,.211,2.991,.019]])
       d.plane(p(a,h,w),p(a+.898,h,w),p(a+.898,q,r),p(a,q,r),j%2?0x5d4735:0x886e54);
   }
 }
 // Divider wall, orange bins and short gate into the service compound.
 b.box(15.314,.483,-14.446,15.281,1.324,.17,0x464747,FRAME);
 for(let k=0;k<7;k++){
   let p=8.061+2.271*k;
   d.box(p,.686,-14.563,.078,1.509,.083,zinc,ALLOY);
   d.box(p+.441,.633,-13.621,.593,.835,.473,k%2?0xd28931:0x574438);
   d.box(p+.441,1.069,-13.621,.615,.074,.505,black);
 }
 // Projecting video screen on the north end of the terrace.
 const u=8.16;
 for(let s of [u-.951,u+.945]){
   d.box(s,5.114,3.02,.108,2.554,.107,black,ALLOY);
   d.beam([s,4.068,4.428],[s,6.212,3.101],.083,.052,black,ALLOY);
 }
 b.box(u,5.926,3.028,4.691,2.509,.326,0x14151d,FRAME);
 b.side(u-2.249,u+2.249,4.757,7.103,2.852,0x39506c);
 for(let k=0;k<8;k++){
   d.box(u+.572*k-1.999,5.996,3.239,.058,2.205,.072,zinc,ALLOY);
   d.box(u+.572*k-1.999,6.522,3.278,.405,.164,.067,0x272428);
 }
}
function fixture(s,side,d,label){
 const f=frame(s),x=side*(f.half+d);
 return new Builder(axes(s,x,0,f.at(x).y),label);
}
function marshal(fans,people){
 for(let [t,x,a,dx,dy] of people){
   const z=frame(t),base=z.at(a*(z.half+x));
   const f=z.right;
   const look=[f.z*dx+f.x*dy,0,-f.x*dx+f.z*dy];
   fans.push(base.x,base.y+.031,base.z,1.003,look[0],look[2],fans.length?49:48,.91);
 }
}
function sector(blocks,m,people){
 const seats=[];
 const a=fixture(1113.63,1,6.271,"Slotemaker · marshal opening");
 // Short returns behind the gap. The driveable width is unchanged.
 for(let k=0;k<3;k++){
   const y=.215+.299*k;
   a.beam([-3.104,y,-.268],[-3.312,y,.926],.147,.238,0x90291d,FRAME,true);
   a.beam([2.646,y,-.287],[4.33,y,1.92],.148,.238,zinc,ALLOY,true);
   a.beam([4.33,y,1.92],[4.33,y,3.829],.139,.23,zinc,ALLOY,true);
 }
 a.box(-1.109,.458,.195,.236,.778,.238,0xba3419);
 a.box(-1.109,.878,.195,.105,.157,.108,zinc,ALLOY);
 a.box(-1.189,.966,.22,.234,.058,.049,black,ALLOY);
 a.box(-.659,1.623,-.195,.063,3.34,.058,silver,ALLOY);
 a.box(-.589,2.843,-.187,.105,.418,.334,cream);
 a.box(-.527,2.831,-.182,.022,.216,.086,0x9d2a1d);
 for(let k=0;k<4;k++)a.box(2.178,.111+.12*k,1.874,.753,.117,.561,0x443830);
 marshal(seats,[[1114.12,6.23,1,-.22,-.976],[1112.18,6.48,1,.21,-.978]]);
 blocks.save(a,m,336);
 const z=fixture(1157.42,-1,7.37,"Slotemaker · communications");
 z.box(0,.518,0,.777,1.343,.619,0xb8b4a5,FRAME);
 z.box(0,1.221,0,.837,.073,.666,silver,ALLOY);
 z.box(.389,.867,-.089,.041,.063,.202,0x5d6567);
 for(let i=0;i<7;i++)z.box(.389,.234+.055*i,0,.028,.018,.408,0x675d4d);
 z.box(1.628,.853,-.306,.098,1.823,.109,0x534637);
 marshal(seats,[[1158.85,7.563,-1,.278,.96]]);
 blocks.save(z,m,253);
 const cc=fixture(1312.18,1,5.52,"Crest · low board");
 cc.box(0,.483,0,.163,.996,4.813,0x191f33,FRAME);
 for(let k of [-1,1]){
   cc.across(k*.089,-2.423,2.423,.027,.988,0xffffff,INK,11,k>0);
   cc.box(.02,.023,1.785*k,.612,.069,.154,0x343135);
   cc.beam([.146,.807,k*1.784],[.297,.077,k*1.784],.044,.058,silver);
 }
 blocks.save(cc,m,309);
 const summit=fixture(1364.84,-1,3.819,"Crest · far board");
 summit.box(0,.291,0,.153,.673,1.863,black);
 summit.across(-.083,-.953,.953,-.011,.639,0xffffff,INK,11);
 blocks.save(summit,m,307);
 people.put(seats,"Officials · Slotemaker");
}
export function ridge(blocks,m,people){
 const origin=makeFrame(),rng=random(202701);
 const b=new Builder(origin,"Slotemaker · roof and cafe");
 const d=new Builder(origin,"Slotemaker · terrace and guests");
 const g=guests(b,rng,people);
 cafe(b,d,g,rng);
 dining(b,d,g,rng);
 outside(b,d);
 trees(d,rng);
 blocks.save(b,m,587);
 blocks.save(d,m,318);
 g.finish("Slotemaker");
 sector(blocks,m,people);
}
