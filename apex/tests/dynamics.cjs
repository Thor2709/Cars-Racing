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
 assert(end>0&&end<250,'stopping distance '+end+' id '+idNum);
 return {metres:rnd(end),time:rnd(ticks/hz),brakeMs:rnd(first*1000/hz),maxG:rnd(highSpeedPeak/9.81),avgG:rnd(ms(speed)**2/(19.62*end)),
  wheelLockPct:rnd(100*locks/Math.max(1,moving)),absSteps:absTicks,cycles:pulses,maxBrakeTicks:highBrake,peakRotorC:rnd(thermal),pitchDeg:rnd(maxPitch),side:rnd(peakSide),yaw:rnd(peakYaw),drift:rnd(drift),minLoad:rnd(minF),maxLoad:rnd(maxF),meanBrakeSlip:rnd(mean(rawSL)),...(record?{trace}:{})}
}
function steer(idNum,vk,sequence,record=false,aids=0){
 start(idNum,ms(vk),aids);
 const steerDeg=Math.min(7,1.9*(80/vk)**2),maxR=Math.atan(rig[idNum][0]/4.38);
 // Use the same requested wheel angle at a given speed. Invert the
 // analogue input shaping independently of the response filter.
 const axis=deg=>{let l=-1,r=1;
  for(let n=0;n<19;n++){let x=(l+r)/2;if(x*(.61+.39*x*x)*maxR<deg*Math.PI/180)l=x;else r=x}
  return (r+l)/2
 };
 let maxYaw=0,maxG=0,first=0,first50=0,roll=0,peakSlip=0,peakSpin=0,minLoad=1e6,maxLoad=0,trace=[],finalYaw=0,settled=0,z=0,yawTail=0;
 for(let j=0;j<540;j++){
  const t=j/hz;
  // Sine with dwell at 0.7 Hz, pausing for 500 ms at the second peak.
  let f=sequence==='step'?+(t<.76):sequence==='ramp'?Math.min(1,t/1.5)*+(t<1.5):Math.sin(Math.min(1/.7,t-Math.min(.5,Math.max(0,t-.75/.7)))*.7*2*Math.PI);
  const old=a[5];
  step(0,0,axis(steerDeg*f));
  const load=d.subarray(16,20);
  maxYaw=Math.max(maxYaw,abs(a[5]));maxG=Math.max(maxG,abs(a[8])/9.81);
  peakSlip=Math.max(peakSlip,Math.atan2(abs(a[3]),Math.max(a[2],.5)));
  peakSpin=Math.max(peakSpin,abs(a[5]-old)*120);
  roll=Math.max(roll,abs(a[9])*180/Math.PI);
  if(!first&&abs(a[8])>.98)first=j+1;
  if(!first50&&abs(a[5])>.1)first50=j+1;
  minLoad=Math.min(minLoad,...load);maxLoad=Math.max(maxLoad,...load);
  if(record&&j%3===0)trace.push([rnd(t),rnd(a[6]*180/Math.PI),rnd(a[8]/9.81),rnd(a[5]),rnd(a[9]*180/Math.PI),rnd(a[3]),rnd(load[0]),rnd(load[1])]);
  // Moving origin for a virtual wide pad. No velocity or steering reset.
  z+=a[1];a[1]=0;
  if(j===353)yawTail=a[5];
  if(j===420)settled=a[5];
  finalYaw=a[5];
 }
 return {steerDeg:rnd(steerDeg),maxYaw:rnd(maxYaw),maxG:rnd(maxG),firstPointOneGms:rnd(first*1000/hz),firstYawMs:rnd(first50*1000/hz),rollDeg:rnd(roll),slipDeg:rnd(peakSlip*180/Math.PI),peakYawRateChange:rnd(peakSpin),minLoad:rnd(minLoad),maxLoad:rnd(maxLoad),endYaw:rnd(finalYaw),displacement:rnd(z),yawAt2p94:rnd(yawTail),yawAt3p5:rnd(settled),...(record?{trace}:{})}
}
function bump(idNum,amplitude,record=false){
 start(idNum,ms(64),0,{bump:amplitude});
 const trace=[];
 let maxCompression=0,hop=0,wheel=0,peakLoad=0,heave=0,rot=0,minLoad=1e8,rms=0,settle=0,maxAcc=0;
 for(let j=0;j<540;j++){
  const old=mean(a.subarray(22,26));
  step();
  let acc=120*(mean(a.subarray(22,26))-old);
  if(j<202)continue;
  maxCompression=Math.max(maxCompression,p[3]);hop+=+(p[8]<=0);
  wheel=Math.max(wheel,abs(d[12]));peakLoad=Math.max(peakLoad,p[8]);
  minLoad=Math.min(minLoad,p[8]);heave=Math.max(heave,abs(a[11]));rot=Math.max(rot,abs(a[10]));
  if(j>285&&abs(a[11])>.002)settle=(j-285)/hz;
  maxAcc=Math.max(maxAcc,abs(acc));rms+=acc*acc;
  if(record&&j%2===0)trace.push([rnd(j/hz),rnd(p[2]*1e3),rnd(d[12]*1e3),rnd(a[11]*1e3),rnd(p[8]),rnd(acc)]);
 }
 return {maxStrokeMm:rnd(maxCompression*1000),airSteps:hop,peakLoad:rnd(peakLoad),minLoad:rnd(minLoad),peakHubMm:rnd(wheel*1000),maxHeaveMm:rnd(heave*1000),pitchDeg:rnd(rot*180/Math.PI),maxAcc:rnd(maxAcc),rmsAcc:rnd(Math.sqrt(rms/338)),tailSeconds:rnd(settle),...(record?{trace}:{})}
}
function coast(idNum){
 const result=[];
 for(let vk of [40,80,120,160,200]){
  start(idNum,ms(vk),0);
  for(let j=0;j<22;j++)step();
  const drag=air[1];
  const q=.6125*(a[2]**2+a[3]**2);
  result.push({vk,dragN:rnd(drag,1),cdA:rnd(drag/q),frontN:rnd(air[2],1),rearN:rnd(air[3],1),coast:rnd(a[7])});
 }
 return result;
}
function creep(idNum){
 const result=[];
 for(let v of [2.5,3.7,3.95,4.05,4.3,6,10]){
  start(idNum,v,0);
  let yaw=0,turn=0,vy=0;
  for(let j=0;j<48;j++){step(0,0,.23);yaw+=a[5];turn+=a[6];vy+=a[2]}
  const expected=(vy/48)*Math.tan(turn/48)/rig[idNum][0];
  result.push([v,rnd(yaw/48),rnd(expected),rnd(yaw/48/expected)]);
 }
 return result
}
const cases=[];
for(const index of ids){
 const info=index===15||index===13;
 start(index,0);
 const load=[...d.subarray(16,20)];
 const rest={front:rnd((load[0]+load[1])/sum(load)),kg:rnd(sum(load)/9.81),ripple:rnd(Math.max(...load)-Math.min(...load))};
 const b={id:index,rest,
  dry:stop(index,100,7,{},info),noAids:stop(index,100,0),fast:stop(index,160,7),yaw:steer(index,80,'step',info),dwell:steer(index,80,'dwell',info,7),bump:bump(index,.034,info),coast:coast(index),creep:creep(index)};
 cases.push(b);
 console.log(index,'kg',rest.kg,'dry',b.dry.metres,'free',b.noAids.metres,'160',b.fast.metres,'lock%',b.dry.wheelLockPct,'1g/10',b.yaw.firstPointOneGms,'deg',b.yaw.rollDeg,'side',b.yaw.slipDeg,'bump',b.bump.maxStrokeMm,'peak',b.bump.peakLoad,'creep',b.creep.slice(2,5).map(q=>q[3]).join(','));
}
const report={sha256:createHash('sha256').update(bytes).digest('hex'),hz,notes:'Virtual strip at constant initial speed. The steering rig translates the lateral origin each tick, preserving yaw and all velocities. Brake and bump trials are free trajectories. Dwell is inspired by FMVSS 126, not a compliance test.',cases};
if(output)fs.writeFileSync(output,JSON.stringify(report,null,1)+'\n')
