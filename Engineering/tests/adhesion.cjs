// Probe discontinuous adhesion, including separate split-grip runs.
// repeated wheel initialization or replacement of the force equations.
// Usage: node tests/adhesion.cjs Results.json [first id] [last id] [path to wasm]
// The 34, 24, 16 and 4-float memories retain the baseline public ABI.
'use strict';
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict');
const {createHash}=require('node:crypto');
const output=process.argv[2];
const root=path.resolve(__dirname,'../build');
const bytes=fs.readFileSync(process.argv[5]||path.join(root,'engine.wasm'));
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

const n=api.corner_stride(),xs=(k)=>wheels.map(w=>details[w*n+k]), avg=k=>mean(xs(k));
const e=view('energy_data',4*api.energy_stride()), water=view('surface_data',4*8);
const therm=api.thermal_data?view('thermal_data',4*api.thermal_stride()):null;

const data={sha256:createHash('sha256').update(bytes).digest('hex'),hz,protocol:'Connected drivetrain, assisted full pedal. Pad 1.0 and 0.27. Nominal wheelbase & axle balance; linear transition 0.15 m, front first. Split test has no steering. Times in milliseconds. Threshold -0.95 wheel slip above 15 km/h. High recovery measured as first of four continuous ticks above 0.7g. The values are sensitivity measures and have no certification meaning.',results:[]};
function run(id,from,to,kph,split){
 const test=split?from<to?'LR':'RL':from<to?'up':'down';
 const left=from,right=split?to:from,v=split?kph:kph+(from>to?24:10);
 start(id,ms(v),7,{flat:true,left,right});
 const x0=a[0],arm=rig[id][0]*(1-fronts[id]);
 let worst=0,locked=0,yaw=0,drift=0,brake0=0,first=split?0:null,by=null,speed=null,run=0,at=null,active=0,after=0,longest=0;
 let streak=[0,0,0,0],sink=1,charge=0,ticks=0,meanLoss=0,meanCount=0,delay=null;
 const trace=[];
 while(a[2]>.12&&ticks<2800){
   if(first===null&&a[2]<=ms(kph)){
     first=ticks;at=a[0];brake0=avg(6);speed=a[2]*3.6;
     assert.equal(api.test_transition(a[0]+arm,to,.15),1);
   }
   step(0,1);ticks++;
   const control=wheels.some(w=>p[w*16+10]>.02);
   if(first===null){active+=+control;continue;}
   const elapsed=ticks-first,g=-a[7]/9.81,slips=wheels.map(w=>-p[w*16+5]),max=Math.max(...slips);
   if(a[2]>ms(15)){
     worst=Math.max(worst,max);locked+=+(max>.95);
     for(const w of wheels){streak[w]=slips[w]>.95?streak[w]+1:0;longest=Math.max(longest,streak[w])}
     if(control)after++;
     if(elapsed<120){meanLoss+=g;meanCount++}
   }
   yaw=Math.max(yaw,abs(a[5]));drift=Math.max(drift,abs(a[1]));
   if(g>.7){run++;if(run>=4)by??=elapsed-3}else run=0;
   if(!split&&from>to&&avg(6)<brake0*.60)delay??=elapsed;
   if((elapsed<=90&&elapsed%2===1)||(elapsed<=180&&elapsed%6===1)||elapsed%24===1)
     trace.push([elapsed,rnd(a[2]*3.6,2),rnd(g,3),rnd(avg(6),3),rnd(max,3),rnd(a[1],3),rnd(a[5],3)]);
 }
 assert(ticks<2800&&first!==null);
 const msTick=t=>t===null?null:rnd(1000*t/hz,2);
 data.results.push({id,test,kph,from,to,speed:rnd(speed??v),seconds:rnd(ticks/hz),distance:rnd(a[0]-x0),remaining:rnd(a[0]-(at??x0)),meanG:rnd(meanLoss/meanCount),preABS:active,postABS:after,worst:rnd(worst),locked:msTick(locked),longest:msTick(longest),yaw:rnd(yaw*180/Math.PI,2),drift:rnd(drift),reapply:test==='up'?msTick(by):null,relief:msTick(delay),trace});
}
for(const i of ids.slice(+(process.argv[3]||0),Number(process.argv[4]||count))){
 for(const [from,to]of [[.27,1],[1,.27]]){
   for(const kph of [40,100])run(i,from,to,kph,false);
   run(i,from,to,50,true);
 }
 console.log(i,data.results.slice(-6).map(x=>[x.test,x.kph,x.reapply??x.relief??x.drift,x.longest,x.worst].join('/')).join(' '));
}
fs.writeFileSync(output,JSON.stringify(data)+'\n');
