// Orthographic projected union. Each covered pixel counted exactly once.
// Input glTF meshes are the production release, in neutral pose and with
// closed windows. Glass is solid for this purpose. No alpha or culling.
'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {MeshoptDecoder:decoder}=require('meshoptimizer');
const {createHash}=require('node:crypto');
const folder=path.resolve(process.argv[2]||path.join(__dirname,'../build/packed'));
const dest=process.argv[3]||'.',img=process.argv.includes('--masks');
const yaw=[0,10,20,30,45,60,75,90,-10,-20,-30];
function load(id){
 const raw=fs.readFileSync(path.join(folder,id+'.glb'));
 const hash=createHash("sha256").update(raw).digest("hex");
 const n=raw.readUInt32LE(12),cfg=JSON.parse(raw.subarray(20,20+n)),bin=raw.subarray(28+n);
 const buffers=new Map(),meshes=[];
 function access(k){
  const a=cfg.accessors[k],v=cfg.bufferViews[a.bufferView],m=v.extensions?.EXT_meshopt_compression;
  if(buffers.has(k))return buffers.get(k);
  let data;
  if(m){
   data=new Uint8Array(m.count*m.byteStride);
   decoder.decodeGltfBuffer(data,m.count,m.byteStride,bin.subarray(m.byteOffset||0,(m.byteOffset||0)+m.byteLength),m.mode,m.filter||'NONE');
  }else data=bin.subarray(v.byteOffset||0,(v.byteOffset||0)+v.byteLength);
  const Type={5126:Float32Array,5125:Uint32Array,5123:Uint16Array,5121:Uint8Array}[a.componentType];
  assert(['SCALAR','VEC3'].includes(a.type)&&!a.normalized&&!a.sparse&&Type);
  const step=a.type==='VEC3'?3:1;
  assert.equal(v.byteStride||step*Type.BYTES_PER_ELEMENT,step*Type.BYTES_PER_ELEMENT);
  const x=new Type(data.buffer,data.byteOffset+(a.byteOffset||0),step*a.count);
  buffers.set(k,x);return x;
 }
 function add(i,offset){
  const node=cfg.nodes[i];
  assert(!node.matrix&&!node.scale&&!node.rotation);
  const shift=offset.map((x,j)=>x+(node.translation?.[j]||0));
  if(node.mesh!=null)for(const prim of cfg.meshes[node.mesh].primitives){
   assert.equal(prim.mode??4,4);
   const verts=access(prim.attributes.POSITION);
   const tri=prim.indices===undefined?Uint32Array.from({length:verts.length/3},(_,i)=>i):access(prim.indices);
   assert.equal(tri.length%3,0);
   meshes.push({verts,tri,shift});
  }
  for(let j of node.children||[])add(j,shift);
 }
 for(let i of cfg.scenes[cfg.scene||0].nodes)add(i,[0,0,0]);
 const wheels=cfg.nodes.filter(q=>['FL','FR','RL','RR'].includes(q.name));
 assert.equal(wheels.length,4);
 const midpoint=wheels.reduce((n,q)=>n+q.translation[2],0)/4;
 return {hash,meshes,midpoint,title:cfg.asset.extras?.title};
}
function project(meshes,deg,scale,file){
 const c=Math.cos(deg*Math.PI/180),s=Math.sin(deg*Math.PI/180);
 const width=6*scale,height=3*scale,cx=width/2,base=scale*0.125;
 const map=new Uint8Array(width*height);
 for(const {verts,tri,shift}of meshes){
  const r=new Float64Array(verts.length/3),v=new Float64Array(r.length);
  for(let j=0;j<r.length;j++){
   r[j]=cx+scale*(c*(shift[0]+verts[3*j])+s*(shift[2]+verts[3*j+2]));
   v[j]=base+scale*(shift[1]+verts[3*j+1]);
   if(r[j]<0||r[j]>width||v[j]<0||v[j]>height)throw Error('Bounds '+[r[j],v[j],scale,deg]);
  }
  // Split at the intermediate vertex. Half-open edges and pixel centres
  // keep shared diagonals watertight and the silhouette unbiased.
  for(let i=0;i<tri.length;i+=3){
   let a=tri[i],b=tri[i+1],d=tri[i+2],q;
   if(v[a]>v[b]){q=a;a=b;b=q}
   if(v[b]>v[d]){q=b;b=d;d=q}
   if(v[a]>v[b]){q=a;a=b;b=q}
   const begin=Math.ceil(v[a]-0.5),end=Math.ceil(v[d]-0.5);
   if(begin>=end)continue;
   const split=Math.ceil(v[b]-0.5);
   const ac=(r[d]-r[a])/(v[d]-v[a]);
   const ab=begin<split?(r[b]-r[a])/(v[b]-v[a]):0;
   const bc=split<end?(r[d]-r[b])/(v[d]-v[b]):0;
   for(let y=begin;y<end;y++){
    const u=r[a]+(y+0.5-v[a])*ac;
    const w=y<split?r[a]+(y+0.5-v[a])*ab:r[b]+(y+0.5-v[b])*bc;
    let start=y*width+Math.ceil(Math.min(u,w)-0.5),stop=y*width+Math.ceil(Math.max(u,w)-0.5);
    if(stop-start>12)map.fill(1,start,stop);
    else for(let p=start;p<stop;p++)map[p]=1;
   }
  }
 }
 let area=0,x=0,y=0,inertia=0,top=0;
 for(let h=0;h<height;h++)for(let p=h*width,stop=p+width;p<stop;p++)if(map[p]){
  const u=(p-h*width+0.5-cx)/scale;
  area++;x+=u;y+=(h+0.5-base)/scale;inertia+=u*u;top=h;
 }
 if(file)fs.writeFileSync(file+'.br',require('node:zlib').brotliCompressSync(Buffer.from(map),{params:{[require('node:zlib').constants.BROTLI_PARAM_QUALITY]:3}}));
 return {deg,area:area/(scale*scale),h:y/area,x:x/area,I:inertia/area-(x/area)**2,top:(top+1-base)/scale};
}
async function run(){
 await decoder.ready;
 const out=[];
 for(let i=0;i<17;i++){
  const {hash,meshes,midpoint,title}=load(i);
  const fine=yaw.map(b=>project(meshes,b,512,img&&[0,20,90].includes(b)?path.join(dest,'mask-'+i+'-'+b+'.raw'):null));
  const coarse=[0,90].map(b=>project(meshes,b,256));
  const err=Math.max(...coarse.map(q=>Math.abs(q.area/fine.find(p=>p.deg===q.deg).area-1)));
  out.push({id:i,hash,title,midpoint,triangles:meshes.reduce((n,o)=>n+o.tri.length/3,0),fine,coarse,err});
  console.log(i,...[fine[0].area,fine[7].area,fine[7].h,fine[7].x,fine[7].I,err].map(q=>+q.toFixed(5)));
 }
 const header=['// Generated by tests/project.cjs from the neutral glTF models.',
 '// Orthographic areas (m²) at 0, 10, 20, 30, 45, 60, 75, 90 degrees.',
 '// Side centroid height, position aft of the axle midpoint, second central moment per unit area, head-on centroid height.',
 'const PROFILE:[[f32;12];FLEET]=['];
 for(let row of out){
  const at=a=>row.fine.find(y=>y.deg===a),side=at(90);
  const area=yaw.slice(0,8).map(a=>[10,20,30].includes(a)?(at(a).area+at(-a).area)*0.5:at(a).area);
  const v=area.concat(side.h,side.x-row.midpoint,side.I,at(0).h);
  header.push('    ['+v.map(t=>t.toFixed(6)).join(',')+'], // '+row.id);
 }
 header.push('];','');
 fs.writeFileSync(path.join(dest,'profile.rs'),header.join('\n'));
 fs.writeFileSync(path.join(dest,'projected.json'),JSON.stringify(out,null,1)+'\n');
}
run().catch(e=>{console.error(e);process.exitCode=1});
