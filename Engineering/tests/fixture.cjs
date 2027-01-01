// Bundle the real track scene in memory with the chosen local GLBs.
// Only the embedded HTTP server in tests/capture.cjs can use this loader.
const path=require('node:path'),fs=require('node:fs');
module.exports=async(stage,trial=null)=>{
 const app=path.resolve(__dirname,'..'),src=path.join(app,'build'),folder=path.resolve(app,'road',stage);
 if(!folder.startsWith(app+path.sep))throw Error('Expected a local model directory');
 const assets=new Map(),map=new Map();
 function media(name,type){
  if(map.has(name))return map.get(name);
  const url='/test/'+assets.size+path.extname(name);
  assets.set(url,{name,type});map.set(name,url);
  return url;
 }
 const fixture={name:'development-models',setup(build){
  if(trial){
   const candidate=path.resolve(trial);
   if(!candidate.startsWith(path.join(app,'dev')+path.sep))throw Error('Missing local trial');
   build.onLoad({filter:/engine\.wasm$/},()=>({loader:'binary',contents:fs.readFileSync(path.join(candidate,'engine.wasm'))}));
  }
  build.onLoad({filter:/\.(webp|jpg|glb)$/},arg=>{
   const model=arg.path.endsWith('.glb');
   const basename=path.basename(arg.path);
   const pick=model&&trial ?path.join(trial,'packed',basename):model&&/^(?:8|9|1[0-4])\.glb$/.test(basename)?path.join(folder,basename):arg.path;
   const url=JSON.stringify(media(pick,model?'model/gltf-binary':arg.path.endsWith('.jpg')?'image/jpeg':'image/webp'));
   return {contents:'export default '+(model?'async()=>new Uint8Array(await (await fetch('+url+')).arrayBuffer())':url)};
  });
 }};
 const {outputFiles}=await require(src+'/node_modules/esbuild').build({
  absWorkingDir:src,entryPoints:['main.js'],bundle:true,write:false,plugins:[fixture],format:'esm',
  target:'es2022',loader:{'.wasm':'binary','.bin':'binary'}
 });
 const js=outputFiles[0].contents;
 const html=fs.readFileSync(src+'/index.html','utf8')
   .replace(/(?:body|title)\.woff2/g,n=>media(path.join(src,n),'font/woff2'))
   .replace(/<script>\s*\/\*APP\*\/\s*<\/script>/,'<script type="module" src="/app.js"></script>');
 if(!html.includes('/app.js'))throw Error('Application placeholder missing');
 return (req,res)=>{
  const key=new URL(req.url,'http://localhost').pathname;
  if(key==='/'||key==='/play.html'){res.setHeader('Content-Type','text/html;charset=utf-8');res.end(html);return;}
  if(key==='/app.js'){res.setHeader('Content-Type','application/javascript');res.end(js);return;}
  if(!assets.has(key)){res.writeHead(204);res.end();return;}
  const {type,name}=assets.get(key);
  res.setHeader('Content-Type',type);res.setHeader('Content-Length',fs.statSync(name).size);fs.createReadStream(name).pipe(res);
 };
};
