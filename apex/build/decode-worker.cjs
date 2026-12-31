const {decoder,ready}=require("./decode.cjs");
let engine;
self.onmessage=async({data})=>{
  if(data.module){engine=decoder(data.module);return;}
  try{
    await ready;
    const result=engine.restore(data.data,data.length);
    self.postMessage({result},[result.buffer]);
  }catch(e){self.postMessage({error:e.message})}
};
