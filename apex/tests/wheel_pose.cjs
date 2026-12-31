// Record the body, upright and tyre poses used by the player renderer.
// Run from trial_fleet with APEX_TYRE_PROBE=1 to use the repacked model.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const dir=path.resolve(process.argv[2]||path.join(__dirname,'../build'));
const {L,road}=JSON.parse(fs.readFileSync(path.join(dir,'circuit.json'),'utf8'));
const id=Number(process.argv[3]||5);
const sim=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync(path.join(dir,'engine.wasm')))).exports;
new Float32Array(sim.memory.buffer,sim.track(),4096*13).set(road.flat());
const a=new Float32Array(sim.memory.buffer,sim.states(),34);
const d=new Float32Array(sim.memory.buffer,sim.drive_data(),24);
const p=new Float32Array(sim.memory.buffer,sim.patch_data(),64);
const poses=[];
const round=x=>+x.toFixed(7);
for(const mixed of [0,1]){
 sim.use_mixed(mixed);sim.reset(L);
 assert.equal(sim.grid_id(id,0),id);
 const rows=[];
 for(let n=0;n<24000;n++){
  sim.tick(0,0,0,1,id,0);
  if(a[16]>0)break;
  const row=[a[9],a[10],a[11],sim.pitch_pivot(id)];
  for(const k of [1,0]){
    const steer=p[16*k+9],stroke=a[18+k]+d[12+k];
    row.push(steer,sim.inclination(id,k,a[9],stroke,steer,d[15]-d[14]),sim.lateral_shift(id,k,a[9],stroke),d[12+k]);
  }
  assert(row.every(Number.isFinite));
  rows.push(row.map(round));
 }
 assert(a[16]>0&&rows.length>1000);
 // Sample at 1 Hz and include every observed channel extremum.
 if(process.env.APEX_TYRE_ALL==='1'){
  poses.push({mixed,rows});continue;
 }
 const ticks=new Set();
 for(let k=0;k<rows.length;k+=120)ticks.add(k);
 for(let j=0;j<12;++j){
  let lo=0,hi=0;
  for(let n=1;n<rows.length;n++){
   if(rows[n][j]<rows[lo][j])lo=n;
   if(rows[n][j]>rows[hi][j])hi=n;
  }
  ticks.add(lo);ticks.add(hi);
 }
 poses.push({mixed,seconds:+a[16].toFixed(3),all:rows.length,
  frames:[...ticks].sort((a,b)=>a-b).map(t=>[t,...rows[t]])});
}
console.log(JSON.stringify({stepHz:120,id,poses}));
