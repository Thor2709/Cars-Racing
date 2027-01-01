// Closed-loop virtual pad, individual stopping tests, split surfaces.
// Run after building the game. Node 22+, no browser or network required.
// Example: node tests/grip.cjs docs/Grip07.json 13,14,15
// Vehicle dynamics / repeatable black-box comparison of the browser WASM.
// Run from the project with node tests/dynamics.cjs [output.json].
// The 34, 24, 16 and 4-float memories retain the baseline public ABI.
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
 if(options.flat&&api.test_film)api.test_film(options.mm??-1,options.wear??0);
 if(api.pressure_setup)api.pressure_setup(options.cold||0,options.cold||0);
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
function stop(idNum,speed=100,aids=7,options={},record=false){
 start(idNum,ms(speed),aids,options);
 const s0=a[0],trace=[];
 let locks=0,moving=0,first=0,minF=1e9,maxF=0,highSpeedPeak=0,absTicks=0,last=0,pulses=0,maxPitch=0;
 let peakYaw=0,drift=0,slips=[],rawSL=[],peakSide=0,thermal=0,highBrake=0;
 let ticks=0,end=0;
 for(let j=0;j<1500;j++){
  const v=a[2];
  step(0,1,options.rack||0);
  ticks++;
  let slip=0,absActive=0;
  for(const k of wheels){
   let q=p.subarray(k*16,k*16+16);
   const b=(q[15]-a[26+k]*rig[id][3+k])/Math.max(abs(q[15]),1);
   if(v>5){moving++;if(b>.95)locks++;slips.push(q[5]);rawSL.push(b)}
   if(v>7&&q[10]>.01){absTicks++;absActive=1}
   if(details)thermal=Math.max(thermal,details[k*api.corner_stride()+3]);
   minF=Math.min(minF,q[8]);maxF=Math.max(maxF,q[8]);slip+=b/4;
  }
  if(a[14]>.9&&v>6)highBrake++;
  if(absActive&&!last)pulses++;
  last=absActive;
  if(!first&&a[7]<-1)first=j+1;
  maxPitch=Math.max(maxPitch,abs(a[10])*180/Math.PI);
  peakYaw=Math.max(peakYaw,abs(a[5]));drift=Math.max(drift,abs(a[1]));peakSide=Math.max(peakSide,abs(a[3]));
  if(v>4)highSpeedPeak=Math.max(highSpeedPeak,-a[7]);
  if(record&&j%2===0)trace.push([rnd(ticks/hz),rnd(a[2]*3.6),rnd(a[0]-s0),rnd(-a[7]),rnd(slip),rnd(p[10]),rnd(d[16]+d[17]),rnd(d[18]+d[19]),rnd(a[10]),rnd(a[5])]);
  if(a[2]<.12){end=a[0]-s0;break}
 }
 assert(end>0&&end<420,'stopping distance '+end+' id '+idNum);
 return {metres:rnd(end),time:rnd(ticks/hz),brakeMs:rnd(first*1000/hz),maxG:rnd(highSpeedPeak/9.81),avgG:rnd(ms(speed)**2/(19.62*end)),
  wheelLockPct:rnd(100*locks/Math.max(1,moving)),absSteps:absTicks,cycles:pulses,maxBrakeTicks:highBrake,peakRotorC:rnd(thermal),pitchDeg:rnd(maxPitch),side:rnd(peakSide),yaw:rnd(peakYaw),drift:rnd(drift),minLoad:rnd(minF),maxLoad:rnd(maxF),meanBrakeSlip:rnd(mean(rawSL)),...(record?{trace}:{})}
}

const selected=process.argv[3]?process.argv[3].split(',').map(Number):ids;
const z=api.surface_data?view("surface_data",32):null;
const cases=selected.map(j=>{
 const flat={flat:true,mm:0,roadC:22,airC:18};
 const wet={...flat,wet:1,mm:1};
 let dry100=stop(j,100,7,flat),dry80=stop(j,80,7,flat);
 let wet80=stop(j,80,7,wet),wet100=stop(j,100,7,wet);
 let line80=stop(j,80,7,{...wet,line:.96}),lineDry80=stop(j,80,7,{...flat,line:.96});
 let worn80=stop(j,80,7,{...wet,wear:.98}),half80=stop(j,80,7,{...wet,wear:.5});
 const ratio=rnd(.64*dry100.metres/wet80.metres);
 const trace=[];
 if(z)for(const [depth,wear,cold]of [[1,0,0],[1,1,0],[7,0,0],[7,0,-25],[7,.5,0],[7,.925,0]]){
   let pts=[];
   start(j,ms(15),7,{...wet,mm:depth,wear,cold});
   let v50=null;
   for(let kmh=16;kmh<=150;kmh++){
     // Flat reference, just one free-rolling sample at each speed.
     spin(ms(kmh));step(0,0);
     if(z[3]>=.5&&v50===null)v50=kmh;
     if(kmh%2===0)pts.push([kmh,rnd(z[3]),rnd(z[4]),rnd(z[5],1),rnd(p[8]),rnd(details[1],1)]);
   }
   trace.push({depth,wear,cold,treadMm:rnd(z[2],2),v50,pts});
 }
 console.log(j,'dry',dry100.metres.toFixed(2),'wet',wet80.metres.toFixed(2),'ratio',ratio,'line',line80.metres.toFixed(2),'worn',worn80.metres.toFixed(2),'50% relief',trace.map(t=>t.v50).join(','));
 return {id:j,ratio,dry100,dry80,wet80,wet100,line80,lineDry80,half80,worn80,trace};
});
fs.writeFileSync(output,JSON.stringify({shaftHz:hz,engine:createHash('sha256').update(bytes).digest('hex'),cases,notes:'ABS on. Distances from pedal application. Wet = prescribed 1 mm, dry 0. Same asphalt, road 22 C and air 18 C. line uses 0.96 rubber influence. Ratio = 0.64 * dry100/wet80. Float tests are separate. v50 is when the model first predicts half of the available contact lost by hydrodynamic relief. The engineering definition here differs from ADAC. pts = km/h, relief, total loss, spray N, Fz, kPa at the left front. Wear is fraction of available tread range.'},null,1)+'\n')
