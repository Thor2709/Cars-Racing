// Combined braking and turn-in from 100 km/h. Pass an output .json file.
'use strict';
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict');
const {createHash}=require('node:crypto');
const output=process.argv[2];
const root=path.resolve(__dirname,'../build');
const bytes=fs.readFileSync(path.join(root,'engine.wasm'));
const api=new WebAssembly.Instance(new WebAssembly.Module(bytes)).exports;
const count=api.catalogue_len(), hz=120;
const view=(method,width)=>new Float32Array(api.memory.buffer,api[method](),width);
const road=view('track',4096*13),field=view('states',34*8),a=field.subarray(0,34),d=view('drive_data',24);
const p=view('patch_data',16*4),air=view('aero_data',4),motor=view('power_data',8);
const details=api.corner_data?view('corner_data',4*api.corner_stride()):null;
const rig=fs.readFileSync(path.join(root,'packed/chassis.rs'),'utf8').split('\n').filter(l=>l.trim().startsWith('[')).map(x=>JSON.parse(x.trim().slice(0,-1)));
assert.equal(rig.length,count);
const roadSpec=JSON.parse(fs.readFileSync(path.join(root,'production.json')));
const scale=[1260,1450,1210,1520,1480,1340,1650,1500,...roadSpec.map(q=>q.weight)];
const ids=Array.from({length:count},(_,j)=>j),fronts=[.5,.5,.5,.5,.5,.5,.5,.5,...roadSpec.map(q=>q.front/100)];
const sum=arr=>arr.reduce((a,b)=>a+b,0),mean=arr=>sum(arr)/Math.max(1,arr.length);
const rnd=(q,n=4)=>{assert(Number.isFinite(q),'nonfinite '+q);return +q.toFixed(n)};
const ms=v=>v/3.6,abs=Math.abs, wheels=[0,1,2,3];
const surface={grade:0,bank:0,bump:0,width:9,kerb:0,line:0};
let id;
function step(gas=0,brake=0,steer=0){
 for(let j=1;j<8;j++){field[34*j]=-700-165*j;field[34*j+16]=999}
 api.tick(gas,brake,steer,0,id,0);
 assert(Number.isFinite(a[0]+a[1]+a[2]+a[3]+a[4]+a[5]+a[8]+a[9]+d[16]+d[19]));
}
function spin(v){a[2]=v; for(const k of wheels)a[26+k]=v/rig[id][3+k]}
function start(i,speed=0,aids=7,options={}){
 id=i;
 const {grade,bank,bump,width,kerb,line}={...surface,...options};
 // A surveyed section is about 1.04 m long. Use a 1 m synthetic grid,
 // away from any course-specific bank overrides and the finish line.
 for(let n=0;n<4096;n++){
  const h=bump&&Math.abs(n-118)<=2 ? bump*.5*(1+Math.cos((n-118)*Math.PI/2)):0;
  road.set([n,0,h+grade*(n-80),bank,0,width,0,0,0,kerb,kerb,line,0],n*13);
 }
 api.distance_laps(1,1);api.use_mixed(0);api.controls(1,1,0,1,options.bias||0,aids);api.reset(4096);api.control_device(1,0);
 if(api.track_conditions)api.track_conditions(options.wet||0,options.roadC??32,options.airC??20);
 if(options.flat&&api.test_surface){
  api.test_surface(options.left??1,options.right??1,options.divide??0,options.line??0);
 }
 a[0]=80;a[1]=options.y||0;
 for(let k=0;k<104;k++)step(0,0);
 a[0]=80;a[1]=options.y||0;a[3]=a[4]=a[5]=0;
 spin(speed);
 if(speed&&id>=8){
  const car=roadSpec[id-8];
  const gear=car.gears.findIndex(g=>speed*car.finalDrive*g*60/(2*Math.PI*rig[id][5]) < car.shift*.85);
  a[15]=gear===-1?car.gears.length:gear+1;
 }
}


// Brake and turn together.  A uniform road eliminates differences in
// line choice, steering delay, grip history and road texture. The road is
// 180 m wide and flat. At all times the player has the same scheduled
// rack angle in a given experiment. There is no line following or ESC
// steering input. These are comparative manoeuvres, not certification.
const rad=Math.PI/180;
function trial(i,sign,which,assist=7,grip=1){
 start(i,ms(100),assist,{flat:true,left:grip,right:grip,width:90});
 const L=rig[i][0],rack=Math.min(.61,Math.max(.43,Math.atan(L/4.38)));
 const trace=[];
 const bound=v=>Math.min(1,Math.max(0,v));
 const turn=which!=='straight',braking=which!=='coast';
 let error=0,kmh=100,peakYaw=0,peakRoll=0,peakSlip=0,g=0,minL=1,maxLoad=0,sumLat=0,sumLong=0,mix=0,work=0,dist=0;
 const outer=sign===1?0:1;
 const abr=api.energy_stride?api.energy_stride():0;
 const energy=abr?view('energy_data',abr*4):null;
 for(let t=0;t<hz*3;t++){
  const s=t/hz;
  // Rise to 84% in 0.15 s, hold for 0.4 s then trail to zero.
  const foot=braking?.84*bound(s/.15)*bound((1.7-s)/1.15):0;
  const angle=turn?sign*Math.atan(L/61)*bound((s-.28)/.56):0;
  let u=angle/rack;
  for(let n=0;n<7;n++)u=angle/(rack*(.61+.39*u*u));
  step(0,foot,u);
  const slip=sign*Math.atan2(a[3],Math.max(a[2],1))/rad,yaw=sign*a[5]/rad;
  error=Math.max(error,Math.abs(a[6]-angle));
  const speed=Math.hypot(a[2],a[3]),k=outer*16;
  kmh=speed*3.6;dist+=speed/hz;
  const ax=-a[7]/9.81,ay=sign*a[8]/9.81;
  const fx=-p[k+6]/1e3,fy=sign*p[k+7]/1e3,fz=p[k+8]/1e3;
  const nw=Array.from({length:4},(_,i)=>p[(i^outer)*16+8]/1e3);
  const total=sum(nw),inside=nw[1]+nw[3],frac=inside/Math.max(.001,total);
  peakYaw=Math.max(peakYaw,Math.abs(yaw));peakRoll=Math.max(peakRoll,Math.abs(a[9]/rad));
  peakSlip=Math.max(peakSlip,Math.abs(slip));g=Math.max(g,Math.hypot(ax,ay));
  minL=Math.min(minL,frac);maxLoad=Math.max(maxLoad,fz);
  if(s>=.55&&s<1.7){sumLat+=ay;sumLong+=ax;mix++}
  let watts=energy?energy[abr*outer+7]:0;
  work+=watts/hz;
  for(let i=0;i<4;i++)assert(p[i*16+8]>=0,'negative load');
  assert(Math.abs(a[1])<85&&speed>1);
  if(t%3===2)trace.push([(t+1)/hz,a[0]-80,sign*a[1],kmh,foot,sign*a[6]/rad,ax,ay,yaw,slip,sign*a[9]/rad,a[10]/rad,fx,fy,...nw,p[k+5],p[k+12],details[outer*api.corner_stride()+6],watts/1000].map(v=>rnd(v,5)));
 }
 assert(error<.000001,'rack angle error '+error);
 const values={kmh,dist,error,peakYaw,peakRoll,peakSlip,g,minL,maxLoad,side:sign*a[1],heading:sign*a[4]/rad,meanAy:sumLat/mix,meanAx:sumLong/mix,work};
 for(let k in values)values[k]=rnd(values[k],7);
 return {id:i,sign,which,assist,grip,...values,trace};
}
const index='t_s forward_m across_m kmh pedal rackDeg brakeG cornerG yawDps sideslipDeg rollDeg pitchDeg Fx_kN Fy_kN outerFront_kN innerFront_kN outerRear_kN innerRear_kN kappa utilization pressure_MPa heat_kW'.split(' ');
const tests=ids.flatMap(i=>[trial(i,1,'trail'),trial(i,-1,'trail'),trial(i,1,'coast'),trial(i,1,'straight'),trial(i,1,'trail',0),trial(i,1,'trail',7,.55)]);
assert(tests.every(r=>r.trace.length===120&&r.trace[0].length===index.length));
let err=Math.max(...ids.map(i=>abs(tests[6*i].side-tests[6*i+1].side)));
console.log(tests.length,'trials, max mirrored displacement difference, m',err);
for(let i of ids){
 let r=tests[6*i];console.log(i,r.kmh,r.side,r.meanAx,r.meanAy,r.peakSlip,r.g,r.minL);
}
fs.writeFileSync(output,JSON.stringify({index,sha256:createHash('sha256').update(bytes).digest('hex'),tests})+'\n');
