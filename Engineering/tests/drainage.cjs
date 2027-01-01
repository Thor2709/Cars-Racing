// Independent checks on water routing, topography, Manning units and
// the planar result. Relative to a stationary synthetic rain scenario.
// Run node tests/drainage.cjs [report.json] [optional-raw-field-file]
'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'../build'),{road,L}=require(path.join(root,'circuit.json'));
const e=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync(path.join(root,'engine.wasm')))).exports;
const N=road.length,W=e.water_pitch(),dy=20/(W-1),ds=L/N;
const f32=(k,n)=>new Float32Array(e.memory.buffer,e[k](),n);
const u8=(k,n)=>new Uint8Array(e.memory.buffer,e[k](),n);
const geometry=f32('track',N*13);
const mm=e.water_range_mm();assert.equal(mm,4);
const build=(shape,moisture)=>{
 geometry.set(shape.flat());
 e.reset(L);
 const old=e.memory.buffer;
 const begin=performance.now();
 e.track_conditions(moisture,15,13);
 const elapsed=performance.now()-begin;
 assert.equal(old,e.memory.buffer);
 const grid=f32('drainage_grid',N*W*4).slice();
 const quantized=u8("water_map",N*W).slice();
 const [rainMmH,cells,areaM2,edgeM2,depressionsM2,balanceM2,sinks,clipped,peak,mean,,,rawPeak,redistributedL,errorL,totalL]=f32('drainage_stats',16);
 const meta={rainMmH,cells,areaM2,edgeM2,depressionsM2,balanceM2,sinks,clipped,peak,mean,rawPeak,redistributedL,errorL,totalL};
 assert(Math.abs(errorL)<.02&&Math.abs(errorL)<totalL*1.0e-6+0.00001);
 assert(Math.abs(balanceM2)<areaM2*1e-5+0.00001);
 assert.equal(clipped,0);
 assert(grid.every(Number.isFinite));
 let error=0,total=0,count=0,d1=0,d2=0;
 const out=[],planes=[];
 for(let i=0;i<N;i++)for(let j=0;j<W;j++){
  const k=W*i+j,y=dy*(j-(W-1)/2);
  const d=grid[k*4],r=grid[k*4+1],slope=grid[k*4+2],run=grid[k*4+3];
  assert(d>=0&&d<=mm&&slope>=0&&r>=0&&r<=.422&&run>=0);
  const diff=Math.abs(quantized[k]*mm/255-d);error=Math.max(error,diff);
  assert(diff<=mm/510+1e-6);
  if(moisture===0)assert(d===0&&r===0&&quantized[k]===0);
  if(Math.abs(y)>dy*Math.round(shape[i][5]/dy))continue;
  total+=d;count++;
  if(d>1)d1++;if(d>2)d2++;
  out.push(d);
  if(d>=peak-.015&&moisture===1)planes.push({i,j,y,d,r,slope,run,metres:ds*i,bank:shape[i][3],half:shape[i][5],row:shape[i]});
 }
 if(moisture>0)assert.equal(cells,count);
 assert(Math.abs(total/count-mean)<.00002);
 out.sort((a,b)=>a-b);planes.sort((a,b)=>b.d-a.d);
 const quantiles=[.01,.1,.25,.5,.75,.9,.99].map(f=>out[Math.floor(out.length*f)]);
 const stats={...meta,quantiles,over1mm:d1,over2mm:d2,peakDecodeMm:error,peaks:planes.slice(0,4)};
 console.log("storm",moisture,elapsed.toFixed(2)+" ms",cells,mean,peak,clipped,sinks,'balance',balanceM2);
 return {grid,stats}
};
const dry=build(road,0),damp=build(road,.5),wet=build(road,1);
const repeats=build(road,1);
assert.deepEqual(wet.grid,repeats.grid);
for(let k=0;k<N*W;k++)assert(wet.grid[k*4]>damp.grid[k*4]&&damp.grid[k*4]>0);
const field=wet.grid;
if(process.argv[3])fs.writeFileSync(process.argv[3],Buffer.from(field.buffer));
const k=(s,y)=>4*(W*(Math.round(N*s/L)%N)+Math.round(y/dy)+(W-1)/2);
const point=(s,y)=>{
 const b=k(s,y);return {s,y,mm:field[b],rate:field[b+1],grade:field[b+2],areaOverWidth:field[b+3]};
};
const stations=[0,340,420,640,760,784,809,826,1500,1700,2260,3000,3800,3990,4110,4230];
const transects=stations.map(s=>Array.from({length:33},(_,n)=>point(s,(n-16)*dy)));
for(const peak of wet.stats.peaks){
 const n=peak.i,j=peak.j,h=peak.half;
 peak.profile=Array.from({length:13},(_,i)=>{
  const row=(n+i+N-6)%N,idx=row*W+j,r=road[row];
  let y=peak.y,u=Math.max(-1,Math.min(1,y/r[5]));
  const elev=r[2]+r[3]*y+u*u*(r[6]+u*(r[7]+u*r[8]));
  return [row,ds*row,elev,field[4*idx],field[4*idx+2],field[4*idx+3],h];
 });
}
const plane=(tilt)=>Array.from({length:N},()=>[0,0,0,tilt,0,6.25,0,0,0,0,0,0,0]);
const planes=[];
for(const tilt of [.02,.055,.125,.31]){
 const positive=build(plane(tilt),1).grid,negative=build(plane(-tilt),1).grid;
 const checks=[];
 for(let n=-20;n<=20;n++){
  const y=n*dy,loc=k(2000,y),mirror=k(2000,-y),length=(20-n+.5)*dy;
  assert(Math.abs(positive[loc+3]-length)<.001);
  assert(Math.abs(positive[loc+2]-tilt)<.00001);
  assert(Math.abs(negative[mirror+3]-length)<.001);
  assert(Math.abs(negative[mirror+2]-tilt)<.00001);
  const I=wet.stats.rainMmH,flowPerMetre=I/(1000*3600)*length;
  // No texture correction is made in these two point estimates.
  // Compare the sheet component to an independent expression in SI
  // and to the empirical Gallaway model under a stated MTD assumption.
  const sheet=1000*Math.pow(.016*flowPerMetre/Math.sqrt(tilt),3/5);
  const gallaway=.01485*.85**.11*length**.43*I**.59/tilt**.42;
  checks.push({n,y,length,positiveMm:positive[loc],mirrorMm:negative[mirror],sheet,gallawayBeforeTextureSubtraction:gallaway});
 }
 assert(checks[0].positiveMm>checks.at(-1).positiveMm);
 assert(checks[0].mirrorMm>checks.at(-1).mirrorMm);
 planes.push({tilt,checks});
}
const summary={lap:L,ds,dy,outputRangeMm:mm,dry:dry.stats,damp:damp.stats,wet:wet.stats,planes,transects};
console.log('peak',wet.stats.peaks[0]);
if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(summary,null,2)+'\n');
