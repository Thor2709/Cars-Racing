const http=require('http'),fs=require('fs'),path=require('path'),{chromium}=require('playwright');
const app=path.resolve(__dirname,'..'),where=path.join(app,'build');
const build=require(path.join(where,'node_modules/esbuild'));
const {STAGE='draft',W='1152',H='648',DST='dev/road05/view',MODES='driver detail'}=process.env;
const dir=path.resolve(app,DST);
fs.mkdirSync(dir,{recursive:true});
const program=build.buildSync({stdin:{contents:fs.readFileSync(__dirname+'/driverseat.js','utf8'),resolveDir:where},write:false,bundle:true,platform:'browser'}).outputFiles[0].contents;
const server=http.createServer((q,res)=>{
 const url=q.url;
 if(url==='/'){
    res.setHeader('Content-Type','text/html');res.end('<body style="margin:0"><script src="/render.js"></script></body>');
 }else if(url==='/render.js'){
    res.setHeader('Content-Type','application/javascript');res.end(program);
 }else if(url==='/day'||/^\/(?:8|9|1[01234])\.glb$/.test(url)){
    const p=url==='/day'?where+'/env/sun0.webp':path.join(app,'road',STAGE,url);
    res.setHeader('Content-Type',url==='/day'?'image/webp':'model/gltf-binary');
    res.setHeader('Content-Length',fs.statSync(p).size);
    fs.createReadStream(p).pipe(res);
 }else{res.writeHead(204);res.end();}
});
(async()=>{
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/chromium',args:['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-dev-shm-usage']});
 try{
  const p=await b.newPage({viewport:{width:+W,height:+H}});
  p.setDefaultTimeout(350000);
  p.on('pageerror',e=>{console.error(e);process.exitCode=1;});
  p.on('console',c=>{if(c.type()==='error'){console.error(c.text());process.exitCode=1;}});
  await p.goto('http://127.0.0.1:'+server.address().port+'/');
  for(let id of process.argv.slice(2).map(Number)){
   for(let mode of MODES.split(' ')){
    const pos=await p.evaluate(args=>window.seatTest(...args),[id,mode,+process.env.UP||0,+process.env.PUSH||0]);
    await p.screenshot({path:dir+'/'+id+'-'+mode+'.jpg',quality:94});
    console.log(id,mode,JSON.stringify(pos));
    if(pos.some(v=>v.obstructed))process.exitCode=1;
   }
  }
 }finally{await b.close();server.close();}
})().catch(e=>{console.error(e);process.exit(1);});
