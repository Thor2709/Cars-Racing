// Three consecutive laps, cold tyres. Real release module with no sensor
// overrides once the driver launches. node tests/stint11.cjs result.json dry|wet
'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const hash=b=>require('node:crypto').createHash('sha256').update(b).digest('hex');
const root=path.resolve(__dirname,'../build'),weather=process.argv[3],out=process.argv[2];
assert(['wet','dry'].includes(weather));
const [rain,roadC,air]=weather==='wet'?[1,15,13]:[0,32,20];
const {road,L}=JSON.parse(fs.readFileSync(path.join(root,'circuit.json')));
const bytes=fs.readFileSync(path.join(root,'engine.wasm')),w=new WebAssembly.Instance(new WebAssembly.Module(bytes)).exports;
const view=(m,n)=>new Float32Array(w.memory.buffer,w[m](),n);
view('track',4096*13).set(road.flat());
const t=w.thermal_stride(),n=w.corner_stride(),q=w.trace_stride(),car=view('states',34*8),s=view('score_data',64),u=view('thermal_data',4*t),c=view('corner_data',4*n),trace=view('trace_data',q*4),p=view('patch_data',64);
const wheels=[0,1,2,3],round=(v,k=2)=>{assert(Number.isFinite(v));return +v.toFixed(k)};
const order=[15,16,9,4,3,10,7,12,8,1,5,6,2,0,11,13,14];
const report={version:'11 A',engine:hash(bytes),weather,roadC,air,rain,Hz:120,laps:3,wind:'gusts',pace:1,mixed:true,tyres:'Cold with no initial wear',L,
 columns:['t','lap','station','kmh','weighted tread FL','FR','RL','RR','mean gas C','mean pressure kPa','max disc C','max pad C','peak wear %','mean carcass C','local road C','max shoulder difference C'],
 cars:[]};
function avg(a,k,offset){return (a[offset]+a[k+offset]+a[k*2+offset]+a[k*3+offset])/4}
function run(id){
 w.use_mixed(1);w.distance_laps(3,1);w.reset(L);w.track_conditions(rain,roadC,air);w.wind_mode(2);w.pressure_setup(0,0);
 assert.equal(w.tyre_preparation(1,0),1);
 assert.equal(w.grid_readings(id),1);
 let ticks=0,prior=0,perLap=[],series=[],carDone=false;
 const index=()=>[ticks/120,1+Math.min(2,s[0]),car[0],car[2]*3.6,...wheels.map(i=>u[t*i+5]),avg(u,t,3),avg(c,n,1),
     Math.max(...wheels.map(i=>c[i*n+3])),Math.max(...wheels.map(i=>c[i*n+4])),100*Math.max(...wheels.map(i=>c[i*n+8])),avg(c,n,0),
     avg(trace,q,3),Math.max(...wheels.map(i=>Math.abs(u[i*t]-u[i*t+2])))].map(x=>round(x));
 function fresh(){return {peakKmh:0,peakTread:0,peakDisc:0,peakPad:0,peakRollDeg:0,peakPitchDeg:0,peakShoulderDiff:0,minimumFade:1,workJ:0,roadJ:0,tyreSlipJ:0,padsJ:0,unbalancedJ:0,clampJ:0,absSeconds:0,lockSeconds:0};}
 let audit=fresh();
 series.push(index());
 const initial=Array.from(series[0]);
 assert.equal(initial[4],air);assert.equal(initial[14],roadC);
 const limit=120*930;
 for(;ticks<limit;){
  w.tick(0,0,0,1,id,0);ticks++;
  if(!carDone){
   assert(Number.isFinite(car[0]+car[1]+car[2]+car[4]+car[5]+car[7]+car[8]+car[9]));
   let cut=false,lock=false;
   audit.peakRollDeg=Math.max(audit.peakRollDeg,Math.abs(car[9])*180/Math.PI);
   audit.peakPitchDeg=Math.max(audit.peakPitchDeg,Math.abs(car[10])*180/Math.PI);
   audit.peakKmh=Math.max(audit.peakKmh,car[2]*3.6);
   for(let i=0;i<4;i++){
    const j=t*i,k=n*i;
    audit.peakTread=Math.max(audit.peakTread,u[j],u[j+1],u[j+2]);
    audit.peakShoulderDiff=Math.max(audit.peakShoulderDiff,Math.abs(u[j]-u[j+2]));
    audit.peakDisc=Math.max(audit.peakDisc,c[k+3]);audit.peakPad=Math.max(audit.peakPad,c[k+4]);
    audit.minimumFade=Math.min(audit.minimumFade,c[k+5]);
    audit.workJ+=u[j+6]/120;audit.roadJ+=u[j+7]/120;audit.tyreSlipJ+=u[j+17]/120;audit.padsJ+=u[j+16]/120;
    audit.unbalancedJ+=(u[j+6]-u[j+7]-u[j+8]-u[j+9]-u[j+10])/120;
    audit.clampJ+=Math.abs(u[j+10])/120;
    cut||=p[16*i+10]>.015;lock||=car[2]>15/3.6&&p[16*i+5]<-.95;
   }
   audit.absSeconds+=cut/120;audit.lockSeconds+=lock/120;
   if(ticks%120===0)series.push(index());
   if(s[0]>prior){
     for(const k of Object.keys(audit))audit[k]=round(audit[k],k==='unbalancedJ'?5:4);
     const at=index();perLap.push({lap:s[0],lapSeconds:round(s[2],3),sectors:[...s.slice(4,7)].map(x=>round(x,3)),trap:round(s[7]),end:at,...audit});
     prior=s[0];audit=fresh();
     if(car[16]>0){carDone=true;series.push(at)}
   }
  }
  if(ticks%60===0&&Array.from({length:8},(_,j)=>car[j*34+16]).every(v=>v>0))break;
 }
 const finish=Array.from({length:8},(_,j)=>round(car[j*34+16],3));
 const entry={id,finish,ticks,perLap,series,allFinished:finish.every(v=>v>0)};
 report.cars.push(entry);
 fs.writeFileSync(out+'.new',JSON.stringify(report)+'\n');fs.renameSync(out+'.new',out);
 console.log(id,finish.every(x=>x>0),perLap.map(x=>[x.lapSeconds,x.end[4],x.peakDisc,x.minimumFade].join('/')).join(' '));
}
for(const id of order)run(id);
