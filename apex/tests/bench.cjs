// Execute the shipped WebAssembly on a flat, wide test strip. Hold the
// opponents away from the measured lane. Never edit car 0 after its start.
const fs=require('node:fs'),assert=require('node:assert/strict');
process.chdir(__dirname+'/../build');
const cars=require('../build/production.json'),bytes=fs.readFileSync('engine.wasm');
const w=new WebAssembly.Instance(new WebAssembly.Module(bytes)).exports;
const buf=w.memory.buffer;
const lane=new Float32Array(buf,w.track(),4096*13);
const a=new Float32Array(buf,w.states(),34);
const d=new Float32Array(buf,w.drive_data(),24);
const pow=new Float32Array(buf,w.power_data(),8);
const field=new Float32Array(buf,w.states(),8*34);
for(let i=0;i<lane.length;i+=13)lane[i+5]=9;
const round=(n,f=2)=>+n.toFixed(f);
const raw=[];
function step(id,gas,brake){
 for(let j=1;j<8;j++){field[34*j]=-900-j*200;field[34*j+16]=999;}
 return w.tick(gas,brake,0,0,id,0);
}
function start(id){
 w.reset(22000);
 a[0]=0;a[1]=0;
 for(let j=0;j<42;j++)step(id,0,1);
 return a[0];
}
function go(c){
 const id=c.id;
 const zero=start(id);
 assert(Math.abs(a[2])<.001);
 const sum=d[16]+d[17]+d[18]+d[19];
 const front=(d[16]+d[17])/sum;
 assert(Math.abs(front-c.front/100)<.003,'stationary load split');
 assert(Math.abs(sum/9.81-c.weight)<3,'static mass');
 assert.equal(w.catalogue_len(),8+cars.length);
 let max=0,peak=0,hp=0,prevGear=1,t60,t100,t160,quarter,step100;
 const gearEvents=[];
 const time=process.env.SHORT?24:153;
 for(let n=1;n<=time*120;n++){
  const speed=a[2]*3.6;
  step(id,1,0);
  const v=a[2]*3.6;
  assert(Number.isFinite(v));
  assert(a[0]>=zero);
  assert(pow[0]<=c.limiter+272 && pow[0]>=c.idle-.01);
  assert(pow[1]<=c.kW+.05);
  assert(pow[2]<=c.torqueNm+.05);
  assert.equal(d[3],0);
  if(c.drivetrain==='RWD')assert.equal(pow[4],0);
  max=Math.max(max,v);peak=Math.max(peak,pow[2]);hp=Math.max(hp,pow[1]);
  if(prevGear!==a[15]){gearEvents.push([a[15],round(v,1)]);prevGear=a[15];}
  const at=(to)=>(n-(v-to)/(v-speed))/120;
  if(!t60&&v>=96.56064)t60=at(96.56064);
  if(!t100&&v>=100){t100=at(100);step100=n;}
  if(!t160&&v>=160)t160=at(160);
  if(!quarter&&a[0]-zero>=402.336)quarter=n/120;
 }
 const measurements={id,topRpm:round(pow[0],0),governor:round(pow[7]),name:c.name,kg:round(sum/9.81,0),front:round(front*100,1),peakNm:round(peak),peakKw:round(hp),to60mph:round(t60),to100:round(t100),target100:c.zero100,to160:round(t160),quarter:round(quarter),top:round(max),nominalTop:c.topKmh,gearEvents};
 start(id);
 for(let n=0;n<step100;n++)step(id,1,0);
 const s0=a[0];
 for(let n=0;n<1000&&a[2]>.1;n++)step(id,0,1);
 measurements.stopFrom100=round(a[0]-s0);
 assert(measurements.stopFrom100>20 && measurements.stopFrom100<65);
 assert(a[2]<.2);
 assert(t100>2&&t100<12);
 assert(gearEvents.length<15,'hunting '+JSON.stringify(gearEvents.slice(-10)));
 console.log(id,measurements.to100+'/'+c.zero100+'s',measurements.top+'/'+c.topKmh+' km/h',measurements.topRpm+' rpm',measurements.governor,measurements.peakKw+' kW',measurements.peakNm+' Nm',measurements.stopFrom100+'m',gearEvents.map(q=>q.join('@')).join(' '));
 raw.push(measurements);
}
for(const c of cars)if(process.argv.length<3||process.argv.includes(String(c.id)))go(c);
if(!process.env.SHORT&&raw.length===cars.length)fs.writeFileSync('../docs/Bench.json',JSON.stringify(raw,null,2)+'\n');
