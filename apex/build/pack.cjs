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
// The #43 source has left/right tyre stagger on both axles. For the
// Zandvoort road course match the smaller casing on each axle. Move the
// whole upright down with the hub, keeping the tyre's original contact
// plane. Update geometric normals with the inverse transpose. This also
// makes the Rust rolling radii, gauges and displayed wheel spin agree.
function roadCircuitTyres(doc,bin,wheels,box){
 const changes=[];
 const scaled=new Map();
 for(const start of [0,2]){
  const pair=wheels.slice(start,start+2);
  const radius=Math.min(...pair.map(n=>box(n,1)));
  for(const wheel of pair){
   const r=box(wheel,1),ratio=radius/r;
   if(Math.abs(1-ratio)<1e-8)continue;
   if(ratio<0.95)throw new Error("Unexpected stagger, inspect the axles");
   changes.push({name:wheel.name,source:r,radius});
   for(const node of [wheel,doc.nodes.find(n=>n.name==='Upright'+wheel.name)]){
    if(!node||node.rotation||node.scale||node.matrix)throw new Error("Unexpected hub transform");
    node.translation[1]-=r-radius;
    for(const prim of doc.meshes[node.mesh].primitives){
     if(prim.targets)throw new Error("Check moving wheel geometry");
     for(const semantic of ["POSITION","NORMAL"]){
      const k=prim.attributes[semantic];
      if(scaled.has(k)){
       if(scaled.get(k)!==ratio)throw new Error("Shared wheel mesh");
       continue;
      }
      scaled.set(k,ratio);
      const a=doc.accessors[k],v=doc.bufferViews[a.bufferView];
      if(a.componentType!==5126||a.type!=='VEC3'||a.sparse||v.byteStride&&v.byteStride!==12)throw new Error("Expected float wheel data");
      const data=new Float32Array(bin.buffer,bin.byteOffset+(v.byteOffset||0)+(a.byteOffset||0),3*a.count);
      const factor=semantic==='POSITION'?ratio:1/ratio;
      const min=[Infinity,Infinity,Infinity],max=[-Infinity,-Infinity,-Infinity];
      for(let i=0;i<data.length;i+=3){
       data[i+1]*=factor;data[i+2]*=factor;
       if(semantic==='NORMAL'){
        const len=Math.hypot(data[i],data[i+1],data[i+2])||1;
        for(let j=0;j<3;j++)data[i+j]/=len;
       }
       for(let j=0;j<3;j++){min[j]=Math.min(min[j],data[i+j]);max[j]=Math.max(max[j],data[i+j]);}
      }
      if(a.min)a.min=min;if(a.max)a.max=max;
     }
    }
   }
  }
 }
 doc.asset.extras={...doc.asset.extras,roadCourseTyres:changes};
}
function pack(id){
 const src=fs.readFileSync("models/"+id+".glb"), len=src.readUInt32LE(12);
 const doc=JSON.parse(src.subarray(20,20+len)), bin=src.subarray(len+28);
 if(doc.asset.extras?.inspectionOnly) throw Error("Geometry-only review asset, run a full bake before packing "+id);
 // Export dimensions in the same index order as the contact patches in Rust.
 const wheels=['FL','FR','RL','RR'].map(name=>doc.nodes.find(node=>node.name===name));
 const box=(n,d,sign=1)=>Math.max(...doc.meshes[n.mesh].primitives.map(p=>sign*doc.accessors[p.attributes.POSITION][sign>0?'max':'min'][d]));
 if(id===7)roadCircuitTyres(doc,bin,wheels,box);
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
