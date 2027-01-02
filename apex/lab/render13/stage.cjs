// Use the ordinary asset pipeline with independent output paths.
// Run after fleet.mjs. Never replace build/models or road/output.
const path=require('node:path'),fs=require('node:fs'),cp=require('node:child_process');
const {createHash}=require('node:crypto');
const assert=require('node:assert/strict');
const build=path.resolve(__dirname,'../../build'), out=path.resolve(process.argv[2]);
const dir=path.join(out,'models'), packed=path.join(out,'packed');
const levels=require('../../build/levels.cjs');
const digest=b=>createHash('sha256').update(b).digest('hex');
const read=(dir,id)=>fs.readFileSync(path.join(dir,id+'.glb'));
const doc=b=>JSON.parse(b.subarray(20,20+b.readUInt32LE(12)));
async function stage(){
 assert.notEqual(fs.realpathSync(out),fs.realpathSync(build));
 const rows=JSON.parse(fs.readFileSync(path.join(dir,'statistics.json')));
 assert.equal(rows.length,8+require('../../build/production.json').length);
 const counts=rows.map((r,id)=>{
   assert.equal(r.id,id);
   const raw=read(path.join(build,'models'),id);
   assert.equal(digest(raw),r.source,'Master changed after reduction');
   const preview=read(dir,id);
   assert.equal(digest(preview),r.result,'Reduced primitive list changed');
   const file=doc(raw);
   return file.meshes.map(m=>m.primitives.map(p=>file.accessors[p.indices].count));
 });
 fs.mkdirSync(packed,{recursive:true});
 assert.notEqual(fs.realpathSync(packed),fs.realpathSync(path.join(build,'packed')));
 for(const name of fs.readdirSync(path.join(build,'packed')).filter(x=>x.endsWith('.webp')))
   fs.copyFileSync(path.join(build,'packed',name),path.join(packed,name));
 fs.copyFileSync(path.join(build,'models','credits.json'),path.join(dir,'credits.json'));
 cp.execFileSync(process.execPath,[path.join(build,'pack.cjs')],{cwd:out,stdio:'inherit'});
 assert.deepEqual(fs.readFileSync(path.join(packed,'chassis.rs')),fs.readFileSync(path.join(build,'packed/chassis.rs')),'Chassis geometry changed');
 await levels.ready;
 const dst=[],switched=[];
 for(const r of rows){
   const cells=[];
   dst.push(levels.car(r.id,dir,true,cells,counts[r.id]));
   for(const p of cells)assert(p.triangles.every(n=>n===p.triangles[0]),'Switchable cell changed');
   switched.push({slot:r.id,cells});
 }
 fs.writeFileSync(path.join(packed,'distance.bin'),Buffer.concat(dst));
 fs.writeFileSync(path.join(out,'lighting.json'),JSON.stringify(switched,null,1));
 console.log('Matched chassis, lights and level streams',switched.reduce((n,c)=>n+c.cells.length,0),'switched groups');
}
stage().catch(e=>{console.error(e);process.exitCode=1})
