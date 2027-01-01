// Original procedural sound effects. One cycle covers two crank revolutions.
// The cylinder count and relative pulse weights determine the firing harmonics.
// These are synthesis profiles, not sampled engine recordings.
const profiles=[
 // cylinders, idle, redline, pulse width, bank offset, induction, turbo
 [4,1030,7740,.35,.06,1.2,1], [4,920,6960,.38,.03,.82,1],
 [4,950,8460,.32,.09,1.35,1],[8,900,7680,.57,.64,1.07,0],
 [8,1120,9060,.49,.5,1.3,0],[6,860,7680,.35,.21,1.18,0],
 [6,725,5100,.59,.17,.8,0],[8,1020,8220,.54,.57,1.16,0],
 [4,850,6650,.34,.055,.98,1],[6,875,6850,.4,.17,1.16,1],
 [6,760,6200,.52,.08,1.09,0],[8,815,6500,.56,.65,1.17,0],
 [8,790,7350,.47,.55,1.33,0],[8,760,7050,.49,.5,1.03,1],
 [6,680,5100,.6,.07,.71,1],
 [5,720,6500,.443,.042,1.013,1],[8,650,6500,.599,.67,1.139,0],
];
const clamp=(v,max=1)=>Math.max(0,Math.min(max,v));
export function cycle(ctx,id,pipe){
 const [count,,,width,unequal]=profiles[id];
 const r=new Float32Array(59),s=new Float32Array(59);
 const bank=count===8?[1,-1,-1,1,-1,1,1,-1]:[1,-1,1,-1,1,-1];
 for(let h=1;h<r.length;h++){
   const k=h/count;
   for(let j=0;j<count;j++){
     const jitter=.016*Math.sin((j+1)*5.02+id*1.3);
     const phase=2*Math.PI*k*(j+jitter+bank[j]*unequal*.124*pipe);
     const size=(1+.058*Math.cos(j*2.37+id*.35)+bank[j]*unequal*.41*pipe);
     const roll=1/(1+(k*width)**2);
     const amp=size*roll*(.55+.45*Math.sin(k*.68+.9)**2);
     r[h]+=amp*Math.cos(phase);
     s[h]-=amp*Math.sin(phase);
   }
 }
 return ctx.createPeriodicWave(r,s);
}
function noise(ctx){
 const buffer=ctx.createBuffer(1,ctx.sampleRate*2,ctx.sampleRate);
 const values=buffer.getChannelData(0);
 let seed=157865;
 for(let j=0;j<values.length;j++){
   seed=(Math.imul(seed,1664525)+1013904223)>>>0;
   values[j]=seed/2147483648-1;
 }
 return buffer;
}
export function engineSound(ctx=new AudioContext({latencyHint:"interactive"})){
 const master=ctx.createGain(),limit=ctx.createDynamicsCompressor();
 master.gain.value=0;
 limit.threshold.value=-10;limit.knee.value=8;limit.ratio.value=6;
 limit.attack.value=.004;limit.release.value=.15;
 master.connect(limit).connect(ctx.destination);
 const shared=noise(ctx),waves=new Map();
 function line(type,q,random=false){
    const src=random?ctx.createBufferSource():ctx.createOscillator();
    if(random){src.buffer=shared;src.loop=true;}
    const gain=ctx.createGain(),filter=ctx.createBiquadFilter(),pan=ctx.createStereoPanner();
    gain.gain.value=0;
    filter.type=type;filter.Q.value=q;
    src.connect(filter).connect(gain).connect(pan).connect(master);
    if(random)src.start(0,(offset+=.173)%1.9);else src.start();
    return {src,gain:gain.gain,pan:pan.pan,cut:filter.frequency};
 }
 let offset=0;
 const engine=Array.from({length:8},()=>({...line("lowpass",.72),id:-1,last:null}));
 const duct={...line("bandpass",1.09),id:-1};
 const air=line("bandpass",.7,true),rolling=line("lowpass",.6,true),compressor=line("bandpass",3,true);
 const tyre=[line("bandpass",4,true),line("bandpass",4.6,true)];
 const tread=[line("bandpass",.71,true),line("bandpass",.69,true)];
 const tinkle=line("lowpass",.98,true),coarse=line("bandpass",.79,true);
 const target=(param,x,t=.036)=>param.setTargetAtTime(x,ctx.currentTime,t);
 function install(m,id,pipe=1){
   if(m.id===id)return;
   m.id=id;
   const k=id*2+(pipe===1?0:1);
   if(!waves.has(k))waves.set(k,cycle(ctx,id,pipe));
   m.src.setPeriodicWave(waves.get(k));
 }
 let pops=0,previousShift=0,now=ctx.currentTime;
 function mute(){
   target(master.gain,0,.018);
   for(const m of engine)m.last=null;
 }
 function update(enabled,prefs,grid,state,drives,power,patches,view){
   if(!enabled){mute();return;}
   const t=ctx.currentTime,dt=t-now;now=t;
   const v=state[0],d=drives[0],id=grid[0],me=profiles[id];
   const speed=Math.abs(v[2]),wind=clamp(speed/69,1.35),road=clamp(speed/24);
   const rear=view===4?-1:1;
   target(master.gain,prefs.volume*.009,.043);
   let rpm=me[1];
   for(let i=0;i<8;i++){
     const slot=engine[i],car=grid[i],s=state[i],m=drives[i],p=profiles[car];
     if(!p||s[16]){target(slot.gain,0);continue;}
     let ds=s[0]-v[0];
     ds-=Math.round(ds/4259)*4259;
     const dx=s[1]-v[1],dist=Math.hypot(ds,dx,2.6);
     if(i&&(dist>98||prefs.rivals===0)){target(slot.gain,0);slot.last=null;continue;}
     install(slot,car);
     const radial=slot.last!=null&&dt>.001&&dt<.12?(dist-slot.last)/dt:0;
     const doppler=346/(346+Math.max(-74,Math.min(74,radial)));
     slot.last=dist;
     const mot=car<8?s[17]*p[2]:power[i][0];
     const rate=Math.max(p[1],mot)*(1+.004*Math.sin((6.2+i*.2)*t+.75*i));
     const cut=m[4]>.02?.46:1;
     const pedal=m[0]*cut,load=.52+.48*pedal;
     const shade=i?clamp(1.19-dist/120):1;
     const rel=i?Math.min(.48,2.9/dist)*prefs.rivals*.01:1;
     const f=rate/120;
     target(slot.src.frequency,f*doppler,.021);
     target(slot.cut,(180+rate*.101+pedal*1150)*shade+(view===2?0:70));
     target(slot.gain,.36*rel*cut*load*shade*(i?1:prefs.motor/100));
     target(slot.pan,i?Math.max(-.95,Math.min(.95,dx/dist*rear)):0);
     if(!i)rpm=rate;
   }
   install(duct,id,-1);
   const gas=d[0],flow=gas*clamp((rpm-me[1])/3000),mtr=prefs.motor/100;
   target(duct.src.frequency,rpm/120,.023);
   target(duct.cut,490+rpm*.173);
   target(duct.gain,mtr*(.021+.24*gas)*me[5]*(view===2?1.12:1));
   target(air.cut,230+630*wind);
   target(air.gain,.172*wind*wind);
   target(rolling.cut,171+427*wind);
   target(rolling.gain,.107*road);
   target(compressor.cut,1700+3200*flow);
   target(compressor.gain,mtr*me[6]*flow*.058);
   const wheels=patches[0];
   let dirt=0;
   for(let side=0;side<2;side++){
     let drag=0,elev=0,level=0;
     for(let j=side;j<4;j+=2){
       const k=j*16;
       const contact=clamp(wheels[k+8]/2800);
       const slip=Math.hypot(wheels[k+4],.7*wheels[k+5]);
       drag+=clamp((slip-.063)*5)*contact;
       level+=wheels[k+12];
       elev+=Math.min(1,(wheels[k+14]===3?.7:0)+.12*Math.abs(wheels[k+1]))*contact;
       if(wheels[k+14]===1||wheels[k+14]===2)dirt+=contact*.25;
     }
     const width=side?.69:-.69;
     const sideGain=prefs.tyres*.01;
     target(tyre[side].pan,width);target(tread[side].pan,width);
     target(tyre[side].cut,1110+160*level-117*drag+50*Math.sin(32*t+side));
     target(tyre[side].gain,sideGain*drag*.151*clamp(speed*.22),.045);
     target(tread[side].cut,92+speed*1.82);
     target(tread[side].gain,sideGain*elev*.29*road,.011);
   }
   target(coarse.gain,prefs.tyres*.00139*dirt*road);
   target(coarse.cut,810+speed*13);
   pops*=Math.exp(-clamp(dt)*21);
   if(d[4]>previousShift&&gas>.6&&speed>8)pops=id===14?.034:.116;
   previousShift=d[4];
   target(tinkle.cut,330+rpm*.055);
   target(tinkle.gain,(pops+clamp(d[3])*gas*.072)*mtr,.012);
 }
 return {ctx,update,mute};
}
