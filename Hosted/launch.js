// Included only in the website launcher. The downloadable offline game has no expiry.
// 00:00 in Europe/Amsterdam on 31 January 2027 = 23:00 UTC on 30 January.
const webDeadline=Date.parse('2027-01-30T23:00:00.000Z');
const buildingTime=Date.now();
let serverBase=0,clockBase=0,expired=false;
function inWindow(){
 if(expired)return false;
 const now=serverBase?serverBase+Math.max(Date.now()-clockBase,0):Date.now();
 if(now<webDeadline)return true;
 expired=true;
 document.title="Apex Run • Preview closed";
 document.body.replaceChildren();
 const frame=document.createElement("main");
 frame.style.cssText="position:fixed;inset:0;padding:8vw;display:grid;align-content:center;background:#111924;color:#f2f3f4;line-height:1.4;font:normal 1.1rem/1.55 system-ui";
 const h=document.createElement("h1");h.textContent="Apex Run";
 h.style.cssText="font-size:clamp(2rem,7vw,5rem);margin:0;color:#ff6c29";
 const p=document.createElement("p");
 p.textContent="The Zandvoort preview closed on 30 January 2027.";
 frame.append(h,p);
 document.body.append(frame);
 return false;
}
async function siteClock(){
 try{
  const result=await fetch('./index.html?check='+buildingTime,{method:'HEAD',cache:'no-store',signal:AbortSignal.timeout(4000)});
  const date=Date.parse(result.headers.get('date'));
  if(result.ok&&Number.isFinite(date)){
    clockBase=Date.now();serverBase=date;
  }
 }catch{/* The cached copy can still use its system clock. */}
 return inWindow();
}

 if(await siteClock()){
 globalThis.__apexWindow=inWindow;
 document.addEventListener('visibilitychange',inWindow);
 window.addEventListener('pageshow',inWindow);
 globalThis.__apexHD=[{"sha256":"cbaeca28ad235d47dffd72dcdea49b1ff682417b58de5f4a4f5d87e4e8a741d4","bytes":29661044,"codec":1,"blocks":[["./masters/0-s0-cbaeca28ad.bin?v=ecc800077f8899",16777216],["./masters/0-s1-cbaeca28ad.bin?v=50d5aa93799b1e",4426572]]},{"sha256":"93663eb5c0130b87e1bf6e89837fe8f92303c5f6fab2f771900c7e69e3968aa0","bytes":37668608,"codec":1,"blocks":[["./masters/1-s0-93663eb5c0.bin?v=daa9907b35125c",16777216],["./masters/1-s1-93663eb5c0.bin?v=1958bc8b0dd8d2",7978723]]},{"sha256":"a7248a33ec48211d9bdf82b2e804071c896eec3ee442ec6dca17d637d5bbbcf6","bytes":28950440,"codec":1,"blocks":[["./masters/2-s0-a7248a33ec.bin?v=6b821f854f6689",16777216],["./masters/2-s1-a7248a33ec.bin?v=7e40203de28555",803793]]},{"sha256":"0386a061caab7368fd3decfee7752e6c8d15ac005a2d6990bb40dd83ee144fe6","bytes":17936112,"codec":1,"blocks":[["./masters/3-s0-0386a061ca.bin?v=45a00de03556b9",10208191]]},{"sha256":"fa228db41bcbe6d6691839dcf42477bab273b0f0b1db735f6aee8b8ff2a1b2d0","bytes":25161388,"codec":1,"blocks":[["./masters/4-s0-fa228db41b.bin?v=7f6875c3b27e0b",16777216],["./masters/4-s1-fa228db41b.bin?v=82e791149af566",1647377]]},{"sha256":"2794ebc7dc3ed168fa27294e5a745b595128a25c45c3a9f133277ae724ca5fb4","bytes":21913928,"codec":1,"blocks":[["./masters/5-s0-2794ebc7dc.bin?v=86396010d94a73",14136934]]},{"sha256":"50aff76ff184b12dafbeda625a51031c3894759a599ce83f172a377b45ef8dc5","bytes":19276336,"codec":1,"blocks":[["./masters/6-s0-50aff76ff1.bin?v=90f8e515a961e7",11900854]]},{"sha256":"f067c802fafde00f0fa2639c57d6d2f7735680b7787f6f2d76050d181a78f746","bytes":15295232,"codec":1,"blocks":[["./masters/7-s0-f067c802fa.bin?v=9573deaf8a22b5",9591357]]},{"sha256":"73dc1e0bef7a6eaa26fb067c8f920e0181343713e04e1f90fcfdb2afa8728190","bytes":10593196,"codec":1,"blocks":[["./masters/8-s0-73dc1e0bef.bin?v=e6b5469082030f",2984337]]},{"sha256":"24b0325ef339ecd6248af7ad3a3836de8a9b8d8f5ce3df62382d230b76441177","bytes":10405532,"codec":1,"blocks":[["./masters/9-s0-24b0325ef3.bin?v=eb43897258058f",2941335]]},{"sha256":"6d53504024e06cf85c2c1a3ff5c7d5a559afc93775f4a05ba9944c0c00ada816","bytes":10522512,"codec":1,"blocks":[["./masters/10-s0-6d53504024.bin?v=ea97b53f111803",2837865]]},{"sha256":"5e9601504a2e71d57cf5a40a0a9ee1aa860c43070052a10ea169cd731fb5d8c8","bytes":11012648,"codec":1,"blocks":[["./masters/11-s0-5e9601504a.bin?v=e9488fb732c2b1",2981914]]},{"sha256":"1cc4b4c3711abd14174744ba976f7e0538d5558305da7b1da9b71848fad849fc","bytes":10201164,"codec":1,"blocks":[["./masters/12-s0-1cc4b4c371.bin?v=184972458bf08b",3062757]]},{"sha256":"c043e7b9e714b45d3bdc3e259a4a5de200d73190cfd48547c5ab0bfea3b60456","bytes":10871660,"codec":1,"blocks":[["./masters/13-s0-c043e7b9e7.bin?v=93d8053d05d56c",3269010]]},{"sha256":"9c814865bc4ceee196fae1a68960fea11dbe18ea0e3ccce0d2349a8ce94fabc4","bytes":11009468,"codec":1,"blocks":[["./masters/14-s0-9c814865bc.bin?v=08933f82ef4f2b",3084233]]}];
 globalThis.__apexBuffer=async (url,length,signal,size=length)=>{
   for(let i=0;i<3;i++){
     try{
       const res=await fetch(url,{cache:i?"reload":"default",signal});
       if(!res.ok)throw Error(url.split('?')[0]+" • HTTP "+res.status);
       const bytes=new Uint8Array(await res.arrayBuffer());
       if(bytes.length!==length)throw Error("Incomplete download");
       if(size===length)return bytes;
       const raw=await new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer();
       if(raw.byteLength!==size)throw Error("Incorrect size for "+url);
       return new Uint8Array(raw);
     }catch(e){if(i===2||signal?.aborted)throw e;}
   }
 };
 const todo=[["env/plants.bin",{"url":"./assets/env/plants.bin.gz.bin?v=f75d7a291228eb","len":4824169,"size":5267500}],["packed/distance.bin",{"url":"./assets/packed/distance.bin.gz.bin?v=2240fee9a14988","len":2057641,"size":3954747}],["env/land.bin",{"url":"./assets/env/land.bin.gz.bin?v=e3de5acd081e19","len":976749,"size":1144587}],["env/coast.bin",{"url":"./assets/env/coast.bin.gz.bin?v=6d2c9bfabcf7d0","len":720932,"size":876324}],["engine.wasm",{"url":"./assets/engine.wasm.gz.bin?v=1d8e989f30b742","len":476574,"size":745754}],["env/ga.bin",{"url":"./assets/env/ga.bin.gz.bin?v=571b9429889696","len":359173,"size":387876}],["env/town.bin",{"url":"./assets/env/town.bin.gz.bin?v=bcb223f4bc17b1","len":156143,"size":613530}],["env/rails.bin",{"url":"./assets/env/rails.bin.gz.bin?v=cabd654eb004b9","len":115193,"size":220832}],["env/city.bin",{"url":"./assets/env/city.bin.gz.bin?v=42720aaa6a5616","len":96969,"size":129488}],["env/hip.bin",{"url":"./assets/env/hip.bin.gz.bin?v=f385b56c585693","len":50061,"size":79904}],["env/shore.bin",{"url":"./assets/env/shore.bin?v=9d48a8fc07ec56","len":6400,"size":6400}]];
 const wrap=document.getElementById("load");
 const line=document.getElementById("loadline");
 const bar=document.getElementById("loadbar");
 const total=todo.reduce((s,m)=>s+m[1].len,0);
 let now=0;
 const store=globalThis.__buffers=new Map();
 function update(){
   bar.style.width=(now/total*100).toFixed(1)+"%";
   line.textContent=now===total?"Preparing cars and circuit":(now/1e6).toFixed(1)+" / "+(total/1e6).toFixed(1)+" MB";
 }
 async function next(){
   while(todo.length){
     const [k,f]=todo.shift();
     const bytes=await globalThis.__apexBuffer(f.url,f.len,null,f.size);
     store.set(k,bytes);
     now+=f.len;update();
   }
 }
 try{
   update();
   await Promise.all(Array.from({length:6},next));
   if(inWindow())await import("./game.js?v=eba17398aae8ae");
   store.clear();delete globalThis.__buffers;
 }catch(e){
    wrap.style.flexDirection="column";
    wrap.textContent="The game could not load. "+e.message;
    const b=document.createElement("button");b.textContent="Retry";b.onclick=()=>location.reload();wrap.append(b);
    console.error(e);
 }
 }