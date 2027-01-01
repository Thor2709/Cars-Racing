// Render deterministic browser samples and check all seven HUD pages.
'use strict';
const path=require("node:path"),fs=require("node:fs"),http=require('node:http'),assert=require('node:assert/strict');
const {chromium}=require('playwright');
const dir=path.resolve(process.argv[2]||'Hosted'),out=path.resolve(process.argv[3]||'dev/wet');
const checkpoint=process.argv[4]||'07';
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
 const page=await b.newPage({viewport:{width:1040,height:650}});
 page.setDefaultTimeout(450000);
 page.on("pageerror",e=>{errors.push(String(e));console.error(e)});
 page.on("console",m=>{if(m.type()==='error'){errors.push(m.text());console.error(m.text().slice(0,2400))}});
 page.on("request",req=>{if(active&&/^https?:/.test(req.url()))later.push(req.url())});
 const grab=async(name)=>{
  if(errors.length)throw Error(errors[0].slice(-600));
  await page.screenshot({path:path.join(out,checkpoint+'-'+name+'.jpg'),quality:94,timeout:180000});
  console.log('Captured',name);
 };
 await page.addInitScript(()=>{window.requestAnimationFrame=fn=>{window.captureFrame=fn}});
 await page.goto("http://127.0.0.1:"+server.address().port+"/?review&quick&stream",{waitUntil:'commit'});
 await page.waitForFunction(()=>document.querySelector('#load')?.hidden||/could not load|Unable to start|failed|not defined/i.test(document.querySelector('#load')?.innerText||''),null,{polling:505});
 const msg=await page.evaluate(()=>[document.querySelector('#load').hidden,document.querySelector('#load').innerText,window.__apexDownload?.files]);
 assert(msg[0],msg[1]);console.log('Upfront',msg[2],'blocks, disconnecting');
 active=true;await page.context().setOffline(true);
 const setup=async (surface,car,hour)=>{
   return await page.evaluate(async({surface,car,hour})=>{
    const r=review;
    await r.garageManager.ready(car);
    r.select(car);
    r.settings.set('time',hour);
    const button=document.querySelector('#surface');
    for(let i=0;i<3&&r.prefs.surface!==surface;i++)button.click();
    r.position();r.render();
    return [r.prefs.surface,button.textContent,r.hour,r.chosen];
   },{surface,car,hour});
 };
 if(!process.argv.includes('--race')){
 let val=await setup(0,15,0);assert.deepEqual(val,[0,'Dry',0,15]);await grab('dry');
 val=await setup(2,15,0);assert.deepEqual(val,[2,'Wet',0,15]);await grab('wet');
 val=await setup(1,15,1);assert.deepEqual(val,[1,'Damp',1,15]);await grab('evening');
 await page.evaluate(()=>{review.settings.show(0)});
 await grab('surface');}else{await page.evaluate(async()=>{await review.garageManager.ready(15);review.select(15);review.settings.show(0);})}
 await page.evaluate(()=>{
  document.querySelector('#closePrefs').click();
  review.settings.set("surface",2);
  review.settings.set("frontKpa",10);
  review.settings.set("rearKpa",-10);
  review.settings.set("telemetry",true);
  review.settings.set("channel",2);
  review.settings.set("time",1);
  document.getElementById('mixed').click();
 });
 await page.evaluate(async()=>{
    await review.race(true);

 });
 assert.equal(await page.evaluate(()=>review.mode),'race');
 const render=await page.evaluate(()=>{
   const r=review;
   const now=performance.now(),draw=r.renderer.render;
   try{
     r.renderer.render=()=>{};
     for(let t=1;t<15&&r.count>0;t++)r.step(now+t*250);
   }finally{r.renderer.render=draw}
   let time=r.time; const s=r.state[0],w=r.w;
   for(let i=0;i<1166;i++){
      time=w.tick(0,0,0,1,r.chosen,0);
      if(i>900&&i%2===0)r.camera.pose(r.cam,s,r.frame(s[0],s[1]),r.chosen,r.view,1/60,r.prefs,false,0,r.fleet[r.chosen]);
   }
   r.speed=time;r.high=false;r.hud();r.position();
   const info=r.renderer.info;info.autoReset=false;info.reset();r.render();
   const gl=r.renderer.getContext(),wd=gl.drawingBufferWidth,ht=gl.drawingBufferHeight;
   const pix=new Uint8Array(wd*ht*4);
   gl.readPixels(0,0,wd,ht,gl.RGBA,gl.UNSIGNED_BYTE,pix);
   let samples=0,total=0,square=0,valid=0;
   for(let j=0;j<pix.length;j+=92){
     const l=(pix[j]+2*pix[j+1]+pix[j+2])/4;
     samples++;total+=l;square+=l*l;valid+=+(pix[j+3]>0);
   }
   const stdev=Math.sqrt(Math.max(0,square/samples-(total/samples)**2));
   return {count:r.count,time,speed:s[2],pos:r.cam.position.toArray(),calls:info.render.calls,triangles:info.render.triangles,screen:[wd,ht],stdev,valid,samples,error:gl.getError(),lost:gl.isContextLost()};
 });
 console.log('Draw',JSON.stringify(render));
 await grab("running");
 assert(!render.lost&&render.stdev>8&&render.triangles>10000&&render.error===0);
 let channels=await page.evaluate(()=>{
    const r=review,w=r.w,head=document.querySelector('#wheelPage'),cells=()=>Array.from(document.querySelectorAll('#tyres div'),e=>e.innerText);
    const was=performance.now.bind(performance);
    const readings=[];
    let elapsed=was();
    Object.defineProperty(performance,'now',{configurable:true,value:()=>elapsed});
    for(let i=0;i<7;i++){
       elapsed+=305;r.hud();readings.push([head.textContent,cells()]);head.click();
    }
    delete performance.now;
    r.settings.show(0);
    const menu=key=>document.getElementById('opt-'+key);
    const locked=menu('surface').disabled;
    document.getElementById('prefTabs').children[1].click();
    const fixed=menu('frontKpa').disabled&&menu('rearKpa').disabled;
    document.querySelector('#closePrefs').click();
    const pressure=new Float32Array(w.memory.buffer,w.corner_data(),w.corner_stride()*4);
    const wet=new Float32Array(w.memory.buffer,w.surface_data(),32);
    return {readings,locked,fixed,kpa:[pressure[1],pressure[2*w.corner_stride()+1]],mm:wet[0],conditions:r.prefs.surface};
 });
 console.log(JSON.stringify(channels));
 assert.equal(channels.conditions,2);
 assert(channels.locked&&channels.fixed&&channels.mm>.25&&channels.kpa[0]-channels.kpa[1]>10);
 assert.equal(new Set(channels.readings.map(v=>v[0])).size,7);
 assert(channels.readings.every(([,w])=>w.length===4&&w.every(s=>/[0-9]/.test(s)&&!(/NaN|undefined/.test(s)))));
 assert.deepEqual(errors,[]);assert.deepEqual(later,[]);
 fs.writeFileSync(path.join(out,checkpoint+'-report.json'),JSON.stringify({channels,render,errors,later},null,1)+'\n');
 }finally{await b.close();server.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
