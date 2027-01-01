// Website distribution. Put every playable asset into one startup list,
// including original detailed models and all four lighting settings.
const fs=require('node:fs'),path=require('node:path'),{createHash}=require('node:crypto');
const dist=path.resolve(process.argv[2]||'dist');
const previous=process.env.APEX_REUSE&&path.resolve(process.env.APEX_REUSE);
process.chdir(__dirname);
const codec=require("./compact.cjs");
const hash=b=>createHash('sha256').update(b).digest('hex').slice(0,14);
const files=new Map();
function add(key,url,data,type,size=data.length,mime){
   if(files.has(url))throw Error('Duplicate file '+key);
   files.set(url,{key,url,type,len:data.length,size,mime,hash:createHash('sha256').update(data).digest('hex')});
}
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
 build.onLoad({filter:/\.(bin|wasm|glb|webp|jpg|jpeg|png|ogg|wav|flac|mp3|ktx2)$|circuit\.json$/},async args=>{
   const base=path.relative(__dirname,args.path).replaceAll('\\','/');
   const bytes=await fs.promises.readFile(args.path);
   const wire=codec.encode(bytes,base);
   const url=put('assets/'+base+(wire!==bytes?".ar":""),wire);
   const key=JSON.stringify(base);
   let expr;
   if(/\.glb$/.test(base)){
     add(base,url,wire,'vehicle',bytes.length);
     expr="()=>globalThis.__apexBuffer("+JSON.stringify(url)+","+wire.length+",null,"+bytes.length+")";
   }else if(/\.(bin|wasm|json|ktx2)$/.test(base)){
     add(base,url,wire,'scene',bytes.length);
     const getter="globalThis.__buffers.get("+key+")";
     expr=base.endsWith(".json")?"JSON.parse(new TextDecoder().decode("+getter+"))":getter;
   }else{
     const mime={jpg:"image/jpeg",jpeg:"image/jpeg",webp:"image/webp",png:"image/png",ogg:"audio/ogg",wav:"audio/wav",flac:"audio/flac",mp3:"audio/mpeg"}[base.split('.').pop()];
     if(!mime||wire!==bytes)throw Error('Unknown texture or audio asset '+base);
     add(base,url,wire,'image',bytes.length,mime);
     expr="globalThis.__apexTextures.get("+key+")";
   }
   return {loader:"js",contents:"export default "+expr+";"};
 });
}};
(async()=>{
 await codec.ready;
 const packed=await require('esbuild').build({absWorkingDir:__dirname,entryPoints:["main.js"],target:"es2022",bundle:true,format:"iife",write:false,minify:true,plugins:[assets]});
 const game=put("game.js","export function start(){\n"+packed.outputFiles[0].text+"\n}\n");
 const masters=require('./master.cjs')((key,data)=>{
    const url=put(key,data);
    add(key,url,data,key.endsWith('.json')?'catalogue':'master');
    return url;
 },dist);
 if(!masters.every(Boolean)||masters.length!==[...files.values()].filter(x=>x.type==='vehicle').length)throw Error('A race car or 4K source is missing');
 const runtime=codec.runtime();
 const workerURL=put("decode-worker.js",runtime.worker);
 add("worker",workerURL,Buffer.from(runtime.worker),"worker");
 const codecURL=put("transport.wasm.gz.bin",runtime.transport);
 add("codec",codecURL,runtime.transport,"codec");
 const credits=["Three-LICENSE","Barlow-LICENSE","Meshopt-LICENSE","Sky-LICENSE","Transport-LICENSE"].map(f=>fs.readFileSync(f,"utf8")).join("\n");
 const licences=put("licences.txt",credits);
 add("licences",licences,Buffer.from(credits),"licences");
 // esbuild visits independent imports concurrently. A stable key order
 // keeps launch.js and its cache key identical across clean builds. The
 // browser still starts the entire set in the same upfront pass.
 const ordered=[...files.values()].sort((a,b)=>a.key<b.key?-1:a.key>b.key?1:0);
 const manifest={game,workerURL,codecURL,masters,files:ordered};
 const start=fs.readFileSync('window.js','utf8')+runtime.helper+'\n'+require('./initial.cjs').toString()+'\nconst startupPlan='+JSON.stringify(manifest)+';\n'+`
 if(await siteClock()){
    document.addEventListener('visibilitychange',inWindow);
    window.addEventListener('pageshow',inWindow);
    try{
       await initialDownload(startupPlan,AssetReader,inWindow);
    }catch(e){
       const wrap=document.getElementById('load');
       if(wrap){
          const message=document.createElement('p');
          message.textContent="The game could not load. "+e.message;
          const b=document.createElement('button');
          b.textContent="Retry";b.onclick=()=>location.reload();
          const group=document.createElement('div');
          group.append(message,b);wrap.replaceChildren(group);
       }
       console.error(e);
    }
 }`;
 const boot=put("launch.js",start);
 const source=fs.readFileSync('index.html','utf8')
   .replace(/(body|title)\.woff2/g,n=>'data:font/woff2;base64,'+fs.readFileSync(n).toString("base64"));
 const html=require("./loading-page.cjs")(source,boot,require('./circuit.json'),masters.length);
 if(!html.includes('launch.js?')||!html.includes('id="loadroute"'))throw Error('boot not installed');
 put('index.html',html);
 console.log('Static game built',dist,files.size,'startup assets',masters.length,'models in both sizes, Three.js',JSON.parse(fs.readFileSync('node_modules/three/package.json')).version);
})().catch(e=>{console.error(e);process.exitCode=1});
