// Exercise the downloaded viewer on loopback. Check that no resource comes from a remote host.
const fs=require('fs'),path=require('path');
const http=require("node:http"),{chromium}=require("playwright");
const assert=require("node:assert/strict");
(async()=>{
 const root=process.cwd();
 const httpServer=http.createServer((req,res)=>{
   const dest=path.resolve(root,'.'+decodeURIComponent(req.url.split('?')[0]));
   if(!dest.startsWith(root+path.sep)||!fs.statSync(dest,{throwIfNoEntry:false})?.isFile()){
     res.writeHead(req.url==='/favicon.ico'?204:404);res.end();return;
   }
   res.setHeader("Content-Type",({'.jpg':'image/jpeg','.png':'image/png','.html':'text/html;charset=UTF-8'})[path.extname(dest)]||"application/octet-stream");
   fs.createReadStream(dest).pipe(res);
 });
 await new Promise(resolve=>httpServer.listen(0,'127.0.0.1',resolve));
 const address='http://127.0.0.1:'+httpServer.address().port+'/';
 const browser=await chromium.launch({executablePath:process.env.CHROME||"/usr/bin/chromium",args:["--no-sandbox","--disable-dev-shm-usage"]});
 const dir=process.env.DST||"dev/album";
 fs.mkdirSync(dir,{recursive:true});
 try{
  for(let target of process.argv.slice(2)){
    const file=/^[0-7]$/.test(target)?"show/full/"+target+"/Compare.html":target;
    const p=await browser.newPage({viewport:{width:1456,height:884}});
    const errors=[];
    p.setDefaultTimeout(85000);
    p.on("pageerror",e=>errors.push(e.message));
    p.on("requestfailed",r=>errors.push(r.url().slice(-150)));
    await p.route('**/*',r=>r.request().url().startsWith(address)?r.continue():r.abort());
    await p.goto(address+file);
    const road=target.includes('real/')||target.includes('Road-cars');
    let tag=target.startsWith('show/real/')?'road-'+target.split('/')[2]:path.basename(target);
    await p.evaluate(()=>document.fonts.ready.then(()=>true));
    const inspect=async()=>await p.evaluate(async()=>{
       let imgs=Array.from(document.querySelectorAll('#a,#b'));
       await Promise.all(imgs.map(x=>x.decode()));
       return [document.querySelector('#who').textContent,document.querySelector('#caption').textContent,
            document.documentElement.scrollWidth-window.innerWidth,...imgs.map(x=>x.naturalWidth)];
    });
    let start=await inspect();
    assert(start[0].length&&start[4]>0);
    if(/^[0-7]$/.test(target)||target.startsWith('show/real/'))assert.equal(start[4],3840);
    await p.screenshot({path:dir+'/'+tag+'-film.jpg',quality:91});
    if(road){await p.locator('#outline').click();assert.equal(await p.locator('.holder svg path').count(),4);await p.locator('#outline').click();}
    for(const i of (road?[2,3,4]:[1,2,3,4])){
       await p.locator('#kinds button').nth(i).click();
       let before=await inspect();
       if(i>1){
          assert.equal(before[3],before[4]);
          await p.keyboard.press('ArrowRight');
          let after=await inspect();assert.notEqual(after[1],before[1]);
          if(i===4)await p.keyboard.press('ArrowLeft');else await p.locator('#prev').click();
          assert.equal((await inspect())[1],before[1]);
          if(i===2){
            await p.screenshot({path:dir+'/'+tag+'-orbit.jpg',quality:90});
            await p.locator('#split').click();
            await p.locator('#plus').click();
            await p.locator('#reset').click();
            await p.locator('#split').click();
          }
       }else await p.screenshot({path:dir+'/'+tag+'-art.jpg',quality:92});
    }
    const n=await p.locator('#fleet button').count();
    if(n>1){
     assert.equal(n,road?7:8);
     const names=new Set();
     for(let i=0;i<n;i++){
       await p.keyboard.press('Shift+ArrowRight');
       const cur=await inspect();names.add(cur[0]);
       assert(cur[3]>0&&cur[3]===cur[4]);
       await p.locator('#kinds button').nth(0).click();
       assert((await inspect())[3]>0);
       if(!road)await p.locator('#kinds button').nth(1).click();
       assert((await inspect())[4]>0);
       await p.locator('#kinds button').nth(3).click();
     }
     assert.equal(names.size,n);console.log("Model and reference switch passed",n);
    }
    await p.setViewportSize({width:390,height:844});
    await p.locator('#kinds button').nth(3).click();
    let mobile=await inspect();
    await p.screenshot({path:dir+'/'+tag+'-mobile.jpg',quality:88});
    assert.deepEqual(errors,[]);
    assert(mobile[2]<=1,'Overflow of '+mobile[2]);
    console.log('Verified local album',target,start,mobile);
    await p.close();
  }
 }finally{await browser.close();httpServer.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
