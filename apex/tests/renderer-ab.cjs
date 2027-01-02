// Locally re-bundle only the graphics code against an existing test build.
// The baseline's GLBs, lighting shapes, voices, launch lists, Wasm and
// textures stay byte-identical. Never run this against a distribution.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const src=path.resolve(__dirname,'../build'),base=path.resolve(process.argv[2]),out=path.resolve(process.argv[3]);
assert(![base,src,src+'/dist'].includes(out));
const plan=JSON.parse(fs.readFileSync(base+'/launch.js','utf8').match(/^const startupPlan=(.*);$/m)[1]);
const list=new Map(plan.files.map(a=>[a.key,a]));
const assets={name:'baseline-test',setup(build){
 build.onLoad({filter:/\.(bin|wasm|glb|webp|jpg|jpeg|png|ogg|wav|flac|mp3|ktx2)$|circuit\.json$/},args=>{
   const file=path.relative(src,args.path).replaceAll('\\','/');
   const key=JSON.stringify(file),value=list.get(file);
   assert(value,'Missing base file '+file);
   const getter="globalThis.__buffers.get("+key+")";
   const expr=value.type==='vehicle'?'()=>globalThis.__apexBuffer('+JSON.stringify(value.url)+','+value.len+',null,'+value.size+')':
    value.type==='image'?'globalThis.__apexTextures.get('+key+')':
    file.endsWith('.json')?'JSON.parse(new TextDecoder().decode('+getter+'))':getter;
   return {loader:'js',contents:'export default '+expr+';'};
 });
 // To isolate renderer changes from a simultaneous lamp or physics pass,
 // supply the earlier sources for any changed per-car features.
 if(process.env.PIN)build.onLoad({filter:/\/(rig\.js|lamp-shapes\.json)$/},args=>{
   const file=path.resolve(process.env.PIN,path.basename(args.path));
   return {loader:file.endsWith('.json')?'json':'js',contents:fs.readFileSync(file,'utf8'),resolveDir:src};
 });
}};
(async()=>{
 const code=await require('../build/node_modules/esbuild').build({absWorkingDir:src,entryPoints:['main.js'],target:'es2022',
  bundle:true,format:'iife',write:false,minify:true,plugins:[assets]});
 if(!fs.existsSync(out)){
   fs.cpSync(base,out,{recursive:true});
   fs.writeFileSync(out+'/.renderer-test',base);
 }
 assert.equal(fs.readFileSync(out+'/.renderer-test','utf8'),base);
 fs.writeFileSync(out+'/game.js','export function start(){\n'+code.outputFiles[0].text+'\n}\n');
 console.log('Renderer test with',list.size,'unchanged assets');
})().catch(e=>{console.error(e);process.exitCode=1});
