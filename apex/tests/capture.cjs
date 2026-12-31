const {chromium}=require("playwright"),fs=require('fs'),path=require('path');
const W=Number(process.env.W||966),H=Number(process.env.H||580),folder=process.env.DST||"/tmp/run";
fs.mkdirSync(folder,{recursive:true});
(async()=>{
 const host=require("node:http").createServer((req,res)=>{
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
   await p.goto('http://127.0.0.1:'+host.address().port+'/play.html?review&lite');
   await p.waitForSelector('#load[hidden]',{state:'attached'});
   log("loaded",await p.evaluate(()=>[review.fleet.map(c=>c.body.userData.rig.jets.length),review.renderer.info.programs.length]));
   async function snap(name){
     await p.screenshot({path:folder+'/'+name+'.jpg',quality:94,timeout:380000});
     log('captured',name);
   }
   for(const spec of process.argv.slice(2)){
      if(process.exitCode===1)throw Error('Page error in '+spec);
      if(spec.startsWith('master=')){
         const id=Number(spec.slice(7));
         await p.evaluate(id=>review.select(id),id);
         if(!global.loaded){
           let root=path.resolve(__dirname,'../cars/output');
           await p.setInputFiles('#masters',fs.readdirSync(root).filter(q=>q.endsWith('.glb')).map(q=>path.join(root,q)));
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
      if(spec.startsWith("area=")){
        let params=spec.slice(5).split('/').map(Number);
        const info=await p.evaluate(([x,y,z,gx,gy,gz,fov=56,station=0,light=0])=>{
          const a=review,v=a.inspect;
          v.enter();if(!v.hidden)v.toggle();a.hour=light;
          a.state[0][0]=station;a.dt=4.151;a.position();
          a.fleet.forEach(c=>c.root.visible=false);let p=a.frame(station).p;
          a.emit([],p,4.151,a.light);a.cast([],a.light);
          a.cam.clearViewOffset();a.cam.fov=fov;a.cam.near=y>=48?.83:y>15?.29:.072;
          a.cam.up.set(0,1,0);a.cam.position.set(x,y,z);a.cam.lookAt(gx,gy,gz);a.cam.updateProjectionMatrix();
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
          a.position();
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

