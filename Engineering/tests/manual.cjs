// Reproduce the old assisted steering problem on an empty, flat test loop.
// The driver can reach its real rails only if the test exceeds the lane width.
const assert=require("node:assert/strict"),fs=require("node:fs");
const w=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync(process.env.WASM||__dirname+"/../build/engine.wasm"))).exports;
const L=200*Math.PI,k=2*Math.PI/L,r=1/k,road=new Float32Array(w.memory.buffer,w.track(),4096*13);
const state=new Float32Array(w.memory.buffer,w.states(),34),all=new Float32Array(w.memory.buffer,w.states(),272);
const brake=()=>new Float32Array(w.memory.buffer,w.drive_data(),24);
const crew=(id,gas,br,axis,ai=0)=>{
 for(let i=1;i<8;i++){all[i*34]=-300-i*18;all[i*34+16]=999}
 w.tick(gas,br,axis,ai,id,0);
};
function reset(radius=100){
 for(let i=0;i<4096;i++){
   const s=i*L/4096,angle=s/radius;
   road.set([radius*(Math.cos(angle)-1),radius*Math.sin(angle),0,0,1/radius,8,0,0,0,0,0,0,1/radius],13*i);
 }
 w.reset(L);
 state[0]=0;state[1]=0;
}
let worst=0,drift=0;
for(const id of [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14]){
 reset();
 for(let n=0;n<245;n++){
    crew(id,1,0,0);
    worst=Math.max(worst,Math.abs(state[6]));
    drift=Math.max(drift,Math.abs(state[4]+k*state[0]));
    if(state[0]>13)break;
 }
 const worldX=(r-state[1])*Math.cos(state[0]/r)-r;
 console.log(id,"m",state[0].toFixed(1),"rack",state[6].toFixed(5),"lane",state[1].toFixed(2),"world drift mm",(worldX*1000).toFixed(2));
 if(!process.env.BASELINE){
   assert.equal(state[6],0);
   assert(Math.abs(worldX)<.075&&state[1]<-.32,'a straight car must depart the curved median');
   assert(Math.abs(state[4]+k*state[0])<.005,'world heading changed');
   reset(100);
   for(let i=0;i<100;i++)crew(id,.6,0,0,1);
   assert(state[6]>0);
   crew(id,1,0,0,0);
   assert.equal(state[6],0,'human steering inherits AI correction');
   for(const sign of [-1,1]){
     for(let j=0;j<10;j++)crew(id,.8,0,sign);
     assert(state[6]*sign>.02);
     for(let j=0;j<18;j++)crew(id,.2,0,0);
     assert.equal(state[6],0);
   }
 }
}
console.log("max commanded rack rad",worst,"max unrelated yaw rad",drift);
