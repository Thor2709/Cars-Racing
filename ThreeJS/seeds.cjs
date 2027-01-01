// Tile the LAS-derived stems. The travelling camera only activates nearby verge and grass tiles.
const fs=require("fs"),{MeshoptEncoder:e}=require('meshoptimizer');
async function main(){
 await e.ready;
 const list=[];
 for(let [level,label] of ['scrub','dune','verge'].entries()){
   const unit=[106,58,26][level];
   const data=fs.readFileSync('env/'+label+'.bin');
   const rows=new Uint16Array(data.buffer,data.byteOffset,data.length/2);
   const tiles=new Map();
   for(let i=0;i<rows.length;i+=6){
      // Lower density in the strip kept mown for races.
      if(level===2&&i%18===6)continue;
      const tx=Math.floor(rows[i]/(unit*40)),tz=Math.floor(rows[i+2]/(unit*40));
      const k=128*tz+tx;
      let r=tiles.get(k);
      if(!r){r=[];tiles.set(k,r);}
      r.push(i);
   }
   let count=0,bytes=0;
   for(let [cell,r] of tiles){
      const interlace=x=>{x=(x|x<<8)&0x00ff00ff;x=(x|x<<4)&0x0f0f0f0f;x=(x|x<<2)&0x33333333;x=(x|x<<1)&0x55555555;return x;};
      const morton=i=>interlace(rows[i])+(interlace(rows[i+2])<<1);
      r.sort((i,j)=>morton(i)-morton(j));
      const g=new Uint16Array(r.length*6);
      let min=[1e5,1e5,1e5],max=[0,0,0],tall=0;
      for(let j=0;j<r.length;j++){
        const i=r[j];
        g.set(rows.subarray(i,i+6),j*6);
        for(let a=0;a<3;a++){
          min[a]=Math.min(min[a],rows[i+a]);
          max[a]=Math.max(max[a],rows[i+a]);
        }
        tall=Math.max(tall,rows[i+3]);
      }
      const out=e.encodeVertexBuffer(new Uint8Array(g.buffer),r.length,12);
      list.push(new Uint8Array(new Uint32Array([out.byteLength,level,r.length,...min,...max,tall]).buffer),out);
      bytes+=out.length;count+=r.length;
   }
   console.log(label,tiles.size,count,bytes);
 }
 fs.writeFileSync('env/plants.bin',Buffer.concat(list));
}
main().catch(e=>{console.error(e);process.exitCode=1;});

