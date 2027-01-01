// Verify the eastern 3DBAG facade, event furniture and marram on the game assets.
// Usage from apex: node tests/crest06.cjs --save
const fs=require("node:fs"),path=require("node:path"),{buildSync}=require("esbuild");
const src=path.resolve(__dirname,"../build");
const code=String.raw`
import * as T from 'three';
import {collection} from './construct';
import {ridge} from './ridge';
import {frame,road,L,groundModel} from './coords';
import {marramRoots} from './marram';
import {population} from './audience';
import {tiles} from './tiles';
import city from './env/city.bin';
import {readFileSync} from 'node:fs';
import {strict as assert} from 'node:assert';
import site from '../docs/Crest06Survey.json';
const w=new WebAssembly.Instance(new WebAssembly.Module(readFileSync(src+'/engine.wasm'))).exports;
new Float32Array(w.memory.buffer,w.track(),4096*13).set(road.flat());w.reset(L);groundModel(w);
const V=T.Vector3;
function camera([x,y,z,a,b,c,f,r]){
 const cam=new T.PerspectiveCamera(f,955/636,.02,3000);
 cam.position.set(x,y,z);
 cam.lookAt(a,b,c);cam.rotateZ(r);cam.updateMatrixWorld(true);
 return v=>{
  const q=v.clone().project(cam);
  return [(1+q.x)*477.5,(1-q.y)*318];
 };
}
async function run(){
 const project=camera(site.line_and_roof.camera),rise=camera(site.rise_raised.camera);
 const scene=new T.Scene(),m=new T.MeshBasicMaterial(),b=collection(scene),fans=population(scene,m);
 ridge(b,m,fans);
 let quads=0,min=Infinity;
 const cityPoints=[],group={};
 await tiles(city,12,(g,n,raw)=>{
  const attr=g.attributes.position;
  for(let i=0;i<n;i++){
    const x=attr.getX(i),y=attr.getY(i),z=attr.getZ(i);
    if(x>606&&x<710&&z>925&&z<980&&y>10&&raw[12*i+10]===29)cityPoints.push(new V(x,y,z));
  }
 });
 const dx=new V(.11781,0,.99304).normalize(),dz=new V(-dx.z,0,dx.x),origin=new V(678.76,10.61,940.38);
 const cityError=site.building_points.map(([u,y,r])=>{
  const p=origin.clone().addScaledVector(dx,u).addScaledVector(dz,r);p.y+=y;
  return Math.min(...cityPoints.map(v=>p.distanceTo(v)));
 });
 assert(Math.max(...cityError)<.002);
 let roof=[],cloth=[],sign=[];
 const all=new T.Box3();
 for(let {mesh} of b.pieces){
  const g=mesh.geometry,p=g.attributes.position;
  assert(p.count%4===0&&g.index.count*2===p.count*3);
  group[mesh.name]=p.count/4;
  quads+=p.count/4;
  for(let a of Object.values(g.attributes)){
   const values=a.isInterleavedBufferAttribute?a.data.array:a.array;
   assert(values.every(Number.isFinite));
  }
  const read=i=>new V().fromBufferAttribute(p,i);
  for(let j=0;j<g.index.count;j+=3){
   const a=read(g.index.getX(j)),q=read(g.index.getX(j+1)),r=read(g.index.getX(j+2));
   all.expandByPoint(a);all.expandByPoint(q);all.expandByPoint(r);
   min=Math.min(min,.5*q.sub(a).cross(r.sub(a)).length());
  }
  for(let j=0;j<p.count;j++){
   const v=read(j);
   const rgb=g.attributes.color,style=g.attributes.style;
   if(mesh.name.includes("roof and cafe")){
     const u=v.clone().sub(origin);
     if(v.y>17.39&&u.dot(dz)>22.5)roof.push(project(v));
     if(rgb.getX(j)>.46&&rgb.getY(j)<.038&&v.y>13&&u.dot(dz)<-2.21)cloth.push(project(v));
   }
   if(mesh.name.includes('low board')&&style.getX(j)===5&&style.getY(j)===11)sign.push(rise(v));
  }
 }
 const verts=fans.rows.map(q=>q.geometry.instanceCount);
 const raw=marramRoots();assert.deepEqual(raw,marramRoots());
 let dist=1e3,delta=0,near=1e3,far=-1;
 const samples=[];
 for(let t=1014;t<1112;t+=.125){
   let f=frame(t);
   samples.push([f.p.x,f.p.z,f.right.x,f.right.z,t,f.half]);
 }
 for(let i=0;i<raw.length;i+=6){
   let p=raw[i]*.025,z=raw[i+2]*.025,h=raw[i+1]*.001+.016;
   let best=Infinity,k;
   for(let j=0;j<samples.length;j++){
    const [x,y]=samples[j];let d=(p-x)*(p-x)+(z-y)*(z-y);
    if(d<best){best=d;k=j;}
   }
   let [x,y,a,b,t,half]=samples[k];
   let off=(p-x)*a+(z-y)*b;
   let height=w.level(t,off);
   near=Math.min(near,raw[i+3]*.001);far=Math.max(far,raw[i+3]*.001);
   dist=Math.min(dist,off-half);delta=Math.max(delta,Math.abs(height-h));
   assert((raw[i+4]&255)<25);
 }
 const f=v=>Number(v.toFixed(5));
 const bounds=a=>{
   assert(a.length);
   const axis=(i,c)=>f(c(...a.map(v=>v[i])));
   return [axis(0,Math.min),axis(1,Math.min),axis(0,Math.max),axis(1,Math.max)];
 };
 const ctr=bounds(sign);
 const result={city_points:cityError.length,city_roundtrip_max_error_mm:f(Math.max(...cityError)*1000),
  quads,min_triangle_area_mm2:f(min*1e6),group,people:verts,
  marram:raw.length/6,min_margin:f(dist),max_root_difference_after_reprojection_m:f(delta),
  height_range:[f(near),f(far)],
  projective_bounds_955px:{upper_terrace:bounds(roof),red_stretch_tent:bounds(cloth),low_board:ctr},
  low_board_foot_offset_in_raised_view_px:f(Math.hypot((ctr[0]+ctr[2])*.5-697,ctr[3]-343))};
 console.log(JSON.stringify(result,null,1));
 assert(min>1.e-9&&quads>5000&&verts.length===2&&verts[1]===3);
 assert(dist>8.2&&delta<.15&&raw.length>6000);
 assert(ctr[2]-ctr[0]>180&&ctr[3]-ctr[1]>35);
 return result;
}
module.exports=run();`;
const text=buildSync({stdin:{contents:code,resolveDir:src},bundle:true,write:false,platform:'node',target:'node20',loader:{'.webp':'empty','.bin':'binary','.glb':'empty','.jpg':'empty'}}).outputFiles[0].text;
const record={exports:{}};
Function('require','src','module',text)(require,src,record);
record.exports.then(out=>{
 if(process.argv.includes('--save'))fs.writeFileSync(src+'/../docs/Crest06Checks.json',JSON.stringify(out,null,1)+'\n');
}).catch(e=>{console.error(e);process.exitCode=1});
