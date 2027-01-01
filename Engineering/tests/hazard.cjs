// Stopped-car avoidance. Insert one real, braked manual entry on each section.
// Keep all seven opponents, contact physics, elevation and tyre coefficients.
const fs=require('node:fs'),assert=require('node:assert/strict');
const [mode,ids,level='1',laps='1',samples='0',places='120',angles='0',locations='0']=process.argv.slice(2);
const {L,road}=JSON.parse(fs.readFileSync('circuit.json'));
const {gap,body}=require('./footprints.cjs')({L,road});
const w=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync('engine.wasm'))).exports;
new Float32Array(w.memory.buffer,w.track(),road.length*13).set(road.flat());
const states=Array.from({length:8},(_,i)=>new Float32Array(w.memory.buffer,w.states()+136*i,34));
const dims=fs.readFileSync('packed/chassis.rs','utf8').split('\n').filter(s=>s.startsWith('    [')).map(s=>JSON.parse(s.trim().slice(0,-1)).slice(7));
const rows=[];
const r=x=>Math.round(x*1000)/1000;
for(const id of ids.split(',').map(Number))for(const station of places.split(',').map(Number))for(const location of locations.split(',').map(Number))for(const angle of angles.split(',').map(Number)){
 w.use_mixed(+mode);w.distance_laps(2,+level);w.reset(L);
 const q=states[0],grid=states.map((s,i)=>w.grid_id(id,i));
 const spans=grid.map(k=>dims[k]);
 states.forEach((v,i)=>{if(i){v[0]+=station-140;const available=road[Math.floor(v[0]*4096/L)&4095][5]-.5*spans[i][1]-.64;
  v[1]=Math.sign(v[1])*Math.min(available,Math.abs(v[1]));}});
 q[0]=station;q[1]=location;q[4]=angle*Math.PI/180;
 let edgeAt=[],minGap=1e3,gapAt=[],actor=1e3,overlap=0,passed=0,margin=99,outside=0,envelopes=0,now=0;
 const track=[];
 for(let tick=0;tick<120*32;tick++){
  now=w.tick(0,1,0,0,id,0);
  const frames=[];
  passed=0;
  for(let i=0;i<8;i++){
   const a=states[i];
   if(!i)assert.equal(a[6],0);
   else{
    if(a[0]>station+12)passed++;
    const span=road[Math.floor(a[0]*4096/L)&4095][5]-(Math.abs(a[1])+.5*(Math.abs(Math.cos(a[4]))*spans[i][1]+Math.abs(Math.sin(a[4]))*spans[i][0]));
    if(span<margin){margin=span;edgeAt=[tick,i,r(a[0]),r(a[1]),r(a[2]),r(a[4])];}outside+=+(span<0);
   }
   for(let j=i+1;j<8;j++){
    if(Math.abs(a[0]-states[j][0])>12)continue;
    frames[i]??=body(a,spans[i]);frames[j]??=body(states[j],spans[j]);
    const d=gap(frames[i],frames[j]);envelopes++;overlap+=+(d<0);
    if(!i)actor=Math.min(actor,d);
    if(d<minGap){minGap=d;gapAt=[tick,i,j,r(a[0]),r(states[j][0]),r(a[1]),r(states[j][1]),r(a[2]),r(states[j][2])];}
   }
  }
  if(+samples&&tick%(+samples)===0)track.push([tick,w.probe_count(1),...states.map((a,i)=>[r(a[0]),r(a[1]),r(a[2]),r(a[4]),r(a[14]),0])]);
  if(passed===7)break;
 }
 const [pairStarts,pairSteps,railStarts,railSteps,speedExchanges,playerHits]=Array.from({length:6},(_,i)=>w.probe_count(i));
 const waiting=states.slice(1).filter(v=>v[0]<q[0]-4&&v[2]<.35).length;
 rows.push({grid:+mode,id,models:grid,station,location,angle,waiting,passed,seconds:r(now),edgeAt,margin:r(margin),minGap:r(minGap),actor:r(actor),gapAt,overlap,envelopes,outside,pairStarts,pairSteps,railStarts,railSteps,speedExchanges,playerHits,drift:r(q[0]-station),...(+samples?{track}:{})});
}
console.log(JSON.stringify(rows));
