// Static, first-party game distribution. Externalise the large files, so the
// browser can decode textures progressively and reuse unchanged meshes on updates.
// Offline builds use bundle.cjs and do not need any fetches.
const fs=require('node:fs'),path=require('node:path'),{createHash}=require('node:crypto');
const dist=path.resolve(process.argv[2]||'dist');
process.chdir(__dirname);
const hash=b=>createHash('sha256').update(b).digest('hex').slice(0,14);
const files=new Map();
function put(key,data){
 if(key.startsWith('.')||key.includes('..')||path.isAbsolute(key))throw Error(key);
 const name=path.join(dist,key);
 fs.mkdirSync(path.dirname(name),{recursive:true});
 fs.writeFileSync(name,data);
 if(data.length>24900000)throw Error('Large static asset '+key);
 return './'+key+'?v='+hash(data);
}
const assets={name:"site-assets",setup(build){
 build.onLoad({filter:/\.(bin|wasm|glb|webp|jpg)$/},async args=>{
   const base=path.relative(__dirname,args.path).replaceAll('\\','/');
   const bytes=await fs.promises.readFile(args.path);
   const url=put('assets/'+base,bytes);
   if(/\.(bin|wasm|glb)$/.test(base)){
     files.set(base,{url,len:bytes.length});
     return {loader:"js",contents:"export default globalThis.__buffers.get("+JSON.stringify(base)+");"};
   }
   return {loader:"js",contents:"export default "+JSON.stringify(url)+";"};
 });
}};
(async()=>{
 const packed=await require('esbuild').build({absWorkingDir:__dirname,entryPoints:["main.js"],target:"es2022",bundle:true,format:"esm",write:false,minify:true,plugins:[assets]});
 const url=put("game.js",packed.outputFiles[0].contents);
 const data=JSON.stringify([...files].sort((a,b)=>b[1].len-a[1].len));
 const start=fs.readFileSync('window.js','utf8')+`
 if(await siteClock()){
 globalThis.__apexWindow=inWindow;
 document.addEventListener('visibilitychange',inWindow);
 window.addEventListener('pageshow',inWindow);
 const todo=`+data+`;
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
     let bytes;
     for(let i=0;i<3;i++){
       try{
         const res=await fetch(f.url,{cache:i?"reload":"default"});
         if(!res.ok)throw Error(k+" • HTTP "+res.status);
         bytes=new Uint8Array(await res.arrayBuffer());
         if(bytes.length!==f.len)throw Error(k+" • Incomplete download");
         break;
       }catch(e){if(i===2)throw e}
     }
     store.set(k,bytes);
     now+=bytes.length;update();
   }
 }
 try{
   update();
   await Promise.all(Array.from({length:6},next));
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
 const credits=["Three-LICENSE","Barlow-LICENSE","Meshopt-LICENSE","Sky-LICENSE"].map(f=>fs.readFileSync(f,"utf8")).join("\n");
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
