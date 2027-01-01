// Lossless index order and sub-0.03 mm position error for the embedded fleet.
// Detailed masters remain full precision without any required extensions.
const fs = require("node:fs");
const {MeshoptEncoder: encode,MeshoptDecoder: decode}=require('meshoptimizer');
const ext="EXT_meshopt_compression";
const rig=[];
// Old checkpoints and test builds may share the same stored bytes. A
// rebuild replaces its own directory entry, never an existing inode.
function publish(name,bytes){
 if(fs.existsSync(name)&&fs.readFileSync(name).equals(Buffer.from(bytes)))return;
 const tmp=name+"."+process.pid+".tmp";
 fs.writeFileSync(tmp,bytes,{flag:"wx"});
 fs.renameSync(tmp,name);
}
function pack(id){
 const src=fs.readFileSync("models/"+id+".glb"), len=src.readUInt32LE(12);
 const doc=JSON.parse(src.subarray(20,20+len)), bin=src.subarray(len+28);
 // Export dimensions in the same index order as the contact patches in Rust.
 const wheels=['FL','FR','RL','RR'].map(name=>doc.nodes.find(node=>node.name===name));
 const box=(n,d,sign=1)=>Math.max(...doc.meshes[n.mesh].primitives.map(p=>sign*doc.accessors[p.attributes.POSITION][sign>0?'max':'min'][d]));
 const mid=(j,d)=>(wheels[j].translation[d]+wheels[j+1].translation[d])/2;
 const wide=(j)=>wheels[j+1].translation[0]-wheels[j].translation[0];
 const dims=[mid(2,2)-mid(0,2),wide(0),wide(2),...wheels.map(wh=>box(wh,1)),box(doc.nodes[0],2)+box(doc.nodes[0],2,-1),box(doc.nodes[0],0)+box(doc.nodes[0],0,-1)];
 rig.push('    ['+dims.map(v=>v.toFixed(5)).join(', ')+'],');
 const mode=new Map();
 for(const mesh of doc.meshes)for(const prim of mesh.primitives){
    for(const [semantic,index] of Object.entries(prim.attributes)){
      mode.set(doc.accessors[index].bufferView, [semantic,doc.accessors[index]]);
    }
    mode.set(doc.accessors[prim.indices].bufferView, ["INDICES",doc.accessors[prim.indices]]);
 }
 let size=0,space=0;
 const chunks=[];
 function store(buf) {
   let ptr=size, pad=(-buf.length&3);
   size+=buf.length+pad;
   chunks.push(buf,Buffer.alloc(pad));
   return ptr;
 }
 doc.bufferViews.forEach((v,k)=>{
    const ar=bin.subarray(v.byteOffset,v.byteOffset+v.byteLength);
    if(!mode.has(k)||ar.length<96){v.byteOffset=store(ar);return;}
    const [semantic,a]=mode.get(k);
    const m=semantic==='INDICES'?'INDICES':'ATTRIBUTES', stride=v.byteLength/a.count;
    if(m=="ATTRIBUTES"&&a.componentType===5126){
      const floats=new Float32Array(ar.buffer,ar.byteOffset,ar.byteLength/4),factor=semantic==="NORMAL"?16384:semantic==="POSITION"?32768:131072;
      for(let j=0;j<floats.length;j++)floats[j]=Math.round(floats[j]*factor)/factor;
      for(const key of ['min','max'])if(a[key])a[key]=a[key].map(x=>Math.round(x*factor)/factor);
    }
    const data=encode.encodeGltfBuffer(ar,a.count,stride,m);
    const out=Buffer.alloc(ar.length);
    decode.decodeGltfBuffer(out,a.count,stride,data,m);
    if(!out.equals(ar))throw Error("Unexpected meshopt decode result");
    if(data.length>ar.length-16){v.byteOffset=store(ar);return;}
    v.buffer=1;v.byteOffset=space;space+=(ar.length+3)&~3;
    v.extensions={[ext]:{buffer:0,byteOffset:store(data),byteLength:data.length,byteStride:stride,count:a.count,mode:m}};
 });
 doc.extensionsUsed.push(ext);doc.extensionsRequired=[ext];
 doc.buffers=[{byteLength:size},{byteLength:space,extensions:{[ext]:{fallback:true}}}];
 let j=Buffer.from(JSON.stringify(doc));
 j=Buffer.concat([j,Buffer.alloc(-j.length&3,32)]);
 const header=Buffer.from(src.subarray(0,20)), footer=Buffer.from(src.subarray(len+20,len+28));
 header.writeUInt32LE(28+j.length+size,8);header.writeUInt32LE(j.length,12);footer.writeUInt32LE(size,0);
 publish("packed/"+id+".glb",Buffer.concat([header,j,footer,...chunks]));
 console.log(id,Math.round(src.length/1024),"KiB ->",Math.round(size/1024),"KiB");
}
Promise.all([encode.ready,decode.ready]).then(()=>{
 fs.mkdirSync('packed',{recursive:true});
 for(let i=0;i<8+require('./production.json').length;i++)pack(i);
 publish('packed/chassis.rs', '// From the rendered GLBs. Metres. Wheelbase, front/rear track, FL FR RL RR radii, length, width.\nconst DIMS: [[f32; 9];'+rig.length+'] = [\n'+rig.join('\n')+'\n];\n');
});
