// Render deterministic browser samples and check the fifteen HUD pages.
'use strict';
const path=require("node:path"),fs=require("node:fs"),http=require('node:http'),assert=require('node:assert/strict');
const {chromium}=require('playwright');
const dir=path.resolve(process.argv[2]||'Hosted'),out=path.resolve(process.argv[3]||'dev/wet');
const checkpoint=process.argv[4]||'12';
fs.mkdirSync(out,{recursive:true});
const issues=[],later=[],log=[],errors=[];
let active=false;
const server=http.createServer((req,res)=>{
 const name=new URL(req.url,"http://127.0.0.1").pathname;
 const base=path.resolve(dir,'.'+(name==='/'?'/index.html':name));
 if(!base.startsWith(dir+'/')||!fs.existsSync(base)){res.writeHead(404);res.end();return}
 const type=({'.html':'text/html','.js':'text/javascript','.json':'application/json','.webp':'image/webp','.jpg':'image/jpeg','.txt':'text/plain'})[path.extname(base)]||'application/octet-stream';
 res.writeHead(200,{'Content-Type':type,'Content-Length':fs.statSync(base).size,'Cache-Control':'no-store'});
 if(req.method==='HEAD')res.end();else fs.createReadStream(base).pipe(res);
});
(async()=>{
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({executablePath:'/usr/bin/chromium',args:['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-dev-shm-usage']});
 try{
 const W=+(process.env.W||1280),H=+(process.env.H||720);
 const page=await b.newPage({viewport:{width:W,height:H}});
 page.setDefaultTimeout(420000);
 const start=Date.now();
 const note=(...msg)=>console.log(((Date.now()-start)/1000).toFixed(2),...msg);
 page.on("pageerror",e=>{errors.push(String(e));console.error(e)});
 page.on("console",m=>{if(m.type()==='error'||/GL_INVALID|INVALID_VALUE|CONTEXT_LOST/.test(m.text())){errors.push(m.text());console.error(m.text().slice(0,990))}});
 page.on("request",req=>{if(active&&/^https?:/.test(req.url()))later.push(req.url())});
 await page.addInitScript(()=>{window.requestAnimationFrame=fn=>window.frameFn=fn});
 await page.goto("http://127.0.0.1:"+server.address().port+"/?review&quick&stream",{waitUntil:'commit'});
 await page.waitForFunction(()=>document.querySelector('#load')?.hidden||/could not load|Unable to start|failed|not defined/i.test(document.querySelector('#load')?.innerText||''),null,{polling:601});
 const msg=await page.evaluate(()=>[document.querySelector('#load').hidden,document.querySelector('#load').innerText,window.__apexDownload?.files]);
 assert(msg[0],msg[1]);
 active=true;await page.context().setOffline(true);
 note('Ready, offline',msg[2]); 
 const record=async(id,surface,hour=1,frames=[535,1020,1470],wind=2)=>{
    const meta=await page.evaluate(async({id,surface,hour,wind})=>{
      const r=review;
      await r.garageManager.ready(id);r.select(id);
      r.settings.set("surface",surface);r.settings.set('time',hour);
      r.settings.set('telemetry',true);r.settings.set('wind',wind);
      r.settings.set('preparation',1);r.settings.set('startingWear',90);r.prefs.laps=1;await r.race(true);
      return [r.mode,r.grid,r.prefs.angle,document.title,r.w.surface_epoch(),r.w.trace_count()];
    },{id,surface,hour,wind});
    note("Race",meta);assert.equal(meta[0],"race");assert.equal(meta[4],0);assert.equal(meta[5],0);
    for(const [k,n]of frames.entries()){
     const channel=[12,14,13,2,1][k%5];
     const report=await page.evaluate(async({frame,channel})=>{
       const r=review,w=r.w;
       // Step the same game for a deterministic exposure. Deliberately
       // decouple the virtual race from the speed of the test renderer.
       const steps=w.surface_epoch();
       for(let i=steps;i<frame;i++)w.tick(0,0,0,1,r.chosen,0);
       r.speed=w.surface_epoch()/120;
       r.settings.set('channel',channel);
       r.dt=r.time;
       r.position();r.hud();
       r.driveHUD.update(r.prefs,r.chosen,r.time,true,0,0);
       const c=r.renderer.info;
       c.autoReset=false;c.reset();r.render();
       const a=Array.from(r.state[0].slice(0,16));
       const recording=Array.from(new Float32Array(w.memory.buffer,w.trace_data(),32));
       const energy=Array.from(new Float32Array(w.memory.buffer,w.energy_data(),32));
       return {channel,frame,initialWear:r.prefs.startingWear,actualWear:new Float32Array(w.memory.buffer,w.corner_data(),w.corner_stride())[8],thermal:Array.from(new Float32Array(w.memory.buffer,w.thermal_data(),4*w.thermal_stride())),wind:Array.from(new Float32Array(w.memory.buffer,w.wind_data(),12)),steps:w.surface_epoch(),view:r.view,time:r.time,cells:w.trace_count(),draws:c.render.calls,triangles:c.render.triangles,
        a,recording,energy,wheel:document.querySelector('#wheelPage').textContent,
        lights:document.querySelector("#center").innerText,overlap:document.querySelector('#carTelemetry').getBoundingClientRect().bottom-document.querySelector('#dash').getBoundingClientRect().top,
        label:document.querySelector('#tyres').innerText};
     },{frame:n,channel});
     if(id===15){
       const clocks=await page.evaluate(()=>[review.w.valve_cycles(0,0,0),review.w.valve_cycles(0,0,1)]);
       assert.equal(clocks[0],Math.ceil(n*500/120));assert.equal(clocks[1],Math.ceil(n*100/120));
       report.clocks=clocks;
     }
     const dest=path.join(out,checkpoint+"-"+id+"-"+surface+"-"+n+".jpg");
     await page.screenshot({path:dest,quality:95,timeout:420000});
     note(report.frame,report.wheel,Math.round(3.6*report.a[2]),report.cells,report.draws,report.triangles);
     assert(report.initialWear===90&&report.actualWear>=0.899);assert(report.cells>0&&report.steps===n);
     assert(report.recording.every(Number.isFinite)&&report.energy.every(Number.isFinite));
     assert(report.label.includes(channel===11?'Wind':'FL'));assert(report.wind.every(Number.isFinite));if(wind)assert(Math.hypot(...report.wind.slice(0,2))>1);assert.equal(report.lights,'');note('overlap',report.overlap);
     log.push({id,surface,hour,...report});
     if(errors.length||later.length)throw Error('Rendering failure or late request');
    }
    const pages=await page.evaluate(()=>{
      const r=review;return Array.from({length:15},(_,v)=>{
       r.settings.set('channel',v);r.driveHUD.update(r.prefs,r.chosen,r.time,true,0,0);
       return [document.querySelector('#wheelPage').textContent,document.querySelector('#tyres').innerText]
      });
    });
    assert.equal(new Set(pages.map(x=>x[0])).size,15);note('wheel pages',pages.map(x=>x[0]));
    assert(pages.every(([k,t])=>(k==="Airflow"?t.includes("Wind")&&(t.includes('Load')||t.includes('Lift')):t.includes("FL")&&t.includes('RR'))&&!/NaN|undefined/.test(t)));
    log.push({pages});fs.writeFileSync(path.join(out,checkpoint+'-report.json'),JSON.stringify({log,errors,later},null,2)+'\n');await page.evaluate(()=>review.home())
 };
 const list=JSON.parse(process.env.RUNS||"[[15,2,1,[512,1057,1587]]]");
 for(const spec of list)await record(...spec);
 fs.writeFileSync(path.join(out,checkpoint+'-report.json'),JSON.stringify({log,errors,later},null,2)+'\n');
 assert.equal(errors.length,0);assert.equal(later.length,0);
 }finally{await b.close();server.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
