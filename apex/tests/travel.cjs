// Export a reproducible envelope of actual positions for the GLB sweep test.
// Positions include body roll, pitch and heave plus each unsprung wheel's z.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {L,road}=require('../build/circuit.json');
const w=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync(process.env.WASM||__dirname+'/../build/engine.wasm'))).exports;
const buf=w.memory.buffer,a=new Float32Array(buf,w.states(),34),d=new Float32Array(buf,w.drive_data(),24),p=new Float32Array(buf,w.patch_data(),64);
new Float32Array(buf,w.track(),4096*13).set(road.flat());
const to=path.resolve(process.env.DST||__dirname+'/../dev/road05/travel');
fs.mkdirSync(to,{recursive:true});
for(let id of process.argv.slice(2).map(Number)){
 w.reset(L);
 const src=[],wheels=[0,1,2,3];
 const staticTest=wheels.map(k=>Array.from({length:k<2?26:1},(_,j)=>{
    const u=w.front_wheel_lock(id,k,j?(j-13)/12:0);
    return [0.,0.,0.,u,0.,w.inclination(id,k,0.,0.,u,0.),w.lateral_shift(id,k,0.,0.)*1000.];
 }));
 let longest=0;
 const choose=new Map(),lo=[.14,.14,.14,.14],hi=[-.14,-.14,-.14,-.14];
 for(let n=0;n<23500&&!a[16];n++){
    w.tick(0,0,0,1,id,0);
    assert.ok([a[9],a[10],a[11],d[12]].every(Number.isFinite));
    let pose=[a[9],a[10],a[11],...d.slice(12,16),p[9],p[25],a[0],a[2]];
    for(const k of wheels)pose.push(w.inclination(id,k,a[9],a[18+k]+d[12+k],k<2?p[16*k+9]:0,d[15]-d[14]));
    for(const k of wheels)pose.push(w.lateral_shift(id,k,a[9],a[18+k]+d[12+k]));
    assert.ok(pose.every(Number.isFinite));
    src.push(pose);
    // Sixteen sectors per lap. Keep the most extended and most
    // compressed pose of each wheel in each sector, plus steering peaks.
    for(let k=0;k<4;k++){
      const step=a[18+k]+d[12+k];
      lo[k]=Math.min(lo[k],step);hi[k]=Math.max(hi[k],step);
      for(let sign of [-1,1]){
       const key=[Math.floor(Math.max(0,a[0])/L*16),k,sign].join('/');
       if((choose.get(key)?.x??-Infinity)<sign*step)choose.set(key,{x:sign*step,n});
      }
    }
    for(let sign of [-1,1]){
      const key='steering'+sign;
      if((choose.get(key)?.x??-Infinity)<sign*a[6])choose.set(key,{x:sign*a[6],n});
    }
    longest=Math.max(longest,Math.abs(a[6]));
 }
 assert.ok(a[16]>0&&new Float32Array(buf,w.score_data(),1)[0]===1,'car '+id+' did not complete lap');
 const pick=[...new Set(Array.from(choose.values(),q=>q.n))].sort((a,b)=>a-b);
 const record={id,staticTest,pivot:w.pitch_pivot(id),stride:src[0].length,dt:1/120,frames:src.length,time:a[16],lock:longest,lo,hi,pick,poses:pick.map(n=>src[n])};
 fs.writeFileSync(to+'/'+id+'.json',JSON.stringify(record)+'\n');
 fs.writeFileSync(to+'/'+id+'.bin',Buffer.from(new Float32Array(src.flat()).buffer));
 console.log(id,src.length,pick.length,'rack (deg)',(longest*180/Math.PI).toFixed(1),'travel mm',lo.map(x=>Math.round(x*1000)),hi.map(x=>Math.round(x*1000)));
}
