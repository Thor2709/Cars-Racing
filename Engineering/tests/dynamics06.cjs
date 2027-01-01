// Independent input and response tests on a level 22-km strip, followed by
// recovery on the measured circuit. No camera or visual position correction.
const fs=require("node:fs"),path=require("node:path"),assert=require('node:assert/strict');
const w=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync(process.env.WASM||__dirname+'/../build/engine.wasm'))).exports;
const buf=w.memory.buffer;
const road=new Float32Array(buf,w.track(),4096*13),a=new Float32Array(buf,w.states(),272),p=new Float32Array(buf,w.patch_data(),64);
const t=(n,c=2)=>Number(n.toFixed(c));
const report=[];
const dt=1/120;
function reset(mask=7){
 w.reset(22000);
 w.controls(1,1,1,1,0,mask);
 w.handbrake(0);w.control_device(0,0);
 a[0]=600.;a[1]=0;
 for(let j=1;j<8;j++){a[j*34]=5000+j*30;a[j*34+16]=100;}
}
for(let j=0;j<4096;j++)road[j*13+5]=12;
for(const id of (process.argv.length>2?process.argv.slice(2).map(Number):Array.from({length:15},(_,j)=>j))){
 const sample={id};
 function run(n,gas,br,axis){
  for(let i=0;i<n;i++){
   w.tick(gas,br,axis,0,id,0);
   assert(Number.isFinite(a[2])&&Number.isFinite(a[3])&&Number.isFinite(a[5]));
  }
 }
 reset();w.control_device(0,1);run(245,1,0,0);
 sample.reverse=t(a[2]*3.6);
 assert(a[2]<-2.5&&a[15]===-1&&a[0]<598,'cannot reverse '+id);
 w.control_device(0,0);run(480,.55,0,0);assert(a[2]>1,'stuck in reverse '+id);
 reset();
 const prep=()=>{
   for(let i=0;i<1600&&a[2]<25;i++)run(1,1,0,0);
   assert(a[2]>24.99);
 };
 prep();
 let step=0;while(step<40&&a[6]<.02){run(1,.35,0,1);step++}
 sample.msToPoint02RadAt90=t(step*1000/120);
 assert(step<35);
 run(19,.30,0,.9);
 assert(a[5]>0&&a[8]>0);sample.responseG=t(a[8]/9.81);
 assert(p[16+9]>p[9]&&p[9]>0,'Ackermann angle');
 run(25,.25,0,0);assert.equal(a[6],0.);
 for(const abs of [true,false]){
   reset(abs?7:0);prep();
   let at=a[0],act=0,skid=0;
   for(let n=0;n<850&&a[2]>.09;n++){
     run(1,0,1,0);
     for(let j=0;j<4;j++){
       if(p[j*16+10]>.01)act++;
       if(a[2]>4&&p[j*16+5]<-.8)skid++;
       assert(p[j*16+12]<=1.001);
     }
   }
   assert(a[2]<=.1,'cannot stop '+id);
   sample[abs?'abs':'unassisted']={metres:t(a[0]-at),modulations:act,locked:skid};
   if(abs)assert(act>0&&skid===0,'anti-lock failure '+id);
   else assert(act===0&&skid>0,'brakes without ABS '+id);
 }
 reset();prep();w.handbrake(1);run(35,0,0,0);
 assert(Math.abs(a[28])+Math.abs(a[29])<.3,'rear wheels did not lock '+id);
 w.handbrake(0);
 for(const mask of [7,0]){
   reset(mask);
   let slip=0,trims=0;
   for(let n=0;n<275;n++){
    run(1,1,0,0);
    for(let j=0;j<4;j++){
      if(a[2]>2)slip=Math.max(slip,Math.abs(p[16*j+5]));
      if(p[16*j+11]>.01)trims++;
    }
   }
   if(!mask)assert.equal(trims,0);
   sample[mask?'tractionControl':'fullPower']={peakSlip:t(slip,3),trims};
 }
 console.log(JSON.stringify(sample));
 report.push(sample);
}
const {road:rows,L}=require('../build/circuit.json');
road.set(rows.flat());
w.reset(L);a[0]=1017;a[1]=w.rail(a[0],1)-.35;a[2]=19;a[4]=.45;
w.tick(.04,0,0,0,4,0);
assert(a[4]>.39,'barrier magnetism');
assert(a[1]<=w.rail(a[0],1));
const s=a[0];w.recover_player();assert.equal(a[0],s);assert.equal(a[2],0);
assert(Math.abs(a[1])<rows[Math.floor(a[0]*4096/L)][5]);
if(report.length===15)fs.writeFileSync(path.resolve(__dirname,'../docs/Handling.json'),JSON.stringify(report,null,2)+'\n');
console.log("HANDLING_OK");
