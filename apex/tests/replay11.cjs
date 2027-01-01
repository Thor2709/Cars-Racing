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

// State and instrument comparison over complete laps including team
// order, steering and wet tyres. Stop at the first disagreement.
// node tests/replay11.cjs result.json old.wasm new.wasm
const views=[['states',34*8],['drive_data',24*8],['patch_data',64*8],['corner_data',versions[0].api.corner_stride()*4*8],['thermal_data',versions[0].api.thermal_stride()*4*8],['score_data',64],['aero_data',4*8]];
const report={initial:versions[0].sha,candidate:versions[1].sha,hz:120,matched:[],keys:views};
const order=[15,1,16,4,11,3,10,9,6,5,13,2,14,0,7,8,12];
for(const id of order){
 const moisture=[.5,1,0][id%3],tc=moisture===1?15:moisture>0?21:32,ta=moisture===1?13:moisture>0?16:20,wind=id%4,prep=(id+1)%3,loss=[0,.25,.5,.1][id%4];
 const cols=versions.map(({api:w})=>{
    w.use_mixed(1);w.distance_laps(1,1);w.reset(data.L);
    w.track_conditions(moisture,tc,ta);w.wind_mode(wind);
    w.pressure_setup(0,0);assert.equal(w.tyre_preparation(prep,loss),1);
    if(w.grid_readings)assert.equal(w.grid_readings(id),1);
    return views.map(([field,n])=>Buffer.from(w.memory.buffer,w[field](),n*4));
 });
 const digest=require('node:crypto').createHash('sha256');
 const a=versions[0].api,b=versions[1].api;
 let n=0,clocks;
 for(;n<33000;){
   a.tick(0,0,0,1,id,0);b.tick(0,0,0,1,id,0);n++;
   // Compare global dynamics every step and detailed arrays once per second.
   for(let x=0;x<(n%120!==0?1:views.length);x++){
      if(!cols[0][x].equals(cols[1][x]))throw Error([id,n,views[x][0],'mismatch'].join(' '));
      digest.update(cols[0][x]);
   }
   if(n%60===0){
     clocks=Array.from({length:8},(_,i)=>versions[0].cars[i*34+16]);
     if(clocks.every(v=>v>0))break;
   }
 }
 assert(n<33000);
 const row={id,moisture,tc,ta,wind,prep,loss,n,seconds:clocks,rollingDigest:digest.digest('hex')};
 report.matched.push(row);
 console.log('matched',id,n,row.rollingDigest.slice(0,11));
 fs.writeFileSync(process.argv[2]+'.new',JSON.stringify(report,null,1)+'\n');
 fs.renameSync(process.argv[2]+'.new',process.argv[2]);
}
