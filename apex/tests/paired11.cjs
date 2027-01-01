// Compare full eight-car physics, AI and road simulation with identical
// starts. Runs alternating AB/BA order in the same Node process.
// node tests/paired11.cjs result.json path/to/10/engine.wasm [new.wasm]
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

const status=versions.map(v=>({sha:v.sha,bytes:v.wasmBytes}));
assert.notEqual(status[0].sha,status[1].sha);
const dataOut={node:process.version,arch:process.arch,platform:process.platform,cpu:os.cpus()[0].model,versions:status,batches:[],contacts:[]};
const hz=120;
const eq=(x,y)=>Buffer.from(x.buffer,x.byteOffset,x.byteLength).equals(Buffer.from(y.buffer,y.byteOffset,y.byteLength));
const stats=([id,water,tc,ta,wind],batch)=>{
 const rig=versions.map(({api:w,cars})=>{
    w.use_mixed(1);w.distance_laps(1,1);w.reset(data.L);w.track_conditions(water,tc,ta);w.wind_mode(wind);
    w.pressure_setup(0,0);assert.equal(w.tyre_preparation(0,0),1);
    if(w.grid_readings)w.grid_readings(id);
    return {w,cars};
 });
 const steps=(k,ticks)=>{
   const {w,cars}=rig[k];
   const began=usage(),start=now();
   for(let n=0;n<ticks;n++)w.tick(0,0,0,1,id,0);
   const elapsed=now()-start,end=usage();
   return [end.user-began.user+end.system-began.system,elapsed*1000].map(n=>+(n/ticks).toFixed(3));
 };
 // V8 has compiled both modules in advance. Warm them on the same grid.
 for(const k of [0,1])steps(k,720);
 const x=rig[0].cars,y=rig[1].cars;
 assert(eq(x,y));
 for(let n=0;n<(batch<0?5:32);n++){
    const first=(n+Math.floor(n/2)+batch+2)%2;
    const time=[];
    time[first]=steps(first,hz);
    time[1-first]=steps(1-first,hz);
    assert(eq(x,y),'Movement differs');
    if(batch>=0)dataOut.batches.push({batch,id,water,tc,ta,wind,n,first,cpu:time.map(e=>e[0]),wall:time.map(e=>e[1])});
 }
 if(batch>=0)dataOut.contacts.push({id,matched:true,atSeconds:38,digest:hash(new Uint8Array(x.buffer,x.byteOffset,x.byteLength))});
};
const pct=(keys,p)=>[...keys].sort((x,y)=>x-y)[Math.ceil(keys.length*p)-1];
const mid=keys=>pct(keys,.5);
function summary(rows,k){
 const original=rows.map(e=>e[k][0]),grid=rows.map(e=>e[k][1]);
 const ratios=rows.map(x=>100*(1-x[k][1]/x[k][0]));
 return {old:mid(original),new:mid(grid),p95old:pct(original,.95),p95new:pct(grid,.95),medianReduction:mid(ratios),meanOld:original.reduce((x,y)=>x+y,0)/rows.length,meanNew:grid.reduce((x,y)=>x+y,0)/rows.length,faster:ratios.filter(x=>x>0).length,paired:ratios.length};
}
stats(cases[0],-1);stats(cases[1],-1);
for(let k=0;k<12;k++){
 stats(k<6?cases[k]:cases[11-k],k);
 console.log(k,summary(dataOut.batches,'cpu').medianReduction);
}
dataOut.total={cpu:summary(dataOut.batches,'cpu'),wall:summary(dataOut.batches,'wall')};
dataOut.byCar=cases.map(([id])=>({id,...summary(dataOut.batches.filter(x=>x.id===id),'cpu')}));
dataOut.byOrder=[0,1].map(first=>({first,...summary(dataOut.batches.filter(x=>x.first===first),'cpu')}));
assert.equal(dataOut.batches.filter(x=>x.first===1).length,dataOut.batches.length/2);
console.log(JSON.stringify(dataOut.total));
fs.writeFileSync(process.argv[2],JSON.stringify(dataOut)+'\n');
