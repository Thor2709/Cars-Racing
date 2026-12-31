const fs=require("node:fs"),p=require("node:path"),{expose,rebuild}=require("../build/attributes.cjs");
const {compress}=require("../build/compact.cjs");
const {MeshoptDecoder:D,MeshoptEncoder:E}=require("../build/node_modules/meshoptimizer");
process.chdir(p.join(__dirname,".."));
(async()=>{
 await Promise.all([D.ready,E.ready]);
 for(let id of process.argv.slice(2)){
  let b=fs.readFileSync("build/packed/"+id+".glb"),n=b.readUInt32LE(12);
  const g=JSON.parse(b.subarray(20,20+n));
  for(let im of g.images||[]){
    let v=g.bufferViews[im.bufferView],a=n+28+v.byteOffset;
    b.fill(0,a,a+v.byteLength);
  }
  for(let test of ["control","float","all"]){
   let a=test==="control"?b:Buffer.from(expose(b,D,test==="all"));
   const pack=compress(a),t=Date.now();
   if(test!=="control"&&!b.equals(rebuild(a,b.length,E,test==="all")))throw Error("Difference "+id);
   console.log(id,test,b.length,a.length,pack.length,Date.now()-t);
  }
 }
})().catch(e=>{console.error(e);process.exitCode=1});
