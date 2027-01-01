// Verify setup, recovery and starts at each weather setting.
// repeated wheel initialization or replacement of the force equations.
// Usage: node tests/preparation.cjs Results.json [first id] [last id] [path to wasm]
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
 if(options.mode!==undefined){
   assert.equal(api.tyre_preparation(options.mode,options.loss),1);
   assert.equal(api.grid_readings(id),1);
   assert.equal(view('trace_data',api.trace_stride())[3],options.roadC);
   assert.equal(avg(3),74);
   assert(avg(1)>130&&avg(1)<380);
   assert.equal(therm[1],[69,options.airC,112][options.mode]);
   assert(Math.abs(avg(8)-options.loss)<1e-5);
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

const data={sha256:createHash('sha256').update(bytes).digest('hex'),hz,protocol:'Generated straight, no synthetic friction pad. All three surface presets and starting temperatures, zero or 90% wear. 104 stationary ticks. Brake from 100 km/h, 0.12 m/s stop. Full assists. Recovery checked for each stop.',results:[]};
const temperatures=[['warm',0],['cold',1],['hot',2]],surfaces=[['dry',0,32,20],['damp',.5,21,16],['wet',1,15,13]];
const band=(i)=>mean(wheels.map(w=>therm[api.thermal_stride()*w+i]));
const capture=()=>({centre:rnd(band(1)),gas:rnd(band(3)),rim:rnd(band(4)),pressure:rnd(avg(1)),wear:rnd(avg(8),6),core:rnd(avg(0)),rotor:rnd(avg(3))});
for(const i of ids.slice(+(process.argv[3]||0),Number(process.argv[4]||count))){
 for(const [roadName,wet,roadC,airC]of surfaces)for(const loss of [0,.9])for(const [temp,mode]of temperatures){
   start(i,ms(100),7,{mode,loss,wet,roadC,airC});
   assert.equal(api.tyre_preparation((mode+1)%3,.3),0);
   const initial=capture(),x0=a[0],trace=[];
   let maxSlip=0,peakHeat=0,peakP=0,lock=0,absActive=0,ticks=0;
   for(;ticks<2400&&a[2]>.12;){
     step(0,1);ticks++;
     const slip=mean(wheels.map(w=>-p[16*w+5])),braking=mean(wheels.map(w=>p[16*w+10]));
     if(a[2]>ms(15)){
       lock+=+wheels.some(w=>-p[16*w+5]>.95);absActive+=+(braking>.01);
       maxSlip=Math.max(slip,maxSlip);
     }
     peakHeat=Math.max(peakHeat,band(1));peakP=Math.max(peakP,avg(1));
     if(ticks%12===0||ticks===1)trace.push([ticks,rnd(a[0]-x0,3),rnd(a[2]*3.6,2),rnd(band(1),2),rnd(avg(1),2),rnd(-a[7]/9.81,3)]);
   }
   assert(ticks<2400&&ticks>100);
   const end=capture(),distance=rnd(a[0]-x0),drift=rnd(a[1]);
   assert(end.wear+1e-6>=loss&&distance>10&&distance<300);
   api.recover_player();
   assert.equal(api.tyre_preparation((mode+1)%3,.3),0);
   assert.deepEqual(capture(),end);
   assert.equal(api.grid_readings(id),0);
   step();const e=capture();
   assert(Math.abs(end.wear-e.wear)<.0001&&Math.abs(end.core-e.core)<.2&&Math.abs(end.rotor-e.rotor)<.5&&Math.abs(end.gas-e.gas)<.2&&Math.abs(end.centre-e.centre)<1,'recovery heat');
   data.results.push({id:i,roadName,temp,loss,initial,end,distance,drift,peakHeat:rnd(peakHeat),peakP:rnd(peakP),maxSlip:rnd(maxSlip),ticks,lock,absActive,trace});
 }
 console.log(i,data.results.filter(x=>x.id===i&&x.loss===0).map(x=>x.distance).join(' '));
}
fs.writeFileSync(output,JSON.stringify(data)+'\n');
