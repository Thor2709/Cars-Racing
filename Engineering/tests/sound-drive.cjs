// Signal-chain test. Actual WASM throttle, wheels, brakes, shift logic and gas pulses.
// Vehicle dynamics / repeatable black-box comparison of the browser WASM.
// Run from the project with node tests/sound-drive.cjs [output directory].
// The 34, 24, 16 and 4-float memories retain the baseline public ABI.
'use strict';
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict');
const {createHash}=require('node:crypto');
const output=process.argv[2]||'dev/sound-drive';fs.mkdirSync(output,{recursive:true});
const root=path.resolve(__dirname,'../build');
const bytes=fs.readFileSync(path.join(root,'engine.wasm'));
const api=new WebAssembly.Instance(new WebAssembly.Module(bytes)).exports;
const count=api.catalogue_len(), hz=120;
const view=(method,width)=>new Float32Array(api.memory.buffer,api[method](),width);
const road=view('track',4096*13),field=view('states',34*8),a=field.subarray(0,34),d=view('drive_data',24);
const p=view('patch_data',16*4),air=view('aero_data',4),motor=view('power_data',8);
const details=api.corner_data?view('corner_data',4*api.corner_stride()):null;
const rig=fs.readFileSync(path.join(root,'packed/chassis.rs'),'utf8').split('\n').filter(l=>l.trim().startsWith('[')).map(x=>JSON.parse(x.trim().slice(0,-1)));
assert.equal(rig.length,count);
const roadSpec=JSON.parse(fs.readFileSync(path.join(root,'production.json')));
const scale=[1260,1450,1210,1520,1480,1340,1650,1500,...roadSpec.map(q=>q.weight)];
const ids=Array.from({length:count},(_,j)=>j),fronts=[.5,.5,.5,.5,.5,.5,.5,.5,...roadSpec.map(q=>q.front/100)];
const sum=arr=>arr.reduce((a,b)=>a+b,0),mean=arr=>sum(arr)/Math.max(1,arr.length);
const rnd=(q,n=4)=>{assert(Number.isFinite(q),'nonfinite '+q);return +q.toFixed(n)};
const ms=v=>v/3.6,abs=Math.abs, wheels=[0,1,2,3];
const surface={grade:0,bank:0,bump:0,width:9,kerb:0,line:0};
let id;
function step(gas=0,brake=0,steer=0){
 for(let j=1;j<8;j++){field[34*j]=-700-165*j;field[34*j+16]=999}
 api.tick(gas,brake,steer,0,id,0);
 assert(Number.isFinite(a[0]+a[1]+a[2]+a[3]+a[4]+a[5]+a[8]+a[9]+d[16]+d[19]));
}
function spin(v){a[2]=v; for(const k of wheels)a[26+k]=v/rig[id][3+k]}
function start(i,speed=0,aids=7,options={}){
 id=i;
 const {grade,bank,bump,width,kerb,line}={...surface,...options};
 // A surveyed section is about 1.04 m long. Use a 1 m synthetic grid,
 // away from any course-specific bank overrides and the finish line.
 for(let n=0;n<4096;n++){
  const h=bump&&Math.abs(n-118)<=2 ? bump*.5*(1+Math.cos((n-118)*Math.PI/2)):0;
  road.set([n,0,h+grade*(n-80),bank,0,width,0,0,0,kerb,kerb,line,0],n*13);
 }
 api.distance_laps(1,1);api.use_mixed(0);api.controls(1,1,0,1,options.bias||0,aids);api.reset(4096);api.control_device(1,0);
 if(api.track_conditions)api.track_conditions(options.wet||0,options.roadC??32,options.airC??20);
 a[0]=80;a[1]=options.y||0;
 for(let k=0;k<104;k++)step(0,0);
 a[0]=80;a[1]=options.y||0;a[3]=a[4]=a[5]=0;
 spin(speed);
 if(speed&&id>=8){
  const car=roadSpec[id-8];
  const gear=car.gears.findIndex(g=>speed*car.finalDrive*g*60/(2*Math.PI*rig[id][5]) < car.shift*.85);
  a[15]=gear===-1?car.gears.length:gear+1;
 }
}


const fs0=48000;
const wav=(out,l,r)=>{const b=Buffer.alloc(44+4*l.length);b.write('RIFF');b.writeUInt32LE(b.length-8,4);b.write("WAVEfmt ",8);b.writeUInt32LE(16,16);b.writeUInt16LE(1,20);b.writeUInt16LE(2,22);b.writeUInt32LE(fs0,24);b.writeUInt32LE(4*fs0,28);b.writeUInt16LE(4,32);b.writeUInt16LE(16,34);b.write('data',36);b.writeUInt32LE(b.length-44,40);for(let i=0;i<l.length;++i){b.writeInt16LE(Math.round(l[i]*32767),44+4*i);b.writeInt16LE(Math.round(r[i]*32767),46+4*i)}fs.writeFileSync(out,b)};
const audioBytes=fs.readFileSync(path.join(root,'acoustics.wasm'));
const player=new WebAssembly.Module(audioBytes);
const mps=100/3.6;
const finish=12;
const labels=['Boost','DJ','Wingo','Snot Rod','McQueen','Sally','Doc Hudson','The King',...roadSpec.map(q=>q.make+' '+q.name)];
let report=[];
for(let j=0;j<17;++j){
 start(j,0,7,{roadC:32,airC:20});
 const e=new WebAssembly.Instance(player).exports;
 assert.equal(e.audio_init(fs0,j),512);
 const u=new Float32Array(e.memory.buffer,e.audio_params(),112);
 const q=new Float32Array(e.memory.buffer,e.audio_meters(),32);
 const c=new Float32Array(api.memory.buffer,api.sound_frame(j),112);
 const aSec=6.5;
 const left=new Float32Array(finish*fs0),right=new Float32Array(finish*fs0);
 let peak=0,energy=0,work=0,brakeWork=0,ab=0,release=0,speed=0,seen=false,distance=0,braking=0,stop=0,control=0,tyrePeak=0,minLoad=1e6,sliding=0,loud=0;
 const frames=400,acc=[],file=String(j+1).padStart(2,"0");
 let audioStream;
 for(let i=0;i<finish*hz;++i){
   let time=i/hz;
   const pull=time>=.5&&time<aSec;
   step(pull?1:0,pull?0:1);
   api.sound_frame(j);
   assert.equal(c[0],j);u.set(c);u[8]=.86;u[9]=.92;u[11]=.90;
   const ptr=e.audio_generate(frames);
   if(!audioStream)audioStream=new Float32Array(e.memory.buffer,ptr,frames*2);
   assert.equal(audioStream.byteOffset,ptr);
   let portion=0;
   for(let k=0;k<frames;k++){
     let x=left[i*frames+k]=audioStream[2*k],y=right[i*frames+k]=audioStream[2*k+1];
     peak=Math.max(peak,abs(x),abs(y));
     portion+=(x*x+y*y)*.5;
   }
   const wheelPower=sum(wheels.map(w=>c[13+w*8]));
   const heat=sum(wheels.map(w=>details[api.corner_stride()*w+28]));
   for(let w=0;w<4;w++){
     const index=w*8+12, stride=w*api.corner_stride();
     const expected=Math.hypot(details[stride+16],details[stride+17]);
     if(p[w*16+8]>1){
       assert(Math.abs(c[index]-expected)<.0001);
       assert.equal(c[index+1],details[stride+2]);
     }
     assert.equal(c[index+2],Math.max(p[w*16+8],0));
     assert.equal(c[index+5],d[20+w]);
     minLoad=Math.min(minLoad,c[index+2]);
     sliding=Math.max(sliding,c[index]);
   }
   work+=wheelPower/hz; brakeWork+=heat/hz;
   energy+=portion;loud=Math.max(loud,Math.sqrt(portion/frames));
   tyrePeak=Math.max(tyrePeak,q[20],q[21]);
   control=Math.max(control,c[1]);speed=Math.max(speed,a[2]);
   if(time===aSec){braking=a[0];release=a[2];}
   if(time>=aSec&&braking&&a[2]<.5&&!seen){
      seen=true;stop=time-aSec;distance=a[0]-braking;
   }
   assert(q[23]===0&&q.every(Number.isFinite)&&c.every(Number.isFinite)&&peak<.97);
   acc.push([time,a[2]*3.6,a[15],c[1],q[22],c[2],c[3],c[4],wheelPower/1000,heat/1000,q[25],q[20],q[21],q[26],Math.sqrt(portion/frames),Math.max(c[17],c[25],c[33],c[41]),a[7],c[12],c[20],c[28],c[36]].map(v=>rnd(v,5)));
 }
 assert(peak>.03&&Number.isFinite(energy)&&seen&&brakeWork>1e5&&work>0&&stop>0);
 let metric={id:j,name:labels[j],seconds:finish,peak:rnd(peak),rms:rnd(Math.sqrt(energy/left.length)),fastest:rnd(speed*3.6),highestRPM:rnd(control),taps:rnd(q[26]),tyrePeak:rnd(tyrePeak),minLoad:rnd(minLoad),maxSlip:rnd(sliding),treadKJ:rnd(work/1000),brakeKJ:rnd(brakeWork/1000),startBrake:rnd(release*3.6),distance:rnd(distance),time:rnd(stop),guard:q[23]};
 console.log(j,metric.fastest,metric.time,metric.brakeKJ,metric.treadKJ,metric.peak);
 const basename=path.join(output,file);
 fs.writeFileSync(basename+'.csv','s,kph,gear,shaft_rpm,acoustic_rpm,pedal,boost,fire,tyre_kW,brake_kW,pitch_hz,tyre_L,tyre_R,ignitions,level,hottest_C,accel,slip_FL,slip_FR,slip_RL,slip_RR\n'+acc.map(x=>x.join(',')).join('\n')+'\n');
 wav(basename+'.wav',left,right);
 report.push(metric);
 fs.writeFileSync(path.join(output,'summary.json'),JSON.stringify({audio:createHash("sha256").update(audioBytes).digest("hex"),engine:createHash("sha256").update(bytes).digest("hex"),procedure:"Dry generated straight, 32 C pavement and 20 C air. Brake 0.5 s, full throttle 6 s then full ABS braking for 5.5 s. Distance from first brake step to 0.5 m/s. Starting speeds vary. 120 Hz controller packets, 48 kHz audio.",results:report},null,1)+'\n');
}
