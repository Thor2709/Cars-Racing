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

const clip=(v,b,c)=>Math.min(c,Math.max(b,v));
const sign=Math.sign;
function pad(j,dir,flatLine=0,radius=45.72,record=false) {
 // A 300-foot diameter course. Follow the circumference with the same
 // tyre dynamics and analog controls. No external force maintains speed.
 // A continuously rising target gives a screening estimate of grip.
 id=j;
 const L=2*Math.PI*radius,theta=2*Math.PI/4096;
 for(let i=0;i<4096;i++){
  const t=i*theta;
  road.set([radius*Math.sin(t),dir*radius*(1-Math.cos(t)),0,0,dir/radius,9,0,0,0,0,0,0,dir/radius],13*i);
 }
 api.distance_laps(24,1);api.use_mixed(0);api.controls(1,1,0,1,0,3);api.reset(L);api.control_device(1,0);
 if(api.test_surface)api.test_surface(1,1,0,flatLine);
 a[0]=24;a[1]=0;a[3]=a[4]=0;
 spin(10);a[5]=dir*10/radius;a[15]=2;
 const maxR=Math.atan(rig[j][0]/4.38);
 let steerSum=0,throttleSum=0,win=[],pool=[],best=0,at=null,ok=0,count=0,fail='duration',last=0;
 const log=[];
 for(let n=0;n<70*hz;n++){
  const t=n/hz,speed=clip(10+(t-2)*.32,10,31);
  const v=Math.hypot(a[2],a[3]),yaw=a[5]*dir;
  const tangent=(a[4]+Math.atan2(a[3],a[2]))*dir;
  const x=a[1]*dir;
  const turn=v/radius;
  const err=-x;
  // Bounded PI controller for the pedals and preview lateral controller.
  const delta=speed-v;throttleSum=clip(throttleSum+0.22*delta/hz,-.09,.66);
  const pedal=clip(.088+throttleSum+delta*.37,-.6,1);
  const lateral=clip(.018*err-0.45*tangent+0.084*(turn-yaw),-.25,.25);
  steerSum=clip(steerSum+(err*.024-tangent*.10)/hz,-.04,.13);
  const request=(Math.atan((rig[id][0]+.00073*v*v)/radius)+lateral+steerSum)*dir;
  let axis=clip(request/(maxR*.61),-1,1);
  for(let m=0;m<4;m++)axis=clip(request/maxR/(.61+.39*axis*axis),-1,1);
  step(Math.max(pedal,0),Math.max(-pedal,0),axis);
  const speed2=Math.hypot(a[2],a[3]),actualLateral=dir*a[8]/9.81;
  let value=speed2*speed2/(radius*9.81);
  const q={t,v,g:value,ay:actualLateral,x,alpha:Math.atan2(a[3],a[2])*dir*180/Math.PI,steer:a[6]*dir*180/Math.PI,roll:a[9]*dir*180/Math.PI,heat:a[12],yaw,usage:a[13]};
  if(t>1&&abs(x)<0.85&&abs(tangent)<.046&&abs(turn-yaw)<.097){
   win.push(q);
   ok++;
   if(win.length>=3*hz){
    const g=mean(win.map(q=>q.g));
    const force=mean(win.map(q=>q.ay));
    if(g>best&&abs(force-g)<.075){
     at={...q};for(const key of Object.keys(q))at[key]=rnd(mean(win.map(q=>q[key])),4);
     best=g
    }
    win.shift()
   }
  }else win.length=0;
  count++;
  if(record&&n%15===0)log.push([t,speed2,x,actualLateral,q.steer,q.alpha,q.roll,q.usage,pedal].map(v=>rnd(v,3)));
  if(abs(x)>1.9||abs(tangent)>.42||abs(a[5])>1.5){fail='line';break}
  if(a[16]>0){fail='time';break}
  if(t>18&&at&&t-at.t>10){fail='plateau';break}
  if(abs(a[0]-last)>L*.8&&n>1)pool.push(n);
  last=a[0];
 }
 return {dir,at,bestG:rnd(best),laps:pool.length,end:fail,validSeconds:rnd(ok/hz),seconds:rnd(count/hz),...(record?{log}:{})}
}
function compare(i){
 const test={flat:true};
 let dry=stop(i,100,7,test),us70=stop(i,70*1.609344,7,test),us100=stop(i,100*1.609344,7,test);
 let wet=stop(i,100,7,{...test,wet:1,roadC:15,airC:13});
 const a=pad(i,1,0,45.72,i===13||i===14),b=pad(i,-1),g=rnd((a.bestG+b.bestG)*.5);
 const surface =stop(i,100,7,{...test,line:.9});
 console.log(i,'m',dry.metres,us70.metres,us100.metres,'wet',wet.metres,'circuit',surface.metres,'g',g,a.at?.g,b.at?.g,'heat',a.at?.heat,'speed',a.at?.v,'slip',a.at?.alpha,'laps',a.laps);
 return {id:i,dry,surface,wet,us70,us100,right:a,left:b,g};
}
const cases=(process.argv[3]?process.argv[3].split(',').map(Number):ids).map(compare);
const result={sha256:createHash('sha256').update(bytes).digest('hex'),hz,notes:'Smooth flat surface. Dry US stops are 70 mph and 100 mph in metres with full pedal from command time. Skidpad is a 45.72 m radius speed sweep in both directions on unprepared asphalt. Peak sustained speed squared over radius averaged over a three-second window within 85 cm of the path. This estimates a lateral envelope, not a replicated magazine protocol.',cases};
if(output)fs.writeFileSync(output,JSON.stringify(result,null,1)+'\n')
