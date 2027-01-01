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
 const stride=e.trace_stride();assert.equal(stride,8);
 const observed=view('trace_data',4*stride);
 const energy=view('energy_data',4*e.energy_stride());
 const field=new Uint8Array(e.memory.buffer,e.water_map(),W*N);
 const pixels=new Uint8Array(e.memory.buffer,e.surface_map(),W*N*4);
 assert.equal(e.trace_count(),0);
 const interp=(map,pitch,row,col,channel=0)=>{
   const i=Math.floor(row),j=Math.floor(col),a=row-i,b=col-j;
   if(j<0||j>=W-1)return 0;
   const read=(x,y)=>map[(((x+N)%N)*W+y)*pitch+channel]*(e.water_range_mm?e.water_range_mm():2)/255;
   return (1-b)*((1-a)*read(i,j)+a*read(i+1,j))+b*((1-a)*read(i,j+1)+a*read(i+1,j+1));
 };
 const errors=()=>({sum:0,peak:0,n:0}),original=errors(),live=errors(),frozen=errors(),equation=errors(),visible=errors();
 function log(x,delta){x.n++;x.sum+=Math.abs(delta);x.peak=Math.max(x.peak,Math.abs(delta))}
 let sampled=0,relief=0,paint=0,cleaned=0,gain=0,compound=0,T=0,loss=0,work=0,temperatures=0,recovered=0;
 const pressures=[],samples=[];
 for(let n=0;n<36000&&s[16]===0;n++){
    // Sample the display before the four wheels deposit for this tick.
    // Compare to continuously refreshed start-of-step contact positions
    // and, separately, the same texture held for 8 ticks in the browser.
    let fresh=n%8===0;
    if(fresh)e.surface_map();
    e.tick(0,0,0,1,m,0);
    for(let w=0;w<4;w++){
      const b=w*stride;
      const removed=observed[b],rubber=observed[b+1],heat=observed[b+3]-15;
      const x=observed[b+4],y=observed[b+5],base=observed[b+6],depth=z[8*w];
      if(n===2)pressures.push(+c[w*e.corner_stride()+1].toFixed(3));
      const initial=interp(field,1,x,y),now=interp(pixels,4,x,y);
      assert(Number.isFinite(removed+rubber+heat+x+y+base+initial+depth+now)&&removed>=0&&removed<1);
      assert(depth>=0&&depth<=base+.00001);
      log(original,initial-base);log(equation,base*(1-removed)-depth);log(frozen,initial-depth);
      log(visible,now-depth);
      if(fresh)log(live,now-depth);
      relief=Math.max(relief,z[w*8+3]);if(z[w*8+6]>.01)paint++;
      if(removed>.04)cleaned++;
      gain+=removed;
      compound=Math.max(compound,rubber);T=Math.max(T,heat);
      loss+=energy[8*w+7]/120;work+=energy[8*w+6]/120;
      if(energy[8*w+6]<0)recovered-=energy[8*w+6]/120;
      if(heat>.001)temperatures++;
      if(fresh&&n%120===0&&w===3)samples.push([n,s[0],x,y,initial,base,removed,depth,now,rubber,heat].map(v=>+v.toFixed(6)));
      sampled++;
    }
 }
 const report=q=>({n:q.n,mean:+(q.sum/q.n).toFixed(7),peak:+q.peak.toFixed(7)});
 const row={wet,front,rear,m,seconds:+s[16].toFixed(3),pressures,samples:sampled,paint,peakReliefPct:+(100*relief).toFixed(4),meanMapErrorMm:report(live).mean,peakErrorMm:report(live).peak,
  base:report(original),equation:report(equation),staticDisplay:report(frozen),refreshed:report(live),heldAt15Hz:report(visible),cells:e.trace_count(),cleaned,
  averageClearingPct:100*gain/sampled,peakRubberGPerM2:compound,peakTemperatureRiseK:T,warmed:temperatures,
  lossJ:loss,contactWorkJ:work,negativeWorkJ:recovered,
 };
 console.log(JSON.stringify(row));
 assert.equal(e.surface_epoch(),sampled/4);
 assert(s[16]>0&&relief<.10&&pressures.length===4);
 assert(report(original).peak<.065&&report(original).mean<.005);
 assert(report(equation).peak<.000001);
 assert(temperatures>0&&compound>0&&T>0);
 if(wet>0){
  assert(removedFraction(row)>0.01);
  assert(report(live).mean<report(frozen).mean);
 }else assert.equal(cleaned,0);
 row.trace=samples;out.push(row);
}
function removedFraction(r){return r.cleaned/r.samples}
test(0,0,0);test(.5,7,-10);test(1,0,0);
assert(out[1].pressures[0]>out[0].pressures[0]+6&&out[1].pressures[2]<out[0].pressures[2]-9);
if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(out,null,2)+'\n');
