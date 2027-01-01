// Per-corner brake and energy traces from an instrumented 100 km/h stop.
// Run once against 07 A and once with the current WebAssembly build.
// A fixed, uniform, level strip isolates the vehicle from road history.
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
const columns='seconds,speed_kph,station_m,ax_g,FL_MPa,RL_MPa,FL_slip,RL_slip,FL_kN,RL_kN,FL_TNm,RL_TNm,FL_alignNm,FL_trailMm,FL_heatW,FL_elasticJ,FL_workW,pedalN,FL_padC'.split(',');
const feature=typeof api.energy_data==='function';
const bank=feature?view('energy_data',api.energy_stride()*4):null;
const stride=api.corner_stride();
const spec=(j,z)=>Array.from({length:8},(_,r)=>api.brake_spec(j,z,r));
function sample(j,gain,bias=0){
 start(j,ms(100),7,{flat:true,bias});
 const config=feature?[spec(j,0),spec(j,1)]:null;
 const ab=feature?api.energy_stride():0;
 const points=[];
 let elastic=0,work=0,loss=0,peak=0,trailing=0,pressureF=0,pressureR=0,peakF=0,peakR=0;
 let achieved=0,delta=0,yaw=0,stopped=false,locks=0;
 const init=a[0];
 for(let t=0;t<1200;t++){
   step(0,gain);
   if(!achieved&&a[7]<-6)achieved=(t+1)/120;
   let v=3.6*a[2],e=bank?.[5]||0,q=bank?.[6]||0;
   const mfa=p[5],mr=p[37];
   if(v>=15&&Math.min(mfa,mr)<-.94)locks++;
   pressureF=Math.max(pressureF,details[6]);pressureR=Math.max(pressureR,details[stride*2+6]);
   yaw=Math.max(yaw,Math.abs(a[5]));peak=Math.max(peak,Math.abs(details[11]));trailing=Math.max(trailing,Math.abs(details[10]));
   const all=[(t+1)/hz,v,a[0]-init,-a[7]/9.81,details[6],details[stride*2+6],mfa,mr,p[8]/1000,p[40]/1000,bank?.[3]||0,bank?.[2*ab+3]||0,details[11],1000*details[10],details[2],e,q,bank?.[4]||0,details[4]];
   if(feature){
     for(let b of [0,1,2,3]){
       const k=b*ab,entry=details[stride*b+5];
       assert(bank[k+1]>=0&&bank[k+1]<=bank[k]+.0001);
       const [piston,radius,coef]=config[b>>1];
       const expected=bank[k+1]*piston*2*coef*radius*entry;
       delta=Math.max(delta,Math.abs(bank[k+3]-expected));
       assert(bank[k+5]>=0&&bank[k+7]>=0);
     }
     peakF=Math.max(peakF,bank[3]);peakR=Math.max(peakR,bank[2*ab+3]);
     elastic=Math.max(elastic,e);work+=q/hz;loss+=bank[7]/hz;
   }
   if(t%3===0&&gain===1&&bias===0)points.push(all.map(x=>rnd(x,5)));
   if(v<.33){stopped=true;break}
 }
 if(feature)assert(delta<.004,'Per-corner torque mismatch '+j+' at '+delta+' Nm');
 return {id:j,config,stopped,gain,bias,points,distance:rnd(a[0]-init),pressureF,pressureR,peakF,peakR,elastic,work,loss,peak,trailing,locks,achieved,delta,yaw};
}
const base=ids.map(i=>sample(i,1));
const setup=ids.map(i=>[sample(i,.50),sample(i,.8),sample(i,1,.06),sample(i,1,-.06)]);
assert(base.every(r=>r.stopped&&r.distance>20&&r.distance<65));
console.log('runs',5*ids.length,'maximum brake-torque reconstruction error, Nm',Math.max(...base.map(x=>x.delta)));
console.log('V70 R',base[15].pressureF,base[15].pressureR,base[15].distance,base[15].locks);
fs.writeFileSync(output,JSON.stringify({feature,hz,checksum:createHash("sha256").update(bytes).digest("hex"),method:'All assists, constant input after rolling setup at 100 km/h on uniform dry test pad. Peaks need not occur together. New channels default to zero when absent in the earlier build. No pressure display existed upstream of the 07 development cycle.',columns,base,setup},null,1)+'\n');
