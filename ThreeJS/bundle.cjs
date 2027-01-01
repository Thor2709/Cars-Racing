// The click-to-play edition contains the same compressed streams as the website.
// Nothing is fetched from a CDN or from a local server, even for night lighting.
const fs=require("node:fs"),path=require("node:path");
const codec=require("./compact.cjs");
const models={},scene={};
process.chdir(__dirname);
const plugin={name:"offline-media",setup(build){
  build.onLoad({filter:/\.(bin|wasm|glb)$|circuit\.json$/},async args=>{
    const name=path.relative(__dirname,args.path).replaceAll("\\","/");
    const data=await fs.promises.readFile(args.path);
    const wire=codec.encode(data,name),record=[wire.toString("base64"),data.length,wire!==data];
    const key=JSON.stringify(name);
    if(name.endsWith(".glb")){
       models[name]=record;
       return {loader:"js",contents:"export default ()=>globalThis.__apexVehicle("+key+")"};
    }
    scene[name]=record;
    const get="globalThis.__buffers.get("+key+")";
    return {loader:"js",contents:"export default "+(name.endsWith(".json")?"JSON.parse(new TextDecoder().decode("+get+"))":get)+";"};
  });
}};
async function play(assets,codec64,workerJS){
   const notice=document.getElementById("load");
   if(!globalThis.__garage)throw Error("Extract vehicles.js next to play.html, then reopen the game.");
   const read=v=>{
      if(Uint8Array.fromBase64)return Uint8Array.fromBase64(v);
      const p=atob(v),d=new Uint8Array(p.length);
      for(let i=0;i<p.length;i++)d[i]=p.charCodeAt(i);
      return d;
   };
   const module=await new Response(new Blob([read(codec64)]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer();
   const script=URL.createObjectURL(new Blob([workerJS],{type:"text/javascript"}));
   const decode=await AssetReader.openReader(module,script);
   const load=async([v,n,packed])=>packed?decode(read(v),n):read(v);
   globalThis.__apexVehicle=key=>load(globalThis.__garage[key]);
   const map=globalThis.__buffers=new Map();
   const jobs=Object.entries(assets).sort((a,b)=>b[1][1]-a[1][1]);
   const count=jobs.length;
   let progress=0;
   await Promise.all(jobs.map(async([k,r])=>{
      map.set(k,await load(r));
      notice.querySelector(".logo").textContent="ZANDVOORT   "+Math.round(++progress/count*100)+"%";
   }));
}
(async()=>{
 await codec.ready;
 const script=(await require("esbuild").build({
    entryPoints:["main.js"],write:false,bundle:true,minify:true,plugins:[plugin],
    loader:{".webp":"dataurl",".jpg":"dataurl"}
 })).outputFiles[0].text;
 const runtime=codec.runtime();
 const licences=["Three-LICENSE","Barlow-LICENSE","Meshopt-LICENSE","Sky-LICENSE","Transport-LICENSE"].map(n=>fs.readFileSync(n,"utf8")).join("\n");
 const entries=Object.entries(models).sort((a,b)=>parseInt(path.basename(a[0]))-parseInt(path.basename(b[0])));
 if(entries.length!==8+require("./production.json").length)throw Error("Missing cars");
 const garage="globalThis.__garage="+JSON.stringify(Object.fromEntries(entries))+";";
 const init=runtime.helper+"\n("+play.toString()+")("+JSON.stringify(Object.fromEntries(Object.keys(scene).sort().map(k=>[k,scene[k]])))+","+JSON.stringify(runtime.transport.toString("base64"))+","+JSON.stringify(runtime.worker)+").then(()=>{"+script+"\n globalThis.__buffers.clear();delete globalThis.__buffers;}).catch(e=>{document.getElementById('load').textContent=e.message;console.error(e)});";
 const html=fs.readFileSync("index.html","utf8")
   .replace(/(title|body)\.woff2/g,n=>"data:font/woff2;base64,"+fs.readFileSync(n).toString("base64"))
   .replace("</html>",()=>'<script type="text/plain" id="licences">'+licences+"</script></html>")
   .replace(/<script>\s*\/\*APP\*\/\s*<\/script>/,()=>'<script src="./vehicles.js"></script><script>'+init.replaceAll("</script","<\\/script")+"</script>");
 if(!html.includes('src="./vehicles.js"')||[garage,html].some(data=>Buffer.byteLength(data)>99e6))throw Error("Invalid offline build");
 for(const [key,data] of [["vehicles.js",garage],["play.html",html]]){
   const tmp=key+".building";
   fs.writeFileSync(tmp,data);
   fs.renameSync(tmp,key);
 }
 console.log("Offline edition",Buffer.byteLength(html),Buffer.byteLength(garage),entries.length,"cars");
})().catch(e=>{console.error(e);process.exitCode=1});
