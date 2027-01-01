// Free path in split friction and lane change. Physical brake applications,
// no steering robot, no position overrides after the first braking instant.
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

const n=api.corner_stride();
function brake(j,muLeft,muRight,aids,speed=80,trace=false,switchM=null,driver=false){
 const low=ms(speed);
 start(j,low,aids,{flat:true,left:muLeft,right:muRight});
 const s=a[0],X=a[1],split=muLeft!==muRight;
 let distance=0,spin=0,brakeSlip=0,mean=0,markGap=100,hard=0,lock=0,peak=0,rawSlip=0;
 let samples=[],t=0,stopped=false,maxDrift=0,lean=0,hub=0,valves=0,dead=0,release=0;
 const widths=fs.readFileSync(path.join(root,'fitment.rs'),'utf8').split('= [\n')[1].split('];')[0].trim().split('\n')[j].trim().slice(1,-2).split(',').map(x=>Number(x)*.001);
 let highBand,lowBand;
 let targetTime=0,absLoss=0,skew=0;
 let steering=0,maximumWheel=0,maxFirst=0,maxMark=0,wobble=0,prior=0;
 const ratio=15.2, angularStop=api.front_wheel_lock(j,0,1);
 const dump=[false,false,false,false];
 for(let k=0;k<hz*17;k++){
  const v=Math.hypot(a[2],a[3]);
  distance+=v/hz;
  if(switchM&&distance>18)api.test_surface(switchM,switchM,0,0);
  // Optional reference driver. The game never receives a desired pose.
  // This controller observes yaw and drift after a 230 ms reaction.
  // Steering-wheel ratio is a test convention, not an OEM value.
  const desired=driver&&k>=28?clip(-0.059*(a[1]-X)-0.66*a[4]-0.174*a[5]-0.40*a[3]/Math.max(v,7),-0.181,0.181):0;
  steering+=clip(desired-steering,-0.006,0.006);
  const rackLimit=Math.atan(rig[j][0]/4.38);
  let axis=clip(steering/(rackLimit*.61),-1,1);
  for(let n=0;n<3;n++)axis=steering/(rackLimit*(.61+.39*axis*axis));
  step(0,1,axis);
  maximumWheel=Math.max(maximumWheel,abs(a[6])*ratio*180/Math.PI);
  if(t<2)maxFirst=maximumWheel;
  const width=rig[j][8],length=rig[j][7];
  maxMark=Math.max(maxMark,abs(a[1]-X)+.5*(abs(Math.cos(a[4]))*width+abs(Math.sin(a[4]))*length));
  wobble+=abs(a[5]-prior);prior=a[5];
  if(v*3.6<=.8*speed&&highBand===undefined)highBand=distance;
  if(v*3.6<=.1*speed&&lowBand===undefined)lowBand=distance;
  for(const axle of [0,1]){
   const track=rig[j][axle+1],pos=(1-fronts[j]-axle)*rig[j][0];
   const mid=(a[1]-X)+pos*Math.sin(a[4]);
   const margin=(track-widths[axle])*.5*Math.cos(a[4])-Math.abs(mid)-.086*Math.abs(Math.sin(a[4]+(axle?0:a[6])));
   markGap=Math.min(markGap,margin)
  }
  if(switchM&&distance>18&&!targetTime)targetTime=k/hz;
  if(switchM&&targetTime&&!release&&-a[7]>7)release=k/hz-targetTime;
  t=(k+1)/hz;maxDrift=Math.max(maxDrift,abs(a[1]-X));
  peak=Math.max(peak,abs(a[5]));spin=Math.max(spin,abs(a[4]));
  lean=Math.max(lean,abs(a[9])*180/Math.PI);let diff=0;
  for(const w of wheels){
   const q=p.subarray(16*w,16*w+16);
   const braking=details[n*w+6];
   if(v>15/3.6){
    const slip=(q[15]-a[26+w]*rig[j][3+w])*signOr(q[15])/Math.max(.1,abs(q[15]));
    brakeSlip+=Math.max(0,slip);
    if(abs(q[15])>15/3.6&&slip>.95)lock++;
    mean++;
    if(q[10]>.005)absLoss++;
    if(details[n*w+7]<-.001&&!dump[w])valves++;
    dump[w]=details[n*w+7]<-.001;
   }
   diff+=q[6]*(w%2?1:-1);
  }
  if(trace&&k%3===0)samples.push([t,v*3.6,distance,a[1],a[4]*180/Math.PI,a[5]*180/Math.PI,...wheels.map(w=>p[16*w+5]),...wheels.map(w=>details[n*w+6]),-a[7],diff].map(u=>rnd(u,4)));
  skew=Math.max(skew,Math.abs(diff));
  if(v<.13){stopped=true;break}
 }
 return {id:j,aids,driver,splitMarginEstM:rnd(markGap),meanDecelG:lowBand>highBand?rnd(.63*ms(speed)**2/(2*(lowBand-highBand)*9.81)):null,maxSteer:rnd(maximumWheel,2),earlySteer:rnd(maxFirst,2),maxEdgeM:rnd(maxMark,3),yawVariation:rnd(wobble),muLeft,muRight,switchM,speed,distance:rnd(distance,2),t:rnd(t),recoveredMs:release?rnd(1000*release,1):null,
 stopped,drift:rnd(maxDrift),endY:rnd(a[1]-X),headingDeg:rnd(spin*180/Math.PI,2),peakYaw:rnd(peak*180/Math.PI,2),
 lockedWheelPct:rnd(lock*100/mean),controlPct:rnd(absLoss*100/mean),slip:rnd(brakeSlip/mean),maxDeltaN:rnd(skew,1),dumps:valves,roll:rnd(lean),...(trace?{samples}:{})}
}
function signOr(x){return x<0?-1:1}
const clip=(v,lo,hi)=>Math.min(hi,Math.max(v,lo));
const chosen=process.argv[3]?process.argv[3].split(',').map(Number):ids;
const cases=chosen.map(i=>{
 const save=i===15||i===13;
 const uniform=brake(i,1,1,7),low=brake(i,.36,.36,7,80),a=brake(i,.30,1,7,80,save),b=brake(i,1,.30,7),
 absOnly=brake(i,.30,1,1,80,save),off=brake(i,.30,1,0,80),rise=brake(i,.30,.30,7,80,save,1),fall=brake(i,1,1,7,80,save,.30);
 console.log(i,a.stopped,a.distance,a.t,a.drift,a.headingDeg,b.headingDeg,absOnly.headingDeg,off.headingDeg,uniform.lockedWheelPct,low.lockedWheelPct,a.lockedWheelPct,rise.recoveredMs);
 const additional=[];
 for(const vk of [50,80,115]){
  const hand=brake(i,.3,1,7,vk,save&&vk===80,null,true);
  const straight=vk===80?a:brake(i,.30,1,7,vk);
  const noEsc=brake(i,.30,1,1,vk,false,null,true);
  additional.push({vk,hand,straight,noEsc,...(vk===50?{lowSide:brake(i,.30,.30,7,vk),highSide:brake(i,1,1,7,vk)}:{})});
 }
 return {id:i,uniform,low,a,b,absOnly,off,rise,fall,additional}
});
fs.writeFileSync(output,JSON.stringify({cases,hz,sha256:createHash('sha256').update(bytes).digest('hex'),method:'80 km/h full braking. Uniform and 30/100% split, fixed stripe boundary, left/right reversed and control variants. Aids=7 all on, 1 ABS only, 0 all off. Rise/fall change grip after 18 m. Distances include pedal ramp. Reference driver only in additional.hand and .noEsc. No lane restraint in any case.'},null,1)+'\n')
