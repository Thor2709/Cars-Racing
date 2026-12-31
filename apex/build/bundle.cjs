// No fetch() for local files. Keep two classic scripts below the per-file
// hosting / repository limit, and decode geometry only on demand.
const fs = require("node:fs"),path=require("node:path");
process.chdir(__dirname);
const models={};
const offline={name:'offline-garage',setup(build){
  build.onLoad({filter:/\.glb$/},async args=>{
    const key=path.basename(args.path);
    models[key]=(await fs.promises.readFile(args.path)).toString('base64');
    return {loader:'js',contents:'export default ()=>globalThis.__apexVehicle('+JSON.stringify(key)+')'};
  });
}};
(async()=>{
 const script=(await require("esbuild").build({
   entryPoints:["main.js"],write:false,bundle:true,minify:true,plugins:[offline],
   loader:{".webp":"dataurl",".wasm":"binary",".bin":"binary",".jpg":"dataurl"}
 })).outputFiles[0].text;
 const licenses=["Three-LICENSE","Barlow-LICENSE","Meshopt-LICENSE","Sky-LICENSE"].map(n=>fs.readFileSync(n,"utf8")).join("\n");
 const entries=Object.entries(models).sort((a,b)=>parseInt(a[0])-parseInt(b[0]));
 if(entries.length!==8+require("./production.json").length)throw Error("Missing cars");
 const garage="(()=>{const table="+JSON.stringify(Object.fromEntries(entries))+";globalThis.__apexVehicle=k=>{const v=table[k];if(Uint8Array.fromBase64)return Uint8Array.fromBase64(v);const p=atob(v),d=new Uint8Array(p.length);for(let i=0;i<p.length;i++)d[i]=p.charCodeAt(i);return d;};})();";
 const html=fs.readFileSync("index.html","utf8")
    .replace(/(title|body)\.woff2/g,n=>"data:font/woff2;base64,"+fs.readFileSync(n).toString("base64"))
    .replace("</html>",()=>'<script type="text/plain" id="licences">'+licenses+"</script></html>")
    .replace(/<script>\s*\/\*APP\*\/\s*<\/script>/,()=>'<script src="./vehicles.js"></script><script>if(!globalThis.__apexVehicle){document.getElementById("load").textContent="Extract vehicles.js next to play.html, then reopen the game."}else{'+script.replaceAll("</script","<\\/script")+'}</script>');
 if(!html.includes('src="./vehicles.js"')||[garage,html].some(data=>Buffer.byteLength(data)>99e6))throw Error("Invalid offline build");
 fs.writeFileSync("vehicles.js",garage);
 fs.writeFileSync("play.html",html);
 console.log("Offline edition",html.length,garage.length,entries.length,"cars");
})().catch(e=>{console.error(e);process.exitCode=1});
