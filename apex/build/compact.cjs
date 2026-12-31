// Encoders used during the build. Asset priority stays identical to checkpoint 04.
// Each candidate must reconstruct the complete original, including each JPEG.
const fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process");
const os=require("node:os"),z=require("node:zlib"),crypto=require("node:crypto");
const {meshStreams}=require("./streams.cjs");
const digest=d=>crypto.createHash("sha256").update(d).digest("hex");
const base=path.resolve(process.env.APEX_CODEC_CACHE||path.join(os.tmpdir(),"apex-transport"));
const {MeshoptDecoder,MeshoptEncoder}=require("meshoptimizer");
const {reveal,retile}=require("./stems.cjs");
const {expose,rebuild}=require("./attributes.cjs");
const ready=Promise.all([MeshoptDecoder.ready,MeshoptEncoder.ready]);
const lepton=process.env.APEX_PHOTOS||path.join(__dirname,"transport","target","release","trackpack");
const cacheUnit=(name)=>path.join(base,name);
const atomic=(name,data)=>{
  fs.mkdirSync(path.dirname(name),{recursive:true});
  const p=name+"-"+process.pid+".tmp";
  fs.writeFileSync(p,data);fs.renameSync(p,name)
};
function run(tool,args,input){
 // Use a regular file for large stdin. Some shells cannot simultaneously
 // drain the output of an external compressor while piping a GLB to stdin.
 let q;
 if(input){
   const dir=fs.mkdtempSync(path.join(os.tmpdir(),"apex-mesh-"));
   const data=path.join(dir,"bytes");
   fs.writeFileSync(data,input);
   const fd=fs.openSync(data,"r");
   try{q=cp.spawnSync(tool,args,{stdio:[fd,"pipe","pipe"],maxBuffer:96*1024*1024,timeout:540000})}
   finally{fs.closeSync(fd);fs.unlinkSync(data);fs.rmdirSync(dir);}
 }else q=cp.spawnSync(tool,args,{maxBuffer:96*1024*1024,timeout:540000});
 if(q.status!==0)throw Error(tool+" "+(q.stderr?.toString().slice(-255)||q.error));
 return q.stdout;
}
function compress(data,preset=6){
 // LZMA2 without an XZ header. The decoder uses the same 8 MiB dictionary.
 const wire=run("xz",["-c","--format=raw","--threads=1","--lzma2=preset="+preset+",dict=8MiB"],data);
 const check=run("xz",["-dc","--format=raw","--lzma2=dict=8MiB"],wire);
 if(!data.equals(check))throw Error("LZMA2 transport mismatch");
 return wire;
}
function leptonPhoto(b){
 const key=cacheUnit(digest(b)+".lep");
 if(fs.existsSync(key))return fs.readFileSync(key);
 if(!fs.existsSync(lepton))throw Error("Build the native transport utility first (cargo build --release --locked).");
 const dir=fs.mkdtempSync(path.join(os.tmpdir(),"apex-texture-"));
 const input=path.join(dir,"source.jpg"),output=path.join(dir,"stream");
 try{
  fs.writeFileSync(input,b);
  run(lepton,["photo",input,output]);
  const data=fs.readFileSync(output);
  if(data.length&&data.length<b.length){atomic(key,data);return data;}
  return b;
 }finally{
  for(const p of [input,output])if(fs.existsSync(p))fs.unlinkSync(p);
  fs.rmdirSync(dir);
 }
}
// Block descriptors are little endian 32-bit integers. A single stitched
// GLB remains compatible with the regular glTF loader and ordinary editors.
function archive(length,flags,list){
 const header=Buffer.alloc(16+list.length*16);
 header.write("AR05","ascii");header.writeUInt32LE(length,4);
 header.writeUInt32LE(flags,8);header.writeUInt32LE(list.length,12);
 for(let i=0;i<list.length;i++){
   let p=16+i*16;const [mode,offset,original,data]=list[i];
   for(const n of [mode,offset,original,data.length]){header.writeUInt32LE(n,p);p+=4;}
 }
 return Buffer.concat([header,...list.map(item=>item[3])]);
}
function encodeCar(bytes,hi,stage=3){
 const choose=stage===8,predict=stage===6||choose;
 if(hi&&!predict)stage=2;
 const hash=digest(bytes),key=cacheUnit(hash+"-"+(hi?"hd":"std")+"-"+stage+".ar");
 if(fs.existsSync(key))return fs.readFileSync(key);
 const src=Buffer.from(bytes),n=src.readUInt32LE(12);
 const doc=JSON.parse(src.subarray(20,n+20)),imageViews=new Set(),parts=[];
 for(const im of doc.images||[]){
   if(im.bufferView==null||imageViews.has(im.bufferView))continue;
   imageViews.add(im.bufferView);
   const v=doc.bufferViews[im.bufferView],at=n+28+(v.byteOffset||0);
   if(v.buffer!==0||v.byteLength<20000)continue;
   const sub=src.subarray(at,at+v.byteLength);
   if(sub[0]!==255||sub[1]!==216)continue;
   const lep=leptonPhoto(sub);
   if(lep.length+32>=sub.length)continue;
   parts.push([2,at,sub.length,lep]);
   sub.fill(0);
 }
 if(hi)meshStreams(src,false,predict);
 let mode=hi?(predict?6:1):0,body=src;
 if(!hi&&stage>=3){
   const all=stage===4;
   body=Buffer.from(expose(src,MeshoptDecoder,all,predict));
   // Fail at build time on unexpected encoder versions or vertex layouts.
   if(!src.equals(rebuild(Buffer.from(body),src.length,MeshoptEncoder,all,predict)))throw Error("Geometry round-trip failed");
   mode=predict?7:all?4:3;
 }
 if(choose){body=require("./select.cjs").choose(body,bytes.length,hi);mode=hi?8:9;}
 const packed=compress(body);
 const data=archive(bytes.length,mode,[[3,0,body.length,packed],...parts]);
 if(!process.env.APEX_BENCH_ONLY)atomic(key,data);
 return data;
}
module.exports={ready,archive,encodeCar,compress,leptonPhoto,digest,cacheUnit,atomic};

function encode(data,key,hi=false){
 const model=key.endsWith('.glb');
 if(!model&&!/\.(bin|wasm|json)$/.test(key))return data;
 // Standalone checkouts contain the exact published, compressed edition.
 // A rebuilt general release never depends on remote files.
 const exported=path.join(__dirname,"../Hosted/assets",key+".ar");
 if(!hi&&fs.existsSync(exported)){
   const saved=fs.readFileSync(exported);
   try{
     const mod=new WebAssembly.Module(fs.readFileSync(path.join(__dirname,"transport.wasm")));
     const got=require("./decode.cjs").decoder(mod).restore(saved,data.length);
     if(data.equals(got))return saved;
   }catch{/* changed material or decoder */}
 }
 if(model)return encodeCar(data,hi);
 const plants=key==="env/plants.bin";
 const hash=digest(data),where=cacheUnit(hash+(plants?"-stems3.ar":"-fixed1.ar"));
 if(fs.existsSync(where))return fs.readFileSync(where);
 const raw=plants?Buffer.from(reveal(data,MeshoptDecoder,3)):data;
 if(plants&&!retile(raw,Buffer.alloc(data.length),MeshoptEncoder).equals(data))throw Error("Plant transport mismatch");
 const wire=compress(raw);
 const packed=archive(data.length,plants?5:2,[[3,0,raw.length,wire]]);
 if(packed.length>=data.length)return data;
 atomic(where,packed);return packed;
}
function runtime(){
 const bundle=(file,name)=>require("esbuild").buildSync({absWorkingDir:__dirname,entryPoints:[file],
  format:"iife",globalName:name,platform:"browser",target:"es2022",minify:true,bundle:true,write:false}).outputFiles[0].text;
 const worker=bundle("decode-worker.cjs","DecodeWorker");
 const helper=bundle("reader.cjs","AssetReader");
 const transport=z.gzipSync(fs.readFileSync(path.join(__dirname,"transport.wasm")),{level:9});
 return {worker,helper,transport};
}
module.exports.encode=encode;
module.exports.runtime=runtime;
