const {chromium}=require("playwright"),fs=require('fs'),path=require('path');
const W=Number(process.env.W||966),H=Number(process.env.H||580),folder=process.env.DST||"/tmp/run";
fs.mkdirSync(folder,{recursive:true});
(async()=>{
 const web=process.env.SITE?path.resolve(process.env.SITE):null;
 const host=require("node:http").createServer((req,res)=>{
   if(web){
     let uri=new URL(req.url,"http://127.0.0.1").pathname;
     if(uri==='/')uri='/index.html';
     const file=path.resolve(web,'.'+uri);
     if(!file.startsWith(web+path.sep)||!fs.statSync(file,{throwIfNoEntry:false})?.isFile()){res.writeHead(404);res.end();return}
     res.setHeader("Content-Type",({'.js':'text/javascript','.html':'text/html','.woff2':'font/woff2','.webp':'image/webp','.jpg':'image/jpeg','.glb':'model/gltf-binary','.wasm':'application/wasm'})[path.extname(file)]||"application/octet-stream");
     res.setHeader('Content-Length',fs.statSync(file).size);
     if(req.method==='HEAD'){res.end();return}
     fs.createReadStream(file).pipe(res);return;
   }
   if(req.url==="/vehicles.js"){res.setHeader("Content-Type","text/javascript");fs.createReadStream(path.resolve(__dirname,"../build/vehicles.js")).pipe(res);return;}
   if(!req.url.startsWith("/play.html")){res.writeHead(204);res.end();return;}
   res.setHeader('Content-Type','text/html;charset=utf-8');
   fs.createReadStream(path.resolve(__dirname,'../build/play.html')).pipe(res);
 });
 await new Promise(resolve=>host.listen(0,"127.0.0.1",resolve));
 const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/chromium',args:['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-dev-shm-usage']});
 try{
   const p=await b.newPage({hasTouch:process.argv.includes("mobile"),viewport:{width:W,height:H}});
   p.setDefaultTimeout(520000);
   const start=Date.now();
   const log=(...a)=>console.log(((Date.now()-start)/1000).toFixed(1),...a);
   p.on('pageerror',e=>{log('Error:',e.message,e.stack);process.exitCode=1;});
   p.on('console',c=>{if(c.type()!=="warning"||!c.text().includes("ReadPixels"))log(c.text().slice(0,2000));if(c.type()==="error"||/GL_INVALID|INVALID_VALUE|CONTEXT_LOST/.test(c.text()))process.exitCode=1;});
   await p.addInitScript(()=>{window.requestAnimationFrame=fn=>{window.doFrame=fn}});
   const assert=require('node:assert/strict');
   const list=[],aborted=[];
   p.on("request",req=>{const url=req.url();if(url.startsWith('http'))list.push(new URL(url).pathname)});
   p.on("requestfailed",r=>aborted.push([new URL(r.url()).pathname,r.failure()?.errorText]));
   const gate=async fn=>p.waitForFunction(fn,undefined,{polling:140,timeout:396000});
   const click=id=>p.evaluate(id=>document.getElementById(id).click(),id);
   const snap=async name=>{
     await p.screenshot({path:folder+'/'+name+'.jpg',quality:95,timeout:320000});
     log("capture",name,await p.evaluate(()=>[review.chosen,review.mode,review.fleet.filter(Boolean).length,review.renderer.info.render.calls,review.renderer.info.render.triangles]));
   };
   const visit=process.argv.includes('file')?require('node:url').pathToFileURL(path.resolve(__dirname,"../build/play.html")).href:"http://127.0.0.1:"+host.address().port+(web?"/":"/play.html");
   await p.goto(visit+"?review&stream&quick");
   await gate(()=>document.querySelector('#load').hidden||/Unable to start|could not load|failed|cannot read|retry|is not defined/i.test(document.querySelector('#load').textContent));
   assert.equal(await p.evaluate(()=>document.querySelector('#load').hidden),true,await p.evaluate(()=>document.querySelector('#load').textContent));
   await p.evaluate(()=>document.fonts.ready.then(()=>true));
   const init=list.filter(x=>/\.glb(?:\.gz\.bin|\.ar)?$/.test(x));log('initial car requests',init);
   if(web&&!process.argv.includes("file"))assert.equal(init.length,1);
   assert.equal(await p.evaluate(()=>review.fleet.filter(Boolean).length),1);
   const sel=async i=>{
      await p.evaluate(i=>review.select(i),i);
      await gate(()=>review.fleet[review.chosen]&&document.getElementById('progress').hidden);
   };
   const draw=async()=>p.evaluate(()=>{review.position();review.render()});
   const resize=async(width,height)=>{
     await p.setViewportSize({width,height});
     await p.evaluate(()=>window.dispatchEvent(new Event('resize')));
   };
   const checkLayout=async(ids)=>{
     let report=await p.evaluate(ids=>{
       const all=ids.map(id=>document.getElementById(id)).filter(a=>a&&a.getClientRects().length);
       const result=[];
       for(const el of all){
         const r=el.getBoundingClientRect();
         if(r.bottom>innerHeight+.5||r.top<-.5||r.left<-.5||r.right>innerWidth+.5)result.push('outside '+el.id);
         for(const e of all){
           if(e.id>=el.id)continue;
           const u=e.getBoundingClientRect();
           if(Math.min(u.right,r.right)>Math.max(u.left,r.left)+2&&Math.min(u.bottom,r.bottom)>Math.max(u.top,r.top)+2)result.push(el.id+' + '+e.id);
         }
       }
       return result;
     },ids);log('layout',p.viewportSize(),report);return report;
   };
   if(process.argv.includes('mobile')){
     assert(await p.evaluate(()=>matchMedia("(pointer:coarse)").matches));
     await click("sound");
     await gate(()=>!!review.audio);
     await p.evaluate(()=>review.settings.set('telemetry',true));
     await click("watch");
     await gate(()=>review.mode==="race");
     assert(await p.evaluate(()=>review.auto));
     const steer=async fraction=>{
       const {x,y,width,height}=await p.locator('#steerPad').boundingBox();
       await p.mouse.move(x+width*fraction,y+height/2);
     };
     const sample=()=>p.evaluate(()=>{review.controller();review.hud();return {...review.inputs,auto:review.auto};});
     await steer(.5);await p.mouse.down();
     let val=await sample();assert(!val.steer&&val.auto);
     await steer(.78);val=await sample();assert(!val.auto&&val.steer>.53&&val.steer<.84);
     await steer(.03);val=await sample();assert.equal(val.steer,-1);
     await p.mouse.up();assert(!(await sample()).steer);
     for(const [key,property] of [['KeyQ','reversing'],['KeyE','hand'],['ArrowDown','stop'],['ArrowUp','gas'],['ShiftLeft','boost']]){
       const r=await p.locator('[data-k="'+key+'"]').boundingBox();
       await p.mouse.move(r.x+r.width*.5,r.y+r.height*.5);await p.mouse.down();assert((await sample())[property],key);
       await p.mouse.up();assert(!(await sample())[property],key);
     }
     for(const [x,y] of [[393,852],[320,568],[844,390],[667,375],[768,1024]]){
       await resize(x,y);
       const info=await p.evaluate(()=>{
          review.hud();
          const boxes=Array.from(document.querySelectorAll("#touch button,#hud header button,#dash,#carTelemetry,#map,#pos,#time,#center")).filter(el=>el.getClientRects().length>0);
          const report=[];
          for(const [idx,el] of boxes.entries()){
             const r=el.getBoundingClientRect(),key=el.id||el.dataset.k||'clock';
             if(r.x<-.5||r.y<-.5||r.right>innerWidth+.5||r.bottom>innerHeight+.5)report.push('outside '+key);
             for(let j=0;j<idx;j++){
                const e=boxes[j],u=e.getBoundingClientRect();
                if(Math.min(r.right,u.right)-Math.max(r.left,u.left)>2&&Math.min(r.bottom,u.bottom)-Math.max(r.top,u.top)>2)report.push('overlap '+key+' '+(e.id||e.dataset.k||'clock'));
             }
          }
          return report;
       });
       log("touch layout",x,y,info);
       assert.deepEqual(info,[],"Race HUD overflow at "+x+" × "+y);
       if(process.env.OLDER_LAYOUT && [320,844].includes(x)){
          const prev=fs.readFileSync(path.resolve(process.env.OLDER_LAYOUT,"index.html"),"utf8");
          const prior=Array.from(prev.matchAll(/<style>([\s\S]*?)<\/style>/g),q=>q[1]);
          if(!prior.length)throw Error("Missing comparison CSS");
          const current=await p.evaluate(()=>Array.from(document.querySelectorAll("style"),el=>el.textContent));
          const setCss=styles=>p.evaluate(styles=>{
            const tags=document.querySelectorAll("style");
            if(tags.length!==styles.length)throw Error("Mismatched style elements");
            tags.forEach((el,i)=>el.textContent=styles[i]);
          },styles);
          await draw();
          await setCss(prior);await p.evaluate(()=>document.fonts.ready);
          await snap("before-"+x);
          await setCss(current);await p.evaluate(()=>document.fonts.ready);
       }
       await snap('touch-'+x);
     }
     await p.evaluate(()=>review.settings.set("touch",1));
     const b=await p.locator('[data-k="ArrowLeft"]').boundingBox();
     await p.mouse.move(b.x+4,b.y+5);await p.mouse.down();assert.equal((await sample()).steer,-1);await p.mouse.up();
     await click("pause");await click("pausePrefs");
     await p.evaluate(()=>review.settings.set("audio",false));
     assert(!await p.evaluate(()=>review.prefs.audio));
     await click("closePrefs");await click("return");
     log('MOBILE_OK');
     return;
   }
   if(process.argv.includes('hd')){
      if(!web)throw Error('Use site build for HTTP masters');
      await click('quality');
      for(const id of [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14]){
        if(id!==0)await sel(id);
        await gate(()=>review.garageManager.master===review.chosen||document.getElementById('quality').textContent.includes("Retry"));
        const summary=await p.evaluate(i=>{
          const model=review.fleet[i],widths=new Set();
          let count=0;
          model.root.traverse(n=>{
            const a=n.material?.map;if(a)widths.add(a.image?.width);
            if(n.isMesh)count+=(n.geometry.index?.count||n.geometry.attributes.position.count)/3;
          });
          review.garageManager.finish([i]);
          return [review.garageManager.master,[...widths],Math.round(count),review.fleet.filter(Boolean).length];
        },id);
        log('loaded master',id,summary);
        assert.equal(summary[0],id);assert(summary[1].includes(4096));assert(summary[3]<=8);
      }
      await click('quality');
      assert.equal(await p.evaluate(()=>review.garageManager.master),-1);
      assert.equal(await p.evaluate(()=>review.garageManager.selected),14);
      log('HD OK',aborted);
      return;
   }
   if(process.argv.includes('offline')){
      await sel(14);await click('start');await gate(()=>review.mode==="race");
      assert.equal(await p.evaluate(()=>review.grid.filter(i=>!!review.fleet[i]).length),8);
      if(process.argv.includes("file"))assert.equal(list.length,0);
      log('offline verified',await p.evaluate(()=>review.grid),list,aborted);
      assert(!list.some(x=>!["/play.html","/vehicles.js","/favicon.ico"].includes(x)));
      return;
   }
   if(process.argv.includes('ui')){
     const ids=['start','groups','mixed','level','laps','watch','cars','details','inspect','dataButton','name','km','graphics','prefs','quality','help','full','sound','nightView'];
     await snap('start');
     await checkLayout(ids);
     await click('lapPlus');await click('lapPlus');await click('lapMinus');
     assert.equal(await p.evaluate(()=>review.prefs.laps),2);
     await click('prefs');await snap('settings');
     assert(await p.evaluate(()=>review.settings.open));
     const panels=['laps','steering','angle','quality'];
     for(let i=0;i<4;i++){
       const control=await p.evaluate(i=>{document.getElementById("prefTabs").children[i].click();return document.querySelector("#prefBody input, #prefBody select").id},i);
       assert.equal(control,"opt-"+panels[i]);
     }
     await p.evaluate(()=>document.getElementById("prefTabs").children[1].click());
     await snap("tune");
     await click("closePrefs");
     for(const [x,y] of [[1280,720],[1440,912],[910,600],[768,1024],[393,852],[360,720],[320,568],[844,390],[740,360],[667,375]]){
       await resize(x,y);await checkLayout(ids);await snap('menu-'+x);
       if(x===393||x===667){
         await click("prefs");await snap('options-'+x);await click('closePrefs');
       }
     }
     await resize(W,H);
     await p.keyboard.press('t');await p.keyboard.press('t');
     assert.equal(await p.evaluate(()=>review.hour),2);
     await p.keyboard.press('n');assert(await p.evaluate(()=>review.lens.open));
     await click('closeSky');
     await p.evaluate(()=>review.hour=0);
     await p.evaluate(()=>{for(let i=0;i<3;i++)review.select(9+i);review.select(14)});
     await gate(()=>review.chosen===14&&!!review.fleet[14]);
     await click('start');await click('abortRace');
     await gate(()=>document.getElementById("gridLoad").hidden);
     assert.equal(await p.evaluate(()=>review.mode),"menu");
     log("UI OK",aborted);
     return;
   }
   await sel(8);
   await p.evaluate(()=>{review.settings.set('laps',3);review.settings.set('telemetry',true);review.settings.set('fps',true);});
   await click('start');await gate(()=>review.mode==='race');
   assert(!await p.evaluate(()=>review.auto));
   const sim=async n=>p.evaluate(n=>{
     const a=review,r=a.renderer,old=r.render;
     // Use the real callbacks, input sampling and Wasm clock. Skip GL draws
     // between stills so the test works on a software WebGL implementation.
     try{
       r.render=()=>{};
       window.fakeTime=window.fakeTime||performance.now();
       for(let i=0;i<n;i++){window.fakeTime+=1000/60;a.step(window.fakeTime);}
       return [a.time,a.state[0][2],a.state[0][6],a.view,a.auto,a.paused,a.inputs,a.count];
     }finally{r.render=old;}
   },n);
   await p.keyboard.down('w');
   let run=await sim(405);
   log('manual gas',run);assert(run[0]>3);assert(run[1]>5);assert(Math.abs(run[2])<1e-6);
   await draw();await snap("manual");
   await p.keyboard.down("d");run=await sim(11);assert(run[2]>0);await p.keyboard.up("d");
   await p.keyboard.up("w");await p.keyboard.down("e");run=await sim(9);assert(run[6].hand);await p.keyboard.up("e");
   await p.keyboard.down("v");run=await sim(2);assert(run[6].lookBack);await p.keyboard.up("v");
   await p.keyboard.press("Space");run=await sim(8);assert(run[4]);
   await p.keyboard.press("c");run=await sim(7);assert.equal(run[3],1);
   await p.keyboard.press("Escape");assert((await sim(1))[5]);
   await snap("pause");
   await click('pausePrefs');await p.evaluate(()=>document.getElementById("prefTabs").children[0].click());
   assert(await p.evaluate(()=>document.getElementById('opt-laps').disabled&&document.getElementById('opt-strength').disabled));
   await click("closePrefs");await click("resume");
   await p.keyboard.press("f");run=await sim(2);assert(!run[4]);assert(!run[5]);
   await p.keyboard.down("q");run=await sim(93);log("reversing",run);
   assert(run[6].reversing);assert(run[1]<0);
   await p.keyboard.up("q");
   await p.evaluate(()=>Object.defineProperty(navigator,"getGamepads",{value:()=>[{mapping:"standard",connected:true,axes:[-.67,0,.4],buttons:Array.from({length:20},(_,i)=>({pressed:[7,3].includes(i),value:i===7?.8:0}))}]}));
   run=await sim(3);log("gamepad",run);assert.equal(run[3],2);assert(run[6].steer<-.4);assert(run[6].gas>.6);assert(run[6].look>0);
   await p.keyboard.press("Escape");await click("return");assert.equal(await p.evaluate(()=>review.mode),"menu");
   log("DRIVE OK",aborted);
 }finally{host.close();await b.close();}
})().catch(e=>{console.error(e);process.exit(1)});
