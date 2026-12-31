// Verify the nearby shader on real emissive material assignments and capture
// uniforms for an optional controlled studio A/B test. From apex/ run
// node tests/spill.cjs [directory containing older emitters.js] [output dir]
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const where=path.resolve(__dirname,'../build'),shapes=require('../build/lamp-shapes.json');
const esbuild=require(where+'/node_modules/esbuild');
(async()=>{
 const T=await import(where+'/node_modules/three/build/three.module.js');
 function compile(file){
   const result=esbuild.buildSync({absWorkingDir:where,
     stdin:{contents:fs.readFileSync(file,'utf8'),resolveDir:where},
     bundle:true,write:false,platform:'node',format:'cjs',external:['three'],loader:{'.webp':'empty'}});
   const m={exports:{}};
   new Function('require','document','module',result.outputFiles[0].text)(k=>{
     assert.equal(k,'three');return {...T,TextureLoader:class{load(){return new T.Texture()}}}
   },null,m);
   return m.exports;
 }
 const previous=process.argv[2];
 const {install,lightBank}=compile(where+'/rig.js');
 const archive=previous&&compile(path.resolve(previous,'emitters.js'));
 const shape=require('../build/lamp-shapes.cjs');
 assert.equal(JSON.stringify(shape.measure(where+'/models')),JSON.stringify(shapes),'Refresh lamp-shapes.json');
 const dst=process.argv[3],modes={day:[-1,0,0,0,0],off:[0,1,0,0,0],low:[1,1,0,0,0],high:[2,1,0,0,0],
  stop:[1,1,1,0,0],reverse:[1,1,0,1,0],fog:[1,1,0,0,1],combo:[2,1,1,1,0],aux:[0,0,1,1,0]};
 if(dst)fs.mkdirSync(dst,{recursive:true});
 function capture(material){
   const s={uniforms:{},vertexShader:'',fragmentShader:'#include <lights_fragment_begin>\n#include <opaque_fragment>'};
   material.onBeforeCompile(s,null);
   return s;
 }
 const details={};
 let cases=0,traces=0;
 for(let id=8;id<15;id++){
   const file=fs.readFileSync(where+'/models/'+id+'.glb');
   const doc=JSON.parse(file.subarray(20,20+file.readUInt32LE(12)));
   const scene=new T.Scene(),bank=lightBank(scene),root=new T.Group(),body=new T.Group();
   scene.add(root);root.add(body);
   const shell=doc.nodes.find(n=>n.name==='Shell');
   body.userData=shell.extras;
   const mat=new Map();
   for(const index of new Set(doc.meshes.flatMap(m=>m.primitives.map(p=>p.material)))){
    const entry=doc.materials[index],m=new T.MeshStandardMaterial();
    m.name=entry.name;m.emissive.fromArray(entry.emissiveFactor||[0,0,0]);
    if(mat.has(m.name)&&shapes[id-8].some(q=>q[0]===m.name))assert.fail('Ambiguous material');
    mat.set(m.name,m);body.add(new T.Mesh(new T.BufferGeometry(),m));
   }
   for(const node of doc.nodes.filter(n=>/^Pod[LR]$/.test(n.name))){
    const g=new T.Group();g.name=node.name;body.add(g);
   }
   root.position.set(1.7,-.71,6.87);root.rotation.y=.643;
   body.position.y=-.006;body.rotation.set(.04,-.021,.064);root.updateMatrixWorld(true);
   const driver=install({body,id,root,wheels:[]});
   const prev=archive?.illuminate(body,id);
   const dummy=new T.MeshStandardMaterial();
   prev?.attach(dummy);
   const formerly=prev&&capture(dummy);
   const now=capture(mat.get('Headlamps')),U=now.uniforms;
   assert(now.fragmentShader.includes('outgoingLight+=lampReturn')&&now.fragmentShader.includes('directLight.visible=false'));
   assert.equal(U.sourceCount,capture(mat.get('Pearl base and lacquer')).uniforms.sourceCount);
   const record=details[id]={};
   let t=1;
   const values=(u,keys)=>Object.fromEntries(keys.map(k=>{
    const a=u[k].value;return [k,Array.isArray(a)?a.map(b=>b.toArray()):a.toArray?a.toArray():a];
   }));
   for(const [mode,[sw,dark,b,r,f]]of Object.entries(modes))for(const near of [false,true]){
    const input=new Float32Array(34);input[14]=b;input[15]=r?-1:1;
    driver.update(null,t+=.21,dark,input,new Float32Array(8),false,0,near,sw,0,0,[0,0,0,0],!!f);
    prev?.update(t,near,driver.amp,dark);cases++;
    bank([{root,body,id,driver}],new T.Vector3(),t,dark);
    const p=scene.children.filter(o=>o.isPointLight&&o.intensity>0);
    assert.equal(p.length,b);
    assert.equal(U.ownBrake.value.w,near?b:0);
    if(!near){assert.equal(U.sourceCount.value,0);continue}
    if(b)assert(p[0].position.distanceTo(new T.Vector3().copy(U.ownBrake.value))<1e-10);
    const identity=U.lensSpace.value.clone().multiply(body.matrixWorld);
    assert(identity.elements.every((v,i)=>Math.abs(v-+(i%5===0))<1e-10));
    const active=shapes[id-8].filter(([name])=>mat.get(name).emissiveIntensity>.0001);
    assert.equal(U.sourceCount.value,active.length);
    if(mode==='off')assert(!active.length);
    for(const [k,[name,x,y,z,u,v,w]] of active.entries()){
      const mid=U.lensCentre.value[k],axis=U.lensAxis.value[k];
      assert(mid.x>=0&&Math.abs(mid.z)>1.4);
      for(const [i,h]of [x,y,z].entries())assert(Math.abs(mid.getComponent(i)*1000-h)<1e-6);
      for(const [i,h]of [u,v,w].entries())assert(Math.abs(axis.getComponent(i)*1000-h)<1e-6);
      const rgb=U.lensEnergy.value[k],tint=mat.get(name).emissive;
      assert(rgb.length()>0&&rgb.clone().normalize().distanceTo(new T.Vector3(tint.r,tint.g,tint.b).normalize())<1e-6);
      traces++;
    }
    record[mode]={before:prev?values(formerly.uniforms,['fixturePower','fixturePos','fixtureTint','fixtureCount']):null,
      after:values(U,['lensCentre','lensAxis','lensEnergy','sourceCount']),
      emission:Object.fromEntries([...mat].filter(([key,m])=>m.emissive.getHex()!==0)
       .map(([key,m])=>[key,m.emissive.toArray().map(v=>v*m.emissiveIntensity)]))};
   }
 }
 if(dst&&previous){
   fs.writeFileSync(path.join(dst,'samples.json'),JSON.stringify(details)+'\n');
   for(const [version,file]of [['before',path.resolve(previous,'emitters.js')],['after',where+'/spill.js']]){
     const glsl=fs.readFileSync(file,'utf8').split('/*glsl*/`')[1].split('`')[0];
     fs.writeFileSync(path.join(dst,version+'.glsl'),glsl);
   }
 }
 console.log(cases,'shader states,',traces,'lit segments checked',shapes.map(s=>s.length).join(','));
})().catch(e=>{console.error(e);process.exit(1)});

