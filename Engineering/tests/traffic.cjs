// Deterministic traffic benchmark. Retain anonymised trajectories for the gallery.
const path=require('node:path'),fs=require('node:fs'),assert=require('node:assert/strict');
const dir=process.cwd(),[mode,ids,level='1',lapCount='1',record='0']=process.argv.slice(2);
const {L,road}=JSON.parse(fs.readFileSync('circuit.json'));
const {body,gap}=require('./footprints.cjs')({road,L});
const w=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync('engine.wasm'))).exports;
new Float32Array(w.memory.buffer,w.track(),road.length*13).set(road.flat());
const scores=Array.from({length:8},(_,i)=>new Float32Array(w.memory.buffer,w.score_data()+i*32,8));
const states=Array.from({length:8},(_,i)=>new Float32Array(w.memory.buffer,w.states()+136*i,34));
const dims=fs.readFileSync('packed/chassis.rs','utf8').split('\n').filter(s=>s.startsWith('    [')).map(s=>JSON.parse(s.trim().slice(0,-1)));
const rows=[];
for(let id of ids.split(',').map(Number)){
 w.use_mixed(+mode);w.distance_laps(+lapCount,+level);w.reset(L);
 const grid=states.map((s,i)=>w.grid_id(id,i));
 assert.equal(grid[0],id);
 const spans=grid.map(k=>dims[k].slice(7)),pos=Array(8).fill(0);
 const order=Array(64).fill(-1);
 let margin=20,outside=0,imp=0,changes=0,firstChange=null,finalSwaps=0,brakes=0,surge=0,adjacent=0;
 const track=[],events=[];
 let minGap=9,nearest=[],overlap=0,envelopes=0;
 const bound=Math.ceil((260*lapCount+15)*120);
 const round=x=>Math.round(x*1000)/1000;
 for(let t=0;t<bound;t++){
  const now=w.tick(0,0,0,1,id,0);
  let done=true;
  for(let i=0;i<8;i++){
   const q=states[i];if(q[16]>0)continue;
   done=false;assert(Number.isFinite(q[0]));
   pos[i]=q[0]+scores[i][0]*L;
   const offset=road[Math.floor(q[0]*4096/L)&4095][5]-(Math.abs(q[1])+.5*(Math.abs(Math.cos(q[4]))*spans[i][1]+Math.abs(Math.sin(q[4]))*spans[i][0]));
   if(offset<margin)margin=offset;
   outside+=+(offset<0);
   if(q[14]>.75)brakes++;
   if(q[2]>2)surge=Math.max(surge,Math.abs(q[7]));
  }
  if(done)break;
  let count=0;const frames=[];
  for(let i=0;i<8;i++)for(let j=i+1;j<8;j++){
   const a=states[i],b=states[j];if(a[16]>0||b[16]>0)continue;
   const ds=pos[i]-pos[j],key=i*8+j;
   const physical=a[0]-b[0];
   if(Math.abs(physical-Math.round(physical/L)*L)<16){
    frames[i]??=body(a,spans[i]);frames[j]??=body(b,spans[j]);
    const sep=gap(frames[i],frames[j]);envelopes++;
    if(sep<0)overlap++;
    if(sep<minGap){minGap=sep;nearest=[t,i,j,...[a[0],b[0],a[1],b[1],a[2],b[2],a[4],b[4]].map(round)];}
   }
   count+=+(Math.abs(ds)<(spans[i][0]+spans[j][0])*.5);
   // Only count a reversal after either car has cleared the other.
   if(Math.abs(ds)>.5*(spans[i][0]+spans[j][0])+.45 && Math.sign(ds)!==order[key]){
    if(firstChange===null)firstChange=round(now);
    changes++;order[key]=Math.sign(ds);
   }
  }
  adjacent+=count;
  const pairs=w.probe_count(1);
  if(pairs!==imp&&events.length<14){
   const bit=w.last_pair(),a=states[bit>>3],b=states[bit&7];
   events.push([t,bit>>3,bit&7,...[a[0],b[0],a[1],b[1],a[2],b[2],a[4],b[4]].map(round)]);
  }
  imp=pairs;
  if(+record&&t%(+record)===0)track.push([t,pairs,...states.map((q,i)=>[round(pos[i]),round(q[1]),round(q[2]),round(q[4]),round(q[14]),+!!q[16]])]);
 }
 const times=states.map(s=>round(s[16]));
 for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)if(times[i]>0&&times[i]<times[j])finalSwaps++;
 const [pairStarts,pairSteps,railStarts,railSteps,speedExchanges]=Array.from({length:5},(_,i)=>w.probe_count(i));
 rows.push({grid:+mode,id,models:grid,times,margin:round(margin),outside,pairStarts,pairSteps,railStarts,railSteps,speedExchanges,passes:changes,firstChange,finalSwaps,sideBySideSec:round(adjacent/120),hardBrakeSec:round(brakes/120),maxAx:round(surge),events,envelopes,overlap,minGap:round(minGap),nearest,...(+record?{track}:{})});
}
console.log(JSON.stringify(rows));
