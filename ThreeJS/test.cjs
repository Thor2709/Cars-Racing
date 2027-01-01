const fs = require("fs"),
  { L, road } = require("./circuit.json"),
  w = new WebAssembly.Instance(
    new WebAssembly.Module(fs.readFileSync("engine.wasm")),
  ).exports;
new Float32Array(w.memory.buffer, w.track(), 4096 * 13).set(road.flat());
let c = new Float32Array(w.memory.buffer, w.states(), 272);
for (let i = 0; i < 8; i++) {
  w.reset(L);
  let max = 0,
    off = 0;
  for (let n = 0; n < 24000; n++) {
    w.tick(0, 0, 0, 1, i);
    max = Math.max(max, Math.abs(c[1]));
    off += Math.abs(c[1]) > 6 ? 1 : 0;
    if ([16,50,84,118,152,186,220,254].every(j=>c[j])) break;
  }
  if (
    ![16, 50, 84,118,152,186,220,254].every((j) => c[j] > 0 && c[j] < 200) ||
    !c.every(Number.isFinite) ||
    off > 2400
  )
    throw Error("auto lap failed");
  console.log(i, max, off, c[16], c[50], c[84], c[118]);
}
const assert = require("node:assert/strict");
for (let i = 0; i < 8; i++) {
  w.reset(L);
  for (let t = 0; t < 480; t++) w.tick(1, 0, 0, 0, i);
  const speed = c[2];
  assert(speed > 18 && speed < 50);
  for (let t = 0; t < 480; t++) w.tick(0, 1, 0, 0, i);
  assert(c[2] < 0.1);
  console.log("acceleration, braking OK", i, speed);
}
w.reset(L);
for (let i = 0; i < 360; i++) w.tick(1, 0, i > 240 ? 0.5 : 0, 0, 0);
assert(c[1]>2.65);
for(let b=0;b<32;b++){
 const pitch=w.sector_pitch(b,0);
 assert.equal(pitch,b===5||b===6?61:21);
 assert.equal(w.build_sector(b,0),128*(pitch-1)*6-(pitch===61?120:0));
 const v=new Float32Array(w.memory.buffer,w.vertices(),129*pitch*15);
 assert(v.every(Number.isFinite));
 for(let i=0;i<129;i+=4){
   const j=(i*pitch+(pitch-1)/2)*15;
   assert(Math.abs(w.deck(v[j+7],0)-v[j+1])<0.0006);
   assert(v[j+4]>0.9);
 }
 for(let s of [-1,1])assert(w.build_sector(b,s)<=128*6*6);
}
