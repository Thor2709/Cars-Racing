const {chromium}=require("playwright"),fs=require('fs'),path=require('path');
const W=Number(process.env.W||966),H=Number(process.env.H||580),folder=process.env.DST||"/tmp/run";
fs.mkdirSync(folder,{recursive:true});
(async()=>{
 const web=process.env.SITE?path.resolve(process.env.SITE):null;
 const fixture=process.env.DEV_STAGE?await require('./fixture.cjs')(process.env.DEV_STAGE):null;
 const host=require("node:http").createServer((req,res)=>{
   if(fixture)return fixture(req,res);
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
   const p=await b.newPage({viewport:{width:W,height:H}});
   p.setDefaultTimeout(520000);
   const start=Date.now();
   const log=(...a)=>console.log(((Date.now()-start)/1000).toFixed(1),...a);
   p.on('pageerror',e=>{log('Error:',e.message,e.stack);process.exitCode=1;});
   p.on('console',c=>{if(c.type()!=="warning"||!c.text().includes("ReadPixels"))log(c.text().slice(0,2000));if(c.type()==="error"||/GL_INVALID|INVALID_VALUE|CONTEXT_LOST/.test(c.text()))process.exitCode=1;});
   await p.addInitScript(()=>{window.requestAnimationFrame=fn=>{window.doFrame=fn}});
   await p.goto('http://127.0.0.1:'+host.address().port+(web?'/':'/play.html')+(process.env.FLAGS||'?review&lite'));
   await p.waitForSelector('#load[hidden]',{state:'attached'});
   log("loaded",await p.evaluate(()=>[review.fleet.map(c=>c.body.userData.rig.jets.length),review.renderer.info.programs.length]));
   async function snap(name){
     await p.screenshot({path:folder+'/'+name+'.jpg',quality:94,timeout:380000});
     log('captured',name);
   }
   for(const spec of process.argv.slice(2)){
      if(process.exitCode===1)throw Error('Page error in '+spec);
      if(spec.startsWith('light=')){
        const [id,view,hour,brake=0,power=-1]=spec.slice(6).split('/').map(Number);
        const info=await p.evaluate(async({id,view,hour,brake,power})=>{
          const a=review,s=a.inspect;
          await a.garageManager.ready(id);
          a.select(id);a.hour=hour;s.enter();if(!s.hidden)s.toggle();
          s.lights=power;s.zoom=1;s.demo=brake===2?3:brake?2:0;
          const model=a.fleet[id],rig=model.body.userData.rig;
          const n=id-8;
          const D=[5.71,5.57,6.18,6.28,5.85,5.99,6.79][n];
          const Y=[.62,.61,.67,.66,.64,.615,.696][n];
          const R=[.04,.0,.043,.134,.014,.036,.077][n];
          const spots=[
            [.735,.148,D*1.045,0,Y,R-.056],[1.571,.081,D*1.145,0,Y,R],[2.48,.174,D*1.125,0,Y,R+.175],
            [.22,.103,4.96,0,Y,-.87],[3.03,.11,4.78,0,Y,1.02]
          ];
          if(view>4){
            const stop=view===6 || view===8;
            const point=(stop?rig.stops:rig.lamps).find(p=>p[0]>0)||(stop?rig.stops:rig.lamps)[0];
            spots[view]=[stop?2.67:.414,.198,view<7?1.57:2.51,Math.abs(point[0]),point[1],point[2]];
          }
          const [az,e,d,x,y,z]=spots[view];
          s.angle=az;s.elevation=e;s.base=d;s.target.set(x,y,z);
          // Settle the pop-up mechanism before taking the still.
          for(const t of [1.1,1.25,1.4,1.55,1.7,1.85]){
            a.dt=t;a.position();
            if(!model.driver.moving)break;
          }
          a.renderer.info.autoReset=false;a.renderer.info.reset();
          a.render();
          if(!model.root.visible||a.chosen!==id)throw Error('Review car hidden');
          const rows={};
          model.root.traverse(o=>{
           if(!o.isMesh)return;
           const m=o.material;
           if(m.emissive?.getHex()||m.name==='Pearl base and lacquer'||m.name==='Glass')rows[m.name]=[m.emissiveIntensity,m.emissive.getHexString(),m.roughness,m.metalness,m.opacity];
          });
          return {amp:model.driver.amp.toArray(),power:s.lights,stats:a.renderer.info.render,material:rows};
        },{id,view,hour,brake,power});
        const name='c'+id+'-'+view+'-'+hour+'-'+brake+'-'+power;
        fs.writeFileSync(path.join(folder,name+'.json'),JSON.stringify(info,null,1)+'\n');
        await snap(name);continue;
      }
      if(spec==="lamp-controls"){
        const result=await p.evaluate(async()=>{
          const a=review,s=a.inspect,bulb=document.getElementById("roadLights");
          const key=code=>{for(const type of ['keydown','keyup'])dispatchEvent(new KeyboardEvent(type,{code,bubbles:true}));};
          await a.garageManager.ready(8);
          a.select(8);a.hour=0;s.enter();
          a.settings.set("lamps",0);a.settings.set("fog",true);
          let frame=5;
          const shots=[];
          function verify(option,on,fog=false){
           for(let repeat=0;repeat<7;repeat++){
            a.dt=frame;frame+=.135;a.position();
            if(!a.fleet[8].driver.moving)break;
           }
           const icon=[+bulb.dataset.mode,bulb.dataset.on,bulb.dataset.fog];
           if(a.prefs.lamps!==option||s.lights!==option-1||icon.join()!==[option,on,''+fog].join())throw Error("Dashboard lamp "+icon);
           shots.push(icon.join('/'));
          }
          verify(0,"idle");
          key("KeyT");verify(0,"low",true);
          key("KeyL");verify(1,"idle");
          document.getElementById("circuit").click();verify(2,"low",true);
          bulb.click();verify(3,"high");
          const saved=JSON.parse(localStorage.getItem("apex-setup-4"));
          if(saved.time!==1||saved.lamps!==3)throw Error("Sky or lights did not persist");
          s.leave();a.lens.enter();
          if(a.hour!==2||a.prefs.time!==1)throw Error("Telescope changed saved time");
          a.lens.leave();
          if(a.hour!==1)throw Error("Telescope did not restore time");
          a.settings.set("time",0);a.settings.set("lamps",0);a.settings.set("fog",false);
          return shots;
        });
        log("Dashboard, hotkeys and settings",result);continue;
      }
      if(spec==='time-controls'){
        const state=await p.evaluate(()=>{
          const a=review,h=document.querySelector('#menu .clock'),times=[h.textContent];
          for(let i=0;i<4;i++){
            h.click();times.push(h.textContent);
            if(!Array.from(document.querySelectorAll('.clock')).every(b=>b.textContent===h.textContent))throw Error('Clocks disagree');
          }
          if(a.hour!==0||times.join()!=='Day,Sunset,Night,Dawn,Day')throw Error('Time switch '+times);
          h.click();const n=a.chosen;
          document.querySelector('#nightView').click();
          if(!a.lens.open||a.hour!==2||document.querySelector('#lookout').hidden)throw Error('Opening sky failed');
          document.querySelector('#closeSky').click();
          if(a.lens.open||a.hour!==1||a.chosen!==n)throw Error('Restoring car and sky failed');
          a.hour=0;
          return [times,n];
        });
        log('time controls',state);
        continue;
      }
      if(spec.startsWith('resize=')){
        const [width,height]=spec.slice(7).split('x').map(Number);
        await p.setViewportSize({width,height});
        await p.evaluate(()=>window.dispatchEvent(new Event('resize')));
        continue;
      }
      if(spec==='back-grid'){
        const result=await p.evaluate(()=>{
          const a=review;
          if(a.lens.open)a.lens.leave();
          if(a.inspect.open)a.inspect.leave();
          a.position();a.render();
          return [a.chosen,a.hour,a.cam.fov];
        });
        log('returned',result);continue;
      }
      if(spec.startsWith('sky=')){
        const [target,hide]=spec.slice(4).split('/').map(Number);
        const state=await p.evaluate(([i,h])=>{
          const a=review;
          if(!a.lens.open)document.querySelector('#nightView').click();
          document.querySelectorAll('#destinations button')[i].click();
          if(a.lens.hidden!==!!h)a.lens.toggle();
          a.position();a.render();
          const scene=document.getElementById('lookout'),hud=document.getElementById('bearing');
          return [scene.hidden,hud.textContent,document.getElementById('opticName').textContent,a.cam.fov,a.hour,innerWidth,innerHeight];
        },[target,hide]);
        if(state[0]!==!!hide||state[4]!==2||!Number.isFinite(state[3]))throw Error('Invalid telescope view');
        log('sky',state);
        await snap('sky'+target+(hide?'-full':'')+'-'+state[5]);
        continue;
      }
      if(spec.startsWith('master=')){
         const id=Number(spec.slice(7));
         await p.evaluate(id=>review.select(id),id);
         if(!global.loaded){
           let root=path.resolve(__dirname,'../cars/output');
           await p.setInputFiles('#masters',[root,path.resolve(__dirname,'../road/output')].flatMap(r=>fs.readdirSync(r).filter(q=>q.endsWith('.glb')).map(q=>path.join(r,q))));
           global.loaded=true;
         }
         await p.waitForFunction(()=>document.getElementById('quality').textContent==="4K on",null,{polling:200,timeout:180000});
         let width=await p.evaluate(id=>{
           let w=0;
           review.fleet[id].root.traverse(o=>{let m=o.material;if(m?.name==="Pearl base and lacquer")w=Math.max(m.map.image.width,w);});
           return w;
         },id);
         log("master",id,width);
         if (width!==4096) throw Error("unexpected width");
         continue;
      }
      if(spec=="start"){await snap("start");continue;}
      if(spec.startsWith("eval=")){log(await p.evaluate(spec.slice(5)));continue;}
      if(spec.startsWith("shot=")){await snap(spec.slice(5));continue;}
      if(spec.startsWith("race=")){
        const vals=spec.slice(5).split('/').map(Number);
        const summary=await p.evaluate(async([id,light=0,seconds=4,view=0,auto=1,telemetry=0,mixed=0,laps=3])=>{
          const a=review,w=a.w;
          if(a.mode==='race')a.home();
          if(a.inspect.open)a.inspect.leave();
          if(a.lens.open)a.lens.leave();
          a.select(id);a.hour=light;
          if(+document.getElementById('mixed').getAttribute('aria-pressed').includes('true')!==mixed)document.getElementById('mixed').click();
          a.prefs.laps=laps;a.prefs.fps=false;a.prefs.telemetry=!!telemetry;
          a.prefs.quality=1;a.prefs.angle=view;a.settings.update();
          await a.race(!!auto);
          const r=a.renderer,original=r.render;
          // Advance the actual countdown and skip the intervening GL passes.
          // Keep the UI, steering, contact state and dynamic simulation active.
          const t0=performance.now();
          try{
             r.render=()=>{};a.high=false;
             if(!auto)window.dispatchEvent(new KeyboardEvent('keydown',{code:"KeyW"}));
             for(let i=1;i<=14&&a.count>0;i++)a.step(t0+250*i);
          }finally{r.render=original;}
          if(a.count>0)throw Error('Countdown did not end');
          const s=a.state[0],c=a.camera;
          const steps=Math.max(0,Math.round((seconds-a.time)*120));
          let elapsed=a.time;
          for(let i=0;i<steps;i++){
            elapsed=w.tick(1,0,0,auto,id,0);
            if(i%2===0&&i>=steps-266)c.pose(a.cam,s,a.frame(s[0],s[1]),id,view,1/60,a.prefs);
          }
          a.speed=elapsed;a.high=true;a.hud();a.position();
          a.renderer.info.autoReset=false;a.renderer.info.reset();a.render();
          return {id,grid:a.grid,seconds:elapsed,station:s[0],speed:s[2],position:w.rank(),triangles:a.renderer.info.render.triangles,heading:s[4],turn:s[6],fov:a.cam.fov};
        },vals);
        log("race render",summary);await snap("race-"+spec.slice(5).replaceAll("/","_"));continue;
      }
      if(spec.startsWith("area=")){
        let params=spec.slice(5).split('/').map(Number);
        const info=await p.evaluate(([x,y,z,gx,gy,gz,fov=56,station=0,light=0,roll=0])=>{
          const a=review,v=a.inspect;
          v.enter();if(!v.hidden)v.toggle();a.hour=light;
          a.state[0][0]=station;a.dt=4.151;a.position(true);
          a.fleet.forEach(c=>c.root.visible=false);let p=a.frame(station).p;
          a.emit([],p,4.151,a.light);a.cast([],a.light);
          a.cam.clearViewOffset();a.cam.fov=fov;a.cam.near=y>=48?.83:y>15?.29:.072;
          a.cam.up.set(0,1,0);a.cam.position.set(x,y,z);a.cam.lookAt(gx,gy,gz);a.cam.rotateZ(roll);a.cam.updateProjectionMatrix();
          a.weather(a.hour,p,a.cam,false);
          a.updateWorld(a.cam,p,true,a.light,4.151,"menu");
          a.renderer.info.autoReset=false;a.renderer.info.reset();a.render();
          return {...a.renderer.info.render,...a.renderer.info.memory};
        },params);
        log(info);await snap("area"+spec.slice(5).replaceAll("/","_"));continue;
      }
      if(spec.startsWith("track=")){
        let params=spec.slice(6).split('/').map(Number);
        const info=await p.evaluate(([station,light=0,dist=9,x=0,y=2.72,far=10,offset=0,fov=57,height=1,sel=4,gas=0,aim=0])=>{
          const a=review,v=a.inspect;
          a.select(sel);a.hour=light;v.enter();if(!v.hidden)v.toggle();v.demo=gas;
          a.state[0][0]=station;a.state[0][1]=offset;a.dt=4.151;
          a.position(sel<0);
          a.cam.clearViewOffset();a.cam.fov=fov;
          a.cam.up.set(0,1,0);
          a.cam.position.copy(a.frame(station-dist).at(x,y));
          a.cam.lookAt(a.frame(station+far).at(aim,height));
          a.cam.updateProjectionMatrix();
          if(sel<0){a.fleet.forEach(c=>c.root.visible=false);a.emit([],a.frame(station).p,4.151,a.light);a.cast([],a.light);}
          a.updateWorld(a.cam,a.frame(station).p,true,a.light,4.151,"menu");
          a.renderer.info.autoReset=false;a.renderer.info.reset();
          a.render();
          return {...a.renderer.info.render,...a.renderer.info.memory};
        },params);
        log(info);await snap('track'+spec.slice(6).replaceAll("/","_"));continue;
      }
      const [car,preset,light,gas=0,az,el,dist,x,y,z,animate=1.22,itr=0]=spec.split("/").map(Number);
      await p.evaluate(({car,preset,light,gas,az,el,dist,x,y,z,animate,itr})=>{
        let a=review,s=a.inspect;
        a.select(car);a.hour=light;
        if(preset>=0){
          s.enter();document.querySelector('[data-view="'+preset+'"]').click();s.demo=gas;
          if(!itr)s.toggle();
          if(Number.isFinite(az))s.angle=az;
          if(Number.isFinite(el))s.elevation=el;
          if(Number.isFinite(dist))s.base=dist;
          if(Number.isFinite(x))s.target.set(x,y,z);
        }else s.leave();
        a.dt=animate;a.position();a.render();
      },{car,preset,light,gas,az,el,dist,x,y,z,animate,itr});
      await snap(spec.replaceAll("/","_"));
   }
 }finally{host.close();await b.close();}
})().catch(e=>{console.error(e);process.exit(1)});
