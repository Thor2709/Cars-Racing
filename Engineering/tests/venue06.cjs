// Project actual stage landmarks into the fixed camera from camera_match.py.
// Run from apex with node tests/venue06.cjs. No web browser or source photos needed.
const fs=require('fs'),path=require('path'),{buildSync}=require('esbuild');
const src=path.resolve(__dirname,'../build');
const code=String.raw`
import * as T from 'three';
import {wheel,fair} from './skyline';
import {collection} from './construct';
import {stands} from './stands';
import {gantries} from './gantry';
import {officials} from './posts';
import {frame} from './coords';
import {hospitality} from './hospitality';
import {cantilever} from './soffit';
import {strict as assert} from 'node:assert';
let scene=new T.Scene(),m=new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide});
let g=collection(scene),people={stand(){},put(){}};
for(let fn of [stands,gantries,officials,hospitality])fn(g,m,people);
const ride=wheel(scene,m);
let cam=new T.PerspectiveCamera(14.66357,965/639,.32,2400);
cam.position.set(559.55414,18.81021,470.44199);cam.lookAt(506.83574,7.32161,599.62706);cam.rotateZ(-.00107);
cam.updateMatrixWorld();
ride(cam,true,4.151);scene.updateMatrixWorld(true);g.update(cam,null,true);
function uv(p) {
 const n=p.clone().project(cam);return [(n.x+1)*965/2,(1-n.y)*639/2];
}
const by=name=>scene.getObjectByName(name);
const hub=by('Ferris wheel · moving rim'),cabins=by('Fan zone · cabins'),deck=by('Ferris wheel · base');
const soffit=by('Main · printed soffit');
assert(hub?.visible&&cabins.visible&&deck.visible);
const C=new T.Vector3(fair.x,fair.y+fair.axis,fair.z),before=new T.Vector3(183.37,31.616,985.34);
const F=new T.Vector3(.995,0,-.102).normalize();
assert.equal(cabins.count,fair.cabins);
assert.equal(soffit.geometry.getAttribute('position').count,4*(cantilever.length-1));
const brim=T=>({mid:uv(T),top:uv(T.clone().addScalar(0).setY(T.y+fair.radius)),base:uv(T.clone().setY(T.y-fair.radius)),
 left:uv(T.clone().addScaledVector(F,fair.radius)),right:uv(T.clone().addScaledVector(F,-fair.radius))});
const residual=(observed,actual)=>Math.hypot(...actual.map((v,i)=>v-observed[i]));
const fmt=x=>Math.round(100*x)/100;
const points=brim(C),observed={mid:[861,134],top:[861,84],left:[819,134],right:[905,134]};
const ties=[];
for(let [key,p]of Object.entries(observed)){
 const photo=[p[0]*965/1280,(p[1]-2)*639/848];
 ties.push({point:key,photo:photo.map(fmt),render:points[key].map(fmt),offset_px:fmt(residual(photo,points[key]))});
}
const old=uv(before),distance=cam.position.distanceTo(C),prev=residual(ties[0].photo,old);
const max=Math.max(...ties.map(t=>t.offset_px));
const roof=soffit.geometry;
let seams=0;
for(let i=4;i<roof.getAttribute('position').count;i+=4){
 for(let kind of ['position','uv']){
  const a=roof.getAttribute(kind);
  for(let k=0;k<2;k++)for(let c=0;c<a.itemSize;c++)
   assert.equal(a.getComponent(i+k,c),a.getComponent(i-1-k,c));
 }
 seams++;
}
function nodes(){
 let triangles=0,vertices=0;
 const unique=new Set();
 scene.traverse(o=>{
    if(!o.geometry||unique.has(o.geometry))return;
    unique.add(o.geometry);
    const g=o.geometry;vertices+=g.attributes.position.count;triangles+=g.index.count/3;
    for(const a of Object.values(g.attributes)){
       for(let i=0;i<a.count;i++)for(let j=0;j<a.itemSize;j++)
         if(!Number.isFinite(a.getComponent(i,j)))throw new Error('Bad vertex in '+o.name);
    }
    for(const j of g.index.array)if(j>=g.attributes.position.count)throw new Error('Out-of-range index in '+o.name);
 });
 return {pieces:unique.size,triangles,vertices};
}
const geometry=nodes();
let step=0,error=0,drop=0;
const mat=new T.Matrix4();
for(let t=0;t<125;t+=.5){
 ride(cam,true,t);scene.updateMatrixWorld(true);
 for(let k=0;k<cabins.count;k++){
    cabins.getMatrixAt(k,mat);
    const centre=new T.Vector3().setFromMatrixPosition(mat);
    const radial=Math.abs(centre.distanceTo(C)-fair.radius);
    error=Math.max(error,radial);
    // Keep the gondolas upright while the rim turns. An attachment
    // vertex is spun by the actual Three matrix, independent of the cabin code.
    const angle=k*2*Math.PI/cabins.count;
    let bolt=F.clone().multiplyScalar(Math.cos(angle)*fair.radius);
    bolt.y=fair.radius*Math.sin(angle);bolt.applyMatrix4(hub.matrixWorld);
    drop=Math.max(drop,centre.distanceTo(bolt));
    assert.equal(mat.elements[5],1);
    step++;
 }
}
assert(error<.0001&&drop<.0001);
assert.equal(seams,5);
assert(prev>300);
assert(max<10);
const image={units:'Pixels at 965 x 639. Photo e003, centred crop, corresponding station camera.',old_wheel_px:old.map(fmt),
 old_centre_error_px:fmt(prev),wheel_distance_m:fmt(distance),wheel:fair,ties,
 canopy_interfaces:seams,upright_gondola_checks:step,max_radius_deviation_mm:fmt(error*1000),max_joint_deviation_mm:fmt(drop*1000),geometry};
console.log(JSON.stringify(image,null,1));`;
const o=buildSync({stdin:{contents:code,resolveDir:src},bundle:true,write:false,platform:'node',loader:{'.webp':'empty','.bin':'empty','.glb':'empty','.jpg':'empty'}});
Function('require',o.outputFiles[0].text)(require);
