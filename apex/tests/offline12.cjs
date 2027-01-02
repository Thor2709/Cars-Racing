// Test only the two packaged files through Playwright interception, with external requests disabled. Run from apex with Playwright and Chromium.
'use strict';
const {chromium}=require('playwright'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const {pathToFileURL}=require('node:url');
(async()=>{
 const version=process.env.APEX_VERSION||'12 A';
 const chosen=Number(process.env.APEX_CAR||'1');
 const b=await chromium.launch({executablePath:'/usr/bin/chromium',args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-gpu-shader-disk-cache']});
 try {
  const cx=await b.newContext({offline:true,viewport:{width:920,height:540}}),p=await cx.newPage();
  const files=[],remote=[],errors=[];
  p.setDefaultTimeout(305000);
  p.on('request',r=>{if(r.url().startsWith('http://127.0.0.1:43721/'))files.push(new URL(r.url()).pathname.split('/').at(-1));else if(/^https?:/.test(r.url()))remote.push(r.url().slice(0,80))});
  p.on('pageerror',e=>{errors.push(e.message.slice(0,120));console.log('error',errors.at(-1))});
  await p.addInitScript(()=>{window.requestAnimationFrame=f=>{window.hold=f}});
  const url='http://127.0.0.1:43721/play.html';
  const parents=path.dirname(path.resolve(process.argv[2]||'build/play.html'));
  await cx.route('**/*',async r=>{
    const u=new URL(r.request().url());
    if(['blob:','data:'].includes(u.protocol))return r.continue();
    if(u.origin!=='http://127.0.0.1:43721'||!['/play.html','/vehicles.js'].includes(u.pathname))return r.abort();
    return r.fulfill({status:200,contentType:u.pathname.endsWith('html')?'text/html':'text/javascript',path:path.join(parents,u.pathname.slice(1))});
  });
  await p.goto(url+'?review&quick&stream',{waitUntil:'commit'});
  await p.waitForFunction(()=>document.querySelector('#load')?.hidden||document.querySelector('#load')?.textContent.includes('Unable to start'),null,{polling:310});
  const opened=await p.evaluate(()=>({title:document.title,cars:Object.keys(globalThis.__garage||{}).length,offline:!navigator.onLine,ready:!!globalThis.review&&document.querySelector('#load').hidden}));
  console.log('Opened',opened,files,remote,errors);
  assert(opened.title.includes(version)&&opened.cars===17&&opened.offline&&opened.ready);
  const result=await p.evaluate(async id=>{
   const r=review,w=r.w;
   r.select(id);await r.garageManager.ready(id);
   r.settings.set('preparation',1);r.settings.set('startingWear',90);r.settings.set('wind',2);r.settings.set('surface',2);
   r.prefs.laps=1;await r.race(true);
   const wear=new Float32Array(w.memory.buffer,w.corner_data(),w.corner_stride())[8];
   const start=r.mode;
   let ticks=0;
   for(;ticks<40500&&!r.state.every(q=>q[16]>0);ticks++)w.tick(0,0,0,1,id,0);
   r.position();
   return {start,id:r.chosen,grid:r.grid,wear,ticks,finishes:r.state.map(q=>+q[16].toFixed(3))};
  },chosen);
  console.log('Finished',result);
  assert.equal(result.id,chosen);assert.equal(result.start,'race');assert.equal(result.finishes.length,8);
  assert(result.finishes.every(s=>s>0)&&Math.abs(result.wear-.9)<.001);
  assert.deepEqual(files,['play.html','vehicles.js']);assert.deepEqual(remote,[]);assert.deepEqual(errors,[]);
  fs.writeFileSync(process.argv[3],JSON.stringify({version,mode:'Only play.html and vehicles.js via Playwright local responses. Network disabled before navigation. Managed browser blocks direct file URLs.',opened,result,files,remote,errors},null,1)+'\n');
  console.log('Two-file offline interception passed');
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
