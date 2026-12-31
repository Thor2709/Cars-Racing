const assert=require('node:assert/strict'),fs=require("fs");
const {L,road,control}=require('../build/circuit.json');
const {timing,items}=require('../build/env/event.json');
const w=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync(__dirname+'/../build/engine.wasm'))).exports;
const f=(name,n)=>new Float32Array(w.memory.buffer,w[name](),n);
f('track',4096*13).set(road.flat());
const beams=f('timing',32),a=f('states',272),led=f('signals',18);
const panels=items.filter(v=>v.type==='LED');
assert.equal(panels.length,18);
function step(){return w.tick(0,0,0,1,4,0);}
w.reset(L);
step();assert.equal(led.filter(x=>x===1).length,18);
for(let i=0;i<18;i++){
 w.reset(L);
 let j=(i+1)%18;
 let v=panels[i];
 let x=v.t+35;
 if(x<0)x+=L;
 // The last 56 m of a timed lap is behind the start line.
 if(i===0)x=-20;
 a[0]=x;a[1]=-road[(Math.floor(x*4096/L)+4096)%4096][5]-2.4;a[2]=21;
 step();
 if(v.t>0 && w.rail(x,-1)>Math.abs(a[1]) && a[1]<-road[Math.floor(x*4096/L)][5]-1)
   assert.equal(led[i],2,'yellow at '+v.id);
}
w.reset(L);
let n=0,prev=0;
let finished=0;
const events=[];
for(;n<120*210;n++){
 const from=a[0],v=step();
 const t=beams;
 if(beams[3]&&events.length===0){assert(a[0]>=timing.speed&&from<timing.speed);events.push('trap');}
 for(let j=0;j<3;j++){
   const beam=[timing.sector1,timing.sector2,L+control][j];
   if(beams[j]&&events.length===j+1){
     assert(a[0]>=beam && from<beam,'gate '+j);
     const time=beams.slice(0,j+1).reduce((s,v)=>s+v,0);
     assert(time<=v+.00005&&time>=prev-.00005);
     events.push(j);
   }
 }
 if(led[0]===3)finished++;
 prev=v;
 if(Array.from({length:8},(_,i)=>a[34*i+16]).every(x=>x!==0))break;
}
assert(finished>0);
assert.equal(events.length,4);
for(let i=0;i<8;i++){
 const [a0,a1,a2,trap]=beams.slice(i*4,i*4+4);
 assert(trap>95&&trap<345 && a0>22 && a1>18 && a2>17);
 assert(Math.abs(a0+a1+a2-a[i*34+16])<.000035);
 console.log(i,'speed trap km/h',trap.toFixed(1),'splits',...[a0,a1,a2].map(x=>x.toFixed(3)),'finish',a[i*34+16].toFixed(3));
}
w.reset(L);
assert.equal(led.every(x=>x===0),true);
assert.equal(beams.every(x=>x===0),true);
console.log('Panel order, timed sectors, speed trap, finish and resets OK');

