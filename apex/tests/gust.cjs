// Repeatable straight-road open-loop gusts on the released WASM.
// Gust durations and speeds after Garje Mohankumar & Sawanth, 2022,
// Table 3.2 (Chalmers). We use smooth ramps, a coasting car and no
// driver steering, so this is not a replication of the driving clinic.
'use strict';
const path=require('node:path'),fs=require('node:fs'),assert=require('node:assert/strict');
const {createHash}=require('node:crypto');
const folder=path.resolve(__dirname,'../build');
const bytes=fs.readFileSync(path.join(folder,'engine.wasm'));
const w=new WebAssembly.Instance(new WebAssembly.Module(bytes)).exports;
const chassis=fs.readFileSync(path.join(folder,'packed/chassis.rs'),'utf8').split('\n').filter(l=>l.trim().startsWith('[')).map(x=>JSON.parse(x.trim().slice(0,-1)));
const cars=JSON.parse(fs.readFileSync(path.join(folder,'production.json')));
const view=(fn,len)=>new Float32Array(w.memory.buffer,w[fn](),len);
const road=view('track',13*4096),grid=view('states',34*8),state=grid.subarray(0,34);
const flow=view('flow_data',8),wind=view('wind_data',12);
for(let i=0;i<4096;i++)road.set([i,0,0,0,0,15,0,0,0,0,0,0,0],i*13);
const round=v=>{assert(Number.isFinite(v));return +v.toFixed(7)};
const pulse=u=>0.5-0.5*Math.cos(Math.PI*Math.max(0,Math.min(1,u)));
function gust(t,shape){
 if(t>=1.6||t<0)return 0;
 if(shape===3)return 5*pulse(Math.min(t,1.6-t)/0.3);
 const up=shape===1?0.5:0.7;
 return 5*(pulse(t/up)-2*pulse((t-up)/(1.6-2*up))+pulse((t-1.6+up)/up));
}
const results=[],curves={},out=process.argv[2]||'Gust.json';
function test(id,v,shape,sign){
 const speed=v/3.6;
 w.wind_mode(0);w.use_mixed(0);w.distance_laps(1,1);w.controls(1,1,0,1,0,0);
 w.reset(4096);w.control_device(1,0);w.test_surface(1,1,0,0);
 state[0]=128;state[1]=0;state[2]=speed;
 for(let j=0;j<4;j++)state[26+j]=speed/chassis[id][j+3];
 if(id>=8){
  const spec=cars[id-8];const gear=spec.gears.findIndex(g=>speed*spec.finalDrive*g*60/(2*Math.PI*chassis[id][5])<0.87*spec.shift);
  state[15]=gear<0?spec.gears.length:gear+1;
 }
 for(let j=1;j<8;j++){grid[34*j]=-420-200*j;grid[34*j+16]=1;}
 let max=Array(12).fill(0),trace=[],elapsed=0,t0=0,s0=0,ridget=0,delay=0;
 for(let k=-36;k<=312;k++){
  let t=k/120;const imposed=sign*gust(t,shape);
  w.wind_vector(0,imposed);
  if(k===0)s0=state[2];
  w.tick(0,0,0,0,id,0);
  const deg=180/Math.PI;
  const x=[state[1],state[4]*deg,state[5]*deg,state[8],state[9]*deg,flow[0],flow[1],wind[6],wind[1]-wind[2],wind[5],flow[3]*deg,state[6]];
  for(let q=0;q<x.length;q++)max[q]=Math.max(max[q],Math.abs(x[q]));
  if(k%3===0&&k>=-12&&sign===1)trace.push([t,state[2]*3.6,imposed,wind[2],...x].map(round));
  if(k===192){elapsed=state[1];t0=state[2];}
  if(k>0&&Math.abs(imposed)>2.5)ridget ||= t;
  if(k>0&&Math.abs(wind[2])>2.5)delay ||= t;
 }
 const row={id,v,shape,sign,atGust:round(s0*3.6),exitSpeed:round(t0*3.6),exit:round(elapsed),drift:round(state[1]),delay:round(delay-ridget)};
 ['lane','heading','yawRate','ay','roll','fy','mz','mx','lag','drag','aeroyaw','steering'].forEach((s,i)=>row[s]=round(max[i]));
 results.push(row);
 if(trace.length&&(v===160||id===15||id===16))curves[id+'-'+v+'-'+shape]=trace;
 assert.ok(row.steering<0.000001&&row.heading<20&&row.lane<10,JSON.stringify(row));
 return row;
}
let loose=0,slope=0,signError=0;const calm=[];
const list=process.argv[3]?process.argv[3].split(',').map(Number):Array.from({length:17},(_,i)=>i);
for(const id of list){
 for(const v of [120,160,200]){
  const noWind=test(id,v,3,0);
  calm.push(results.pop());
  assert.ok(Math.abs(noWind.drift)<0.0015&&noWind.fy<1,JSON.stringify(noWind));
  for(const shape of [1,2,3]){
   const a=test(id,v,shape,1),b=test(id,v,shape,-1);
   assert.ok(a.fy>0&&b.fy>0&&a.delay>0&&b.delay>0);
   if(shape===3)assert.ok(a.drift>0&&b.drift<0);
   signError=Math.max(signError,Math.abs(a.drift+b.drift));
   loose=Math.max(loose,a.lane,b.lane);
   slope=Math.max(slope,a.yawRate,b.yawRate);
  }
 }
 console.log(id,results.length,round(loose),round(slope),round(signError));
}
assert.ok(signError<0.001,'mirrored gust result differs by more than 1 mm');
fs.writeFileSync(out,JSON.stringify({sha:createHash('sha256').update(bytes).digest('hex'),loose,slope,signError,results,calm,
 channels:'elapsed speedKmh gust delayed lane heading yawRate ay roll fy mz mx lag drag aeroyaw steering'.split(' '),curves})+'\n');
