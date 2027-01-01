// Compare full eight-car physics, AI and road simulation with identical
// starts. Runs alternating AB/BA order in the same Node process.
// node tests/timing10.cjs result.json path/to/09/engine.wasm
'use strict';
const fs=require('node:fs'), path=require('node:path'),assert=require('node:assert/strict');
const os=require('node:os'),hash=b=>require('node:crypto').createHash('sha256').update(b).digest('hex');
const now=()=>performance.now(),usage=process.threadCpuUsage?()=>process.threadCpuUsage():()=>process.cpuUsage();
const root=path.resolve(__dirname,'../build');
const data=JSON.parse(fs.readFileSync(path.join(root,'circuit.json'))),road=new Float32Array(data.road.flat());
const cases=[[15,0,32,20,2],[9,.5,21,16,1],[16,1,15,13,3],[3,1,15,13,2],[5,0,32,20,0],[14,.5,21,16,2]];
const versions=[process.argv[3]].map(filename=>{
 const raw=fs.readFileSync(filename),mod=new WebAssembly.Module(raw);
 const api=new WebAssembly.Instance(mod).exports;
 const cars=new Float32Array(api.memory.buffer,api.states(),34*8);
 new Float32Array(api.memory.buffer,api.track(),road.length).set(road);
 return {api,cars,sha:hash(raw),wasmBytes:raw.length};
});
function run(variant,which,iteration){
 const [id,water,tc,ta,wind]=cases[which],{api:w,cars}=versions[variant],batches=[];
 w.use_mixed(1);w.distance_laps(1,1);w.reset(data.L);w.track_conditions(water,tc,ta);w.wind_mode(wind);
 if(w.tyre_preparation)assert.equal(w.tyre_preparation(0,0),1);
 // Warm the compiler, roll off the starting grid, skip startup work.
 for(let j=0;j<720;j++)w.tick(0,0,0,1,id,0);
 const pages=w.memory.buffer.byteLength;
 const N=2160,stride=60;
 for(let b=0;b<N/stride;b++){
   const p=usage(),t=now();
   for(let j=0;j<stride;j++)w.tick(0,0,0,1,id,0);
   const dt=now()-t,q=usage();
   batches.push({cpuUs:(q.user+q.system-p.user-p.system)/stride,wallUs:1000*dt/stride});
 }
 assert(pages===w.memory.buffer.byteLength&&cars.every(Number.isFinite)&&cars[0]>100);
 const sample={variant,iteration,id,water,wind,pages,N,metres:cars[0],digest:hash(new Uint8Array(cars.buffer,cars.byteOffset,cars.byteLength)),batches};
 return sample;
}

const {Session}=require('node:inspector/promises');
(async()=>{
 const s=new Session();s.connect();
 run(0,0,0);run(0,1,0);
 await s.post('Profiler.enable');
 await s.post('Profiler.setSamplingInterval',{interval:300});
 await s.post('Profiler.start');
 for(let i=0;i<9;i++)run(0,i%6,0);
 const {profile:p}=await s.post('Profiler.stop');s.disconnect();
 const groups={};
 for(const n of p.nodes)if(n.hitCount){
   const name=n.callFrame.functionName;
   groups[name]=(groups[name]||0)+n.hitCount;
 }
 const all=Object.entries(groups).sort((a,b)=>b[1]-a[1]);
 const out=Object.fromEntries(all);
 fs.writeFileSync(process.argv[2],JSON.stringify({hash:versions[0].sha,interval:300,hits:out},null,1)+'\n');
 console.table(all.slice(0,16));
})().catch(e=>{console.error(e);process.exitCode=1});
