// NODE_PATH should point to build/node_modules. Set SWIFT=1 for a CPU run.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http');
const {chromium}=require('playwright'),esbuild=require('esbuild');
const dir=path.resolve(process.argv[2]),out=path.resolve(process.argv[3]);
const ids=process.argv.slice(4).map(Number);
const specs=require('./panels.json');
const bundle=esbuild.buildSync({entryPoints:[path.join(__dirname,'studio.js')],bundle:true,
 nodePaths:[path.resolve(__dirname,'../../build/node_modules')],write:false,loader:{'.webp':'dataurl'}}).outputFiles[0].contents;
const server=http.createServer((req,res)=>{
 const p=req.url;
 if(p==='/'){res.setHeader('content-type','text/html');res.end('<!doctype html><link rel="icon" href="data:,"><body><script src="/studio.js"></script></body>');return;}
 if(p==='/studio.js'){res.setHeader('content-type','text/javascript');res.end(bundle);return;}
 if(/^\/(?:[89]|1[0-6])\.glb$/.test(p)){
  const f=path.join(dir,p.slice(1));
  if(fs.existsSync(f)){res.setHeader('content-type','model/gltf-binary');fs.createReadStream(f).pipe(res);return;}
 }
 res.writeHead(404).end();
});
(async()=>{
 fs.mkdirSync(out,{recursive:true});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const args=['--disable-dev-shm-usage'];
 if(process.env.SWIFT==='1')args.push('--enable-unsafe-swiftshader','--use-angle=swiftshader');
 const browser=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/chromium',args});
 try{
  const errors=[],page=await browser.newPage();
  page.on('pageerror',e=>errors.push(e.message));
  page.on('console',m=>{if(m.type()==='error'){errors.push(m.text().slice(0,1000));console.error(errors.at(-1));}});
  await page.goto('http://127.0.0.1:'+server.address().port);
  for(const id of ids){
   await page.evaluate(id=>window.loadCar(id),id);
   const views=Object.entries(specs).filter(([key,s])=>s.id===id);
   const k=id===14||id===16?169:191;
   for(const [name,yaw,rotation,light,brake] of [
    ['tail',131,.33,-1,false],['nose',-42,-.41,-1,false],
    ['stop',-145,1.16,1,true],['low',24,1.74,1,false]]){
     views.push([id+'-'+name,{cam:[yaw,9.5,0,10,k,506,253],box:[0,0,1040,486],rotation,light,brake}]);
   }
   if(process.env.SET==='review'){
    // Same controlled exposure for all cars. A long lens keeps the
    // proportions readable straight on, with more depth in the corners.
    const large=id>=14||id===11, tall=id>=14;
    const center=id===11||id===14?583:id===10?560:id===13?575:567;
    const sidemag=id===14?205:large?215:237;
    views.length=0;
    for(const [name,yaw,pitch,range,mag,rotation] of [
      ['front',0,2.25,17,tall?254:285,.81],
      ['side',id===8||id>=14?90:-90,1.6,45,sidemag,-.52],
      ['rear',180,2.6,17,tall?254:285,-.35],
      ['approach',-38,11.5,10,large?216:238,.29],
      ['depart',id===10?151:136,9,11,id===10?252:large?215:228,-.68],
      ['above',-90,64,15,sidemag*.91,1.03],
    ]){
     const h=name==='above'?610:514;
     const cy=h*.5+(tall?21:6);
     views.push([id+'-'+name,{cam:[yaw,pitch,0,range,mag,center,cy],box:[0,0,1140,h],rotation,frame:true}]);
    }
   }
   for(const [key,s] of views){
    if(process.env.ONLY&&!new RegExp(process.env.ONLY).test(key))continue;
    const data=await page.evaluate(s=>window.expose(s),{...s,size:+(process.env.SCALE||1.5)});
    fs.writeFileSync(path.join(out,key+'.png'),Buffer.from(data,'base64'));console.log(id,key);
   }
  }
  if(errors.length)throw Error(errors.join('\n'));
 }finally{await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1}).finally(()=>server.close());
