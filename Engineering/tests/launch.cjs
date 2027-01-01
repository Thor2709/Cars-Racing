// Instrument the launch to identify tractive or power limits.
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

function run(j,helpers,prepared){
 start(j,0,helpers);
 if(api.test_surface)api.test_surface(1,1,0,prepared?0.90:0.);
 for(let k=0;k<42;k++)step(0,1);
 let rc=0,peak=0,tc=0,entry=0,stop=0,dist=a[0],loads=0,ax=0;
 let samples=[],vPrev=0,band=0,limit=0,angle=0;
 let times={};
 const hundred=ms(100);
 for(let n=1;n<=hz*15;n++){
  const prev=a[2];
  step(1);
  const t=n/hz;
  const v=a[2];
  for(let target of [10,20,40,60,80,96.56064,100,120,160,160.9344]){
   if(!times[target]&&v>=ms(target))times[target]=rnd((n-(v-ms(target))/(v-prev))/hz,3)
  }
  if(!times.roll&&a[0]-dist>=.3048)times.roll=rnd(t);
  if(!times.quarter&&a[0]-dist>=402.336){times.quarter=rnd(t);times.mph=rnd(v*2.236936,2)}
  if(v<hundred){
   tc+=(p[43]+p[59])*.5;
   rc++;
   angle+=(p[37]+p[53])*.5;
   loads+=(d[18]+d[19])/scale[j]/9.81;
   ax+=a[7]/9.81;
   limit+=(p[44]+p[60])*.5;
   peak=Math.max(peak,a[7]/9.81);
  }
  if(n%3===0)samples.push([t,v*3.6,a[7]/9.81,motor[0],a[15],motor[2],motor[6],p[37],p[43],p[44],p[40],p[38],p[45],a[10],d[22],motor[4]].map(y=>rnd(y)));
  if(times.quarter&&times[160.9344])break;
 }
 const q={id:j,helpers,prepared,times,peak:rnd(peak),meanG:rnd(ax/rc),tc:rnd(tc/rc),use:rnd(limit/rc),meanSlip:rnd(angle/rc),rear:rnd(loads/rc),samples};
 console.log(j,helpers,prepared,q.meanG,q.peak,q.tc,q.use,q.meanSlip,q.rear,q.times[100],q.times.roll,q.times.quarter,q.times.mph);
 return q;
}
const cases=process.argv[3].split(',').map(Number).flatMap(k=>[run(k,7,1),run(k,7,0),run(k,0,1)]);
fs.writeFileSync(output,JSON.stringify({cases,columns:'s, kph, g, rpm, gear, crank Nm, engagement, left rear slip, torque cut, utilization, vertical N, Fx N, peak lateral mu, pitch rad, tread C, front fraction'},null,1)+'\n');
