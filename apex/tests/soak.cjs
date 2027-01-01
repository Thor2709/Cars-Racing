// Instrumented brake heating and hot-stop cycle inspired by FMVSS 135 S7.13–14.
// Nominal game mass, pre-warmed brakes, uniform hub speed between applications.
// For sensitivity and consistency assessment only. Not a certification test.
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

const n=api.corner_stride(),peak=k=>Math.max(...wheels.map(j=>details[n*j+k]));
const average=k=>mean(wheels.map(j=>details[n*j+k]));
const floor=k=>Math.min(...wheels.map(j=>details[n*j+k]));
const band=offset=>wheels.map(j=>rnd(details[n*j+offset],1));
const trim=(v,lo,hi)=>Math.max(lo,Math.min(hi,v));
function journal(idNum,mode='normal'){
 const stress=mode==='short', fast=ms(stress?180:120),low=ms(stress?30:60);
 const cycles=stress?12:15,period=stress?16:45,target=stress?7:3;
 start(idNum,fast,7);
 // Roller dynamometer resets longitudinal belt position only after it runs
 // through the common flat interval. Centre the car laterally on each tick.
 let progress=0,distance=0,friction=0,heat=0,idle=0,wear=0;
 let norm=0,tilt=0,dev=0,peakC=0,maxPad=0,minFade=1,lock=0,revs=0;
 let peakTemp=0,release=0;
 const tick=(pedal,belt)=>{
  if(a[0]>496)a[0]-=390;
  a[1]=a[3]=a[4]=a[5]=0;
  if(belt)spin(belt);
  const start=a[0],current=a[2];
  step(0,pedal);
  distance+=a[0]-start;
  if(!belt){
   progress+=current/hz;
   heat+=4*average(28)/hz;
   friction+=4*average(2)/hz;
   for(const w of wheels){
    revs+=+(current>4);
    lock+=+(current>4&&a[26+w]*rig[id][3+w]<.05*current);
   }
   if(peak(6)<.002)idle++;
  }
  if(peak(3)>peakC)peakC=peak(3);
  maxPad=Math.max(maxPad,peak(4));
  minFade=Math.min(minFade,floor(5));
  peakTemp=Math.max(peakTemp,...d.subarray(20,24));
  wear=peak(8);
 };
 const records=[];
 const mark=(idx,duration,peakPedal,meanDecel,speed)=>({
  idx,seconds:rnd(duration,3),maxPedal:rnd(peakPedal),avgDecel:rnd(meanDecel),endKmh:rnd(speed*3.6,2),
  distanceM:rnd(progress,2),discC:band(3),padC:band(4),coreC:band(0),tyreC:wheels.map(w=>rnd(d[20+w],1)),
  pressureKpa:band(1),frictionKj:rnd(friction/1000,1),brakeKj:rnd(heat/1000,1),
  brakeFactor:rnd(floor(5),3),peakTreadLoss:rnd(peak(8),6)
 });
 for(let i=1;i<=cycles;i++){
  progress=friction=heat=0;
  spin(fast);
  let pdl=target/(9.81*(idNum<8||idNum===12||idNum===13?1.91:1.64));
  let j=0,meanDecel=0,peakPedal=pdl,upper=0,lower=0;
  while(a[2]>low&&j<hz*period*0.85){
   tick(pdl,0);
   if(j>=hz){
    dev+=Math.abs(-a[7]-target);
    tilt=Math.max(tilt,Math.abs(-a[7]-target));
    norm++;
   }
   meanDecel-=a[7];peakPedal=Math.max(peakPedal,pdl);
   pdl=trim(pdl+0.009*(target+a[7]),0,1);
   j++;
  }
  assert(j<hz*period*0.85,'deceleration shortfall '+idNum+' #'+i);
  records.push(mark(i,j/hz,peakPedal,meanDecel/j,a[2]));
  const gap=i===cycles ? (stress?3:5)*hz:period*hz-j;
  const back=a[2],goal=i===cycles?ms(100):fast;
  for(let h=0;h<gap;h++)tick(0,back+(goal-back)*Math.min(1,(h+1)/Math.min(gap,hz*(stress?8:10))));
  spin(goal);
 }
 const stops=[];
 for(let idx=1;idx<=2;idx++){
  progress=friction=heat=0;
  const speed=ms(100);spin(speed);
  let j=0;
  while(a[2]>.12&&j<hz*10){tick(1,0);j++}
  assert(j<hz*10);
  stops.push(mark(idx,j/hz,1,speed*hz/j,a[2]));
  if(idx===1)for(let k=0;k<7*hz;k++)tick(0,Math.min(1,k/(hz*6.5))*speed||.001);
 }
 const startCool=band(3);
 for(let j=0;j<hz*108;j++)tick(0,ms(50));
 const result={id:idNum,mode,period,cycles,target,meanError:rnd(dev/norm),peakError:rnd(tilt),peakC:rnd(peakC,1),maxPad:rnd(maxPad,1),minFade:rnd(minFade),peakTemp:rnd(peakTemp,1),loss:rnd(wear,6),lockPct:rnd(100*lock/revs,3),startCool,endCool:band(3),records,stops};
 console.log(idNum,mode,'C',result.peakC,'pad',result.maxPad,'fade',result.minFade,'tread',result.peakTemp,'error',result.meanError,'hot distance',stops[0].distanceM,'lock',result.lockPct);
 return result
}
const chosen=process.argv[3]?process.argv[3].split(',').map(Number):ids;
const modes=process.argv[4]?process.argv[4].split(','):['normal','short'];
const runs=chosen.flatMap(j=>modes.map(mode=>journal(j,mode)));
const report={hash:createHash('sha256').update(bytes).digest('hex'),hz,methods:'Uniform rolling-road speed between applications. Lateral and yaw motion constrained. Service brakes through the normal pedal actuator, with ABS. Engine off throttle in gear, nominal game mass. The short cycle is an extreme sensitivity probe. Caution. Hot stop 2 follows a 7 s belt ramp. No compliance claim.',runs};
if(output)fs.writeFileSync(output,JSON.stringify(report,null,1)+'\n')
