// Run from apex. Use the original hosted 05 directory, with the first
// scene file held until the screenshot. The 06 test holds the last master.
const {chromium}=require('playwright');
const fs=require('node:fs'),path=require('node:path'),http=require('node:http');
const root=path.resolve(process.argv[2]);
const dir=path.resolve(__dirname,'../media/track/06/nine');
const art=path.resolve(dir,'startup05.png');
fs.mkdirSync(dir,{recursive:true});
let release;
const server=http.createServer((req,res)=>{
 const file=new URL(req.url,'http://localhost').pathname;
 const f=path.resolve(root,'.'+(file==='/'?'/index.html':file));
 if(!f.startsWith(root+path.sep)||!fs.statSync(f,{throwIfNoEntry:false})?.isFile()){
   res.writeHead(404);res.end();return;
 }
 const send=()=>{
   res.writeHead(200,{'Content-Type':({'.js':'text/javascript','.woff2':'font/woff2','.html':'text/html'})[path.extname(f)]||'application/octet-stream'});
   if(req.method==='HEAD'){res.end();return}
   fs.createReadStream(f).pipe(res);
 };
 if(!release&&file.startsWith('/assets/')){release=send;return}
 send();
});
(async()=>{
 await new Promise(res=>server.listen(0,'127.0.0.1',res));
 const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/chromium',args:['--no-sandbox','--disable-dev-shm-usage']});
 try{
  const p=await b.newPage({viewport:{width:960,height:600}});
  await p.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'commit'});
  await p.waitForFunction(()=>document.querySelector('#loadline')?.textContent.includes(' MB')&&parseFloat(document.querySelector('#loadbar').style.width)>9,null,{polling:70,timeout:97000});
  await p.evaluate(()=>document.fonts.ready.then(()=>true));
  await p.screenshot({path:art});console.log(art);
 }finally{await b.close();server.close();}
})().catch(e=>{console.error(e);server.close();process.exitCode=1});
