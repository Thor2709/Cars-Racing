// Bundle this function in launch.js. A single admission barrier includes the
// image atlas, every GLB, optional-detail packets, workers and sky textures.
// Fetches start together. Only decoding or GPU allocation may happen later.
async function initialDownload(plan,assetReader,inWindow) {
 const {files,masters,game,codecURL,workerURL}=plan;
 const $=id=>document.getElementById(id);
 const tasks=new Map(files.map(entry=>[entry.url,entry]));
 const packets=new Map(),images=new Map(),store=new Map();
 if(tasks.size!==files.length)throw Error('Duplicate launch record');
 const limit=files.reduce((n,item)=>n+item.len,0);
 const line=$('loadline'),bar=$('loadbar'),pct=$('loadpercent'),route=$('loadroute'),label=$('loadphase');
 const fmt=b=>(b/1e6).toFixed(1);
 let now=0,count=0,verified=0,shown=-Infinity,done=false;
 function progress(force=false) {
    if(!force&&performance.now()-shown<83)return;
    shown=performance.now();
    const percent=now/limit*100;
    bar.style.width=percent.toFixed(2)+'%';
    bar.setAttribute('aria-valuenow',String(Math.floor(percent)));
    pct.textContent=Math.floor(percent)+'%';
    route.style.strokeDashoffset=String(100-percent);
    line.textContent=fmt(now)+' / '+fmt(limit)+' MB  ·  '+count+' / '+tasks.size+' files';
 }
 progress(true);
 const gate=new AbortController();
 async function fetchOnce(item){
    const {url,len,hash}=item;
    const path=url.split('?')[0];
    for(let attempt=0;attempt<3;attempt++){
       let added=0;
       try{
          const res=await fetch(url,{signal:gate.signal,cache:attempt?'reload':'default'});
          if(!res.ok)throw Error('HTTP '+res.status);
          const body=res.body?.getReader();
          let bin;
          if(body){
             bin=new Uint8Array(len);
             for(;;) {
                const {done,value}=await body.read();
                if(done)break;
                if(value.length+added>len) {
                   await body.cancel();
                   throw Error('Unexpected file length');
                }
                bin.set(value,added);added+=value.length;now+=value.length;progress();
             }
          }else{
             bin=new Uint8Array(await res.arrayBuffer());
             added=bin.length;now+=added;
          }
          if(added!==len)throw Error('Incomplete file');
          if(globalThis.crypto?.subtle){
             const sum=await crypto.subtle.digest('SHA-256',bin);
             const hex=[...new Uint8Array(sum)].map(x=>x.toString(16).padStart(2,'0')).join('');
             if(hash!==hex)throw Error('Integrity check failed');
             verified++;
          }
          count++;progress(true);return bin;
       }catch(e){
          now-=added;
          if(attempt===2||gate.signal.aborted)throw Error(path+' • '+e.message);
       }
    }
 }
 function check(signal){if(signal?.aborted)throw new DOMException('Cancelled','AbortError')}
 // Keep the transfer function private. A missing packet after startup must
 // be reported rather than silently falling back to a network request.
 async function unpack(url,len,signal,size=len){
    check(signal);
    const bin=packets.get(url);
    if(!bin||bin.length!==len)throw Error('Missing startup data for '+url.split('?')[0]);
    if(size===len)return bin;
    const read=await reader;
    check(signal);
    const data=await read(bin,size);
    check(signal);
    if(data.length!==size)throw Error('Incorrect decoded size for '+url.split('?')[0]);
    return data;
 }
 // No additional HTTP requests are needed for the decoder workers.
 async function open() {
    const [wasm,worker]=await Promise.all([codecURL,workerURL].map(url=>jobs.get(url)));
    const module=await new Response(new Blob([wasm]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
    const script=URL.createObjectURL(new Blob([worker],{type:'text/javascript'}));
    return assetReader.openReader(module,script);
 }
 const program=import(game);
 const fonts=Promise.all([document.fonts.load('24px Race'),document.fonts.load('16px B')]);
 // Initiate every asset request in this task, regardless of which game
 // modes, grid entries or time of day the player will choose.
 const jobs=new Map(files.map(item=>[item.url,fetchOnce(item)]));
 const reader=open();
 const stage=async item=>{
    const {url,key,type,len,size,mime}=item;
    const data=await jobs.get(url);
    if(type==='image')images.set(key,URL.createObjectURL(new Blob([data],{type:mime})));
    if(type==='vehicle'||type==='master')packets.set(url,data);
    if(type==='scene'){
       if(len===size)store.set(key,data);
       else{
         const read=await reader,decoded=await read(data,size);
         if(decoded.length!==size)throw Error('Unexpected data in '+key);
         store.set(key,decoded);
       }
    }
 };
 try{
    const received=Promise.all(jobs.values()).then(()=>{
       done=true;progress(true);
       label.textContent='Preparing cars and circuit';
    });
    const [app]=await Promise.all([program,fonts,reader,received,...files.map(stage)]);
    if(!done||count!==files.length||now!==limit)throw Error('The startup pack is incomplete');
    if(!inWindow())return;
    if(!masters.every(m=>m&&m.blocks.every(([url,n])=>packets.get(url)?.length===n)))
      throw Error('Incomplete detailed cars');
    jobs.clear();
    globalThis.__apexWindow=inWindow;
    globalThis.__apexHD=masters;
    globalThis.__apexReader=reader;
    globalThis.__apexBuffer=unpack;
    globalThis.__apexTextures=images;
    globalThis.__buffers=store;
    globalThis.__apexDownload=Object.freeze({bytes:limit,files:count,verified,cars:masters.length,ready:performance.now()});
    app.start();
    store.clear();images.clear();
    delete globalThis.__buffers;
    delete globalThis.__apexTextures;
 }catch(e){
    gate.abort();
    throw e;
 }
}
module.exports=initialDownload;
