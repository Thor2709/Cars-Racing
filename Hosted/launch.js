
 const todo=[["packed/1.glb",{"url":"./assets/packed/1.glb?v=cbfb0feaa79b9b","len":6927628}],["packed/4.glb",{"url":"./assets/packed/4.glb?v=080531ccc6f619","len":5356440}],["env/plants.bin",{"url":"./assets/env/plants.bin?v=fef1f079822187","len":5267500}],["packed/0.glb",{"url":"./assets/packed/0.glb?v=0daca5d7be2396","len":5215256}],["packed/2.glb",{"url":"./assets/packed/2.glb?v=3b564a44cdcce9","len":4904348}],["packed/6.glb",{"url":"./assets/packed/6.glb?v=24f275186eee18","len":4486472}],["packed/5.glb",{"url":"./assets/packed/5.glb?v=8a3556be559fad","len":4129536}],["packed/3.glb",{"url":"./assets/packed/3.glb?v=af72e1a96bd282","len":3391916}],["packed/7.glb",{"url":"./assets/packed/7.glb?v=46a113151451e0","len":3307688}],["packed/distance.bin",{"url":"./assets/packed/distance.bin?v=90e18c9867c9f6","len":2637558}],["env/land.bin",{"url":"./assets/env/land.bin?v=d1456f8c4f2b6b","len":1144587}],["env/coast.bin",{"url":"./assets/env/coast.bin?v=d1ddfe885b61e2","len":876324}],["engine.wasm",{"url":"./assets/engine.wasm?v=ad3f0b92fe033e","len":723709}],["env/town.bin",{"url":"./assets/env/town.bin?v=1a3c37f5f5b3cd","len":613530}],["env/ga.bin",{"url":"./assets/env/ga.bin?v=086fe7362e5818","len":387876}],["env/rails.bin",{"url":"./assets/env/rails.bin?v=f49885262ab50f","len":220832}],["env/city.bin",{"url":"./assets/env/city.bin?v=009651cd1cd183","len":129488}],["env/shore.bin",{"url":"./assets/env/shore.bin?v=9d48a8fc07ec56","len":6400}]];
 const wrap=document.getElementById("load");
 const line=document.getElementById("loadline");
 const bar=document.getElementById("loadbar");
 const total=todo.reduce((s,m)=>s+m[1].len,0);
 let now=0;
 const store=globalThis.__buffers=new Map();
 function update(){
   bar.style.width=(now/total*100).toFixed(1)+"%";
   line.textContent=now===total?"Preparing cars and circuit":(now/1e6).toFixed(1)+" / "+(total/1e6).toFixed(1)+" MB";
 }
 async function next(){
   while(todo.length){
     const [k,f]=todo.shift();
     let bytes;
     for(let i=0;i<3;i++){
       try{
         const res=await fetch(f.url,{cache:i?"reload":"default"});
         if(!res.ok)throw Error(k+" • HTTP "+res.status);
         bytes=new Uint8Array(await res.arrayBuffer());
         if(bytes.length!==f.len)throw Error(k+" • Incomplete download");
         break;
       }catch(e){if(i===2)throw e}
     }
     store.set(k,bytes);
     now+=bytes.length;update();
   }
 }
 try{
   update();
   await Promise.all(Array.from({length:6},next));
   await import("./game.js?v=bdeec0c2c80c0e");
   store.clear();delete globalThis.__buffers;
 }catch(e){
    wrap.style.flexDirection="column";
    wrap.textContent="The game could not load. "+e.message;
    const b=document.createElement("button");b.textContent="Retry";b.onclick=()=>location.reload();wrap.append(b);
    console.error(e);
 }