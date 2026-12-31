// node tests/film-stage.cjs dj 1 b "macro tail low:jet rear:off"
const path=require('node:path'),http=require('node:http'),fs=require('node:fs');
const {chromium}=require('playwright');
const build=path.resolve(__dirname,'../build');
const esbuild=require(path.join(build,'node_modules/esbuild'));
const [study,number,list,views]=process.argv.slice(2);
const id=Number(number),tags=list.split(',');
const file=['Boost','DJ','Wingo','Snot Rod','Lightning McQueen','Sally','Doc Hudson','The King'][id]+'.glb';
const fx=process.env.FX==='1';
const hi=process.env.FAST!== '1',width=Number(process.env.PX||1100);
if(!Number.isInteger(id)||id<0||id>=8+require('../build/production.json').length||![...tags,study].every(s=>/^[a-z0-9_-]+$/.test(s))||width<500||width>4000)throw Error('Invalid selection');
const root=path.join(build,'../dev/film06');
const tune=process.env.CABINET==='1';
const skip=Number(process.env.SKIP||0);
const palettes=tune?JSON.parse(fs.readFileSync(path.join(build,'../cars/dj06-colours.json'))):[null];
const dir=path.join(root,study),shots=JSON.parse(fs.readFileSync(path.join(dir,'views.json')));
function model(tag) {
 if(id>=8){
   if(!['live','next'].includes(tag))throw Error('Use live or next');
   if(hi)return path.join(build,tag==='live'?'../road/output':'../road/revision06',id+(tag==='live'?'.glb':'-master.glb'));
   return path.join(build,tag==='live'?'packed':'../dev/game06/packed',id+'.glb');
 }
 const base=tag==='live'?path.join(build,hi?'../cars/output':'models'):path.join(root,'builds',tag);
 return path.join(base,hi?file:id+'.glb');
}
for(const tag of tags)fs.accessSync(model(tag));
(async()=>{
 // Keep the *old* emitters on the before frame. The current game
 // includes a new pulse law. Re-rendering both with it invalidates the pair.
 const plugins=[];
 if(id===3&&tags.includes('live')){
  if(tags.length!==1)throw Error('Capture Snot Rod before and after in separate passes');
  const rev='7554a60e6b3e3f9bfae4485d42cfbd23ca2d085f';
  const repo=process.env.APEX_05_REPO||path.resolve(build,'../..');
  plugins.push({name:'header-baseline',setup(api){
   api.onLoad({filter:/\/(rig|emitters|afterfire)\.js$/},args=>{
    if(path.dirname(args.path)!==build)return;
    const name=path.basename(args.path);
    const text=require('node:child_process').execFileSync('git',
      ['-C',repo,'show',rev+':apex/build/'+name],{encoding:'utf8'});
    return {contents:text+(name==='rig.js'?'\nexport function connectHeaders(){throw Error("New header law on the old mesh")}':''),loader:'js'};
   });
  }});
 }
 const js=(await esbuild.build({absWorkingDir:build,plugins,stdin:{contents:fs.readFileSync(path.join(__dirname,'film-stage.js'),'utf8'),resolveDir:build},loader:{'.webp':'dataurl'},bundle:true,write:false,format:'iife'})).outputFiles[0].contents;
 const server=http.createServer((req,res)=>{
  if(req.url==='/engine'&&id===3){
   res.setHeader("Content-Type","application/wasm");res.end(fs.readFileSync(path.join(build,'engine.wasm')));return;
  }
  if(req.url==='/js'){res.setHeader("Content-Type","text/javascript");res.end(js);return}
  const tag=req.url.slice(5);
  if(req.url.startsWith('/car/')&&tags.includes(tag)){
   res.setHeader('Content-Type','model/gltf-binary');
   fs.createReadStream(model(tag)).pipe(res);return;
  }
  res.setHeader("Content-Type","text/html");res.end('<!DOCTYPE html><script src="/js"></script>');
 });
 await new Promise(resolve=>server.listen(0,"127.0.0.1",resolve));
 const b=await chromium.launch({executablePath:'/usr/bin/chromium',args:['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-dev-shm-usage']});
 try{
  const p=await b.newPage(),started=Date.now();
  let error;
  p.on('pageerror',e=>{console.error(e.message);error=e});
  p.on('console',m=>{if(m.type()==='error'){error=Error(m.text());console.error(m.text().slice(0,1200))}});
  await p.goto('http://127.0.0.1:'+server.address().port,{timeout:120000});

  for(const tag of tags){
    console.log(tag,await p.evaluate(options=>window.mount(options),{id,tag,width,tune}));
    for(const [n,swatches] of palettes.entries())if(n>=skip)for(const item of views.trim().split(/\s+/)){
     const [key,mode='on',stamp='1.54']=item.split(':'),seconds=Number(stamp);
     if(!shots[key]||!/^[a-z0-9_-]+$/.test(key)||!['on','day','off','jet','brake','lift','part','focus','smile','blink','half','open','reverse','fog','dipped'].includes(mode)||!Number.isFinite(seconds))throw Error('Bad shot '+item);
     const file=path.join(dir,(tune?'cab'+n+'-':'')+(fx?'fx-':'')+(hi?'web-':'fast-')+tag+'-'+item.replaceAll(':','-')+'.jpg');
     const [image,triangles,calls]=await p.evaluate(settings=>window.take(settings),{shot:shots[key],mode,seconds,fx,swatches});
     const frame=Buffer.from(image,'base64');
     if(error)throw error;
     if(frame.length<5900)throw Error('Empty view '+file+' '+frame.length);
     fs.writeFileSync(file+'.tmp',frame);fs.renameSync(file+'.tmp',file);
     console.log(Math.round((Date.now()-started)*.001),tag,n,item,frame.length,triangles,calls);
    }
  }
 }finally{await b.close();server.close()}
})().catch(err=>{console.error(err);process.exit(1)})
