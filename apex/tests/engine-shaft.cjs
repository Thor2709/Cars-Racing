// Node evaluation on the released acoustic binary, with pressure returns.
// Measure indicated work over integer cycles once thermally settled.
// The conversion to shaft output is a prior, NOT a power calibration.
const fs=require('node:fs'),assert=require('node:assert/strict');
const mod=new WebAssembly.Module(fs.readFileSync(process.argv[2]||"build/acoustics.wasm"));
const motors=fs.readFileSync('build/motor_spec.rs','utf8').match(/^\s*motor\(\d+,.+$/gm).map(s=>s.split('(')[1].split(',').slice(0,8).map(Number));
const real=fs.readFileSync(process.argv[3]||'build/packed/production.rs','utf8').split('Variant {').slice(1).map(x=>Object.fromEntries(Array.from(x.matchAll(/(\w+):\s*([\d.]+),/g),m=>[m[1],Number(m[2])])));
assert.equal(real.length,9);
const rows=['slot,rpm,load,boost,cr,displacement_cc,target_kw,target_nm,indicated_kw,friction_bar,shaft_kw,shaft_nm,delta_pct,low_loss_kw,high_loss_kw,measured_cycles,peak_bar,integrated_J,chemical_kW,thermal_eff,guards'];
for(let i=0;i<9;i++){
 const id=i+8,t=real[i], [n,bore,stroke,cr,rod,idle,cut,bar]=motors[id];
 assert.equal(idle,t.idle);assert.equal(cut,t.cut);
 const cc=n*Math.PI/4*bore*bore*stroke/1000;
 for(const [rpm,target] of [[t.onset,t.peak*t.onset*Math.PI/30000],[t.rated,t.kw]]){
  let e=new WebAssembly.Instance(mod).exports;
  assert.equal(e.audio_init(48000,id),512);
  let s=new Float32Array(e.memory.buffer,e.audio_meters(),32),p=new Float32Array(e.memory.buffer,e.audio_params(),48);
  p.set([id,rpm,1,bar>0?1:0,1,294,101325,0,1,0,0,1]);
  function loops(n){
   let frames=Math.round(n*120*48000/rpm);
   let peak=0;
   for(let j=0;j<frames;j+=17){
     e.audio_generate(Math.min(frames-j,17));peak=Math.max(peak,s[14]);
   }
   return [frames/48000,peak/1e5];
  }
  loops(24);const w=s[28],heat=s[29];
  let [time,pk]=loops(32);
  const rpmToKw=rpm*Math.PI/30000,demand=target/rpmToKw;
  const kw=(s[28]-w)/1000/time,chem=(s[29]-heat)/1000/time;
  const speed=2*stroke*rpm/60000; // m/s
  // Net indicated already includes the open pumping loop. Only add a
  // sensitivity allowance for rubbing and accessory losses. See report.
  const friction=.24+.033*speed+.002*speed*speed+.005*pk;
  const loss=friction*.1*cc*rpm/(120*1000);
  const shaft=kw-loss;
  assert.equal(s[23],0);
  rows.push([id,rpm,1,p[3],cr,cc,target,demand,kw,friction,shaft,shaft/rpmToKw,(shaft/target-1)*100,kw-.6*loss,kw-1.4*loss,32,pk,s[28]-w,chem,shaft/chem,s[23]].map(x=>+x.toFixed(5)).join(','));
 }
}
console.log(rows.join('\n'));
