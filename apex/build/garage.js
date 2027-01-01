import {meshStreams} from "./streams.cjs";
import {car, specs} from "./cars";
const $=id=>document.getElementById(id);
const masterNames=specs.map(([n],i)=>(i>=8?i:i===4?"Lightning McQueen":n)+".glb");
const full=globalThis.__apexHD;
const local=new Map();
const dispose=vehicle=>{
  const maps=new Set(),materials=new Set(),geo=new Set();
  vehicle.lod(0);
  vehicle.root.traverse(o=>{
    if(!o.isMesh)return;
    geo.add(o.geometry);
    materials.add(o.material);
    for(const t of Object.values(o.material))if(t?.isTexture)maps.add(t);
  });
  geo.forEach(g=>g.dispose());materials.forEach(m=>m.dispose());maps.forEach(t=>t.dispose());
};
async function getHD(id,signal){
  const file=local.get(masterNames[id]);
  if(file)return file.arrayBuffer();
  const m=full?.[id];
  if(!m)throw Error("Choose "+masterNames[id]);
  const data=await Promise.all(m.blocks.map(([url,len])=>globalThis.__apexBuffer(url,len,signal)));
  let buf;
  if(m.codec===2){
    if(signal.aborted)throw new DOMException('Cancelled','AbortError');
    const packet=new Uint8Array(await new Blob(data).arrayBuffer());
    const decode=await globalThis.__apexReader;
    buf=(await decode(packet,m.bytes)).buffer;
  }else{
    const stream=new Blob(data).stream().pipeThrough(new DecompressionStream("gzip"));
    buf=await new Response(stream).arrayBuffer();
  }
  if(buf.byteLength!==m.bytes)throw Error("Incomplete 4K model");
  if(m.codec===1)meshStreams(new Uint8Array(buf),true);
  if(globalThis.crypto?.subtle){
    const h=await crypto.subtle.digest("SHA-256",buf);
    if([...new Uint8Array(h)].map(x=>x.toString(16).padStart(2,"0")).join("")!==m.sha256)
      throw Error("4K model verification failed");
  }
  return buf;
}
// Detailed models are downloaded up front. Install only the current selection
// on the GPU, even if the player changes cars during local decoding.
export function garage(scene,shades,mirrors,refresh,eager){
  const fleet=new Array(specs.length);
  const standard=new Map(),queue=new Map(),retired=[];
  const status=$("quality"),picked=$("masters");
  let hd=-1,want=false,chosen=0,job=null,serial=0;
  const attach=m=>{
    m.root.visible=false;
    shades.install(m.root);mirrors.install(m.root);scene.add(m.root);
    fleet[m.id]=m;
    refresh();
    return m;
  };
  function ready(id){
    if(standard.has(id)){
      const m=standard.get(id);
      standard.delete(id);standard.set(id,m);
      return Promise.resolve(m);
    }
    if(!queue.has(id)){
      const result=car(id).then(m=>{
        standard.set(id,m);
        return attach(m);
      }).finally(()=>queue.delete(id));
      queue.set(id,result);
    }
    return queue.get(id);
  }
  function release(keep){
    if(eager)return;
    for(const [id,m] of standard){
      if(standard.size<=8)break;
      if(id===chosen||id===hd||keep.includes(id)||m.root.visible)continue;
      scene.remove(m.root);
      standard.delete(id);
      fleet[id]=undefined;
      retired.push(m);
    }
  }
  function revert(){
    job?.abort();job=null;
    if(hd>=0){
      const old=fleet[hd];
      scene.remove(old.root);retired.push(old);
      fleet[hd]=standard.get(hd);
      scene.add(fleet[hd].root);
      hd=-1;
    }
    status.disabled=false;
    status.textContent=full?.[chosen]?"Use 4K":"Load 4K";
    status.title=full?.[chosen]?"Use the downloaded 4K model":"Select "+masterNames[chosen]+" from the Masters folder";
    refresh();
  }
  async function high(){
    if(!want||!standard.has(chosen)||hd===chosen||job)return;
    const id=chosen;
    if(!full?.[id]&&!local.has(masterNames[id]))return;
    const controller=job=new AbortController();
    const {signal}=controller;
    status.textContent="Preparing…";
    status.title="Cancel preparing the 4K model";
    try{
      const buf=await getHD(id,signal);
      if(signal.aborted)return;
      const m=await car(id,buf);
      if(signal.aborted||chosen!==id){dispose(m);return;}
      scene.remove(fleet[id].root);
      attach(m);hd=id;
      status.textContent="4K on";status.title="Return to the race model";
    }catch(e){
      if(signal.aborted)return;
      want=false;
      status.textContent="Retry 4K";status.title=e.message;
      console.warn(e.message);
    }finally{if(job===controller)job=null;}
  }
  status.onclick=()=>{
    if(hd===chosen||job){want=false;revert();return;}
    if(!local.has(masterNames[chosen])&&!full?.[chosen])picked.click();
    else{want=true;high();}
  };
  picked.onchange=async e=>{
    for(const f of e.target.files)if(masterNames.includes(f.name))local.set(f.name,f);
    picked.value="";
    if(!local.has(masterNames[chosen])){
      status.title="Choose "+masterNames[chosen];status.textContent="Select GLB";return;
    }
    want=true;await high();
  };
  function focus(id){
    const key=++serial;
    if(chosen!==id){chosen=id;revert();}
    if(fleet[id]){
      $("progress").hidden=true;
      ready(id);
      high();
      return;
    }
    $("progress").hidden=false;
    $("wait").textContent="Preparing "+specs[id][0]+"…";
    $("retry").hidden=true;status.disabled=true;
    ready(id).then(()=>{
      if(key!==serial)return;
      $("progress").hidden=true;status.disabled=false;
      high();
    }).catch(e=>{
      if(key!==serial)return;
      $("wait").textContent="Car could not load";
      $("retry").hidden=false;$("retry").onclick=()=>focus(id);
      console.warn(e.message);
    });
  }
  // Limit parallel GLB parsing and keep the UI responsive while staging a grid.
  async function prepare(ids,advance,signal){
    let count=0;
    const todo=ids.slice();
    async function worker(){
      while(todo.length&&!signal.aborted){
        await ready(todo.shift());
        if(!signal.aborted)advance(++count);
      }
    }
    await Promise.all([worker(),worker(),worker()]);
  }
  function finish(keep){
    release(keep);
    while(retired.length)dispose(retired.pop());
  }
  return {fleet,ready,prepare,finish,focus,get selected(){return chosen},get master(){return hd}};
}
