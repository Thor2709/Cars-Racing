// Run from apex with node tests/turn_nine06.cjs. Optionally append
// --observations to read binary triples of (station, offset, NAP y).
const fs=require('node:fs'),assert=require('node:assert/strict'),base=__dirname+'/..';
const {L,road}=require('../build/circuit.json'),N=road.length;
const label=process.argv.includes('--dunes')?'Scheivlak06':'TurnNine06';
const {zones}=require('../docs/'+label+'Fit.json');
const w=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync(base+'/build/engine.wasm'))).exports;
new Float32Array(w.memory.buffer,w.track(),N*13).set(road.flat());
w.reset(L);
const ranges=zones.map(({start,end,side})=>({start,end,side,vertices:0,peak:0,peakUnder:0}));
let shared=0;
for(const sign of [-1,1]){
 let prior=null;
 for(let k=0;k<32;k++){
   const count=w.build_sector(k,sign);
   let b=new Float32Array(w.memory.buffer,w.vertices(),129*105).slice();
   let ix=new Uint16Array(w.memory.buffer,w.indices(),count);
   assert(ix.every(i=>i<129*7));
   if(prior){assert.deepEqual(prior,b.slice(0,105));shared++;}
   prior=b.slice(-105);
   for(let j=0;j<128;j++){
     let a=j*105,s=b[a+7],r=ranges.find(v=>v.side===sign&&s>=v.start&&s<v.end);
     let width=road[k*128+j][sign<0?9:10];
     if(!r||width<=.02)continue;
     for(let m=0;m<=6;m++){
       let p=a+15*m;
       let lane=b[p+6],deck=w.deck(s,lane),bed=w.level(s,lane),render=b[p+1]-.006;
       assert(Number.isFinite(render));
       r.vertices++;
       r.peak=Math.max(r.peak,Math.abs(deck-render));
       r.peakUnder=Math.max(r.peakUnder,Math.abs(deck-bed));
     }
   }
 }
}
assert.equal(shared,62);
for(const r of ranges){
 r.max_surface_error_mm=+(1000*r.peak).toFixed(6);
 r.max_rib_mm=+(1000*r.peakUnder).toFixed(6);
 delete r.peak;delete r.peakUnder;
}
if(process.argv.includes('--observations')){
 const obs=fs.readFileSync(0);
 for(const [index,r] of ranges.entries()){
   let square=0,n=0,sum=0;
   for(let i=0;i<obs.length;i+=24){
     const s=obs.readDoubleLE(i),x=obs.readDoubleLE(i+8),h=obs.readDoubleLE(i+16);
     if(r.side*x<=0||s<r.start||s>=r.end)continue;
     let e=(h-w.deck(s,x))*1000;
     square+=e*e;n++;sum+=e;
   }
   assert.equal(n,zones[index].fit.points);
   r.ground_returns=n;
   r.rms_runtime_mm=+Math.sqrt(square/n).toFixed(4);
   r.mean_runtime_mm=+(sum/n).toFixed(4);
   r.fit_mm=zones[index].fit.rms_mm;
 }
}
const report={description:'Render and tyre surfaces in WebAssembly, after subtracting a 6 mm rendering bias. Full survey fit is separate from held-out strip checks.',kerb_seams:shared,ranges};
console.log(JSON.stringify(report,null,1));
for(const r of ranges){
 assert(r.vertices>50&&r.max_surface_error_mm<=.03&&r.max_rib_mm<4.02);
 if(r.ground_returns)assert(Math.abs(r.rms_runtime_mm-r.fit_mm)<.012);
}
if(process.argv.includes('--save')&&process.argv.includes('--observations'))
 fs.writeFileSync(base+'/docs/'+label+'Checks.json',JSON.stringify(report,null,1)+'\n');
