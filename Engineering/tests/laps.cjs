const fs=require('fs'),path=require('path'),{L,road}=require('../build/circuit.json');
let w=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync(path.resolve(__dirname,'../build/engine.wasm')))).exports;
new Float32Array(w.memory.buffer,w.track(),4096*13).set(road.flat());
let states=Array.from({length:8},(_,i)=>new Float32Array(w.memory.buffer,w.states()+136*i,34));
let drive=Array.from({length:8},(_,i)=>new Float32Array(w.memory.buffer,w.drive_data()+96*i,24));
const dims=fs.readFileSync(path.resolve(__dirname,"../build/packed/chassis.rs"),"utf8").split("\n").filter(s=>s.startsWith("    [")).map(s=>JSON.parse(s.trim().slice(0,-1)));
// Edge counters here measure track excursions. Run tests/traffic.py
// to count actual car/rail contacts and intersecting vehicle envelopes.
const summary=[];
if(dims.length!==w.catalogue_len())throw Error("Rig mismatch");
fs.mkdirSync(path.resolve(__dirname,"../logs"),{recursive:true});
let models=process.argv.slice(2).map(Number);
if(!models.length)models=[0];
const full=+process.env.FULL, mixed=+process.env.MIXED||0;
w.use_mixed(mixed);
for(let id of models){
 w.reset(L);
 const grid=states.map((s,i)=>w.grid_id(id,i));
 if(grid[0]!==id||new Set(grid).size!==8)throw Error("Bad starter list");
 const logs=states.map(()=>({next:0,least:12,edges:0,hits:0,max:0,air:0,slip:0,stops:0,body:0,off:[],snaps:[]}));
 for(let n=0;n<24000;n++){
   const time=w.tick(0,0,0,1,id,0);
   let done=true;
   for(let j=0;j<8;j++){
     if(process.env.SOLO&&j>0){states[j][16]=999;states[j][0]=-1000-85*j;continue;}
     const a=states[j],t=logs[j],d=drive[j],q=road[(Math.floor(a[0]*4096/L)&4095)];
     if(a[16]>0)continue;
     done=false;
     if(!Number.isFinite(a[1]))throw Error('nonfinite');
     if(a[2]>t.max)t.max=a[2];
     if(n>1500&&a[2]<5)t.stops++;
     const rig=dims[grid[j]];
     const half=.5*(Math.abs(Math.cos(a[4]))*rig[8]+Math.abs(Math.sin(a[4]))*rig[7]);
     t.least=Math.min(t.least,q[5]-Math.abs(a[1])-half);
     if(Math.abs(a[1])+half>q[5]){t.edges++;if(t.off.length===0||Math.abs(t.off.at(-1)-a[0])>50)t.off.push(Math.round(a[0]))}
     if(Math.abs(a[1])>q[5]+.9)t.hits++;
     if(d[16]<101||d[17]<101||d[18]<101||d[19]<101)t.air++;
     if(a[13]>.97)t.slip++;
     t.body=Math.max(t.body,Math.abs(a[11]));
     if(j===0&&a[0]>t.next){
       t.next+=+(process.env.STEP||50);
       let x=[a[0],time,a[2]*3.6,a[1],q[5],a[4],a[5],a[6],a[7],a[8],a[12],a[13],d[0],a[14],w.advisory()*3.6].map(q=>Math.round(q*100)/100);
       t.snaps.push(x)
     }
   }
   if(done)break;
 }
 let avg=logs.reduce((s,t)=>s+t.edges,0)/8,imp=logs.reduce((s,t)=>s+t.hits,0);
 if(!process.env.SOLO && (states.some(s=>!(s[16]>0))||imp>0||avg>0))process.exitCode=1;
 summary.push({selection:id,models:grid,times:states.map(s=>+s[16].toFixed(3)),minEdgeMeters:logs.map(t=>+t.least.toFixed(3)),edgeSteps:logs.map(t=>t.edges)});
 console.log(mixed?'mixed':'grid',id,'finish',states.map(s=>+s[16].toFixed(1)).join(' '),'off/sec',(avg/120).toFixed(2),'centreBeyondEdgeSteps',imp);
 if(full)for(let i=0;i<8;i++){
    const {snaps,...info}=logs[i];
    console.log(w.grid_id(id,i),...Object.keys(info).map(k=>k+'='+(Array.isArray(info[k])?info[k].join(','):Math.round(info[k]*100)/100)));
 }
 fs.writeFileSync(path.resolve(__dirname,'../logs/'+(mixed?'mixed':'grid')+id+'.json'),JSON.stringify(logs));
}
if(!process.env.SOLO && models.length===w.catalogue_len()){
 const dest=path.resolve(__dirname,'../docs/'+(mixed?'Mixed':'Class')+'-laps.json');
 fs.writeFileSync(dest,JSON.stringify(summary,null,1)+'\n');
}

