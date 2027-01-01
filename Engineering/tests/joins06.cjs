// Topology and safety checks for the adaptive road mesh and guardrails.
// From apex, run "node tests/joins06.cjs --save".
const fs=require('node:fs'),assert=require('node:assert/strict');
const {road,L}=require('../build/circuit.json');
const w=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync(__dirname+'/../build/engine.wasm'))).exports;
new Float32Array(w.memory.buffer,w.track(),4096*13).set(road.flat());w.reset(L);
const joins=[];
let triangles=0,minimum=Infinity,interior=0,orphan=0;
for(let k=0;k<32;k++){
  const pitch=w.sector_pitch(k,0);
  const count=w.build_sector(k,0);
  const vertices=new Float32Array(w.memory.buffer,w.vertices(),129*pitch*15).slice();
  const ids=new Uint16Array(w.memory.buffer,w.indices(),count).slice();
  const edges=new Map();
  assert.equal(count%3,0);assert(ids.every(i=>i<pitch*129));
  const XYZ=i=>Array.from(vertices.slice(i*15,i*15+3));
  const side=(a,b)=>{
     const key=Math.min(a,b)*65536+Math.max(a,b);
     if(!edges.has(key))edges.set(key,[]);
     edges.get(key).push(a<b?1:-1);
  };
  const begin=[],end=[];
  let left=0,right=0;
  for(let j=0;j<count;j+=3){
    const [a,b,c]=ids.subarray(j,j+3);
    const [x,y,z]=XYZ(a),[t,u,v]=XYZ(b),[g,h,i]=XYZ(c);
    const projected=((v-z)*(g-x)-(t-x)*(i-z))*.5;
    assert(projected>.013,'off-axis or degenerate triangle '+k+' / '+j+' area '+projected);
    minimum=Math.min(minimum,projected);
    side(a,b);side(b,c);side(c,a);triangles++;
  }
  for(let [key,sides] of edges){
     assert(sides.length<3);
     if(sides.length===2){assert.equal(sides[0]+sides[1],0);interior++;continue;}
     const a=Math.floor(key/65536),b=key%65536;
     const c=a%pitch,d=b%pitch;
     if(b<pitch)begin.push([a,b]);
     else if(a>=128*pitch)end.push([a,b]);
     else if(c===0&&d===0)left++;
     else if(c===pitch-1&&d===pitch-1)right++;
     else orphan++;
  }
  assert.equal(left,128);assert.equal(right,128);
  let pack=r=>r.sort((a,b)=>a[0]-b[0]).map(([a,b])=>[...XYZ(a),...XYZ(b)]);
  joins.push([pack(begin),pack(end)]);
}
let max=0,matched=0;
for(let j=0;j<32;j++){
  const a=joins[j][1],b=joins[(j+1)%32][0];
  assert.equal(a.length,b.length);
  for(let i=0;i<a.length;i++){
    const err=Math.max(...a[i].map((x,k)=>Math.abs(b[i][k]-x)));
    max=Math.max(err,max);matched++;
  }
}
assert(max<.0001&&orphan===0);
const rails=fs.readFileSync(__dirname+'/../build/env/rails.bin');
let peak=0,loads=0,quads=0;
for(let i=0;i<rails.length;){
 const n=rails.readUInt32LE(i);i+=4;
 const f=new Float32Array(rails.buffer,rails.byteOffset+i,n*12);
 new Float32Array(w.memory.buffer,w.guide_input(),n*12).set(f);
 for(let level=0;level<3;level++){
    const size=w.barrier(n,level);
    assert(size<=8192&&size%4===0);
    const q=new Float32Array(w.memory.buffer,w.barrier_vertices(),size*12);
    assert(q.every(Number.isFinite));
    peak=Math.max(size,peak);quads+=size/4;loads++;
 }
 i+=48*n;
}
const out={asphalt_triangles:triangles,minimum_horizontal_triangle_m2:+minimum.toFixed(6),
   paired_interior_edges:interior,unpaired_interior:orphan,sector_joins:32,paired_joint_edges:matched,
   max_gap_mm:+(1000*max).toFixed(6),barrier_builds:loads,barrier_all_lods_quads:quads,
   most_barrier_vertices_in_chunk:peak,capacity:8192};
console.log(out);
if(process.argv.includes('--save'))fs.writeFileSync(__dirname+'/../docs/Bowl06Topology.json',JSON.stringify(out,null,1)+'\n');
