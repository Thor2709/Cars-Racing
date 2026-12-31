// Paired WebGL rendering test. Reuse real car materials and the two versions
// of the game light bank. Hold framing, camera, model and exposure constant.
import * as T from 'three';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';
import * as previous from 'previous-rig';
import * as current from './rig';
const renderer=new T.WebGLRenderer({alpha:false,antialias:true,preserveDrawingBuffer:true});
renderer.toneMapping=T.ACESFilmicToneMapping;renderer.toneMappingExposure=1.04;
renderer.setSize(756,456);
const origin=new T.Vector3();
const scene=new T.Scene();
scene.background=new T.Color(0x1a2436);
const sky=new T.HemisphereLight(0xe9eeff,0x8298b4,.45);
const key=new T.DirectionalLight(0xffebd5,1.15);key.position.set(4,6,2);
const edge=new T.DirectionalLight(0xb0d8ff,.76);edge.position.set(-2,4,-5);
scene.add(sky,key,edge);
const floor=new T.Mesh(new T.PlaneGeometry(20,20),new T.MeshStandardMaterial({color:0x2a3444,roughness:.56,metalness:.14}));
floor.rotation.x=-Math.PI/2;floor.position.y=-.012;scene.add(floor);
const canvas=document.createElement('canvas');canvas.width=768;canvas.height=384;
const pen=canvas.getContext('2d');pen.fillStyle='#22344e';pen.fillRect(0,0,768,384);
for(const [x,y,w,h,c] of [[0,0,768,132,'#080f1a'],[0,265,768,119,'#6b7792'],[25,249,170,32,'#c2cceb'],[198,276,191,14,'#d3ecff'],[428,235,116,34,'#fff5e7'],[602,218,24,81,'#b6cefa'],[685,231,49,16,'#f3eee4']]){
 pen.fillStyle=c;pen.fillRect(x,y,w,h);
}
const env=new T.CanvasTexture(canvas);env.colorSpace=T.SRGBColorSpace;env.flipY=false;
env.mapping=T.EquirectangularReflectionMapping;scene.environment=env;scene.environmentIntensity=.57;
const shadow=document.createElement('canvas');shadow.width=128;shadow.height=128;
const p=shadow.getContext('2d'),mask=p.createRadialGradient(64,64,14,64,64,64);
mask.addColorStop(0,'rgba(0,0,0,.92)');mask.addColorStop(.61,'rgba(0,0,0,.65)');mask.addColorStop(1,'rgba(0,0,0,0)');
p.fillStyle=mask;p.fillRect(0,0,128,128);
const contact=new T.Mesh(new T.PlaneGeometry(5.9,2.92),new T.MeshBasicMaterial({map:new T.CanvasTexture(shadow),transparent:true,depthWrite:false}));
contact.rotation.set(-Math.PI/2,0,Math.PI/2);contact.position.y=-.008;scene.add(contact);
const camera=new T.PerspectiveCamera(28,756/456,.015,64);
const bank=current.lightBank(scene);
let car;
const loader=new GLTFLoader();
function dispose(root){
 const links=new Set();root.traverse(o=>{
  if(!o.isMesh)return;
  links.add(o.geometry);links.add(o.material);
  for(let v of Object.values(o.material))if(v?.isTexture)links.add(v);
 });for(const q of links)q.dispose();
}
window.mount=async(id,updated)=>{
 if(car){scene.remove(car.root);dispose(car.root);car=null;}
 const raw=await fetch('/car/'+id);
 const data=await loader.parseAsync(await raw.arrayBuffer(),'');
 const root=data.scene,body=root.getObjectByName('Shell');
 root.updateMatrixWorld(true);
 const d=(updated?current:previous).install({body,root,id,wheels:[]});
 scene.add(root);root.updateMatrixWorld(true);
 car={id,root,body,driver:d};
 return [d.rig.stops[0],d.rig.lamps[0]];
};
window.take=key=>{
 const {id,driver:d,root}=car,n=id-8;
 const rear=key==='rear'||key==='brake'||key==='reverse',detail=key==='beam'||key==='brake'||key==='reverse';
 const az=detail?rear?2.652:.412:rear?2.425:key==='side'?Math.PI/2:.70;
 const range=[5.84,5.79,6.15,6.58,5.99,6.25,6.91][n];
 const point=(rear?d.rig.stops:d.rig.lamps)[0];
 const target=detail?new T.Vector3(Math.abs(point[0]),point[1],point[2]):new T.Vector3(0,[.636,.662,.669,.686,.637,.652,.716][n],.014);
 const elevation=detail?.16:key==='side'?.066:.208;
 const dist=detail?(rear?1.63:1.91):range*(key==='side'?1.106:1.063);
 camera.position.set(Math.sin(az)*Math.cos(elevation),Math.sin(elevation),-Math.cos(az)*Math.cos(elevation)).multiplyScalar(dist).add(target);
 camera.lookAt(target);camera.updateMatrixWorld();
 const demo=key==='reverse'?3:rear?2:0;
 d.update(camera,1.54,1,new Float32Array(34),new Float32Array(24),true,demo,true,2,0,0,[0,0,0,0],false);
 root.updateMatrixWorld(true);
 bank([car],origin,1.54,1);
 renderer.render(scene,camera);
 return renderer.domElement.toDataURL('image/jpeg',.942).split(',')[1];
};
