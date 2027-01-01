// Controlled sideways slide diagnostics at 20 m/s. Pass an output .json file.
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



// Enter the flat pad with a prescribed transverse component. This
// diagnostic looks for nonphysical speed loss when vx crosses zero.
// Compare kinetic energy at the body CG to the work of the reported
// ground and air forces. No post-launch speed or lane commands.
const rad=Math.PI/180;
function skid(j,beta,speed=20,r=0,aids=0){
 const vx=beta===90?0:speed*Math.cos(beta*rad),vy=speed*Math.sin(beta*rad);
 start(j,Math.abs(vx),aids,{flat:true,width:136});
 spin(vx);a[1]=0;a[3]=vy;a[5]=r;
 let energy=0,peak=0,largestLoss=0,largestGain=0,loss=0,cost=0,delay=0;
 let maxYaw=0,zeroCross=0,lastU=vx,atHalf=null,atQuarter=null,atTwo=null,initial=null;
 let trace=[],involuntaryBrake=0;
 for(let n=0;n<360;n++){
  const [u,v]=[a[2],a[3]],sp=Math.hypot(u,v);
  const yaw=a[5],heading=a[4];
  step(0,0,0);
  involuntaryBrake=Math.max(involuntaryBrake,a[14]);
  const speed1=Math.hypot(a[2],a[3]);
  const t=(n+1)/120;
  const ax=a[7],ay=a[8],dpsi=(a[4]-heading);
  const energyBefore=sp*sp/2,energyAfter=speed1*speed1/2;
  const forceWork=(ax*u+ay*v)/hz+(ax*ax+ay*ay)/(2*hz*hz);
  if(sp>2){
   const discrepancy=energyAfter-energyBefore-forceWork;
   largestLoss=Math.min(largestLoss,discrepancy);largestGain=Math.max(largestGain,discrepancy);
   energy+=discrepancy;cost+=Math.abs(discrepancy);
   peak=Math.max(peak,Math.abs((speed1-sp)*hz)/9.81);
   if(speed1<sp)loss+=sp-speed1;
  }
  if(u*a[2]<0)zeroCross++;
  maxYaw=Math.max(maxYaw,Math.abs(a[5]));
  if(!n)initial=speed1;
  if(n===29)atQuarter=speed1;
  if(n===59)atHalf=speed1;
  if(n===239)atTwo=speed1;
  if(beta===90||r)trace.push([t,a[2],a[3],a[4],a[5],a[7],a[8],a[0]-80,a[1],speed1,energy].map(x=>rnd(x,6)));
  assert(Math.abs(a[1])<124&&speed1<80);
 }
 return {j,beta,speed,r,aids,involuntaryBrake,initial,atQuarter,atHalf,atTwo,end:Math.hypot(a[2],a[3]),maxYaw,zeroCross,peak,largestLoss,largestGain,energy,cost,trace}
}
let trials=[];
for(let i of ids){
 for(let angle of [0,5,25,70,85,89.5,90,90.5,95,115,170,180])trials.push(skid(i,angle));
 for(let angle of [0,65,89,105])for(let yaw of [-1.1,1.1])trials.push(skid(i,angle,20,yaw));
 const q=trials.at(-14);
 console.log(i,rnd(q.atQuarter),rnd(q.peak),rnd(q.energy),rnd(q.maxYaw));
}
fs.writeFileSync(output,JSON.stringify({sha256:createHash('sha256').update(bytes).digest('hex'),channels:'t u v psi r ax ay x y speed residual_J_kg'.split(' '),trials})+'\n');
