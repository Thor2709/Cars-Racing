// Unit vectors have a predictable remaining coordinate. Store the error,
// including the sign of zero. The original data are never normalised.
// The detailed meshes use raw IEEE words and a deterministic predictor.
// The race meshes use the grid of the existing meshoptimizer stream.
const float=new Float32Array(1),word=new Uint32Array(float.buffer);
function expected(x,y){
 const v=1-x*x-y*y;
 if(!(v>0))return 0;
 float[0]=v;
 word[0]=(word[0]>>>1)+0x1fc00000;
 let a=float[0];
 // The prediction only needs to be close. Four binary64 operations with
 // each result rounded before the next operation keep it deterministic.
 for(let i=0;i<4;i++)a=(a+v/a)*.5;
 float[0]=a;
 return word[0];
}
function floatResiduals(array,restore){
 const data=new DataView(array.buffer,array.byteOffset,array.byteLength);
 for(let k=0;k+12<=array.length;k+=12){
   const guess=expected(data.getFloat32(k,true),data.getFloat32(k+4,true));
   const n=data.getUint32(k+8,true);
   const bits=restore?(((n>>>1)+guess)&0x7fffffff)|(n<<31):((n-guess)<<1)|(n>>>31);
   data.setUint32(k+8,bits,true);
 }
}
function gridResiduals(elements,factor,stride,restore){
 for(let k=0;k<elements.length;k+=stride){
   const x=elements[k]*factor,y=elements[k+1]*factor;
   const square=Math.max(0,factor*factor-x*x-y*y);
   let r=Math.floor(Math.sqrt(square));
   if(r*r>square)r--;
   if((r+1)*(r+1)<=square)r++;
   r+=square>r*r+r?1:0;
   const z=elements[k+2]*factor;
   if(restore){
     const mag=(z>>1)+r;
     elements[k+2]=(z&1?-mag:mag)/factor;
   }else{
     if(!Number.isInteger(z)||Math.abs(z)>factor*2)throw Error("Unexpected normal");
     elements[k+2]=(2*(Math.abs(z)-r)+(z<0||Object.is(z,-0)?1:0))/factor;
   }
 }
}
module.exports={floatResiduals,gridResiduals};
