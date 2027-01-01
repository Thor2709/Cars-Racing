// Confirm that the statistical counters added to the research build did
// not change the observations. The unmodified shipped .wasm is used here.
// From apex run node tests/release12.cjs dry dry-result.json.
// Arguments for the other grids are wet, maxdry and maxwet.
'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..'),build=fs.existsSync(path.join(root,'build/engine.wasm'))?path.join(root,'build'):path.join(root,'../ThreeJS');
const key=process.argv[2],out=process.argv[3];assert(['dry','wet','maxdry','maxwet'].includes(key));
const read=f=>JSON.parse(fs.readFileSync(f));
const label='q21-prep-'+key+'-used.json';
const sample=read(path.join(root,'lab/grids12',label));
const {L,road}=read(path.join(build,'circuit.json'));
const bytes=fs.readFileSync(path.join(build,'engine.wasm'));
const digest=require('node:crypto').createHash('sha256').update(bytes).digest('hex');
assert.equal(digest,sample.releaseSha256);
const w=new WebAssembly.Instance(new WebAssembly.Module(bytes)).exports;
assert.equal(typeof w.probe_count,'undefined');
const matrix=new Float32Array(w.memory.buffer,w.track(),road.length*13);matrix.set(road.flat());
const states=Array.from({length:8},(_,i)=>new Float32Array(w.memory.buffer,w.states()+i*136,34));
const dims=fs.readFileSync(path.join(build,'packed/chassis.rs'),'utf8').split('\n').filter(l=>l.startsWith('    [')).map(l=>JSON.parse(l.trim().slice(0,-1)));
const round=n=>Math.round(n*1000)/1000;
const report={key,sha256:digest,expected:label,replays:[]};
for(const test of sample.races){
 const id=test.id;
 w.use_mixed(test.grid);w.distance_laps(+sample.laps,+sample.level);w.reset(L);
 w.track_conditions(+sample.moisture,+sample.temperature,+sample.air);w.wind_mode(+sample.wind);
 assert.equal(w.tyre_preparation(sample.preparation,sample.startingWear),1);
 const models=states.map((_,i)=>w.grid_id(id,i));
 assert.deepEqual(models,test.models);
 const tyre=new Float32Array(w.memory.buffer,w.thermal_data(),4*w.thermal_stride());
 const cor=new Float32Array(w.memory.buffer,w.corner_data(),4*w.corner_stride());
 let n=0,count=0,margin=Infinity,off=0;
 do{
  w.tick(0,0,0,1,id,0);
  if(n%120===0&&states[0][16]===0){
   const wheel=[0,1,2,3].map(i=>{
    const start=i*w.thermal_stride(),corner=i*w.corner_stride();
    return Array.from(tyre.slice(start,start+6)).concat([cor[corner],cor[corner+1],cor[corner+8]]).map(round);
   });
   const actual=[n/120,round(states[0][0]),round(states[0][2]*3.6),...wheel];
   assert.deepEqual(actual,test.tempLog[count++],'car '+id+' at '+n+' steps');
  }
  for(let i=0;i<8;i++){
   const a=states[i];if(a[16]>0)continue;
   const car=dims[models[i]],roadHalf=road[Math.floor(a[0]*4096/L)&4095][5];
   const side=roadHalf-(Math.abs(a[1])+0.5*(Math.abs(Math.cos(a[4]))*car[8]+Math.abs(Math.sin(a[4]))*car[7]));
   if(side<0)off++;
   margin=Math.min(margin,side);
  }
  n++;
 }while(n<33000&&states.some(a=>a[16]===0));
 const times=states.map(a=>round(a[16]));
 assert.deepEqual(times,test.times);assert(times.every(t=>t>0));
 assert.equal(off,test.outside);assert.equal(round(margin),test.margin);
 assert.equal(count,test.tempLog.length);
 const entry={id,ticks:n,thermalSamples:count,finishTimes:times,narrowest:round(margin),outside:off};
 report.replays.push(entry);
 console.log(key,id,n,count,entry.narrowest);
}
assert.equal(report.replays.length,17);
fs.writeFileSync(out,JSON.stringify(report,null,1)+'\n');
