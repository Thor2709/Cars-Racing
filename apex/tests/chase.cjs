// Numerical rig tests. Use the shipped coordinates and WASM, plus a level
// surface to isolate camera response from surveyed gradients.
const path=require("node:path"),assert=require("node:assert/strict"),fs=require('node:fs');
const home=path.resolve(__dirname,"../build");
const esbuild=require(path.join(home,"node_modules/esbuild"));
const compiled=esbuild.buildSync({
 stdin:{contents:"export {validateCameras,cameras} from './views';export {chase,angles} from './chase';export {frame,groundModel,road,L} from './coords';export * as T from 'three';",resolveDir:home},
 bundle:true,write:false,platform:"node",format:"cjs",target:"node18"
});
const api={exports:{}};
new Function("module","exports",compiled.outputFiles[0].text)(api,api.exports);
const {chase,angles,frame,groundModel,road,L,T}=api.exports;
const conf={motion:47,damping:58,fov:55,distance:100,lift:0,bank:54,dynamic:true};
const w=new WebAssembly.Instance(new WebAssembly.Module(fs.readFileSync(path.join(home,'engine.wasm')))).exports;
new Float32Array(w.memory.buffer,w.track(),4096*13).set(road.flat());
w.reset(L);groundModel(w);
const v=()=>new T.Vector3(),s=new Float32Array(34);
const flat={u:v().set(0,1,0),f:v().set(0,0,-1),r:v().set(1,0,0),k:0,at:(x,y)=>v().set(x,y,0)};
const plain={rail:()=>100,level:()=>0};
const cam=new T.PerspectiveCamera(55,16/9,.07,4700);
const dir=()=>cam.getWorldDirection(v());
const rig=chase(plain);
let n=0,maxMove=0;
const vehicles=w.catalogue_len();
api.exports.validateCameras(vehicles);
assert.equal(vehicles,api.exports.cameras.length);
function finite(cam,id,angle) {
 const values=[...cam.position.toArray(),...cam.up.toArray(),...cam.quaternion.toArray(),cam.fov];
 assert(values.every(Number.isFinite),'Nonfinite car '+id+' camera '+angle+' '+values.join(' '));
}
for(let id=0;id<vehicles;id++)for(let angle=0;angle<angles.length;angle++){
 for(let phi of [0,.72,-1,2.31]){
   rig.reset();s[4]=phi;
   rig.pose(cam,s,flat,id,angle,0,conf);
   finite(cam,id,angle);
   const body=v().set(Math.sin(phi),0,-Math.cos(phi));
   const align=body.dot(dir())*(angle===4?-1:1);
   assert(align>(angle===5?.7:.88),'view '+angle+' heading '+align);
   assert.equal(cam.up.y,1);
   rig.pose(cam,s,flat,id,angle,1/60,conf,true);
   finite(cam,id,angle);
   assert(body.dot(dir())<-.84,'look back');
   n++;
 }
}
function rate(hz){
 s.fill(0);rig.reset();
 rig.pose(cam,s,flat,1,0,1/hz,conf);
 s[2]=78;s[4]=.53;s[7]=3.7;s[8]=4.7;s[5]=.22;
 for(let i=0;i<hz/3;i++)rig.pose(cam,s,flat,1,0,1/hz,conf);
 return [cam.position.clone(),dir(),cam.fov];
}
const [a,b,c]=rate(30),[d,e,h]=rate(120);
const r=a.distanceTo(d),q=b.distanceTo(e);
assert(r<.01&&q<.002&&Math.abs(c-h)<.001,'refresh dependence '+[r,q,c-h]);
assert(h>60&&h<66);
s.fill(0);
const track=chase(w);
let prev;
for(let i=0;i<8192;i++){
 s[0]=L*i/8192;s[1]=3*Math.sin(i/480);s[2]=40;
 const f=frame(s[0],s[1]);
 s[5]=s[2]*f.k;
 track.pose(cam,s,f,14,0,L/(8192*40),conf);
 const pos=cam.position;
 assert([...pos.toArray(),...cam.quaternion.toArray(),cam.fov].every(Number.isFinite));
 if(prev)maxMove=Math.max(maxMove,prev.distanceTo(pos));
 prev=pos.clone();
}
assert(maxMove<1.5,'camera jumped '+maxMove);
const saved=Float32Array.from(s);s[0]=L*.6;s[1]=1;
const f=frame(s[0],s[1]);
track.pose(cam,s,f,14,0,.016,conf);
assert(cam.position.distanceTo(f.at(s[1]))<12);
assert.deepEqual(s.slice(2),saved.slice(2));
cam.aspect=.49;track.pose(cam,s,f,14,0,.016,conf);assert(cam.fov>74&&cam.fov<104);
let banked=0;
for(let id=0;id<vehicles;id++)for(let angle=0;angle<angles.length;angle++){
 track.reset();
 for(let j=0;j<1024;j++){
   s[0]=j*L/1024;s[1]=Math.sin(j/41)*2.86;s[2]=25+18*Math.sin(j/70);
   s[3]=.9*Math.sin(j/27);s[4]=.15*Math.cos(j/33);
   const f=frame(s[0],s[1]);
   track.pose(cam,s,f,id,angle,1/60,conf,j%32===0,.21*Math.sin(j/14));
   finite(cam,id,angle);banked++;
 }
}
console.log('CAMERA_OK', {vehicles,angles:angles.length,banked,headings:n,frames:8192,ratePositionMetres:r,rateDirection:q,maxFrameTravelMetres:maxMove});
