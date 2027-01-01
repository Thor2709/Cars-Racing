// Offline model selection only. Test a subsample with a quick entropy
// coder. The finished file is selected by actual transport size.
const {sections,pack,unpack}=require('./adaptive.cjs');
const z=require('node:zlib');
function lags(src,n){
 const cost=new Float32Array(129);
 const jump=Math.max(1,(n-130)/210|0);
 for(let i=130;i<n;i+=jump){
   const x=src[i];
   for(let k=1;k<129;k++){
     const e=Math.abs((x-src[i-k])|0);
     cost[k]+=32-Math.clz32(e);
   }
 }
 let best=2;
 for(let k=3;k<129;k++)if(cost[k]<cost[best])best=k;
 return best;
}
function choose(body,size,hd){
 const {length,out}=sections(body,size,hd);
 if(length!==body.length)throw Error('Unexpected planes');
 const result=Buffer.alloc(length+out.length*2);
 result.set(body);
 let p=length;
 const expense=buf=>z.deflateRawSync(buf,{level:3,memLevel:6}).length;
 for(const [start,n,step]of out){
   const bytes=result.subarray(start,start+n*step);
   const x=unpack(bytes,n,step);
   const size=Math.min(5600,n),sample=Buffer.alloc(size*step);
   const lag=lags(x,size);
   let best=[0,1],score=Infinity;
   for(const test of [[0,1],[1,1],[2,1],[3,1],[4,lag],[5,lag],[6,1],[7,lag]]){
     pack(x,sample,size,step,...test);
     const e=expense(sample);
     if(test[0]===0)score=e*.974-6;
     else if(e<score){best=test;score=e;}
   }
   result[p++]=best[0];result[p++]=best[1];
   if(best[0])pack(x,bytes,n,step,...best);
 }
 return result;
}
module.exports={choose};
