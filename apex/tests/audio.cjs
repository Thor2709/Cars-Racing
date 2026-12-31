// Render original Web Audio motor effects with virtual audio hardware.
const {chromium}=require("playwright"),assert=require('node:assert/strict'),path=require('node:path');
const script=require("../build/node_modules/esbuild").buildSync({bundle:true,write:false,format:"iife",globalName:"motors",entryPoints:[path.resolve(__dirname,'../build/engine-sound.js')]}).outputFiles[0].text;
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME||"/usr/bin/chromium",args:["--no-sandbox","--disable-dev-shm-usage"]});
 try{
   const p=await browser.newPage();p.on("pageerror",e=>{throw e;});
   await p.addScriptTag({content:script});
   const result=await p.evaluate(async()=>{
     const sampleRate=44100;
     const ctx=new OfflineAudioContext({numberOfChannels:2,length:sampleRate*5,sampleRate});
     const bank=motors.engineSound(ctx);
     const grid=Array.from({length:8},(_,i)=>i);
     const arr=n=>grid.map(()=>new Float32Array(n));
     const state=arr(34),drives=arr(24),power=arr(8),patches=arr(64);
     const prefs={volume:89,motor:96,rivals:71,tyres:96};
     const update=(id,t)=>{
       grid.forEach((_,i)=>{
         grid[i]=(id+i)%15;
         const s=state[i];s[0]=20+11*i;s[1]=i%2?3:0;s[2]=t===0?5:37;s[17]=t===0?.21:.75;
         power[i][0]=t===0?1100:4144;
         drives[i][0]=t===0?.15:.94;
         drives[i][4]=t===1?.13:0;
         for(let w=0;w<4;w++){
           const k=w*16;
           patches[i][k+4]=t===2?.21:.01;
           patches[i][k+8]=2511;
           patches[i][k+14]=t===2?3:0;
         }
       });
       bank.update(true,prefs,grid,state,drives,power,patches,0);
     };
     update(0,0);
     for(let n=1;n<=45;n++){
       ctx.suspend(n/10).then(()=>{
         if(n===45)bank.mute();else update(Math.floor(n/3),n%3);
         return ctx.resume();
       });
     }
     const samples=await ctx.startRendering();
     return [0,1].map(i=>{
       const a=samples.getChannelData(i);
       let peak=0,mute=0;
       const energy=new Array(15).fill(0);
       for(let j=0;j<a.length;j++){
          if(!Number.isFinite(a[j]))throw Error("Non-finite sample");
          peak=Math.max(peak,Math.abs(a[j]));
          if(j>sampleRate*4.91)mute=Math.max(mute,Math.abs(a[j]));
          const ix=Math.floor(j/(.3*sampleRate));
          if(ix<15)energy[ix]+=a[j]*a[j];
       }
       return {peak,mute,rms:energy.map(s=>Math.sqrt(s/(sampleRate*.3)))};
     });
   });
   for(const v of result){
      console.log("Peak",v.peak,"muted",v.mute,"lowest RMS",Math.min(...v.rms));
      assert(v.peak<.99&&v.mute<.0001&&Math.min(...v.rms)>.01);
   }
   console.log("AUDIO_OK");
 }finally{await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
