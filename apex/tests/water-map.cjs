// Verify that the race shader and all 4 wheels agree on film depth.
'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'../build');
const {L,road}=JSON.parse(fs.readFileSync(path.join(root,'circuit.json')));
const e=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync(path.join(root,'engine.wasm')))).exports;
const view=(method,size)=>new Float32Array(e.memory.buffer,e[method](),size);
view('track',13*4096).set(road.flat());
const s=view('states',34),c=view('corner_data',4*e.corner_stride()),z=view('surface_data',32);
const m=15,rig=fs.readFileSync(path.join(root,'packed/chassis.rs'),'utf8').split('\n').filter(l=>l.trim().startsWith('[')).map(x=>JSON.parse(x.trim().slice(0,-1)))[m];
const frac=JSON.parse(fs.readFileSync(path.join(root,'production.json')))[m-8].front/100;
const out=[];
const test=(wet,front,rear)=>{
 e.use_mixed(1);e.distance_laps(1,.93);e.reset(L);e.track_conditions(wet,15,13);e.pressure_setup(front,rear);
 const W=e.water_pitch(),N=4096;
 const field=new Uint8Array(e.memory.buffer,e.water_map(),W*N);
 const read=(i,j)=>field[((i+N)%N)*W+Math.min(W-1,Math.max(0,j))]/127.5;
 const interp=(x,y)=>{
  const u=x*N/L,v=(y/20+.5)*(W-1),i=Math.floor(u),j=Math.floor(v),a=u-i,b=v-j;
  return (1-b)*((1-a)*read(i,j)+a*read(i+1,j))+b*((1-a)*read(i,j+1)+a*read(i+1,j+1));
 };
 let samples=0,relief=0,err=0,peak=0,count=0,paint=0;
 const pressures=[];
 for(let n=0;n<32000&&s[16]===0;n++){
  const [station,lane,v,side,heading]=s;
  const section=road[(Math.floor(station*N/L)+N)%N];
  const sin=Math.sin(heading),cos=Math.cos(heading);
  e.tick(0,0,0,1,m,0);
  for(let w=0;w<4;w++){
   if(n===2)pressures.push(+c[w*e.corner_stride()+1].toFixed(3));
   let x=(1-frac-(w<2?0:1))*rig[0],y=(w%2?1:-1)*.5*rig[1+(w>>1)];
   const px=station+(x*cos-y*sin)/Math.max(1-section[4]*lane,.64);
   const py=lane+(x*sin+y*cos)/Math.sqrt(1+section[3]**2);
   let sampled=interp(px,py),delta=Math.abs(sampled-z[w*8]);
   assert(Number.isFinite(delta));err+=delta;peak=Math.max(peak,delta);samples++;
   if(z[w*8+6]>.01)paint++;
   if(z[w*8+3]>=.10)count++;relief=Math.max(relief,z[w*8+3]);
  }
 }
 let lo=255,hi=0;for(const v of field){lo=Math.min(lo,v);hi=Math.max(hi,v)}
 // The relief is continuous. A shallow film can relieve a small
 // fraction of load. Here it must stay below ten percent.
 assert.equal(count,0);assert(s[16]>0);assert(pressures.length===4);assert(peak<.065 && err/samples<.005);
 const row={wet,front,rear,m,seconds:+s[16].toFixed(3),pressures,samples,paint,peakReliefPct:+(100*relief).toFixed(4),maxMm:+(hi/127.5).toFixed(4),minMm:+(lo/127.5).toFixed(4),meanMapErrorMm:+(err/samples).toFixed(6),peakErrorMm:+peak.toFixed(6)};
 console.log(JSON.stringify(row));out.push(row);
};
test(0,0,0);test(.5,7,-10);test(1,0,0);
assert(out[1].pressures[0]>out[0].pressures[0]+6 && out[1].pressures[2]<out[0].pressures[2]-9);
if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(out,null,2)+'\n');
