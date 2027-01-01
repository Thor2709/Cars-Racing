// Capture 720 crank degrees after 25 cycles. Fixed 3000 rpm, 80% pedal.
// The audio path is identical to the real-time one, including both returns.
const fs=require("node:fs"),assert=require("node:assert/strict");
const path=process.argv[2]||'build/acoustics.wasm',dir=process.argv[3]||'data/cycle';
const mod=new WebAssembly.Module(fs.readFileSync(path));
fs.mkdirSync(dir,{recursive:true});
for(let id=0;id<17;id++){
 const e=new WebAssembly.Instance(mod).exports;
 assert.equal(e.audio_init(48000,id),512);
 const u=new Float32Array(e.memory.buffer,e.audio_params(),48),s=new Float32Array(e.memory.buffer,e.audio_meters(),32);
 u.set([id,3000,.8,.8,1,294,101325,0,.85,0,0,.94]);
 for(let i=0;i<375;i++)e.audio_generate(128);
 const f=s[26];
 let a=['deg,litres,bar,K,grams,fresh_g,exhaust_gs,heat_kW,plenum_bar,bank_bar,bank_K,intake_gs,all_exhaust_gs,work_kW,peak_bar,inlet_gs'];
 for(let i=0;i<960;i++){
  e.audio_generate(2);
  const scales=[1,1e3,1e-5,1,1e3,1e3,1e3,.001,1e-5,1e-5,1,1e3,1e3,.001,1e-5,1e3];
  a.push(Array.from(s.slice(0,16),(v,j)=>+(v*scales[j]).toFixed(5)).join(','));
 }
 assert.equal(s[23],0);
 assert.ok(s[26]-f>=4&&s[26]-f<=8);
 fs.writeFileSync(dir+'/'+String(id+1).padStart(2,'0')+'.csv',a.join('\n')+'\n');
}
