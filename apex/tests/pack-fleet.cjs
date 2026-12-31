const fs=require("fs"),p=require("path"),c=require("../build/compact.cjs");
const names=['Boost','DJ','Wingo','Snot Rod','Lightning McQueen','Sally','Doc Hudson','The King'];
const stage=Number(process.env.PASS||2);
process.chdir(p.resolve(__dirname,".."));
const started=Date.now(),list=[];
(async()=>{
 await c.ready;
 for(let hi of [false,true]){
 let sum=0;
 for(let i=0;i<15;i++){
   const n=hi?(i<8?"cars/output/"+names[i]+".glb":"road/output/"+i+".glb"):"build/packed/"+i+".glb";
   const data=fs.readFileSync(n),wire=c.encodeCar(data,hi,stage);
   const stats={n,input:c.digest(data),sha256:c.digest(wire),raw:data.length,encoded:wire.length,hi};
   list.push(stats);sum+=wire.length;
   console.log(n,data.length,wire.length,Math.round((Date.now()-started)/1000));
   if(process.env.SAVE_LIST)fs.writeFileSync(process.env.SAVE_LIST,JSON.stringify(list,null,1)+'\n');
 }
 console.log(hi?"4K":"Standard",sum);
}
})().catch(e=>{console.error(e);process.exitCode=1});
