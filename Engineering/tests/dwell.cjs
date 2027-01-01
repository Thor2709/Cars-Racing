// Sine with dwell stability test from 80 km/h. Pass an output .json file.
'use strict';
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict');
const {createHash}=require('node:crypto');
const output=process.argv[2];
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
 if(options.flat&&api.test_surface){
  api.test_surface(options.left??1,options.right??1,options.divide??0,options.line??0);
 }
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



// Inspired by 49 CFR 571.126 S5, S7.6, S7.9 and S7.11. This is NOT a
// compliance test. Use the game body state at 120 Hz, default tyres,
// automatic gear selection, no real driver, burnish or tyre conditioning,
// the virtual flat pad and a nominal 15.2:1 steering ratio. No yaw or
// lateral motion is prescribed. Raw records allow separate re-analysis.
const rad=Math.PI/180,ratio=15.2,omega=2*Math.PI*.7,period=1/.7;
const clamp=(v,lo,hi)=>Math.min(hi,Math.max(lo,v));
function axis(j,degrees){
 const lock=clamp(Math.atan(rig[j][0]/4.38),.43,.61);
 const target=rad*degrees/(ratio*lock);
 let f=target;
 for(let n=0;n<8;n++)f-=(f*(.61+.39*f*f)-target)/(.61+1.17*f*f);
 assert(Math.abs(f)<=1);
 return f
}
// Cascade three Butterworth biquads in both directions. Reflect the
// endpoints. A six-pole pass repeated backwards gives 12 poles overall.
function filter(signal,fc){
 const k=Math.tan(Math.PI*fc/hz),pad=90;
 let x=[...signal.slice(1,pad+1).reverse(),...signal,...signal.slice(-pad-1,-1).reverse()];
 for(let pass=0;pass<2;pass++){
  for(let m=0;m<3;m++){
   const q=1/(2*Math.cos((2*m+1)*Math.PI/12));
   const c=1/(1+k/q+k*k),b=k*k*c,a1=2*(k*k-1)*c,a2=(1-k/q+k*k)*c;
   let x1=x[0],x2=x1,y1=x1,y2=y1;
   x=x.map(v=>{let y=b*(v+2*x1+x2)-a1*y1-a2*y2;x2=x1;x1=v;y2=y1;y1=y;return y});
  }
  x.reverse();
 }
 return x.slice(pad,-pad)
}
function calibrate(j,sign){
 start(j,ms(80),7,{flat:true,width:130});
 let gas=.09,vMax=0,vMin=100,ctrl=0,ay=[],sa=[],stopped=false;
 for(let k=0;k<7*hz;k++){
  const angle=13.5*(k+1)/hz;
  const e=ms(80)-a[2];ctrl=clamp(ctrl+.55*e/hz,-.07,.70);
  gas=clamp(.09+ctrl+.46*e,0,.85);
  step(gas,0,axis(j,sign*angle));
  ay.push(sign*a[8]/9.81);sa.push(sign*a[6]/rad*ratio);
  vMin=Math.min(vMin,a[2]*3.6);vMax=Math.max(vMax,a[2]*3.6);
  if(ay.at(-1)>=.5){stopped=true;break}
 }
 assert(stopped,'did not achieve 0.5 g in ramp');
 const avg=mean(ay),theta=mean(sa);
 let slope=sum(ay.map((v,k)=>(v-avg)*(sa[k]-theta)))/sum(sa.map(v=>(v-theta)**2));
 return {sign,A:rnd(theta+(.3-avg)/slope,1),vMin:rnd(vMin,3),vMax:rnd(vMax,3),n:ay.length}
}
const pre=1.5,cos0=period+.5;
const stamp=(v,k)=>v[k];
const timeAt=i=>i/hz-pre;
function at(a,t){
 let n=(t+pre)*hz,k=Math.floor(n);
 assert(k>=0&&k+1<a.length);
 return a[k]+(n-k)*(a[k+1]-a[k]);
}
function cross(series,from,to,value,sign){
 for(let t=Math.ceil((pre+from)*hz);t+1<series.length&&timeAt(t)<=to;t++){
  if(sign*(series[t]-value)<=0&&sign*(series[t+1]-value)>0)
   return timeAt(t)+(value-series[t])/(series[t+1]-series[t])/hz;
 }
 throw Error('no crossing '+[from,to,value,sign]);
}
function sweep(j,sign,amp,A,aids){
 start(j,ms(80),aids,{flat:true,width:130});
 let wheel=[],accel=[],yaw=[],pos=[],slip=[],vel=[],effort=[];
 // The 1.5 s straight lead-in balances just the small rolling losses.
 let gas=.09,ctrl=0;
 for(let k=-pre*hz;k<=(cos0+3.2)*hz;k++){
  const s=k/hz;
  const z=clamp(s-clamp(s-.75*period,0,.5),0,period);
  let angle=sign*amp*Math.sin(omega*z);
  const e=ms(80)-a[2];ctrl=clamp(ctrl+.55*e/hz,-.07,.7);
  gas=s>=0?0:clamp(.09+ctrl+.46*e,0,.85);
  step(gas,0,axis(j,angle));
  wheel.push(sign*a[6]/rad*ratio);accel.push(sign*a[8]);yaw.push(sign*a[5]/rad);
  pos.push(sign*a[1]);slip.push(sign*Math.atan2(a[3],Math.max(1,a[2]))/rad);
  vel.push(3.6*Math.hypot(a[2],a[3]));effort.push(api.vector_data?view('vector_data',8)[6]:0);
 }
 const zero=(x,f)=>{let d=filter(x,f);let base=mean(d.slice(hz*.36|0,hz*1.36|0));return d.map(y=>y-base)};
 const u=zero(wheel,10),g=zero(accel,6),r=zero(yaw,6);
 const bos=cross(u,-.05,.4,5,1),reverse=cross(u,.45,1,0,-1);
 const cos=cross(u,cos0-.13,cos0+.13,0,1);
 let peak=0,when=0;
 for(let i=Math.floor((pre+reverse)*hz);i<r.length-1;i++){
  if(r[i]<-1&&r[i]<r[i-1]&&r[i]<=r[i+1]){peak=-r[i];when=timeAt(i);break}
 }
 // Interpolate at BOS and BOS+1.07, integrate twice by trapezoids.
 let disp=0,v=0;
 for(let t=bos;t<bos+1.07;){
  let t1=Math.min(t+1/hz,bos+1.07),dt=t1-t;
  let v1=v+.5*dt*(at(g,t)+at(g,t1));disp+=.5*dt*(v+v1);v=v1;t=t1;
 }
 const p1=peak?Math.abs(at(r,cos+1))/peak:Infinity,p2=peak?Math.abs(at(r,cos+1.75))/peak:Infinity;
 const meet=peak>0&&p1<=.35&&p2<=.20;
 const target=amp>=5*A-1e-6;
 const pos107=at(pos,bos+1.07)-at(pos,bos);
 const metrics={id:j,sign,aids,amp,A,bos,reverse,cos,when,peak,yaw1:at(r,cos+1),yaw175:at(r,cos+1.75),p1,p2,disp,pos107,target,meet,response:!target||disp>=1.83,startKmh:at(vel,0),slip:Math.max(...slip.map(Math.abs)),vFinal:vel.at(-1)};
 for(let k in metrics)if(typeof metrics[k]==='number')metrics[k]=Number.isFinite(metrics[k])?rnd(metrics[k],6):null;
 if(sign===1&&(amp>=269.9||Math.abs(amp-5*A)<.0001||!meet))metrics.trace=wheel.map((w,i)=>[timeAt(i),w,yaw[i],accel[i],r[i],g[i],pos[i],slip[i],vel[i],effort[i]].map(x=>rnd(x,5)));
 return metrics
}
const select=process.argv[3]&&process.argv[3]!=='all'?process.argv[3].split(',').map(Number):ids;
const groups=[],mode=process.argv[4]||'full';
for(let j of select){
 const cal=[1,-1,1,-1,1,-1].map(s=>calibrate(j,s));
 let A=rnd(mean(cal.map(t=>t.A)),1);assert(A>5&&A<75);
 let max=Math.min(300,Math.max(6.5*A,270)),amps=[];
 for(let n=3;n<=13&&n*A*.5<max-.005;n++)amps.push(rnd(n*A*.5,2));
 amps.push(rnd(max,2));
 if(mode==='quick')amps=amps.filter(a=>a===amps.at(-1)||abs(a-5*A)<.01);
 let seq=amps.flatMap(a=>[1,-1].flatMap(sign=>[7,3].map(aids=>sweep(j,sign,a,A,aids))));
 let active=seq.filter(t=>t.aids===7);
 console.log(j,A,active.length,active.filter(t=>t.meet&&t.response).length,active.filter(t=>!t.meet).length,active.filter(t=>!t.response).length,rnd(Math.max(...active.map(t=>t.slip)),2),rnd(Math.max(...seq.map(t=>t.slip)),2));
 groups.push({id:j,A,cal,amps,seq});
}
const channels='time_s steering_deg yaw_dps ay_mps2 filteredYaw_dps filteredAy_mps2 position_m beta_deg speed_kph brakeCorrection'.split(' ');
fs.writeFileSync(output,JSON.stringify({hz,ratio,channels,mode,sha256:createHash('sha256').update(bytes).digest('hex'),groups})+'\n');
