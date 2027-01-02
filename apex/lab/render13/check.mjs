// Validate the compacted GLBs, badges and streams for this exact build.
// Also export the compacted player's shell for the Blender comparison.
import path from 'node:path';
import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {load} from './fleet.mjs';
import validate from '../../build/node_modules/gltf-validator/index.js';
const [src,stage,out]=process.argv.slice(2);
const list=JSON.parse(fs.readFileSync(path.join(stage,'models/statistics.json')));
const results=[];
const hashes={};
function digest(b){return createHash('sha256').update(b).digest('hex')}
function summary(x){
 const {numErrors,numWarnings,messages}=x.issues;
 return {numErrors,numWarnings,codes:[...new Set(messages.filter(m=>m.severity<2).map(m=>m.code))]};
}
for(const item of list){
 const id=item.id;
 const original=load(path.join(src,id+'.glb'));
 const current=load(path.join(stage,'models',id+'.glb'));
 const packed=fs.readFileSync(path.join(stage,'packed',id+'.glb'));
 hashes[id+'.glb']=digest(packed);
 assert.equal(item.id,results.length);
 assert.equal(item.source,digest(original.b));assert.equal(item.result,digest(current.b));
 function pick(m,node,name){
  const k=m.d.nodes.find(q=>q.name===node).mesh;
  return m.d.meshes[k].primitives.find(p=>m.d.materials[p.material].name===name)
 }
 for(const [i,reference] of (original.d.asset.extras?.inlays||[]).entries()){
  const reduced=current.d.asset.extras.inlays[i];
  assert.deepEqual({...reduced,first:reference.first},reference);
  const slice=(m,q,k,w)=>m.attr(pick(m,q.part,q.material).attributes[k]).subarray(q.first*w,(q.first+q.count)*w);
  for(const [tag,n] of [['POSITION',3],['NORMAL',3],['TEXCOORD_0',2]])
   assert.deepEqual(slice(original,reference,tag,n),slice(current,reduced,tag,n),'Inlay changed on '+id)
 }
 if(id>=8&&out){
  const p=pick(current,'Shell','Pearl base and lacquer');
  const capture=(key,a)=>fs.writeFileSync(path.join(out,id+'-near'+key+'.bin'),a);
  capture('',Uint32Array.from(current.attr(p.indices)));
  for(const [key,tag] of [['pos','POSITION'],['norm','NORMAL'],['uv','TEXCOORD_0']])
   capture('-'+key,current.attr(p.attributes[tag]));
 }
 const [source,reduced,delivery]=await Promise.all([original.b,current.b,packed].map(b=>validate.validateBytes(b,{maxIssues:0}).then(summary)));
 const r={id,source,reduced,delivery};
 console.log(id,reduced.numErrors,reduced.numWarnings,delivery.numErrors);
 if(reduced.numErrors>source.numErrors||delivery.numErrors>source.numErrors||
      [...reduced.codes,...delivery.codes].some(code=>!source.codes.includes(code))){
    console.log(JSON.stringify(r));process.exitCode=1;
 }
 results.push(r);
}
assert.equal(results.length,17);
fs.writeFileSync(path.join(stage,'validation.json'),JSON.stringify(results,null,1));
hashes['distance.bin']=digest(fs.readFileSync(path.join(stage,'packed/distance.bin')));
if(!process.exitCode)fs.writeFileSync(path.join(stage,'packed-hashes.json'),JSON.stringify(hashes,null,1)+'\n');
