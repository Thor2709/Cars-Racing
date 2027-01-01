// Interleave the height, position, colour and species of each stem only
// after decompression. Morton order, tile boundaries and all metadata stay exact.
function field(raw,columns,n,back=false,mask=7){
 for(let c=0;c<8;c++){
  let prev=0,k=c<4?2*c:4+c,j=k*n;
  const wide=c<4,delta=!!((mask>>c)&1);
  for(let i=0;i<n;i++,k+=12,j++){
    if(back){
       let x=columns[j]|(wide?columns[j+n]<<8:0);
       if(delta){x=prev+((x>>>1)^-(x&1));prev=x;}
       raw[k]=x;
       if(wide)raw[k+1]=x>>>8;
    }else{
       let x=raw[k]|(wide?raw[k+1]<<8:0);
       if(delta){
         let d=x-prev;prev=x;
         d=wide?(d<<16)>>16:(d<<24)>>24;
         x=(d<<1)^(d>>31);
       }
       columns[j]=x;
       if(wide)columns[j+n]=x>>>8;
    }
  }
 }
}
function reveal(input,decoder,mask=7){
 const data=new DataView(input.buffer,input.byteOffset,input.byteLength);
 let meta=[],n=0;
 for(let k=0;k<input.length;){
   const len=data.getUint32(k,true),count=data.getUint32(k+8,true);
   meta.push([len,k,count]);
   k+=40+len;n+=count;
 }
 const first=12+40*meta.length;
 const wire=new Uint8Array(first+12*n),header=new DataView(wire.buffer);
 header.setUint32(0,meta.length,true);header.setUint32(4,n,true);header.setUint32(8,mask,true);
 const raw=new Uint8Array(n*12);
 let k=0,g=12;
 for(const [len,pos,count]of meta){
   wire.set(input.subarray(pos,pos+40),g);g+=40;
   decoder.decodeVertexBuffer(raw.subarray(k,k+count*12),count,12,input.subarray(pos+40,pos+40+len));
   k+=count*12;
 }
 field(raw,wire.subarray(first),n,false,mask);
 return wire;
}
function retile(input,out,encoder){
 const data=new DataView(input.buffer,input.byteOffset,input.byteLength);
 const num=data.getUint32(0,true),n=data.getUint32(4,true),mask=data.getUint32(8,true);
 const first=12+40*num;
 if(first+n*12!==input.length||!n||!num)throw Error('Corrupt planting map');
 const raw=new Uint8Array(n*12);
 field(raw,input.subarray(first),n,true,mask);
 let k=0,dst=0;
 for(let g=12;g<first;g+=40){
   const len=data.getUint32(g,true),count=data.getUint32(g+8,true);
   if(k+count*12>raw.length||dst+40+len>out.length)throw Error("Corrupt planting tile");
   out.set(input.subarray(g,g+40),dst);dst+=40;
   const coded=encoder.encodeVertexBuffer(raw.subarray(k,k+12*count),count,12);
   if(coded.length!==len)throw Error("Invalid stem compression");
   out.set(coded,dst);
   k+=count*12;dst+=len;
 }
 if(k!==raw.length||dst!==out.length)throw Error("Unexpected stem count");
 return out;
}
module.exports={reveal,retile};
