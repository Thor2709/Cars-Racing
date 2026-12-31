const {MeshoptEncoder:E,MeshoptDecoder:D}=require("../build/node_modules/meshoptimizer");
const {reveal,retile}=require("../build/stems.cjs"),{compress}=require("../build/compact.cjs");
const input=require("fs").readFileSync(require("path").join(__dirname,"../build/env/plants.bin"));
(async()=>{
 await Promise.all([D.ready,E.ready]);
 for(let mask of [7,5,3,15,0,135]){
    const b=Buffer.from(reveal(input,D,mask));
    const c=compress(b),t=Date.now(),o=Buffer.alloc(input.length);
    if(!retile(b,o,E).equals(input))throw Error("Tile mismatch");
    console.log(mask,input.length,b.readUInt32LE(0),b.readUInt32LE(4),b.length,c.length,Date.now()-t);
 }
})().catch(e=>{console.error(e);process.exitCode=1;});
