// Run node tests/studio.cjs <older build directory> <output> <model IDs...>
const path=require('node:path'),http=require('node:http'),fs=require('node:fs');
const {chromium}=require('playwright');
const build=path.resolve(__dirname,'../build'),old=path.resolve(process.argv[2]),dst=path.resolve(process.argv[3]);
const esbuild=require(path.join(build,'node_modules/esbuild'));
const alias={name:"old-rig",setup(ctx){
 ctx.onResolve({filter:/^previous-rig$/},()=>({path:'rig.js',namespace:"old"}));
 ctx.onResolve({filter:/^\.\/emitters$/,namespace:'old'},()=>({path:'emitters.js',namespace:"old"}));
 ctx.onLoad({filter:/.*/,namespace:'old'},args=>({contents:fs.readFileSync(path.join(old,args.path),'utf8'),resolveDir:build}));
}};
(async()=>{
 const js=(await esbuild.build({absWorkingDir:build,stdin:{contents:fs.readFileSync(path.join(__dirname,'studio.js'),'utf8'),resolveDir:build},plugins:[alias],loader:{'.webp':'dataurl'},bundle:true,write:false,format:'iife'})).outputFiles[0].contents;
 const server=http.createServer((req,res)=>{
  if(req.url==='/js'){res.setHeader("Content-Type","text/javascript");res.end(js);return}
  if(/^\/car\/(8|9|1[0-4])$/.test(req.url)){
   res.setHeader('Content-Type','model/gltf-binary');
   fs.createReadStream(path.join(build,"models",req.url.slice(5)+'.glb')).pipe(res);return;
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
  for(let id of process.argv.slice(4).map(Number)){
   if(!Number.isInteger(id)||id<8||id>=15)throw Error("Bad selection");
   const dir=path.join(dst,''+id);fs.mkdirSync(dir,{recursive:true});
   for(const phase of ['before','after']){
    await p.evaluate(([id,phase])=>window.mount(id,phase==='after'),[id,phase]);
    for(const key of (process.env.SHOTS||'front side rear brake beam reverse').split(' ')){
     if(!/^[a-z]+$/.test(key))throw Error('Bad shot');
     const file=path.join(dir,phase+'-'+key+'.jpg');
     const frame=Buffer.from(await p.evaluate(key=>take(key),key),'base64');
     if(error)throw error;
     if(frame.length<9500)throw Error('Empty view '+file+' '+frame.length);
     fs.writeFileSync(file+'.tmp',frame);fs.renameSync(file+'.tmp',file);
     console.log(Math.round((Date.now()-started)*.001),id,phase,key,frame.length);
    }
   }
  }
 }finally{await b.close();server.close()}
})().catch(err=>{console.error(err);process.exit(1)})
