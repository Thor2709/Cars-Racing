// Copy a verified reduced fleet to build/packed. Retain imported and 4K
// sources, the circuit maps and all physics dimensions byte for byte.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {createHash}=require('node:crypto');
const dest=path.resolve(__dirname,'../../build');
if(!process.argv[2])throw Error('Expected a directory prepared by stage.cjs');
const src=path.resolve(process.argv[2]);
const read=(folder,key)=>fs.readFileSync(path.join(folder,key));
const hash=b=>createHash('sha256').update(b).digest('hex');
const data=s=>JSON.parse(read(src,s));
const checks=data('validation.json'),rows=data('models/statistics.json'),lights=data('lighting.json');
assert.equal(rows.length,8+require('../../build/production.json').length);
assert.equal(checks.length,rows.length);
assert.equal(lights.length,rows.length);
assert(read(dest,'packed/chassis.rs').equals(read(src,'packed/chassis.rs')),'Vehicle dimensions changed');
const files=['distance.bin'];
for(const [k,r] of rows.entries()){
 assert.equal(r.id,k);
 assert.equal(checks[k].id,k);
 assert.equal(lights[k].slot,k);
 assert.equal(hash(read(dest,'models/'+k+'.glb')),r.source);
 assert.equal(hash(read(src,'models/'+k+'.glb')),r.result);
 for(const stage of ['source','reduced','delivery']){
   const result=checks[k][stage];
   assert.equal(result.numErrors,0);
   assert.equal(result.numWarnings,0);
 }
 for(const cell of lights[k].cells)assert(cell.triangles.every(n=>n===cell.triangles[0]));
 files.push(k+'.glb');
}
const manifest=data('packed-hashes.json');
assert.deepEqual(Object.keys(manifest).sort(),files.slice().sort());
for(const key of files)assert.equal(hash(read(src,'packed/'+key)),manifest[key],'Changed since validation '+key);
for(const key of files){
 const name=path.join(dest,'packed',key);
 const temp=name+'.'+process.pid+'.tmp';
 if(fs.existsSync(name)&&hash(fs.readFileSync(name))===manifest[key])continue;
 fs.copyFileSync(path.join(src,'packed',key),temp,fs.constants.COPYFILE_EXCL);
 assert.equal(hash(fs.readFileSync(temp)),manifest[key]);
 fs.renameSync(temp,name);
}
console.log('Verified '+rows.length+' driving cars and their distance buffers.');
