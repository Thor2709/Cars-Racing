// Sweep the fixed reference marks through recorded poses from the Rust
// simulation. This is a sensitivity check, not a reconstruction of that race.
// Usage    node tests/deck_pose.cjs build/
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const dir=path.resolve(process.argv[2]||path.join(__dirname,'../build'));
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
const {L,road}=read(path.join(dir,'circuit.json'));
const marks=read(path.resolve(__dirname,'../cars/mcqueen06.json'));
const study=read(path.resolve(__dirname,'../docs/McQueenMeasurement.json'));
const before=read(path.resolve(__dirname,'../cars/mcqueen06-before.json'));
const {sin,cos,abs,hypot,PI}=Math;
const id=4;
const sim=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync(path.join(dir,'engine.wasm')))).exports;
new Float32Array(sim.memory.buffer,sim.track(),4096*13).set(road.flat());
const a=new Float32Array(sim.memory.buffer,sim.states(),34);
assert.equal(sim.pitch_pivot(id),0);
function points(key,model){
 const ob=marks[key],out=[];
 for(const [kind,v] of Object.entries(model)){
   if(!ob[kind]?.length)continue;
   const offset=key==='graphic'&&['lamps','links'].includes(kind)?1:0;
   assert.equal(v.length-offset,ob[kind].length);
   ob[kind].forEach(([x,y],i)=>out.push([...v[i+offset],x+ob.offset[0],y+ob.offset[1]]));
 }
 return out;
}
function metric(key,model){
 const rows=points(key,model);
 const [az,el,roll,d,k,u,v]=study.camera[key].camera;
 const [alpha,beta,r]=[az,el,roll].map(deg=>deg*PI/180);
 const ca=cos(alpha),sa=sin(alpha),cb=cos(beta),sb=sin(beta),cr=cos(r),sr=sin(r);
 const project=(rotation,pitch,heave)=>{
  let error=0;
  const cz=cos(rotation),sz=sin(rotation),cx=cos(pitch),sx=sin(pitch);
  for(const [x,y,z,tx,ty] of rows){
    // Main.js uses Three.js XYZ (X after Z) on the exported body at (-x,y,-z).
    const X=x*cz+y*sz,mid=y*cz-x*sz;
    const Y=mid*cx+z*sx-heave-.85,Z=z*cx-mid*sx;
    const depth=Z*ca-X*sa,scale=k/(1-(depth*cb+Y*sb)/d);
    const dx=(X*ca+Z*sa)*scale,dy=(depth*sb-Y*cb)*scale;
    error+=hypot(u+dx*cr-dy*sr-tx,v+dy*cr+dx*sr-ty);
  }
  return error/rows.length;
 };
 const base=project(0,0,0);
 assert(abs(base-study.summary[key][model===before?'before':'after'].meanPx)<.01);
 return project;
}
const tests=Object.keys(study.summary).map(key=>({key,p:metric(key,before),q:metric(key,study.after)}));
const results=[];
function stat(list){
 list.sort((a,b)=>a-b);
 return [0,.05,.5,.95,1].map(n=>+list[Math.round((list.length-1)*n)].toFixed(4));
}
for(const mixed of [0,1]){
 sim.use_mixed(mixed);sim.reset(L);
 assert.equal(sim.grid_id(id,0),id);
 const pose=[];
 for(let n=0;n<24000;n++){
  sim.tick(0,0,0,1,id,0);
  if(a[16]>0)break;
  if(a[2]>=12)pose.push([a[9],a[10],a[11]]);
 }
 assert(a[16]>0&&pose.length>1000);
 const row={mixed,seconds:+a[16].toFixed(3),samples:pose.length,
   rollDeg:stat(pose.map(x=>x[0]*180/PI)),pitchDeg:stat(pose.map(x=>x[1]*180/PI)),heaveMm:stat(pose.map(x=>x[2]*1000)),views:{}};
 for(const {key,p,q} of tests){
  const v0=pose.map(x=>p(...x)),v1=pose.map(x=>q(...x));
  const closer=v1.filter((v,i)=>v<v0[i]).length;
  row.views[key]={closer,before:stat(v0),after:stat(v1)};
 }
 results.push(row);
}
console.log(JSON.stringify({stepHz:120,minimumMps:12,percentiles:[0,5,50,95,100],results}));
