const assert=require("node:assert/strict"),fs=require("node:fs");
const {L,road}=require("../build/circuit.json");
const w=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync(__dirname+"/../build/engine.wasm"))).exports;
new Float32Array(w.memory.buffer,w.track(),4096*13).set(road.flat());
const a=new Float32Array(w.memory.buffer,w.states(),272);
const v=new Float32Array(w.memory.buffer,w.drive_data(),24);
w.reset(L);
const counts=[0,0,0];
let checks=0,peak=0;
for(let j=0;j<4096;j++){
 const q=road[j],s=L*j/4096;
 for(let k of [-1,1]){
  const limit=w.rail(s,k);
  assert(limit>q[5]-.13,"edge collapse "+j+" "+limit+" "+q[5]);
  for(let lane=.4;lane<limit;lane+=.42){
    const x=k*lane,h=w.level(s,x),rise=w.deck(s,x)-h,mat=w.pavement(s,x);
    assert(h>-.3&&h<23&&rise>=0&&rise<.049&&mat<=2);
    if(lane>q[5]+.35)counts[mat]++;
    else if(lane<q[5]-.1)assert.equal(mat,0);
    peak=Math.max(peak,rise);
    checks++;
  }
 }
}
assert(peak>.0435);
for (let x of counts)assert(x>2000);
console.log('Runoff samples',checks,'[paved,grass,gravel]',counts,'peak kerb lift',peak);
for(let station of [35,300,784,1685,2050,2440,3040,3779,3970]){
 let test=[];
 for(let side of [-1,1]){
   w.reset(L);
   a[0]=station;a[1]=side*w.rail(station,side);a[2]=29;a[4]=side*.165;
   for(let i=0;i<2400;i++){
     w.tick(0,0,0,1,4,0);
     if(i===0)assert(a[2]<29);
     assert(a.every(Number.isFinite)&&v.every(Number.isFinite));
     assert(Math.abs(a[1])<w.rail(a[0],a[1]));
   }
   assert(Math.abs(a[1])<road[Math.floor(a[0]*4096/L)&4095][5], 'Did not return to circuit');
   test.push([w.rail(station,side),a[1],a[2]].map(x=>+x.toFixed(2)));
 }
 console.log(station,test.flat().join(' '));
}
let frames=0,total=0;
const data=fs.readFileSync(__dirname+'/../build/env/rails.bin');
for(let o=0;o<data.length;){
 const n=data.readUInt32LE(o);o+=4;assert(n>1&&n<=45);
 new Float32Array(w.memory.buffer,w.guide_input(),n*12).set(new Float32Array(data.buffer,data.byteOffset+o,n*12));
 o+=48*n;
 for(let pass=0;pass<3;pass++){
   let nc=w.barrier(n,pass);assert(nc<=8192&&nc%4===0);
   const vertices=new Float32Array(w.memory.buffer,w.barrier_vertices(),nc*12);
   assert(vertices.every(Number.isFinite));
   for(let j=0;j<vertices.length;j+=12){
    let l=Math.hypot(...vertices.subarray(j+3,j+6));
    assert(l>.97&&l<1.03,'Bad panel normal '+l);
   }
   total+=nc/2;
 }
 frames++;
}
console.log('All',frames,'chunks pass, including both LODs,',total,'triangles');

