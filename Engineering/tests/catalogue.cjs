const { chromium }=require('playwright'),fs=require('fs'),{pathToFileURL}=require('url'),path=require('path'),assert=require('assert');
(async()=>{
 const launch=await chromium.launch({executablePath:'/usr/bin/chromium',args:['--no-sandbox','--disable-dev-shm-usage']});
 const folder=process.env.DST||'dev/catalogue';
 fs.mkdirSync(folder,{recursive:true});
 try{
 const index=path.resolve(process.argv[2]||'show/test.html'),baseDir=path.dirname(index);
 const server=require('http').createServer((req,res)=>{
  const u=decodeURIComponent(req.url.split('?')[0]).slice(1);
  const loc=u===''?index:path.resolve(baseDir,u);
  if(!loc.startsWith(baseDir+path.sep)||!fs.existsSync(loc)||!fs.statSync(loc).isFile()){res.writeHead(204);res.end();return;}
  res.setHeader('Content-Type',loc.endsWith('.html')?'text/html;charset=utf-8':loc.endsWith('.png')?'image/png':'image/jpeg');
  fs.createReadStream(loc).pipe(res);
 });
 await new Promise(ok=>server.listen(0,'127.0.0.1',ok));server.unref();
 const p=await launch.newPage({viewport:{width:1320,height:805}});
 p.on("console",c=>{if(c.type()==='error')console.log(c.text().slice(0,144));});
 p.on("pageerror",e=>{console.log(e.message,e.stack?.slice(0,170));process.exitCode=1;});
 let snap=async name=>{
   await p.evaluate(()=>Promise.all(['a','b'].map(k=>document.getElementById(k).decode())));
   const s=await p.evaluate(()=>[document.documentElement.scrollWidth,innerWidth,document.getElementById('a').naturalWidth,document.getElementById('b').naturalWidth,document.getElementById('who').textContent]);
   console.log(name,s.join('/'));
   assert(s[0]<=s[1]+1&&s[2]>0&&s[3]>0);
   await p.screenshot({path:folder+'/'+name+'.jpg',quality:90});
 };
 await p.goto('http://127.0.0.1:'+server.address().port+'/',{waitUntil:'domcontentloaded',timeout:120000});
 await p.locator('#who').filter({hasText:/[A-Z]/i}).waitFor();
 await snap('entry');
 if(await p.locator('#fleet button').count()>1)await p.locator('#fleet button').nth(3).click();
 await p.click('#outline');await snap('compare');assert(await p.locator('.holder svg path').count()>=4);
 await p.click('#split');await p.click('#plus');await p.focus('#handle');await p.keyboard.press("ArrowRight");await snap("wipe");
 assert((await p.locator('#handle').getAttribute('aria-valuenow'))==="52");
 await p.click('#split');await p.click('#reset');
 await p.locator('#kinds button').nth(1).click();await snap('print');
 await p.locator('#kinds button').nth(2).click();await p.click('#next');await p.click('#prev');
 assert((await p.locator('#strip button').count())===24);await snap('orbit');
 await p.selectOption('#left','Workshop');await p.click('#spin');await p.locator('#where').filter({hasText:/^(?!30°)/}).waitFor({state:'visible'});await p.click('#spin');
 for(const [j,width,height] of [[3,390,843],[4,360,770],[0,345,715],[1,480,820],[2,814,450]]){
  await p.setViewportSize({width,height});
  await p.locator('#kinds button').nth(j).click();
  await p.evaluate(()=>scrollTo(0,0));await snap("mobile"+j);
 }
 await p.setViewportSize({width:1280,height:820});await p.locator('#kinds button').nth(0).click();
 let n=await p.locator('#fleet button').count();
 if(n>1)for(let i=0;i<n;i++){
   await p.locator('#fleet button').nth(i).click();
   await p.evaluate(()=>Promise.all([document.getElementById('a').decode(),document.getElementById('b').decode()]));
 }
 console.log("Catalogue switched",n,"cars.");
 }finally{await launch.close();}
})().catch(e=>{console.error(String(e).slice(0,350));process.exitCode=1;});
