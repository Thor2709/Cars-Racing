// Count response bodies on a clean browser profile. No browser cache, credentials,
// compression negotiation or third-party requests are involved on this local server.
const {chromium}=require("playwright"),fs=require("node:fs"),path=require("node:path");
const assert=require("node:assert/strict"),z=require('node:zlib');
const web=path.resolve(process.argv[2]),tag=process.argv[3],result={label:tag,phases:[]};
assert(/^[0-9a-z]+$/i.test(tag));
const dir=path.resolve(__dirname,'../dev/transfer');fs.mkdirSync(dir,{recursive:true});
const entries=[],faults=[];
let index=0,amount=0,total=0,requests=0;
function measure(label){
 const list=entries.slice(index);index=entries.length;
 const bytes=list.reduce((a,b)=>a+b.bytes,0);
 amount+=bytes;
 total+=list.reduce((a,b)=>a+b.encoded,0);requests+=list.length;
 result.phases.push({label,bytes,amount,requests,total,entries:list});
 console.log(label,'+',bytes,'total',amount,'GET',requests,'gzip text',total);
 fs.writeFileSync(path.join(dir,tag+'.json'),JSON.stringify(result,null,2)+'\n');
}
const host=require("node:http").createServer((req,res)=>{
 const url=new URL(req.url,"http://127.0.0.1");
 let uri=url.pathname;if(uri==='/')uri='/index.html';
 const f=path.resolve(web,'.'+uri);
 if(uri==='/favicon.ico'){res.writeHead(204);res.end();return}
 if(!f.startsWith(web+path.sep)||!fs.statSync(f,{throwIfNoEntry:false})?.isFile()){
  faults.push(uri);res.writeHead(404);res.end();return
 }
 const m=({'.js':'text/javascript','.html':'text/html','.json':'application/json','.webp':'image/webp','.jpg':'image/jpeg','.woff2':'font/woff2','.svg':'image/svg+xml','.wasm':'application/wasm'})[path.extname(f)]||"application/octet-stream";
 res.setHeader("Content-Type",m);
 res.setHeader("Content-Length",fs.statSync(f).size);
 if(req.method==="HEAD"){res.end();return;}
 const bytes=fs.statSync(f).size;
 const encoded=m.startsWith('text/')||m.includes('json')?z.gzipSync(fs.readFileSync(f),{level:6}).length:bytes;
 entries.push({uri,bytes,encoded});
 fs.createReadStream(f).pipe(res);
});
(async()=>{
 await new Promise(fn=>host.listen(0,"127.0.0.1",fn));
 const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/chromium',args:['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-dev-shm-usage']});
 try{
  const p=await b.newPage({viewport:{width:810,height:506}});
  p.setDefaultTimeout(520000);
  p.on('console',c=>{if(c.type()==="error")console.error(c.text().slice(0,512));});
  p.on('pageerror',e=>{console.error(e);faults.push(e.message)});
  p.on('requestfailed',r=>{if(r.method()!=='HEAD')faults.push([r.url(),r.failure()?.errorText])});
  const gate=async fn=>p.waitForFunction(fn,null,{polling:80});
  const settle=async()=>{await p.evaluate(()=>document.fonts.ready.then(()=>true));await p.waitForLoadState('networkidle')};
  await p.addInitScript(()=>{window.requestAnimationFrame=fn=>{window.doFrame=fn}});
  await p.goto("http://127.0.0.1:"+host.address().port+"/?review&stream");
  await gate(()=>document.querySelector('#load').hidden||/Unable to start|could not load|failed|cannot read|retry|is not defined/i.test(document.querySelector('#load').textContent));
  assert.equal(await p.evaluate(()=>document.querySelector('#load').hidden),true,await p.evaluate(()=>document.querySelector('#load').textContent));
  await settle();measure("grid");
  if(process.argv.includes('menu'))return;
  await p.evaluate(async()=>{if(window.review)await review.race(false);else document.getElementById("start").click()});
  await gate(()=>window.review&&review.mode==='race');
  await settle();measure("first race");
  assert.equal(await p.evaluate(()=>review.grid.length),8);
  await p.evaluate(async()=>{await review.home();await review.hourReady?.(2);review.hour=2;review.position();});
  await gate(()=>review.hour===2);
  await settle();measure("night");
  if(process.argv.includes('sky')){
    await p.evaluate(()=>document.getElementById('nightView').click());
    await gate(()=>review.lens.open);
    await settle();measure('telescope');
  }
  assert.deepEqual(faults,[]);
 }finally{await b.close();host.close();}
})().catch(e=>{console.error(e);process.exitCode=1;host.close()});
