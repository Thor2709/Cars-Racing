// Run node tests/startup12.cjs /path/to/hosted-game [--save].
// Withhold the last full-detail model block until the other bytes arrive.
// Then cut the connection and exercise a complete game session.
const {chromium}=require("playwright");
const fs=require("node:fs"),http=require("node:http"),path=require("node:path");
const assert=require("node:assert/strict");
const web=path.resolve(process.argv[2]),root=path.resolve(__dirname,'..');
const plans=JSON.parse(fs.readFileSync(path.join(web,'masters/catalogue.json')));
const held=plans.at(-1).blocks.at(-1)[0].split('?')[0].slice(1);
const folder=path.resolve(process.env.APEX_TEST_OUT||path.join(root,'dev/transfer'));
const list=[],issues=[],later=[],written=[],responses=[],earlySignals=[];
const tree=base=>fs.readdirSync(base,{withFileTypes:true}).flatMap(r=>{
 const p=path.join(base,r.name);
 return r.isDirectory()?tree(p):['/'+path.relative(web,p).replaceAll('\\','/')];
});
const expected=tree(web).sort();
const result={mode:"All files before the garage. Held one real master GLB block, then disconnected the browser.",held,expected:expected.length};
fs.mkdirSync(folder,{recursive:true});
let release,ready=false;
const server=http.createServer((req,res)=>{
 const {pathname}=new URL(req.url,'http://127.0.0.1');
 const key=pathname==='/'?'/index.html':pathname;
 if(!expected.includes(key)){issues.push('Unexpected '+key);res.writeHead(404);res.end();return}
 const p=path.join(web,key);
 const mime=({'.html':'text/html','.js':'text/javascript','.json':'application/json','.webp':'image/webp','.jpg':'image/jpeg','.txt':'text/plain'})[path.extname(key)]||'application/octet-stream';
 const len=fs.statSync(p).size;
 const send=()=>{
    res.writeHead(200,{'Content-Type':mime,'Content-Length':len,'Cache-Control':'no-store'});
    if(req.method==='HEAD')res.end();else{res.on('finish',()=>written.push(key));fs.createReadStream(p).pipe(res);}
 };
 if(req.method==='HEAD'){send();return}
 list.push({key,len});
 if(key===held&&!release){release=send;return}
 send();
});
(async()=>{
 await new Promise(res=>server.listen(0,'127.0.0.1',res));
 const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/chromium',args:['--no-sandbox','--autoplay-policy=no-user-gesture-required','--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-dev-shm-usage']});
 try{
    const c=await b.newContext({viewport:{width:960,height:600}});
    const p=await c.newPage();
    p.setDefaultTimeout(360000);
    p.on('pageerror',e=>{issues.push(e.message);console.error(e)});
    p.on('console',e=>{if(e.type()==='error'){issues.push(e.text().slice(0,270));console.error(e.text().slice(0,270))}});
    c.on('request',r=>{if(ready&&/^https?:/.test(r.url()))later.push(r.url())});
    p.on('response',r=>{
       if(!/^https?:/.test(r.url())||r.request().method()==='HEAD')return;
       const name=new URL(r.url()).pathname;
       if(!r.ok())issues.push([name,r.status()]);
       responses.push(name==='/'?'/index.html':name);
    });
    p.on('requestfailed',r=>{
       if(!/^https?:/.test(r.url()))return;
       const signal=[r.method(),new URL(r.url()).pathname,r.failure()?.errorText];
       // Chromium can emit ERR_ABORTED for a consumed stream, including
       // the document HEAD. Record it, then require a complete server write,
       // a successful HTTP response and a digest for every asset packet.
       if(!ready&&signal[2]==='net::ERR_ABORTED')earlySignals.push(signal);
       else issues.push(signal);
    });
    // Freeze the animation loop between actions. Network and physics are real.
    await p.addInitScript(()=>{window.requestAnimationFrame=fn=>{window.captureFrame=fn}});
    const until=(fn,timeout=310000)=>p.waitForFunction(fn,null,{polling:130,timeout});
    await p.goto('http://127.0.0.1:'+server.address().port+'/?review&stream&quick',{waitUntil:'commit'});
    try{
       await until(()=>document.querySelector('#loadline')?.textContent.includes(' files')&&
         /(\d+) \/ (\d+) files/.test(document.querySelector('#loadline').textContent)&&
         document.querySelector('#loadline').textContent.split('·')[1].split(' / ').map(v=>parseInt(v,10)).reduce((a,b)=>b-a)===1||document.getElementById('load')?.textContent.includes('could not load'),95000);
       console.log('Requested',list.length,expected.length,'missing',expected.filter(k=>!list.some(f=>f.key===k)).slice(0,3));
       assert.equal(typeof release,'function');
       assert.deepEqual(list.map(f=>f.key).sort(),expected);
       result.progress=await p.evaluate(()=>({
          menuLocked:!document.querySelector('#load').hidden&&!window.review,
          amount:document.querySelector('#loadline').textContent
       }));
       console.log(result.progress);
       assert(result.progress.menuLocked);
       await p.screenshot({path:path.join(folder,'full-startup.png')});
    }finally{release?.();}
    await until(()=>document.querySelector('#load').hidden||/could not load|Unable to start|failed|not defined/i.test(document.getElementById('load').textContent));
    const snapshot=await p.evaluate(()=>[document.getElementById('load').hidden,document.getElementById('load').textContent,window.__apexDownload]);
    assert(snapshot[0],snapshot[1]);
    assert.equal(snapshot[2].cars,plans.length);
    result.startup={requests:list.length,bytes:list.reduce((n,x)=>n+x.len,0),payload:snapshot[2].bytes,packets:snapshot[2].files};
    console.log('Ready',result.startup);
    await p.waitForLoadState('networkidle');
    result.hashChecks=await p.evaluate(()=>globalThis.__apexDownload.verified);
    assert.equal(result.hashChecks,result.startup.packets);
    assert.deepEqual(written.sort(),expected);
    assert.deepEqual(responses.sort(),expected);
    result.earlySignals=earlySignals;
    console.log('Completed writes',written.length,'HTTP success',responses.length,'verified',result.hashChecks,'browser notices',earlySignals.length);
    ready=true;
    await c.setOffline(true);
    const noRequests=()=>{
       assert.deepEqual(list.map(f=>f.key).sort(),expected);
       assert.deepEqual(later,[]);assert.deepEqual(issues,[]);
    };
    result.standard=[];result.original=[];
    const smoke=process.argv.includes('--smoke');
    const order=smoke?[15,16]:plans.map((v,i)=>i);
    for(const id of order){
       await p.evaluate(async id=>{review.select(id);await review.garageManager.ready(id);review.position();},id);
       await until(()=>!!review.fleet[review.chosen]&&document.getElementById("progress").hidden);
       assert.equal(await p.evaluate(()=>review.chosen),id);
       result.standard.push(id);
       if(smoke){noRequests();console.log('Wagon loaded',id);continue;}
       await p.evaluate(()=>document.getElementById('quality').click());
       await until(()=>review.garageManager.master===review.chosen||document.querySelector('#quality').textContent.includes('Retry'));
       const [master,why]=await p.evaluate(()=>[review.garageManager.master,document.getElementById('quality').title]);
       assert.equal(master,id,why);
       result.original.push(id);
       await p.evaluate(()=>{review.position();document.getElementById('quality').click();review.garageManager.finish([review.chosen]);});
       noRequests();console.log('Standard and detailed',id);
    }
    result.hours=[];
    for(const h of [0,1,3,2]){
       await p.evaluate(h=>{review.hour=h;review.position();},h);
       if(h===2){
          await p.evaluate(()=>document.getElementById('nightView').click());
          await until(()=>review.lens.open);
          await p.evaluate(()=>review.lens.leave());result.sky=true;
       }
       result.hours.push(await p.evaluate(()=>review.hour));
       noRequests();
    }
    assert.deepEqual(result.hours,[0,1,3,2]);
    result.gridTyres=await p.evaluate(()=>{
       const g=review,w=g.w, change=(id,val,type='change')=>{
          const control=document.getElementById('opt-'+id);
          if(!control||control.disabled)throw Error('Unusable menu '+id);
          control.value=String(val);control.dispatchEvent(new Event(type));
       };
       g.settings.show(1);
       const tyre=new Float32Array(w.memory.buffer,w.thermal_data(),w.thermal_stride()),log=new Float32Array(w.memory.buffer,w.corner_data(),w.corner_stride());
       const read=()=>[tyre[1],tyre[3],tyre[4],log[8]];
       change('startingWear',80,'input');
       change('preparation',1);const cold=read();
       g.settings.set('surface',2);const wet=read();
       change('preparation',2);const hot=read();
       g.settings.set('surface',0);
       change('preparation',0);change('startingWear',0,'input');
       document.getElementById('closePrefs').click();
       return {cold,wet,hot,warm:read()};
    });
    console.log('Grid states',result.gridTyres);
    const {cold,wet,hot,warm}=result.gridTyres;
    assert(cold[0]===20&&wet[0]===13&&hot[0]===112&&Math.abs(hot[3]-.8)<1e-5&&warm[0]===69&&warm[3]===0);
    await p.evaluate(async()=>{review.prefs.laps=1;document.getElementById('mixed').click();await review.race(true)});
    await until(()=>review.mode==='race');
    result.instruments=await p.evaluate(()=>{
        const g=review;
        g.settings.show(1);
        const locked=['preparation','startingWear'].every(id=>document.getElementById('opt-'+id).disabled);
        document.getElementById('closePrefs').click();
        g.settings.set('telemetry',true);
        const pages=[14,13,12].map(n=>{
           g.settings.set('channel',n);g.driveHUD.update(g.prefs,g.chosen,0,false,0,0);
           return [document.getElementById('wheelPage').textContent,document.getElementById('tyres').textContent];
        });
        return {locked,pages};
    });
    console.log(result.instruments);
    const pages=result.instruments.pages;
    assert(result.instruments.locked&&pages[0][1].includes('32.0°C')&&pages[0][1].includes('kW')&&pages[1][1].includes('Gas')&&pages[2][1].includes('L '));
    await p.evaluate(()=>{review.hour=0;review.position();});
    console.log('Race ready with dashboard locked');
    result.audio=await p.evaluate(async()=>{
       const game=window.review;
       const button=document.getElementById('sound');
       if(!game.audio)button.click();
       const a=game.audio;
       if(!a)throw Error('Audio toggle did not start');
       await a.ctx.resume();
       const actual=await a.ready;
       game.prefs.volume=77;game.prefs.motor=92;game.prefs.tyres=88;game.prefs.rivals=61;
       for(let j=0;j<430;j++)game.w.tick(0,0,0,1,game.chosen,0);
       game.speed=430/120;
       game.view=6;
       game.step(performance.now());
       await new Promise(r=>setTimeout(r,390));
       const a0=await a.status();
       button.click();
       await new Promise(r=>setTimeout(r,280));
       const a1=await a.status();
       button.click();game.view=0;game.step(performance.now());
       await new Promise(r=>setTimeout(r,390));
       const a2=await a.status();
       button.click();
       return {actual,blocks:a0.blocks,id:a0.parameters[0],car:game.chosen,cam:a0.parameters[10],rpm:a0.parameters[1],
         meterRpm:a0.meters[22],activity:a0.meters[26],peak:a0.meters[24],guards:a0.meters[23],load:a0.parameters[14],rub:a0.parameters[13],
         registered:a0.parameters.filter((x,n)=>n>=48&&(n-48)%8===0&&n<104),mute:a1.paused,unmute:!a2.paused&&a2.blocks>a1.blocks&&a2.parameters[10]===0};
    });
    console.log('Sound after disconnect',result.audio);
    assert.equal(result.audio.actual,'worklet');assert(result.audio.activity>0&&result.audio.rpm>500&&result.audio.load>1&&result.audio.peak>0);
    assert(result.audio.cam===1&&result.audio.unmute&&result.audio.mute&&result.audio.guards===0&&result.audio.id===result.audio.car);
    assert.deepEqual(result.audio.registered,await p.evaluate(()=>review.grid.slice(1)));
    noRequests();
    await p.evaluate(()=>{review.w.reset(review.L);review.w.distance_laps(1,1);review.speed=0;});
    result.race=await p.evaluate(()=>{
       const {w,state,chosen,grid}=review;
       let n=0;
       for(;n<27000&&!state.every(t=>t[16]>0);n++){
          w.tick(0,0,0,1,chosen,0);
          if(n%480===0)review.position();
       }
       review.position();review.hud();
       return {grid,ticks:n,seconds:state.map(x=>+x[16].toFixed(3))};
    });
    assert(result.race.seconds.length===8&&result.race.seconds.every(x=>x>0));
    console.log('Eight finishers',result.race);
    await p.evaluate(()=>review.home());
    noRequests();
    result.requests_after_garage=later.length;
    const data=JSON.stringify(result,null,1)+'\n';
    console.log('Upfront test passed',result.race, 'requests after ready',later.length);
    fs.writeFileSync(path.join(folder,smoke?'smoke.json':'startup12.json'),data);
    if(!smoke&&process.argv.includes('--save'))fs.writeFileSync(path.join(root,'docs/Startup12Check.json'),data);
 }finally{await b.close();server.close();}
})().catch(e=>{console.error(e);server.close();process.exitCode=1});
