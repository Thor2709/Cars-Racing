// Run from apex with node track/access.cjs. Requires Rust 2021 or newer.
const {buildSync}=require('esbuild');
const {execFileSync}=require('node:child_process');
const fs=require('node:fs'),path=require('node:path'),os=require('node:os');
const work=fs.mkdtempSync(path.join(os.tmpdir(),'apex-access-'));
const base=path.resolve(__dirname,'../build');
const main=String.raw`
import * as T from 'three';
import {collection} from './construct';
import {place} from './placement';
import {channels,descriptor} from './access';
import {population} from './audience';
import {road,L,groundModel} from './coords';
import {readFileSync,writeFileSync} from 'node:fs';
import {gzipSync} from 'node:zlib';
import {createHash} from 'node:crypto';
import {strict as assert} from 'node:assert';
import rays from './env/sun.json';
function bake(){
const wasm=new WebAssembly.Instance(new WebAssembly.Module(readFileSync(base+'/engine.wasm'))).exports;
new Float32Array(wasm.memory.buffer,wasm.track(),4096*13).set(road.flat());
groundModel(wasm);wasm.reset(L);
const m=new T.MeshBasicMaterial(),scene=new T.Scene();
const blocks=collection(scene),fans=population(scene,m);
place(blocks,m,fans);
const all=channels(blocks,fans);
const records=all.map(descriptor);
const header=Buffer.from(JSON.stringify(records));
const size=Buffer.alloc(4);size.writeUInt32LE(header.length);
const input=[Buffer.from(Float32Array.from(rays.flat()).buffer)];
let quads=0,spectators=0;
for(const mesh of all){
 const g=mesh.geometry;
 const person=g.isInstancedBufferGeometry;
 const p=person?g.attributes.seat:g.attributes.position;
 const n=descriptor(mesh)[1];
 if(!person)assert.equal(n%4,0);
 const q=new Float32Array(n*(person?12:3));
 for(let i=0;i<n;i++){
   const x=p.getX(i),y=p.getY(i),z=p.getZ(i);
   if(!Number.isFinite(x+y+z))throw Error('Invalid coordinates in '+mesh.name+' at '+i+': '+[x,y,z]);
   if(person){
     // A zero-area receiver at chest height cannot shadow the other people.
     for(let j=0;j<4;j++)q.set([x,y+1.156*p.getW(i),z],12*i+j*3);
   }else q.set([x,y,z],3*i);
 }
 if(person)spectators+=n;else quads+=n/4;
 input.push(Buffer.from(q.buffer));
}
const world=Buffer.concat(input);
const sha=b=>createHash('sha256').update(b).digest('hex');
const data=base+'/env/skyview.bin',study=base+'/../docs/Skylight06.json';
if(check){
 const stats=JSON.parse(readFileSync(study));
 assert.equal(sha(world),stats.input);
 assert.equal(sha(readFileSync(data)),stats.gzip);
 console.log('Verified',records.length,'batches including',spectators,'people');
 return;
}
writeFileSync(work+'/mesh',world);
compile();
const raw=readFileSync(work+'/output');
assert.equal(raw.length,16*(quads+spectators));
const sections=[size,header];let pos=0;
let lists={},grand=[0,0,0,0];
let count=0;
for(let i=0;i<all.length;i++){
 const mesh=all[i],g=mesh.geometry;
 const stride=g.isInstancedBufferGeometry?16:4;
 const [name,n]=records[i];
 const bytes=Buffer.alloc(n*4);
 const sums=[0,0,0,0];
 for(let j=0;j<n;j++){
   for(let k=0;k<4;k++){
     const v=raw[pos+k];
     bytes[4*j+k]=v;
     sums[k]+=v;
     grand[k]+=v;
   }
   pos+=stride;
 }
 count+=n;
 sections.push(bytes);
 const previous=lists[name]||(lists[name]=[0,0,0,0,0]);
 previous[0]+=n;
 sums.forEach((v,k)=>previous[k+1]+=v);
}
assert.equal(pos,raw.length);
const bytes=gzipSync(Buffer.concat(sections),{level:9});
const averages=([n,...rest])=>[n,...rest.map(v=>Number((v/(255*n)).toFixed(4)))];
const doc={
 input:sha(world),gzip:sha(bytes),size:bytes.length,quads,spectators,
 columns:["receiver count","sky access","midday sun","sunset sun","dawn sun"],
 all:averages([count,...grand]),groups:Object.fromEntries(Object.entries(lists).map(([k,v])=>[k,averages(v)]))
};
writeFileSync(data+'.next',bytes);replace(data);
writeFileSync(study,JSON.stringify(doc,null,1)+'\n');
console.log('Sky, midday, sunset and dawn',doc.all,doc.size,'bytes');
}
bake();
`;
const check=process.argv.includes('--check');
function compile(){
 const file=path.join(__dirname,'access.rs');
 execFileSync('rustc',['--edition=2021','-O',file,'-o',work+'/trace'],{stdio:'inherit'});
 execFileSync(work+'/trace',[work+'/mesh',work+'/output'],{stdio:'inherit'});
}
function replace(file){fs.renameSync(file+'.next',file);}
const code=buildSync({stdin:{resolveDir:base,contents:main,loader:'js'},write:false,minify:process.argv.includes('--minify'),target:'es2022',platform:'node',bundle:true,loader:{'.bin':'binary','.webp':'empty'}}).outputFiles[0].text;
try{
 Function('require','base','work','check','compile','replace',code)(require,base,work,check,compile,replace);
}finally{fs.rmSync(work,{recursive:true,force:true});}
