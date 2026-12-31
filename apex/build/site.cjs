// Static, first-party game distribution. Externalise the large files, so the
// browser can decode textures progressively and reuse unchanged meshes on updates.
// Offline builds use bundle.cjs and do not need any fetches.
const fs=require('node:fs'),path=require('node:path'),{createHash}=require('node:crypto');
const dist=path.resolve(process.argv[2]||'dist');
const previous=process.env.APEX_REUSE&&path.resolve(process.env.APEX_REUSE);
process.chdir(__dirname);
const codec=require("./compact.cjs");
const hash=b=>createHash('sha256').update(b).digest('hex').slice(0,14);
const files=new Map();
const z=require("node:zlib");
function put(key,data){
 if(key.startsWith('.')||key.includes('..')||path.isAbsolute(key))throw Error(key);
 const name=path.join(dist,key);
 fs.mkdirSync(path.dirname(name),{recursive:true});
 if(data.length>24900000)throw Error('Large static asset '+key);
 // Prior candidates are immutable. Link a tested identical blob, never overwrite it.
 const bytes=Buffer.from(data),cached=previous&&path.join(previous,key);
 const same=f=>!!f&&fs.statSync(f,{throwIfNoEntry:false})?.size===bytes.length&&fs.readFileSync(f).equals(bytes);
 if(!same(name)){
   const staging=name+"."+process.pid+".tmp";
   if(same(cached)){
     try{fs.linkSync(cached,staging)}catch{fs.writeFileSync(staging,bytes,{flag:"wx"})}
   }else fs.writeFileSync(staging,bytes,{flag:"wx"});
   fs.renameSync(staging,name);
 }
 return './'+key+'?v='+hash(data);
}
const assets={name:"site-assets",setup(build){
 build.onLoad({filter:/\.(bin|wasm|glb|webp|jpg)$|circuit\.json$/},async args=>{
   const base=path.relative(__dirname,args.path).replaceAll('\\','/');
   const bytes=await fs.promises.readFile(args.path);
   const wire=codec.encode(bytes,base);
   const url=put('assets/'+base+(wire!==bytes?".ar":""),wire);
   if(/\.glb$/.test(base)){
     // Keep the 15 cars out of the critical path for the circuit.
     return {loader:"js",contents:"export default ()=>globalThis.__apexBuffer("+JSON.stringify(url)+","+wire.length+",null,"+bytes.length+");"};
   }
   if(/\.(bin|wasm|json)$/.test(base)){
     files.set(base,{url,len:wire.length,size:bytes.length});
     const getter="globalThis.__buffers.get("+JSON.stringify(base)+")";
     return {loader:"js",contents:"export default "+(base.endsWith(".json")?"JSON.parse(new TextDecoder().decode("+getter+"))":getter)+";"};
   }
   return {loader:"js",contents:"export default "+JSON.stringify(url)+";"};
 });
}};
(async()=>{
 await codec.ready;
 const packed=await require('esbuild').build({absWorkingDir:__dirname,entryPoints:["main.js"],target:"es2022",bundle:true,format:"esm",write:false,minify:true,plugins:[assets]});
 const url=put("game.js",packed.outputFiles[0].contents);
 const data=JSON.stringify([...files].sort((a,b)=>b[1].len-a[1].len));
 const hd=require('./master.cjs')(put,dist);
 const runtime=codec.runtime();
 const worker=put("decode-worker.js",runtime.worker);
 const codecURL=put("transport.wasm.gz.bin",runtime.transport);
 const start=fs.readFileSync('window.js','utf8')+runtime.helper+`
 if(await siteClock()){
 globalThis.__apexWindow=inWindow;
 document.addEventListener('visibilitychange',inWindow);
 window.addEventListener('pageshow',inWindow);
 globalThis.__apexHD=`+JSON.stringify(hd)+`;
 globalThis.__apexBuffer=async (url,length,signal,size=length)=>{
   for(let i=0;i<3;i++){
     try{
       const res=await fetch(url,{cache:i?"reload":"default",signal});
       if(!res.ok)throw Error(url.split('?')[0]+" • HTTP "+res.status);
       const bytes=new Uint8Array(await res.arrayBuffer());
       if(bytes.length!==length)throw Error("Incomplete download");
       if(size===length)return bytes;
       if(url.split("?")[0].endsWith(".ar"))return (await reader)(bytes,size);
       const raw=await new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer();
       if(raw.byteLength!==size)throw Error("Incorrect size for "+url);
       return new Uint8Array(raw);
     }catch(e){if(i===2||signal?.aborted)throw e;}
   }
 };
 const todo=`+data+`;
 const reader=globalThis.__apexReader=(async()=>{
   const url=`+JSON.stringify(codecURL)+`;
   const packed=await globalThis.__apexBuffer(url,`+runtime.transport.length+`);
   const code=await new Response(new Blob([packed]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer();
   return AssetReader.openReader(code,`+JSON.stringify(worker)+`);
 })();
 reader.catch(()=>{});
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
   await Promise.all([reader,...Array.from({length:6},next)]);
   if(inWindow())await import(`+JSON.stringify(url)+`);
   store.clear();delete globalThis.__buffers;
 }catch(e){
    wrap.style.flexDirection="column";
    wrap.textContent="The game could not load. "+e.message;
    const b=document.createElement("button");b.textContent="Retry";b.onclick=()=>location.reload();wrap.append(b);
    console.error(e);
 }
 }`;
 const boot=put("launch.js",start);
 const credits=["Three-LICENSE","Barlow-LICENSE","Meshopt-LICENSE","Sky-LICENSE","Transport-LICENSE"].map(f=>fs.readFileSync(f,"utf8")).join("\n");
 put("licences.txt",credits);
 let html=fs.readFileSync('index.html','utf8')
   .replace(/(body|title)\.woff2/g,x=>put(x,fs.readFileSync(x)))
   .replace('<div class="logo"><i></i> LOADING ZANDVOORT</div>',`<div style="text-align:center">
   <div class="logo"><i></i> LOADING ZANDVOORT</div>
   <div style="height:4px;background:#2f394b;margin:24px auto 12px;width:min(78vw,348px);overflow:hidden;border-radius:8px">
     <div id="loadbar" style="height:100%;width:0;background:#ff6325;transition:width .22s"></div>
   </div>
   <span id="loadline" role="status" aria-live="polite">Connecting</span></div>`)
   .replace(/<script>\s*\/\*APP\*\/\s*<\/script>/,'<script type="module" src="'+boot+'"></script>');
 if(!html.includes('launch.js?'))throw Error('boot not installed');
 put('index.html',html);
 console.log('Static game built',dist,files.size,'binary assets, Three.js',JSON.parse(fs.readFileSync('node_modules/three/package.json')).version);
})().catch(e=>{console.error(e);process.exitCode=1});
