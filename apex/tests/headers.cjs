// Run the real 120 Hz drivetrain on a flat strip and sample all eight
// outlets through the game renderer interface. No analytical mock motor.
const fs=require('node:fs'), assert=require('node:assert/strict');
const w=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync(process.env.WASM||__dirname+'/../build/engine.wasm'))).exports;
const buffer=w.memory.buffer;
const road=new Float32Array(buffer,w.track(),4096*13);
const states=new Float32Array(buffer,w.states(),272);
const drive=new Float32Array(buffer,w.drive_data(),24);
for(let j=0;j<4096;j++)road[j*13+5]=12;
w.reset(22000);
w.controls(1,1,1,1,0,7);
w.control_device(0,0);
states[0]=600;states[1]=0;
for(let j=1;j<8;j++){states[j*34]=5100+j*34;states[j*34+16]=100}
const logs=[],off=Array(8).fill(0),high=Array(8).fill(0);
const dt=1/120;
let wraps=0,peak=0,low=0,mix=0;
const sample=(angle,hz,flash)=>Array.from(new Float32Array(buffer,w.header_output(angle,hz,flash),8));
for(let [stage,steps,gas,brake,boost]of [['idle',32,0,0,0],['launch',452,1,0,0],['power',190,1,0,1],['lift',98,0,0,0],['brake',150,0,1,0]]){
 let t=0,b=0,avg=0;
 for(let i=0;i<steps;i++){
  const prior=drive[5];
  w.tick(gas,brake,0,0,3,boost);
  const hz=states[17]*128;
  const angle=drive[5],flash=drive[3];
  const row=sample(angle,hz,flash);
  const expected=(prior+hz*2*Math.PI*dt)%(4*Math.PI);
  assert(Math.abs(angle-expected)<1e-4,'720 degree cycle');
  if(angle<prior)wraps++;
  assert(row.length===8&&row.every(v=>v>=0&&v<=1.261));
  if(flash<=.022)assert(row.every(v=>v===0));
  if(flash>.022&&flash<.28){
   low++;
   if(row.some(v=>v>.7)&&row.some(v=>v<.114))mix++;
   for(let i=0;i<8;i++)if(row[i]<.114)off[i]++;
  }
  if(flash>.93){
   peak++;
   assert(Math.min(...row)>.93);
   for(let i=0;i<8;i++)if(row[i]>1)high[i]++;
  }
  if(Math.max(...row)>0)t++;
  b=Math.max(b,flash);
  avg+=flash;
 }
 logs.push({stage,steps,active:t,max:+b.toFixed(4),mean:+(avg/steps).toFixed(4)});
}
assert(logs[0].active===0&&logs[1].active>0&&logs[2].active>0&&logs[3].active>0&&logs[4].active===0);
assert(wraps>80&&peak>100&&low>10&&mix>5&&Math.min(...high)>0&&Math.min(...off)>0);
console.log(JSON.stringify({steps:logs.reduce((s,r)=>s+r.steps,0),wraps,low,mix,peak,off,high,stages:logs},null,1));
