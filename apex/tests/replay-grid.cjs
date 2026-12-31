// Development only. Load one of the freshly compiled engines and step it
// directly. The camera never modifies the vehicle state during a race.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {chromium}=require("playwright"),serve=require('./fixture.cjs');
const base=path.resolve(__dirname,'../dev/traffic'),out=path.join(base,'pictures');
const scenes=[
 // Filename, update count, light index, eye station, lateral, height, aim station,
 // lateral, height, FOV, parked car flag and model.
 ['straight',861,0,169,-4.9,4.85,147,1,.91,37],
 ['turnin',1251,0,275,4.9,10.4,255,.17,.54,46],
 ['aerial',1251,0,251,-26,31,251,0,0,35],
 ['bank',1701,1,352,-4.3,7.25,327,1,.64,36],
 ['deeper',2121,0,421,-6.5,5.8,395,0,.45,34],
 ['hazard',795,0,134,-4.2,5.7,114,.7,.62,41,1,2],
 ['space',1082,0,139,3.45,7.35,120,1,.71,41,1,2]
];
async function picture(browser,version,subjects){
 const fixture=await serve('models',path.join(base,version));
 const host=require("node:http").createServer(fixture);
 await new Promise(resolve=>host.listen(0,'127.0.0.1',resolve));
 const page=await browser.newPage({viewport:{width:+process.env.W||1680,height:+process.env.H||950}});
 const errors=[];
 try{
  page.setDefaultTimeout(380000);
  page.on('pageerror',e=>{errors.push(e.message);console.log(e.stack)});
  page.on('console',m=>{if(m.type()==='error'||/CONTEXT_LOST|GL_INVALID/.test(m.text())){errors.push(m.text());console.log(m.text().slice(0,180))}});
  await page.addInitScript(()=>{window.requestAnimationFrame=fn=>{window.doFrame=fn}});
  await page.goto('http://127.0.0.1:'+host.address().port+'/play.html?review&lite');
  await page.waitForSelector('#load[hidden]',{state:'attached'});
  await page.addStyleTag({content:'body>*:not(#scene){display:none!important} #scene{display:block!important}'});
  for(const spec of scenes.filter(s=>!subjects.length||subjects.includes(s[0]))){
   const record=await page.evaluate(async spec=>{
    const [name,ticks,hour,eye,x,y,at,z,h,fov,park=0,id=0]=spec;
    const a=review;
    if(a.mode!=='menu')a.home();
    a.select(id);a.hour=hour;
    await a.race(!park);
    if(a.mode!=='race'||a.grid[0]!==id)throw Error('Selection failed');
    const w=a.w;w.distance_laps(park?2:1,1);w.reset(a.L);
    if(park){
      // Same straight as the 120 m obstruction test. No lateral clipping is needed here.
      for(let i=1;i<8;i++)a.state[i][0]-=20;
      a.state[0][0]=120;a.state[0][1]=0;
    }
    for(let i=0;i<ticks;i++)a.speed=w.tick(0,park,0,1-park,id,0);
    a.dt=ticks/120;a.view=0;a.position();
    const cam=a.cam;
    cam.clearViewOffset();cam.up.set(0,1,0);
    cam.position.copy(a.frame(eye).at(x,y));cam.lookAt(a.frame(at).at(z,h));
    cam.near=.14;cam.fov=fov;cam.updateProjectionMatrix();
    const pos=a.frame(at).p;
    a.weather(hour,pos,cam,false);
    a.updateWorld(cam,pos,true,a.light,a.time,"race");
    a.render();
    return {name,grid:a.grid,seconds:a.time,ticks,hour,eye:cam.position.toArray(),target:[at,z,h],fov,
      positions:a.state.map(v=>[v[0],v[1],v[2],v[4],v[14]])};
   },spec);
   const file=path.join(out,version+'-'+spec[0]);
   await page.screenshot({path:file+'.jpg',quality:97,timeout:250000});
   assert(!errors.length,errors.join('; '));
   fs.writeFileSync(file+'.json',JSON.stringify(record,null,1)+'\n');
   console.log(version,record.name,record.seconds.toFixed(2),record.positions.map(s=>s[0].toFixed(2)).join(' '));
  }
 }finally{await page.close();host.close();}
}
(async()=>{
 fs.mkdirSync(out,{recursive:true});
 const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/chromium',args:['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-dev-shm-usage']});
 try{
  for(const version of (process.env.REPLAY||'before,after').split(',')){
   assert(['before','after'].includes(version));await picture(b,version,process.argv.slice(2));
  }
 }finally{await b.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
