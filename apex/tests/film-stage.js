// Neutral paired lamp inspection. Real glTF, Three.js material hooks, time,
// exposure and lights from Apex Run in a repeatable environment.
import * as T from 'three';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';
import {MeshoptDecoder} from 'three/examples/jsm/libs/meshopt_decoder.module.js';
import {optics,broadcast} from './optics';
import {install,lightBank,connectHeaders} from './rig';
import tables from './env/ephemeris.json';
const renderer=new T.WebGLRenderer({alpha:false,antialias:true,preserveDrawingBuffer:true});
renderer.toneMapping=T.ACESFilmicToneMapping;
renderer.setSize(1100,660);
const origin=new T.Vector3();
const scene=new T.Scene();
scene.background=new T.Color(0x0c1222);
const sky=new T.HemisphereLight(0x7487b8,0x53557f,.614);
const key=new T.DirectionalLight(0xcbdcff,.417);key.position.fromArray(tables.moon.direction);
const edge=new T.DirectionalLight(0xb0d8ff,.462);edge.position.set(-2,4,-5);
scene.add(sky,key,edge);
const floor=new T.Mesh(new T.PlaneGeometry(20,20),new T.MeshStandardMaterial({color:0x2a3444,roughness:.56,metalness:.14}));
floor.rotation.x=-Math.PI/2;floor.position.y=-.012;scene.add(floor);
const canvas=document.createElement('canvas');canvas.width=768;canvas.height=384;
const pen=canvas.getContext('2d');pen.fillStyle='#22344e';pen.fillRect(0,0,768,384);
for(const [x,y,w,h,c] of [[0,0,768,132,'#080f1a'],[0,265,768,119,'#6b7792'],[25,249,170,32,'#c2cceb'],[198,276,191,14,'#d3ecff'],[428,235,116,34,'#fff5e7'],[602,218,24,81,'#b6cefa'],[685,231,49,16,'#f3eee4']]){
 pen.fillStyle=c;pen.fillRect(x,y,w,h);
}
const env=new T.CanvasTexture(canvas);env.colorSpace=T.SRGBColorSpace;env.flipY=false;
env.mapping=T.EquirectangularReflectionMapping;scene.environment=env;scene.environmentIntensity=.343;
const shadow=document.createElement('canvas');shadow.width=128;shadow.height=128;
const p=shadow.getContext('2d'),mask=p.createRadialGradient(64,64,14,64,64,64);
mask.addColorStop(0,'rgba(0,0,0,.92)');mask.addColorStop(.61,'rgba(0,0,0,.65)');mask.addColorStop(1,'rgba(0,0,0,0)');
p.fillStyle=mask;p.fillRect(0,0,128,128);
const contact=new T.Mesh(new T.PlaneGeometry(5.9,2.92),new T.MeshBasicMaterial({map:new T.CanvasTexture(shadow),transparent:true,depthWrite:false}));
contact.rotation.set(-Math.PI/2,0,Math.PI/2);contact.position.y=-.008;scene.add(contact);

const camera=new T.PerspectiveCamera(28,5/3,.031,100);
const bank=lightBank(scene),paint=optics(renderer,broadcast());
let car;
const loader=new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
function dispose(root){
 const links=new Set();root.traverse(o=>{
  if(!o.isMesh)return;
  links.add(o.geometry);links.add(o.material);
  for(let v of Object.values(o.material))if(v?.isTexture)links.add(v);
 });for(const q of links)q.dispose();
}

// Match the packed DJ emitter table. Read the actual swatches back
// first. Tests must fail on a different palette, rather than re-colour it.
function swatchTest(root){
 let lamp;
 root.traverse(o=>{if(o.material?.name==='Cabinet lights')lamp=o.material});
 const ref=lamp.emissiveMap,src=ref.image;
 if(src.width!==24||src.height!==4)throw Error('Expected the six swatches from the first 06 test body');
 const c=document.createElement('canvas');c.width=24;c.height=4;
 const ctx=c.getContext('2d');ctx.drawImage(src,0,0);
 const initial=ctx.getImageData(0,0,24,4).data;
 const first=[...initial.slice(8*4,8*4+3),...initial.slice(12*4,12*4+3)];
 if(first.join(',')!=='100,0,177,0,208,177')throw Error('Stale fixture order '+first);
 const table=new T.DataTexture(initial.slice(),24,4,T.RGBAFormat,T.UnsignedByteType);
 table.colorSpace=ref.colorSpace;table.flipY=ref.flipY;
 table.magFilter=ref.magFilter;table.minFilter=ref.minFilter;
 table.wrapS=ref.wrapS;table.wrapT=ref.wrapT;
 table.generateMipmaps=true;lamp.emissiveMap=table;
 ref.dispose();
 return swatches=>{
  for(let j=0;j<2;j++)for(let y=0;y<4;y++)for(let x=0;x<4;x++){
    table.image.data.set(swatches[j],4*(y*24+8+j*4+x));
  }
  table.needsUpdate=true;
 };
}
window.mount=async({id,tag,width,tune})=>{
 if(car){scene.remove(car.root);dispose(car.root);car=null;}
 renderer.setSize(width,Math.round(.6*width));
 if(id===3&&tag!=='live'){
   const wasm=await fetch('/engine');
   connectHeaders((await WebAssembly.instantiate(await wasm.arrayBuffer())).instance.exports);
 }
 const raw=await fetch('/car/'+tag);
 if(!raw.ok)throw Error('Vehicle unavailable');
 const data=await loader.parseAsync(await raw.arrayBuffer(),'');
 const root=data.scene,body=root.getObjectByName('Shell');
 root.updateMatrixWorld(true);
 const d=install({body,root,id,wheels:[]});
 scene.add(root);root.updateMatrixWorld(true);
 car={id,root,body,driver:d,tune:tune?swatchTest(root):null};
 return [d.rig.neon.length,d.rig.stops.length,d.rig.lamps.length];
};
export function aim(lens) {
 // XYZ in the inspection frame. The glTF exporter reflects x and z.
 const [A,B,R,D,k,u,v,cx,cy]=lens;
 const [a,b,r]=[A,B,R].map(T.MathUtils.degToRad),{cos,sin}=Math;
 const right=new T.Vector3(-cos(a),0,-sin(a));
 const up=new T.Vector3(-sin(a)*sin(b),cos(b),cos(a)*sin(b));
 const out=new T.Vector3(sin(a)*cos(b),sin(b),-cos(a)*cos(b));
 const x=right.clone().multiplyScalar(cos(r)).addScaledVector(up,sin(r));
 const y=up.clone().multiplyScalar(cos(r)).addScaledVector(right,-sin(r));
 camera.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,out));
 camera.position.set(0,.85,0).addScaledVector(out,D);
 if(cx!=null)camera.position.addScaledVector(x,(cx-u)/k).addScaledVector(y,(v-cy)/k);
 camera.fov=2*Math.atan(150/(D*k))*180/Math.PI;
 camera.updateProjectionMatrix();
 camera.projectionMatrix.elements[8]=1-2*(cx??u)/500;
 camera.projectionMatrix.elements[9]=2*(cy??v)/300-1;
 camera.projectionMatrixInverse.copy(camera.projectionMatrix).invert();
 camera.updateMatrixWorld(true);
}
window.take=({shot,mode,seconds,fx,swatches})=>{
 const {driver:d,root}=car;
 aim(shot.camera);
 if(car.tune)car.tune(swatches);
 const preview=mode!=='lift'&&mode!=='part';
 const dayModes=['day','focus','smile','blink','half','open'];
 const night=dayModes.includes(mode)?0:1,demo=mode==='jet'?1:mode==='brake'?2:mode==='reverse'?3:0;
 const lights=mode==='off'||!night?0:['fog','dipped'].includes(mode)?1:2;
 renderer.toneMappingExposure=night?1.198:1.027;
 sky.intensity=night?.614:.956;
 sky.color.setHex(night?0x7487b8:0xd8eeff);
 sky.groundColor.setHex(night?0x53557f:0xaa9680);
 scene.background.setHex(night?0x0c1222:0x98b3cf);
 key.intensity=night?.417:2.77;
 key.color.setHex(night?0xcbdcff:0xffefd9);
 if(night)key.position.fromArray(tables.moon.direction);else key.position.set(4,6,2);
 scene.environmentIntensity=night?.343:.84;
 // Controlled overrun and part throttle at a fixed road speed, through
 // the same telemetry path as the race. No steering or suspension in this rig.
 const vehicle=new Float32Array(34),engine=new Float32Array(24);
 if(!preview){
   vehicle[2]=32;vehicle[17]=.67;
   engine[0]=mode==='part'?.25:.083;
   engine[3]=mode==='lift'?.17:0;
   engine[5]=(seconds*.67*128*Math.PI*2)%(4*Math.PI);
 }
 const face=({focus:2,smile:3,blink:4})[mode]||0;
 const raised=mode==='open'?1:mode==='half'?.5:0;
 d.update(camera,seconds,night,vehicle,engine,preview,demo,true,lights,face,raised,[0,0,0,0],mode==='fog');
 if((mode==='fog')!==d.fog||(mode==='reverse')!==d.reverse)throw Error("Unexpected lamp state");
 root.updateMatrixWorld(true);
 bank([car],origin,seconds,night);
 if(fx&&!renderer.extensions.has('EXT_color_buffer_float'))throw Error('HDR unavailable');
 renderer.info.autoReset=false;renderer.info.reset();
 paint(scene,camera,night,fx);
 return [renderer.domElement.toDataURL('image/jpeg',.961).split(',')[1],renderer.info.render.triangles,renderer.info.render.calls];
};
