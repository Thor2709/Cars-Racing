// Keep geometry and photographic reconstruction out of the renderer.
// Each Worker owns an isolated Rust allocator and processes one job at a time.
const {decoder,ready}=require("./decode.cjs");
async function openReader(code,workerScript) {
 const [module]=await Promise.all([WebAssembly.compile(code),ready]);
 let single;
 const fallback=(input,size)=>{single??=decoder(module);return single.restore(input,size)};
 const lanes=[];
 const slots=navigator.hardwareConcurrency>=6?2:1;
 for(let i=0;i<slots;i++){
   try{
     const worker=new Worker(workerScript,{name:"Asset decoder "+(i+1)});
     const lane={worker,available:true,load:0,queue:[],active:null};
     function drain(){
       if(lane.active||!lane.queue.length)return;
       const job=lane.active=lane.queue.shift();
       if(!lane.available){fail();return;}
       // Retain a copy of the compressed data until success for CSP + browser fallback.
       try{worker.postMessage({data:job.data,length:job.length})}catch{fail();}
     }
     function fail(){
       lane.available=false;worker.terminate();
       const tasks=[lane.active,...lane.queue].filter(Boolean);
       lane.active=null;lane.queue=[];lane.load=0;
       for(const job of tasks){
         try{job.resolve(fallback(job.data,job.length))}catch(e){job.reject(e)}
       }
     }
     worker.onerror=e=>{e.preventDefault();fail()};
     worker.onmessageerror=fail;
     worker.onmessage=({data})=>{
       const job=lane.active;
       if(!job)return;
       lane.load-=job.length;lane.active=null;
       if(data.error)job.reject(Error(data.error));else job.resolve(data.result);
       drain();
     };
     worker.postMessage({module});
     lane.send=(data,length)=>new Promise((resolve,reject)=>{
        lane.queue.push({data,length,resolve,reject});
        lane.load+=length;drain();
     });
     lanes.push(lane);
   }catch{/* Some local-file browsers prohibit workers. */}
 }
 return async(data,size)=>{
   const lane=lanes.filter(x=>x.available).sort((a,b)=>a.load-b.load)[0];
   if(!lane)return fallback(data,size);
   return lane.send(data,size);
 };
}
module.exports={openReader};
