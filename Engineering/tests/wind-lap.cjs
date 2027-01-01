// Capture one reproducible lap per wind preset using the race controller.
'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'../build');
const {L,road}=JSON.parse(fs.readFileSync(path.join(root,'circuit.json')));
const e=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync(path.join(root,'engine.wasm')))).exports;
const view=(method,size)=>new Float32Array(e.memory.buffer,e[method](),size);
view('track',13*4096).set(road.flat());
const score=view('score_data',8),s=view('states',34),w=view('wind_data',12),f=view('flow_data',8),a=view('aero_data',4);
const r=x=>+x.toFixed(6);
const car=+(process.argv[3]||7);
const laps=[];
for(const wind of [0,1,2,3]){
 e.use_mixed(0);e.distance_laps(2,0.92);e.reset(L);
 e.track_conditions(0,32,20);e.wind_mode(wind);
 const samples=[];let passes=0;let prev=-1e4,top=0,peak=0,tail=0,head=0,side=0;
 for(let j=1;j<32000;j++){
   e.tick(0,0,0,1,car,0);
   const speed=s[2]*3.6;
   top=Math.max(top,speed);peak=Math.max(peak,Math.abs(f[0]));
   tail=Math.max(tail,w[0]);head=Math.max(head,-w[0]);side=Math.max(side,Math.abs(w[1]));
   if(j%12===0||s[0]-prev>3||j===1558||j===2076||j===4332){
    const k=Math.round(s[0]/L*road.length)&4095;
    samples.push([j,j/120,s[0],road[k][0],road[k][1],speed,w[0],w[1],w[2],w[5],f[0],f[1],w[6],f[3]*180/Math.PI,a[2]+a[3],s[1],s[4],s[9]].map(r));prev=s[0];
   }
   if(score[0]>=1)break;
 }
 assert(score[0]>=1);
 laps.push({wind,top,peak,tail,head,side,time:score[2],samples});
 console.log(wind,top,peak,side,samples.length,samples.at(-1)[1]);
}
fs.writeFileSync(process.argv[2],JSON.stringify({car,channels:'step t s x z speed tail cross delayed drag fy mz mx beta load lane heading roll'.split(' '),laps})+'\n');
