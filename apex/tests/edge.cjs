// Investigate peak lateral tracking and minimum individual tyre contact.
// Pass grid:car pairs e.g. "0:5 1:13". Requires no probe instrumentation.
const fs=require("node:fs");
const w=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync("engine.wasm"))).exports;
const {L,road}=JSON.parse(fs.readFileSync('circuit.json'));
const dims=fs.readFileSync('packed/chassis.rs','utf8').split('\n').filter(s=>s.startsWith('    [')).map(s=>JSON.parse(s.trim().slice(0,-1)));
const [level,wet,...runs]=process.argv.slice(2);
const view=(slot,n)=>new Float32Array(w.memory.buffer,w[slot](),n);
const states=view('states',272);
const health=view('drive_data',8*24);
const patches=view('patch_data',8*64);
view("track",road.length*13).set(road.flat());
let report=[];
for(const key of runs){
 const [mode,id]=key.split(':').map(Number);
 w.use_mixed(mode);w.distance_laps(1,+level);w.reset(L);
 w.track_conditions(+wet,32-17*wet,20-7*wet);
 const result=Array.from({length:8},(_,i)=>({id:w.grid_id(id,i),gap:20,events:0,minLoad:1e6,maxLoad:0,peakTemp:0,peakG:0,yaw:0,maxSlip:0,time:0,station:0,kmh:0,offset:0,angle:0,usage:0,braking:0,slipDeg:0,pressure:0}));
 const v=Array.from({length:8},(_,i)=>states.subarray(i*34));
 for(let t=0;t<120*260;t++){
  const cur=w.tick(0,0,0,1,id,0);
  let done=1;
  for(let i=0;i<8;i++){
   const a=v[i],q=result[i];
   if(a[16]>0){q.time=a[16];continue}
   done=0;
   const d=dims[q.id],r=road[Math.floor(a[0]*4096/L)&4095];
   const gap=r[5]-(Math.abs(a[1])+.5*(Math.abs(Math.cos(a[4]))*d[8]+Math.abs(Math.sin(a[4]))*d[7]));
   if(gap<q.gap)Object.assign(q,{gap,station:a[0],kmh:a[2]*3.6,offset:a[1],angle:a[4]*180/Math.PI,usage:a[13],braking:a[14],slipDeg:Math.atan2(a[3],a[2])*180/Math.PI,force:a[8],steer:a[6],curvature:r[4],width:r[5],target:r[11]});
   if(gap<0)q.events++;
   q.peakG=Math.max(q.peakG,Math.abs(a[8])/9.81);
   q.yaw=Math.max(q.yaw,Math.abs(a[5]));
   for(let j=0;j<4;j++){
    q.minLoad=Math.min(q.minLoad,health[24*i+16+j]);
    q.maxLoad=Math.max(q.maxLoad,health[24*i+16+j]);
    q.peakTemp=Math.max(q.peakTemp,health[24*i+20+j]);
    q.maxSlip=Math.max(q.maxSlip,Math.abs(patches[64*i+16*j+4]));
   }
  }
  if(done)break;
 }
 report.push({mode,id,level:+level,wet:+wet,result});
}
console.log(JSON.stringify(report,(_,v)=>typeof v==='number'?+v.toFixed(4):v,1));
