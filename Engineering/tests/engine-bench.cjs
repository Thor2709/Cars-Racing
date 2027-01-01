// node tests/engine-bench.cjs build/acoustics.wasm stage/p1 [48000] [0,1,2...]
const fs=require("node:fs"),{performance}=require("node:perf_hooks"),assert=require("node:assert/strict");
const wasm=process.argv[2]||'build/acoustics.wasm',dir=process.argv[3]||'stage/output',fs0=+(process.argv[4]||48000),frames=128;
const cars=(process.argv[5]||Array.from({length:17},(_,i)=>i).join(',')).split(',').map(Number);
fs.mkdirSync(dir,{recursive:true});
const read=file=>fs.readFileSync(file),mod=new WebAssembly.Module(read(wasm));
const specs=read("build/motor_spec.rs").toString().match(/^\s*motor\(\d+,.+$/gm).map(line=>line.split('(')[1].split(',').slice(0,8).map(Number));
const wav=(out,l,r)=>{const b=Buffer.alloc(44+4*l.length);b.write('RIFF');b.writeUInt32LE(b.length-8,4);b.write("WAVEfmt ",8);b.writeUInt32LE(16,16);b.writeUInt16LE(1,20);b.writeUInt16LE(2,22);b.writeUInt32LE(fs0,24);b.writeUInt32LE(4*fs0,28);b.writeUInt16LE(4,32);b.writeUInt16LE(16,34);b.write('data',36);b.writeUInt32LE(b.length-44,40);for(let i=0;i<l.length;++i){b.writeInt16LE(Math.round(l[i]*32767),44+4*i);b.writeInt16LE(Math.round(r[i]*32767),46+4*i)}fs.writeFileSync(out,b)};
const m=(x,a,b)=>Math.max(0,Math.min(1,(x-a)/(b-a)));
function run(id,kind,duration){
 const e=new WebAssembly.Instance(mod).exports;
 assert.equal(e.audio_init(fs0,id),512);assert.equal(e.audio_generate(0),0);assert.equal(e.audio_generate(513),0);
 const buf=e.memory.buffer,u=new Float32Array(buf,e.audio_params(),48),meter=new Float32Array(buf,e.audio_meters(),32);
 const [n,bore,stroke,cr,rod,idle,red,bar]=specs[id];
 const total=Math.round(duration*fs0),l=new Float32Array(total),r=new Float32Array(total),ft=[],rows=["s,rpm,throttle,fire,boost,kph,crank,vol_l,pressure_bar,K,MAP_bar,exh_bar,left,right,inlet,metal,tread0,tread1,guard,peak_input,tread_Hz,events,J,fuel_J,rms,peak"];
 const base=dir+'/'+String(id+1).padStart(2,'0')+'-'+kind;
 let a=null,sum=0,max=0,mx=0,g=0,num=0,hot=0;
 for(let i=0;i<total;i+=frames){
  let t=i/fs0,rpm=3000,pedal=.80,fire=1,speed=0,slip=0,force=0,load=3400,wet=0,wear=0;
  const tyre=kind.startsWith("rub");
  if(kind==="sweep"){
    let pull=m(t,.66,2.91),next=m(t,3.03,4.33);
    rpm=idle+65*Math.sin(t*11)*(1-pull)+(.935*red-idle)*pull-.304*red*m(t,2.91,3.03)+.207*red*next-(.838*red-idle)*m(t,4.33,duration+.12);
    pedal=m(t,.57,.72)*(1-m(t,2.87,2.923)+m(t,3.00,3.094)-m(t,4.26,4.37));
    fire=t>2.90&&t<3.012||t>4.37&&rpm>idle*1.62?0:1;
  }else if(tyre){
    speed=29;slip=.15+2.91*(m(t,.45,1.56)-m(t,2.20,2.98)+m(t,3.17,3.55)-m(t,4.5,4.9));
    force=slip*3850;wet=(kind==='rubwet'?1:0);wear=(kind==='rubworn'?0.65:0);
    if(kind==='rubair')load=0;
    if(kind==='rubzero')force=0;
    if(kind==='rubpark')speed=0;
  }else if(kind==="cut")fire=t<1?1:0;
  else if(kind==="idle"){rpm=idle;pedal=0}
  else if(kind==="full"){rpm=red*.9;pedal=1}
  u.set([id,rpm,pedal,pedal*m(rpm,idle,3200),fire,294,101325,speed,tyre?0:.85,tyre?.85:0,0,.94]);
  for(let w=0;w<4;++w)u.set([slip*(1-.015*w),force,load,Math.min(1,slip*.67),wear,65,wet,0],12+8*w);
  const count=Math.min(frames,total-i),start=performance.now(),ptr=e.audio_generate(count),ms=performance.now()-start;
  assert.equal(buf,e.memory.buffer);if(!a)a=new Float32Array(buf,ptr,frames*2);assert.equal(ptr,a.byteOffset);
  if(i>fs0*.2)ft.push(ms);
  let power=0,pk=0;
  for(let j=0;j<count;j++){
    const x=l[i+j]=a[2*j],y=r[i+j]=a[2*j+1];power+=.5*(x*x+y*y);pk=Math.max(pk,Math.abs(x),Math.abs(y));
    if(Math.max(Math.abs(x),Math.abs(y))>.93)hot++;
  }
  assert.ok(Number.isFinite(power)&&pk<=.961&&meter.every(Number.isFinite));
  rows.push([t,meter[22],pedal,fire,u[3],speed*3.6,meter[0],meter[1]*1000,meter[2]*1e-5,meter[3],meter[8]*1e-5,meter[9]*1e-5,...meter.slice(16,22),meter[23],meter[24],meter[25],meter[26],meter[28],meter[29],Math.sqrt(power/count),pk].map(x=>+x.toFixed(5)).join(','));
  sum+=power;max=Math.max(max,pk);mx=Math.max(mx,meter[24]);g=Math.max(g,meter[23]);num=meter[26];
 }
 ft.sort((a,b)=>a-b);
 const pct=v=>ft[Math.floor(ft.length*v)]*fs0/(frames*10);
 let info={id,kind,fs:fs0,duration,n,idle,red,peak:max,input:mx,rms:Math.sqrt(sum/total),guard:g,events:num,hot,median_pct:pct(.5),p95_pct:pct(.95),p99_pct:pct(.99)};
 console.log(id,kind,...Object.values(info).slice(7).map(x=>+x.toFixed(4)));
 wav(base+'.wav',l,r);fs.writeFileSync(base+'.csv',rows.join('\n')+'\n');return info;
}
let report=[];
for(let id of cars)for(let [kind,len] of [['steady',2],['sweep',5.7],['idle',1.5],['full',1.5]])report.push(run(id,kind,len));
if(cars.includes(8))for(let k of ['rub','rubwet','rubworn','rubzero','rubair','rubpark','cut'])report.push(run(8,k,k=='cut'?2:5.1));
fs.writeFileSync(dir+'/bench.json',JSON.stringify(report,null,2)+'\n');
