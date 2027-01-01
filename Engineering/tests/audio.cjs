// Verify browser-side synthesis with the real driving binary and actual
// Web Audio output. No speaker, microphone or fetched sound is needed.
const fs=require("node:fs"),path=require("node:path"),http=require("node:http"),{createHash}=require('node:crypto');
const {chromium}=require("playwright"),assert=require("node:assert/strict");
const build=path.resolve(__dirname,"../build");
const esbuild=require(path.join(build,"node_modules","esbuild"));
const hash=n=>createHash("sha256").update(fs.readFileSync(path.join(build,n))).digest('hex');
const script=esbuild.buildSync({bundle:true,write:false,format:"iife",globalName:"motors",minify:true,loader:{".wasm":"binary"},entryPoints:[path.join(build,'engine-sound.js')]}).outputFiles[0].text;
const packed=esbuild.buildSync({bundle:true,write:false,format:"iife",globalName:"data",minify:true,loader:{".wasm":"binary"},stdin:{contents:'export {default as car} from "./engine.wasm";export {default as track} from "./circuit.json"',resolveDir:build}}).outputFiles[0].text;
const doc='<meta charset=utf-8><title>Engine bench</title><link rel="icon" href="data:,"><script>'+script+'\n'+packed+'</script>';
const base=path.resolve(process.argv[2]||"dev/sound");fs.mkdirSync(base,{recursive:true});
const file=path.join(base,"standalone.html");fs.writeFileSync(file,doc);
const srv=http.createServer((req,res)=>{if(req.url!=='/'){res.writeHead(204);return res.end()}res.writeHead(200,{'Content-Type':'text/html'});res.end(doc)});
(async()=>{
 await new Promise(r=>srv.listen(0,"127.0.0.1",r));
 const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/chromium',args:['--no-sandbox','--mute-audio','--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required']});
 let reports=[];
 try{
  for(const [format,hz,forced] of [['web',48000,false],['web',44100,false],['web',48000,true]]){
   const context=await b.newContext(),page=await context.newPage(),errors=[],network=[];
   page.on('pageerror',e=>errors.push(e.message));
   page.on('console',m=>{if(m.type()==='error')errors.push([m.text().slice(0,220),m.location().url?.slice(0,130)])});
   await page.goto('http://127.0.0.1:'+srv.address().port+'/');
   await context.setOffline(true);
   page.on("request",r=>{if(/^https?:/.test(r.url()))network.push(r.url())});
   const result=await page.evaluate(async({hz,forced,all})=>{
    const e=(await WebAssembly.instantiate(data.car)).instance.exports;
    new Float32Array(e.memory.buffer,e.track(),data.track.road.length*13).set(data.track.road.flat());
    const err=[],ac=new AudioContext({sampleRate:hz,latencyHint:'interactive'});
    await ac.resume();
    const ctx=ac,original=AudioNode.prototype.connect,probe=ctx.createAnalyser();
    probe.fftSize=2048;
    AudioNode.prototype.connect=function(target,...args){
     if(target===ctx.destination&&this!==probe){
      original.call(this,probe);original.call(probe,target);return target;
     }
     return original.call(this,target,...args);
    };
    if(forced)Object.defineProperty(ac,'audioWorklet',{value:null});
    const bank=motors.engineSound(ac,e,x=>err.push(String(x)));
    const wait=ms=>new Promise(r=>setTimeout(r,ms));
    const timeout=(p,name)=>Promise.race([p,wait(7500).then(()=>{throw Error(name+' timed out '+JSON.stringify(err))})]);
    const route=await timeout(bank.ready,'Audio boot');
    if(route==='failed')throw Error(JSON.stringify(err));
    const samples=new Float32Array(probe.fftSize);
    function read(){
     probe.getFloatTimeDomainData(samples);let sq=0,peak=0;
     for(let v of samples){sq+=v*v;peak=Math.max(peak,Math.abs(v))}
     return [Math.sqrt(sq/samples.length),peak];
    }
    const prefs={motor:94,tyres:86,rivals:77,volume:87};
    let ids=all?Array.from({length:17},(_,i)=>i):[16,14,4],cars=[];
    for(const id of ids){
     e.reset(data.track.L);
     if(e.mixed_grid)e.mixed_grid(1);
     for(let k=0;k<420;k++)e.tick(1,0,0,1,id,0);
     bank.update(true,prefs,id,id===16?6:0);
     await wait(242);
     const r=await timeout(bank.status(),'status'),f=r.parameters,diagnostics=r.meters;
     let a=read();
     if(a[0]<.0001){await wait(300);a=read()}
     if(f[0]!==id||!f.every(Number.isFinite)||!diagnostics.every(Number.isFinite))throw Error('Unexpected frame '+f.slice(0,5));
     cars.push({id,model:f[0],shaft_rpm:f[1],throttle:f[2],pedal:f[4],mps:f[7],room:f[10],hot:Math.max(f[17],f[25],f[33],f[41]),work:[f[13],f[21],f[29],f[37]],loads:[f[14],f[22],f[30],f[38]],rival:f.slice(48,56),rms:a[0],peak:a[1],blocks:r.blocks,meter_rpm:diagnostics[22],guards:diagnostics[23],ignitions:diagnostics[26]});
    }
    const pinned=(await timeout(bank.status(),'last')).parameters;
    const single=Array.from(pinned);
    single[0]=15;single[1]=4300;single[2]=.72;single[3]=.69;single[4]=1;
    single[7]=33;single[8]=single[9]=single[44]=0;single[11]=.89;
    async function test(frame){bank.control(frame);await wait(345);return read()}
    const silent=await test(single);
    const rival=single.slice();rival[44]=1;rival.splice(48,8,16,4850,.97,1,.5,5,0,0);
    const traffic=await test(rival);
    const slide=single.slice();slide[9]=1;
    for(let i=0;i<4;i++)slide.splice(12+8*i,8,3.4,8660,3400,.98,0,78,0,0);
    const squeal=await test(slide);
    for(let i=0;i<4;i++)slide[14+8*i]=0;
    const lift=await test(slide);
    const motor=single.slice();motor[8]=1;const engine=await test(motor);
    bank.mute();await wait(530);const zero=read(),status=await timeout(bank.status(),'mute');
    await ac.close();
    return {hz,actual:ctx.sampleRate,forced,route,cars,silent,traffic,squeal,lift,engine,zero,paused:status.paused,err};
   },{hz,forced,all:!forced});
   result.format=format;result.errors=errors;result.late=network;
   console.log(format,hz,result.route,'min rms',Math.min(...result.cars.map(c=>c.rms)),'max peak',Math.max(...result.cars.map(c=>c.peak)),'silence, traffic, squeal, lift, motor, mute',...['silent','traffic','squeal','lift','engine','zero'].map(k=>Number(result[k][0].toFixed(5))),errors.slice(0,1));
   reports.push(result);
   fs.writeFileSync(path.join(base,'audio.json'),JSON.stringify({engine:hash('engine.wasm'),audio:hash('acoustics.wasm'),reports},null,1)+'\n');
   assert.equal(errors.length+network.length+result.err.length,0);
   assert.equal(result.route,forced?'compatibility':'worklet');
   assert.equal(result.actual,hz);assert(result.paused);
   assert(result.cars.every(c=>c.rms>.0002&&c.peak<.99&&c.model===c.id&&c.guards===0&&c.ignitions>0&&c.loads.some(x=>x>100)));
   assert(result.silent[1]<.0002&&result.traffic[0]>.0002&&result.squeal[0]>.01&&result.lift[0]<result.squeal[0]*.25&&result.engine[0]>.003&&result.zero[1]<.0001);
   await context.close();
  }
  console.log("AUDIO_OK")
 }finally{await b.close();srv.close();}
})().catch(e=>{console.error(e);process.exitCode=1;srv.close()});
