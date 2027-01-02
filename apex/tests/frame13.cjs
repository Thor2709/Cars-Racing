// Compare two builds with a fixed camera, simulation tick and pixel budget.
// Run with NODE_PATH pointing at build/node_modules. Supply dist and an empty
// report directory. Uses Chromium's GPU unless SWIFT=1 is explicitly requested.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http');
const assert=require('node:assert/strict');
const {chromium}=require('playwright');
const root=path.resolve(process.argv[2]),out=path.resolve(process.argv[3]);
const width=+(process.env.W||960),height=+(process.env.H||540);
const frames=+(process.env.FRAMES||5),id=+(process.env.CAR||8);
const profiles=(process.env.PROFILES||'low,high').split(',');
const server=http.createServer((req,res)=>{
 const key=new URL(req.url,'http://localhost').pathname;
 const name=path.resolve(root,'.'+(key==='/'?'/index.html':key));
 if(!name.startsWith(root+path.sep)||!fs.statSync(name,{throwIfNoEntry:false})?.isFile()){
  res.writeHead(404).end();return;
 }
 const mime={'.html':'text/html','.js':'text/javascript','.json':'application/json','.webp':'image/webp','.jpg':'image/jpeg'};
 res.writeHead(200,{'Content-Type':mime[path.extname(name)]||'application/octet-stream','Content-Length':fs.statSync(name).size});
 if(req.method==='HEAD')res.end();else fs.createReadStream(name).pipe(res);
});
(async()=>{
 assert(frames>=1&&profiles.every(v=>['low','high','wet','night','grid','cockpit','far'].includes(v)));
 fs.mkdirSync(out,{recursive:true});
 await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
 const args=['--disable-dev-shm-usage','--disable-gpu-shader-disk-cache'];
 if(process.env.SWIFT==='1')args.push('--enable-unsafe-swiftshader','--use-angle=swiftshader');
 const browser=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/chromium',args});
 try{
  const p=await browser.newPage({viewport:{width,height},deviceScaleFactor:1});
  const errors=[];p.on('pageerror',e=>{errors.push(e.message);console.error(e.message)});
  p.on('console',m=>{if(m.type()==='error'){errors.push(m.text().slice(0,300));console.error(errors.at(-1))}});
  await p.addInitScript(()=>{window.requestAnimationFrame=f=>{window.heldFrame=f}});
  await p.goto('http://127.0.0.1:'+server.address().port+'/?review&quick&stream',{waitUntil:'commit'});
  await p.waitForFunction(()=>document.querySelector('#load')?.hidden||/unable to start|could not load/i.test(document.querySelector('#load')?.innerText),null,{polling:300,timeout:300000});
  const device=await p.evaluate(async id=>{
    const r=window.review;
    if(!r)throw Error(document.querySelector('#load').innerText);
    r.select(id);await r.garageManager.ready(id);
    const renderer=r.renderer,gl=renderer.getContext(),ext=gl.getExtension('WEBGL_debug_renderer_info');
    r.prefs.render=100;
    renderer.info.autoReset=false;
    const orig=renderer.renderBufferDirect;
    let stats;
    const owners=new WeakMap();
    // Use Three's own counters so instance counts, material groups and
    // draw ranges are charged exactly once, including offscreen passes.
    renderer.renderBufferDirect=function(camera,scene,geometry,material,object,group){
      const c=this.info.render;
      const calls=c.calls,tri=c.triangles;
      orig.call(this,camera,scene,geometry,material,object,group);
      if(!stats||c.calls===calls)return;
      const car=owners.get(object);
      const label=car===undefined?'world':car===r.chosen?'player':'traffic';
      const pass=camera===r.cam?'main':material.isMeshDepthMaterial||material.isMeshDistanceMaterial?'shadow':camera.isPerspectiveCamera?'probe':camera.isOrthographicCamera?'ortho':'other';
      const bucket=pass+' '+label;
      const name=label==='world'?(object.name||object.parent?.name||material.name||material.type):material.name;
      for(const [dict,key] of [[stats.total,'all'],[stats.pass,bucket],[stats.detail,bucket+' '+name]]){
        const q=dict[key]??={calls:0,triangles:0};
        q.calls+=c.calls-calls;q.triangles+=c.triangles-tri;
      }
    };
    const pixel=new Uint8Array(4);
    window.prepare=async profile=>{
      if(r.mode==='race')r.home();
      r.settings.set('surface',profile==='wet'?2:0);
      r.hour=profile==='night'?2:0;
      r.high=profile!=='low';
      await r.race(true);
      if(r.mode!=='race')throw Error('Race failed');
      r.view=profile==='cockpit'?6:0;
      for(const c of r.fleet)if(c)c.root.traverse(o=>owners.set(o,c.id));
      const n=profile==='grid'?0:profile==='far'?7300:920;
      for(let i=0;i<n;i++)r.w.tick(0,0,0,1,id,0);
      r.speed=n/120;
      return {grid:r.grid,profile,view:r.view,tick:n,position:Array.from(r.state[0].slice(0,3)),size:[gl.drawingBufferWidth,gl.drawingBufferHeight]};
    };
    window.sample=(capture,steps)=>{
      for(let i=0;i<steps;i++)r.speed=r.w.tick(0,0,0,1,id,0);
      stats={total:{},pass:{},detail:{}};
      renderer.info.reset();
      const t0=performance.now();
      r.position();r.hud();
      const t1=performance.now();r.render();const t2=performance.now();
      gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,pixel);
      const t3=performance.now();
      if(gl.isContextLost()||gl.getError()!==gl.NO_ERROR)throw Error('GL error');
      const {calls,triangles}=renderer.info.render;
      const {pass,detail,total}=stats;
      stats=null;
      // Three can dispatch directly, e.g. for auxiliary passes. Keep
      // the authoritative counters and explicitly expose the difference.
      const missed={calls:calls-total.all.calls,triangles:triangles-total.all.triangles};
      if(missed.calls||missed.triangles)pass.unassigned=missed;
      const shot=capture?renderer.domElement.toDataURL('image/png'):null;
      return {calls,triangles,pass,top:Object.entries(detail).sort((a,b)=>b[1].triangles-a[1].triangles).slice(0,28),
       positionMs:t1-t0,submitMs:t2-t1,readbackMs:t3-t2,totalMs:t3-t0,shot};
    };
    return {gpu:ext?gl.getParameter(ext.UNMASKED_RENDERER_WEBGL):gl.getParameter(gl.RENDERER),userAgent:navigator.userAgent};
  },id);
  console.log(device);
  const report={device,width,height,id,frames,profiles:[]};
  for(const profile of profiles){
    const run=await p.evaluate(p=>window.prepare(p),profile);
    assert.deepEqual(run.size,[width,height]);assert.equal(run.grid.length,8);
    run.samples=[];
    for(let i=-1;i<frames;i++){
      const {shot,...sample}=await p.evaluate(([i,steps])=>window.sample(i===0,i<=0?0:steps),[i,+(process.env.STEPS||2)]);
      if(shot)fs.writeFileSync(path.join(out,profile+'.png'),Buffer.from(shot.split(',')[1],'base64'));
      if(i<0)run.warmup=sample;else run.samples.push(sample);
      assert(sample.calls>0&&sample.triangles>1000);
      console.log(profile,i,sample.calls,sample.triangles,Math.round(sample.totalMs)+' ms');
    }
    report.profiles.push(run);
    fs.writeFileSync(path.join(out,'frames.json'),JSON.stringify(report,null,1)+'\n');
  }
  assert.deepEqual(errors,[]);
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1}).finally(()=>server.close());
