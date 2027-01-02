// Load the exported material assignments of the road cars, apply the real
// rig state to THREE materials and verify electrical behaviour without drawing.
// Run from apex with node tests/lamps.cjs models [output.json].
const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict");
const app=path.resolve(__dirname,".."),where=path.join(app,"build");
(async()=>{
const T=await import(path.join(where,"node_modules/three/build/three.module.js"));
const esbuild=require(path.join(where,"node_modules/esbuild"));
const source=esbuild.buildSync({absWorkingDir:where,entryPoints:["rig.js"],bundle:true,write:false,
 platform:"node",format:"cjs",external:["three"],loader:{".webp":"empty"}}).outputFiles[0].text;
const bundle={exports:{}};
// No image or WebGL context is needed for an electrical test.
new Function("require","document","module",source)(moduleName=>{
 assert.equal(moduleName,"three");
 return {...T,TextureLoader:class{load(){return new T.Texture()}}};
},null,bundle);
const {install}=bundle.exports;
const stage=process.argv[2]||"models";
const hours=[0,.427,1,.353];
const out={stage,states:0,perVehicle:[],checks:["automatic","off","dipped","main","front fog","reverse","stop","combined","view switch","pod interlock"]};
const complete=['models','output','race','master'].includes(path.basename(stage));
for(let id=8;id<=(complete?16:14);++id){
 const file=fs.readFileSync(path.resolve(app,"road",stage,id+".glb"));
 assert.equal(file.toString("ascii",0,4),"glTF");
 const doc=JSON.parse(file.subarray(20,20+file.readUInt32LE(12)));
 const root=new T.Group(),body=new T.Group(),pods=[];
 const shell=doc.nodes.find(n=>n.name==="Shell");
 body.userData=shell.extras;root.add(body);
 const table=new Map();
 const slots=name=>table.get(name)||[];
 const used=new Set(doc.meshes.flatMap(m=>m.primitives.map(p=>p.material)));
 for(const [i,m] of doc.materials.entries()){
  if(!used.has(i))continue;
  const mat=new T.MeshStandardMaterial();
  mat.name=m.name;mat.emissive.fromArray(m.emissiveFactor||[0,0,0]);
  mat.emissiveIntensity=m.extensions?.KHR_materials_emissive_strength?.emissiveStrength??1;
  const list=slots(mat.name);
  list.push(mat);table.set(mat.name,list);
  body.add(new T.Mesh(new T.BufferGeometry(),mat));
 }
 for(const n of doc.nodes)if(/^Pod[LR]$/.test(n.name)){
  const pod=new T.Group();pod.name=n.name;body.add(pod);pods.push(pod);
 }
 assert.equal(pods.length,id===8?2:0);
 const driver=install({body,id,root,wheels:[]});
 assert(!body.children.some(m=>m.name.startsWith("Plume ")));
 const count=out.states,lights=["Headlamps","Reverse",...([9,10].includes(id)?[]:["Full beam"])];
 const tail=({8:"Tail and brake",9:"Dual",10:"Tail and brake",11:"Tail and brake",12:"Rear guides",13:"Tail and brake",14:"Rear guides",15:"Rear guides",16:"Rear guides"})[id];
 const stop=id===9?"Dual":id===10?"Tail and brake":"Brake";
 // The bolt-on production Vantage has open cooling ducts below the
 // bumper. Earlier releases had a pair of rectangular fog lamps.
 const ducts=id===11&&doc.asset.extras?.series==="V540-manual";
 const optional={"Daylight":[13,14,16],"Fog lamp":ducts?[8,9,14,15]:[8,9,11,14,15],"Position":[10,11,12,16]};
 for(const [name,models] of Object.entries(optional)){
  assert.equal(slots(name).length>0,models.includes(id),id+" "+name);
  if(models.includes(id))lights.push(name);
 }
 for(const name of [...lights,tail,stop])assert(slots(name).every(m=>m.emissive.r>0)&&slots(name).length,id+" lacks "+name);
 // The 951 carries a separate faceted reflex square below each clear
 // reverse lamp. Require the actual material and test every passive layer.
 const cut951=id===8&&doc.asset.extras?.inlays?.some(e=>e.tag==="lettering"&&e.components===10);
 const passive=cut951?["Ruby facets","Ruby","Fog well","Red glass"]:["Reflector"];
 for(const name of passive)assert(slots(name).length,id+" "+name+" missing");
 if(cut951)assert(slots("Plate lamp").length,"951 registration illumination missing");
 const visible=name=>slots(name).some(m=>m.emissiveIntensity*m.emissive.r>.001);
 let t=1;
 function run(sw,h,brake,reverse,fog,near=false,preview=false,demo=0){
  const a=new Float32Array(34);a[14]=brake;a[15]=reverse?-1:2;
  t+=1/60;
  driver.update(null,t,h,a,[0,0,0,0,0,0,0,0],preview,demo,near,sw,0,0,[0,0,0,0],fog);
 }
 for(const h of hours)for(let sw=-1;sw<=2;sw++)for(const b of [0,.04,1])for(const r of [false,true])for(const fog of [false,true]){
  run(sw,h,b,r,fog);
  const dip=sw<0?h>0:sw>0;
  const hasFog=optional["Fog lamp"].includes(id);
  function check(n,q){assert.equal(visible(n),!!q,JSON.stringify({id,n,h,sw,b,r,fog}));}
  check("Headlamps",dip);check("Reverse",r);check("Full beam",sw===2&&id!==9&&id!==10);
  check("Daylight",sw!==0&&optional.Daylight.includes(id));check("Fog lamp",hasFog&&dip&&sw!==2&&fog);
  check("Position",dip&&optional.Position.includes(id));check("Reflector",false);
  for(const name of passive)check(name,false);
  if(cut951||id>=15)check("Plate lamp",dip);
  if(id>=15)check("Dual",dip||b>0);
  check(tail,dip||(tail===stop&&b>0));
  if(stop!==tail)check(stop,b>0);
  if(b>0)assert(slots(stop).every(m=>m.emissiveIntensity>6),"stop intensity");
  if([9,12,14].includes(id))check("Tail and brake",false);
  assert.equal(driver.amp.y,+dip);assert.equal(driver.amp.z,+(b>0));
  assert.equal(driver.reverse,r);assert.equal(driver.full,sw===2);
  assert.equal(driver.fog,!!(hasFog&&dip&&sw!==2&&fog));
  ++out.states;
 }
 for(const demo of [0,1,2,3]){
  run(0,1,.9,true,true,true,true,demo);
  assert.equal(visible("Reverse"),demo===3);assert.equal(visible(stop),demo===2);
  ++out.states;
 }
 const result={id,states:out.states-count,filaments:[...new Set([...lights,tail,stop])]};
 if(pods.length){
  run(0,0,0,false,false);
  for(const sw of [1,0]){
   let cutoff=0;
   for(let j=0;j<45;j++){
    run(sw,1,0,false,false,true);
    if(driver.raised<=.64){assert(!visible("Headlamps"));cutoff++;}
   }
   assert(cutoff>0);assert.equal(driver.raised,sw);
   const motion=body.userData.rig.podTravel;
   assert(pods.every(p=>p.visible===(!!motion||!!sw)));
   if(motion)assert(pods.every(p=>Math.abs(p.rotation.x+motion*(1-sw))<1e-8));
   assert.equal(visible("Headlamps"),!!sw);
  }
  result.interlockFrames=90;
 }
 result.samples={};
 for(const [mode,setting,light,braking,reverse,fog] of [
  ["day",-1,0,0,false,false],["low",1,1,0,false,false],
  ["high",2,1,0,false,false],["fog",1,1,0,false,true],
  ["stop",1,1,1,false,false],["reverse",1,1,0,true,false]]){
  run(setting,light,braking,reverse,fog);
  const readings={};
  for(const [name,[mat]]of table){
   if(mat.emissive.getHex()===0)continue;
   if(["Ivory","Needle","Gauges","Halo"].includes(name))continue;
   readings[name]=mat.emissive.toArray().map(x=>+(x*mat.emissiveIntensity).toFixed(5));
  }
  result.samples[mode]=readings;
 }
 out.perVehicle.push(result);
}
console.log(out.states,"states,",out.perVehicle.length,"road cars, 90 additional pop-up frames verified");
if(process.argv[3])fs.writeFileSync(process.argv[3],JSON.stringify(out,null,2)+"\n");
})().catch(e=>{console.error(e);process.exitCode=1;});
