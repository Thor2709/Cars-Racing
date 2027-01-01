// Repeatable smooth disturbances to profile coefficients. These are
// sensitivity probes, not a claimed distribution of AHN survey errors.
'use strict';
const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict");
const root=path.resolve(__dirname,"../build"),{road,L}=require(path.join(root,"circuit.json"));
const e=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync(path.join(root,"engine.wasm")))).exports;
const n=road.length,m=e.water_pitch();
const shape=new Float32Array(e.memory.buffer,e.track(),n*13);
const run=r=>{
 shape.set(r.flat());
 e.reset(L);e.track_conditions(1,15,13);
 const cells=new Float32Array(e.memory.buffer,e.drainage_grid(),4*n*m);
 const log=new Float32Array(e.memory.buffer,e.drainage_stats(),12);
 assert(log[7]===0&&Math.abs(log[5])<.12&&log[8]<=4);
 return cells.filter((x,i)=>i%4===0);
};
const mask=[],edges=[];
for(let i=0;i<n;++i)for(let j=0;j<m;++j){
 const k=m*i+j;
 if(Math.abs(j-32)<=Math.round(road[i][5]*3.2)){
  mask.push(k);
  if(Math.abs(j-32)>Math.round((road[i][5]-1.24)*3.2))edges.push(k);
 }
}
const field=run(road);
const perturbed=(a,p)=>road.map((r,i)=>{
 const t=i*2*Math.PI/n;
 const out=r.slice();
 out[2]+=a*(.6*Math.cos(137*t+p*.81)+.4*Math.sin(320*t-p));
 out[3]+=a*(.56*Math.cos(199*t-p*.3)-.44*Math.sin(87*t+p))/r[5];
 out[6]+=a*(.42*Math.cos(286*t+p)+.35*Math.sin(347*t+p*.71));
 return out;
});
const measure=(a,b,indices)=>{
 const d=new Float32Array(indices.length);let integral=0,sq=0,plus=0,count=0;
 for(const [u,k]of indices.entries()){
  const err=Math.abs(a[k]-b[k]);d[u]=err;
  integral+=err;sq+=err**2;
  if(err>=.4)plus++;
  if((a[k]>1)!==(b[k]>1))count++;
 }
 d.sort();const n=d.length;
 return {mean:integral/n,rms:Math.sqrt(sq/n),p95:d[Math.floor(.95*n)],p999:d[Math.floor(.999*n)],max:d.at(-1),changed400um:plus,crossed1mm:count};
};
const probe=(n,a,b)=>({n,onRoad:measure(a,b,mask),edge:measure(a,b,edges),at95m:b[92*m+52]});
const shift=run(road.map(r=>{const t=r.slice();t[2]+=.25;return t}));
const out={cells:mask.length,shoulders:edges.length,base95:field[92*m+52],datum:probe('uniform +0.25 m',field,shift),trials:[]};
for(const h of [.5,1,2,5,10])for(let p=0;p<5;++p){
 const b=run(perturbed(h*.001,p*2.683));
 const q=probe(h,field,b);q.phase=p;out.trials.push(q);
}
for(const h of [.5,1,2,5,10]){
 const b=out.trials.filter(x=>x.n===h);
 const avg=(s,k)=>+(b.reduce((z,x)=>z+x[s][k],0)/b.length).toFixed(6);
 console.log(h,avg('onRoad','mean'),avg('onRoad','p95'),avg('edge','mean'),avg('onRoad','changed400um'),b.map(x=>+x.at95m.toFixed(3)));
}
console.log('datum',out.datum.onRoad);
if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(out,null,2)+'\n')
