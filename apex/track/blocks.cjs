// Cache the same batched architecture for the sunlight baker. Node doesn't need a renderer.
const {buildSync}=require("esbuild"),fs=require("fs");
const main=String.raw`
import * as T from 'three';
import {collection} from './construct';
import {hospitality} from './hospitality';
import {officials} from './posts';
import {stands} from './stands';
import {paddock} from './paddock';
import {pit} from './pit';
import {gantries} from './gantry';
import {writeFileSync} from 'node:fs';
let scene=new T.Scene(),mat=new T.MeshBasicMaterial(),visitors={stand(){},put(){}};
let g=collection(scene);
for(let fn of [pit,paddock,hospitality,gantries,stands,officials])fn(g,mat,visitors);
let n=0,blob=[],roster=[];const test=process.argv.includes("--check");
for(let {mesh,cast} of g.pieces){
 if(!test&&!cast)continue;
 const p=mesh.geometry.attributes.position;
 const ix=mesh.geometry.index.array;
 const pos=new Float32Array(ix.length*3);
 for(let k=0;k<ix.length;k++){
   const u=ix[k];
   pos[3*k]=p.getX(u);pos[3*k+1]=p.getY(u);pos[3*k+2]=p.getZ(u);
 }
 roster.push([mesh.name,ix.length/3]);
 n+=ix.length/3;
 blob.push(Buffer.from(pos.buffer));
}
if(test)writeFileSync("cache/batch-names.json",JSON.stringify(roster));
writeFileSync(test?"cache/batch-all.f32":"cache/buildings.f32",Buffer.concat(blob));
console.log({structures:g.pieces.length,triangles:n});`;
const options={stdin:{resolveDir:require('path').resolve('../build'),contents:main,loader:"js"},
    write:false,platform:"node",bundle:true,loader:{".bin":"empty",".webp":"empty",".glb":"empty"}};
Function("require",buildSync(options).outputFiles[0].text)(require);
