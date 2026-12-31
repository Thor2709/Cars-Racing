// Small, reproducible viewport test for actual settings and inspector DOM.
// This does not start WebGL. The on-circuit test lives in tests/capture.cjs.
const {chromium}=require("playwright"),http=require("http"),fs=require("fs"),path=require("path");
const app=path.join(__dirname,".."),here=path.join(app,"build"),esbuild=require(here+"/node_modules/esbuild");
const dir=path.resolve(app,process.env.DST||"dev/panel"),read=process.argv[2]?["before","after"]:["after"];
fs.mkdirSync(dir,{recursive:true});
const docs=Object.create(null);
for(const tag of read){
 const folder=tag==="before"?path.resolve(process.argv[2]):here;
 const prog=esbuild.buildSync({stdin:{resolveDir:folder,contents:`
  import {setup} from './setup';
  import {inspection} from './inspection';
  const s=window.controls=setup({controls(){}},{racing:()=>false,before(){},after(){},changed(k,v){if(k==="lamps")l.lights=v-1;}});
  const l=window.inspector=inspection(()=>{},()=>{},v=>s.set("lamps",1+v));
  if(s.prefs.lamps!==undefined)l.lights=s.prefs.lamps-1;
  document.getElementById("menu").hidden=true;document.getElementById("load").hidden=true;
  s.show(0);`},nodePaths:[here+"/node_modules"],write:false,bundle:true,platform:"browser",minify:true}).outputFiles[0].text;
 docs[tag]=fs.readFileSync(folder+"/index.html","utf8").replace("/*APP*/",()=>prog);
}
const server=http.createServer((q,r)=>{
 const name=q.url.slice(1);
 if(/^(body|title)\.woff2$/.test(name)){r.setHeader("Content-Type","font/woff2");r.end(fs.readFileSync(here+"/"+name));return;}
 if(Object.hasOwn(docs,name)){r.setHeader("Content-Type","text/html;charset=utf-8");r.end(docs[name]);return;}
 r.writeHead(204);r.end();
});
(async()=>{
 await new Promise(r=>server.listen(0,"127.0.0.1",r));
 const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/chromium',args:['--no-sandbox','--disable-dev-shm-usage']});
 try{
  const p=await b.newPage({viewport:{width:1200,height:810}});
  p.setDefaultTimeout(85000);
  p.on("pageerror",e=>{console.error(e);process.exitCode=1;});
  for(const tag of read){
   await p.goto("http://127.0.0.1:"+server.address().port+"/"+tag);
   await p.evaluate(()=>document.fonts.ready);
   await p.selectOption("#opt-time","2");
   if(tag==="after")await p.selectOption("#opt-lamps","2");
   await p.locator("#settings").screenshot({path:dir+"/"+tag+".jpg",quality:96});
   if(tag!=="after")continue;
   await p.locator("#opt-fog").check();
   await p.reload();
   const start=await p.evaluate(()=>[controls.prefs.time,controls.prefs.lamps,controls.prefs.fog,inspector.lights]);
   if(start.join()!=="2,2,true,1")throw Error("Stored settings "+start);
   for(const [width,height] of [[1280,850],[1024,768],[844,390],[736,348],[640,360],[430,932],[390,844],[360,720],[320,574]]){
    await p.setViewportSize({width,height});
    const bad=await p.evaluate(()=>{
      const els=[...document.querySelectorAll("#prefBody select,#prefBody .slider,#prefBody input[type=checkbox]")];
      return els.filter(el=>{
        const a=el.previousElementSibling.getBoundingClientRect(),b=el.getBoundingClientRect(),m=document.querySelector("#settings").getBoundingClientRect();
        return b.left-a.right<-1||b.right>m.right+1||b.right>innerWidth||a.left<0;
      }).map(el=>el.id||el.className);
    });
    if(bad.length)throw Error("Settings overflow at "+width+" "+bad);
    if(width===390)await p.screenshot({path:dir+"/mobile.jpg",quality:96});
   }
   await p.locator("#closePrefs").click();
   const checks=await p.evaluate(()=>{
    inspector.commit(14);inspector.enter();
    const cycle=id=>Array.from({length:4},()=>{document.getElementById(id).click();return document.getElementById(id).textContent;});
    const lamps=cycle("circuit"),effects=cycle("engine");
    return [lamps,effects,controls.prefs.lamps];
   });
   if(checks.flat().join()!=="High beam,Auto lights,Lights off,Low beam,Revving,Braking,Reverse,Idle,2")throw Error("Cycle "+checks);
   console.log("9 viewports, storage, lamp and inspection switches",checks);
  }
 }finally{await b.close();server.close();}
})().catch(e=>{console.error(e);server.close();process.exitCode=1;});
