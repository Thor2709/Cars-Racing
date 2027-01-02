// WebGL bench for the actual game rig. Controlled light, no track or
// camera post-processing, no modification of the GLB paint or glass.
import * as T from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {MeshoptDecoder} from 'meshoptimizer';
import {install} from '../../build/rig';
const renderer=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});
renderer.toneMapping=T.ACESFilmicToneMapping;
renderer.toneMappingExposure=1.02;
document.body.appendChild(renderer.domElement);
const scene=new T.Scene();
scene.background=new T.Color(0xc8cdd2);
const studio=new T.Scene();
studio.background=new T.Color(0x3d4550);
function panel(x,y,z,w,h,light,angle=0){
 const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(light,light*.995,light*.966),side:T.DoubleSide}));
 m.position.set(x,y,z);m.lookAt(0,0,0);m.rotateZ(angle);studio.add(m);
}
panel(0,4,0,14,9,2.2);
panel(0,-4,0,14,12,.28);
for(const s of [-1,1]){
 panel(4*s,1.85,0,17,1.1,5.8,.08*s);
 panel(4*s,-.84,0,17,1.26,.31);
 panel(4*s,.29,1.61,1.24,1.36,1.8);
 panel(0,1.71,5*s,4,1.66,4.85);
 panel(-2.35,.43,5*s,.59,2.6,3.1);
 panel(2.1,.28,5*s,.27,2.9,2.8);
}
const gen=new T.PMREMGenerator(renderer);
const env=gen.fromScene(studio,.01,.1,30,{size:256});
scene.environment=env.texture;scene.environmentIntensity=.75;
gen.dispose();
const key=new T.DirectionalLight(0xfff5ea,1.18);
key.position.set(-2.6,5,3.5);
const fill=new T.DirectionalLight(0xdfedff,1.02);
fill.position.set(2.4,3,-3.8);
scene.add(key,fill,new T.HemisphereLight(0xf7faff,0x4a4544,.67));
const ground=new T.Mesh(new T.PlaneGeometry(300,300),new T.MeshBasicMaterial({color:0xc8cdd2,toneMapped:false}));
ground.rotation.x=-Math.PI/2;ground.position.y=-.007;
scene.add(ground);
const shade=new T.Group();scene.add(shade);
const stamp=(x,z,w,h,a)=>{
 const mat=new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{weight:{value:a}},
 vertexShader:'varying vec2 v;void main(){v=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:'varying vec2 v;uniform float weight;void main(){vec2 u=v*v;float r=dot(u,u);gl_FragColor=vec4(.028,.038,.047,weight*(1.-smoothstep(.013,1.,r)));}'});
 const m=new T.Mesh(new T.PlaneGeometry(w,h),mat);
 m.rotation.x=-Math.PI/2;
 m.position.set(x,-.003,z);
 shade.add(m);
};
const loader=new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
let car,driver;
function dispose(o){
 const resources=new Set();
 o.traverse(m=>{
  if(m.geometry)resources.add(m.geometry);
  if(m.material){
    resources.add(m.material);
    if(m.material.map)resources.add(m.material.map);
  }
 });
 for(const r of resources)r.dispose();
}
window.loadCar=async(id)=>{
 if(car){dispose(car);scene.remove(car);dispose(shade);shade.clear();}
 const model=await loader.loadAsync('/'+id+'.glb');
 car=model.scene;scene.add(car);
 const body=car.getObjectByName('Shell');
 const [L,W,,,fa]=model.parser.json.asset.extras.dimensions_mm;
 const wheels=[];
 for(const name of ['FL','RL','FR','RR']){
   const wh=car.getObjectByName(name);
   const upright=body.getObjectByName('Upright'+name);
   if(upright){upright.position.set(0,0,0);wh.add(upright);}
   wheels.push({wh});
   const p=wh.position;
   stamp(p.x,p.z,.49,.73,.74);
   stamp(p.x,p.z,.34,.33,.89);
 }
 const center=(L*.5-fa)*.001-wheels[1].wh.position.z;
 stamp(0,center,W*.00148,L*.00118,.41);
 stamp(0,center,W*.00109,L*.00102,.89);
 stamp(0,center,W*.00095,L*.00095,.91);
 car.updateMatrixWorld();
 driver=install({body,id,wheels,root:car});
};
window.expose=({cam,box,size=1,brake=false,light=-1,rotation=.18,dark=0,frame=false})=>{
 const [a,b,r]=cam.map(T.MathUtils.degToRad);
 const [d,k,cx,cy]=cam.slice(3);
 const [x0,y0,w,h]=box;
 const c=d ? new T.PerspectiveCamera(T.MathUtils.radToDeg(2*Math.atan(h/(2*d*k))),w/h,.08,120)
           : new T.OrthographicCamera(-w/(2*k),w/(2*k),h/(2*k),-h/(2*k),.08,120);
 const normal=new T.Vector3(Math.sin(a)*Math.cos(b),Math.sin(b),-Math.cos(a)*Math.cos(b));
 const right=new T.Vector3(-Math.cos(a),0,-Math.sin(a)).applyAxisAngle(normal,r);
 c.up.copy(normal).cross(right);
 c.position.copy(normal).multiplyScalar(d||10);c.position.y+=.65;c.lookAt(0,.65,0);
 c.setViewOffset(w,h,w/2+x0-cx,h/2+y0-cy,w,h);
 c.updateMatrixWorld();
 scene.environmentRotation.y=rotation;
 renderer.setSize(Math.round(w*size),Math.round(h*size));
 driver.update(c,0,dark,null,null,true,brake?2:0,true,light,0,0,[0,0,0,0]);
 if(frame){
   // Use projected vertices, including bumpers, wheels and mirrors. Frame
   // only the presentation views. Never recentre a calibrated comparison.
   car.updateMatrixWorld();
   const bounds=new T.Box2(),point=new T.Vector3(),screen=new T.Vector2();
   const vp=new T.Matrix4().multiplyMatrices(c.projectionMatrix,c.matrixWorldInverse);
   const matrix=new T.Matrix4();
   car.traverseVisible(m=>{
     if(!m.isMesh)return;
     const positions=m.geometry.getAttribute('position');
     matrix.multiplyMatrices(vp,m.matrixWorld);
     for(let i=0;i<positions.count;i++){
       point.fromBufferAttribute(positions,i).applyMatrix4(matrix);
       bounds.expandByPoint(screen.set(point.x,point.y));
     }
   });
   const mid=bounds.getCenter(screen);
   const factor=Math.max((bounds.max.x-bounds.min.x)/1.83,(bounds.max.y-bounds.min.y)/1.68);
   c.setViewOffset(w,h,w/2+x0-cx+w*(mid.x+1-factor)/2,
     h/2+y0-cy+h*(1-mid.y-factor)/2,w*factor,h*factor);
 }
 renderer.render(scene,c);
 const gl=renderer.getContext();
 if(gl.isContextLost()||gl.getError()!==gl.NO_ERROR)throw Error('GL error');
 return renderer.domElement.toDataURL('image/png').split(',')[1];
};
