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
const versions=[process.argv[3],process.argv[4]||path.join(root,'engine.wasm')].map(filename=>{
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
const d={node:process.version,os:os.platform(),arch:process.arch,cpu:os.cpus()[0]?.model,kind:process.threadCpuUsage?'Node main thread':'Node process',builds:versions.map(({sha,wasmBytes})=>({sha,wasmBytes})),cases,rows:[]};
for(let cycle=0;cycle<2;cycle++)for(let j=0;j<cases.length;j++){
 const k=cycle?cases.length-1-j:j;
 for(const variant of [(k+cycle)%2,1-(k+cycle)%2]){
   const row=run(variant,k,cycle);
   d.rows.push(row);
   console.log(variant,k,cycle,row.metres.toFixed(2),row.digest.slice(0,12));
 }
}
function pct(arr,f){const a=[...arr].sort((x,y)=>x-y);return a[Math.max(0,Math.ceil(f*a.length)-1)]}
for(let version=0;version<2;version++){
 const q=d.rows.filter(x=>x.variant===version),b=q.flatMap(x=>x.batches);
 const stat=key=>[.5,.95,.99].map(f=>+pct(b.map(x=>x[key]),f).toFixed(2));
 const c=d.builds[version];
 c.cpuUs=stat('cpuUs');c.wallUs=stat('wallUs');
 c.deterministic=cases.map(s=>new Set(q.filter(x=>x.id===s[0]).map(x=>x.digest)).size===1);
 c.guardedMemoryBytes=Math.max(...q.map(x=>x.pages));
 c.corePctAt120Hz=+(c.cpuUs[0]*120/10000).toFixed(2);
 console.log(JSON.stringify(c));
}
fs.writeFileSync(process.argv[2],JSON.stringify(d)+'\n');
