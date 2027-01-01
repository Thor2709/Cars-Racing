// WebGL inspection fixture. No game downloads, network resources or external APIs.
import * as T from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {controls} from './seat';
import {dashboard} from './dashboard';
import {chase} from './chase';
import sunlight from './env/sun.json';
import cars from './production.json';
import clusters from '../road/cluster.json';
const scene=new T.Scene(),cam=new T.PerspectiveCamera(55,innerWidth/innerHeight,.072,4720);
const renderer=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});
renderer.setSize(innerWidth,innerHeight);
renderer.toneMapping=T.ACESFilmicToneMapping;
renderer.toneMappingExposure=1.027;
document.body.appendChild(renderer.domElement);
const v=(...a)=>new T.Vector3(...a);
const flat={u:v(0,1,0),f:v(0,0,-1),r:v(1,0,0),k:0,at:(x,y)=>v(x,y,0)};
const motion=chase({rail:()=>65,level:()=>0});
const conf={motion:47,damping:58,fov:55,distance:100,lift:0,bank:54,dynamic:true};
const sun=new T.DirectionalLight(0xffefd9,2.77);
sun.position.fromArray(sunlight[0]);scene.add(sun);
scene.add(new T.HemisphereLight(0xd8eeff,0xaa9680,.956));
const tarmac=new T.Mesh(new T.PlaneGeometry(19,180),new T.MeshStandardMaterial({color:0x595a5b,roughness:.97}));
tarmac.rotation.x=-Math.PI/2;tarmac.position.z=-73;scene.add(tarmac);
for(const d of [-1,1]){
 const line=new T.Mesh(new T.BoxGeometry(.15,.1,180),new T.MeshStandardMaterial({color:0xf3f0ef}));
 line.position.set(d*5.9,0,-78);scene.add(line);
}
const task=new T.TextureLoader().loadAsync('/day').then(map=>{
  const env=document.createElement("canvas");env.width=1024;env.height=512;
  env.getContext("2d").drawImage(map.image,0,0,1024,512);
  const dome=new T.CanvasTexture(env);dome.mapping=T.EquirectangularReflectionMapping;
  dome.colorSpace=T.SRGBColorSpace;
  map.dispose();map=dome;
  scene.background=map;scene.environment=map;scene.environmentIntensity=.84;
});
let car;
window.seatTest=async(id,mode,height=0,depth=0)=>{
  await task;
  if(!car||car.id!==id){
   if(car){
     scene.remove(car.g);
     car.g.traverse(o=>{if(o.isMesh){o.geometry.dispose();o.material.map?.dispose();o.material.dispose();}});
   }
   const g=(await new GLTFLoader().loadAsync('/'+id+'.glb')).scene;
   scene.add(g);
   const body=g.getObjectByName('Shell');
   const seat=controls(body,id);
   car={id,g,body,seat,display:dashboard(body,id)};
   g.traverse(o=>{if(o.material?.map)o.material.map.anisotropy=8;});
  }
  const a=new Float32Array(34),{g,body,seat}=car;
  g.updateMatrixWorld();
  const {steering,speed,tach}=seat,rig=body.userData.rig.cockpit;
  const corner=mode==='lock',tilt=mode==='detail';
  const velocity=mode==='rest'?0:39.83,rack=corner?.281:0;
  const rpm=mode==='rest'?cars[id-8].idle:cars[id-8].shift*.78;
  car.display?.(17.1,velocity,3,578,false);
  seat.update(true,rack,velocity,rpm,0.);
  const test=(node,ang,axis)=>{
    const ref=new T.Quaternion().setFromAxisAngle(v(...axis).normalize(),ang);
    if(node.quaternion.angleTo(ref)>1e-6)throw Error('Axis error '+node.name);
  };
  const k=rig.speed[2]==='MPH'?2.2369362920544:3.6;
  test(speed,-rig.speed[1]*(velocity*k)/rig.speed[0],rig.needleAxis);
  test(tach,-rig.tach[1]*rpm/rig.tach[0],rig.needleAxis);
  test(steering,-rack*rig.ratio,rig.steeringAxis);
  motion.reset();
  motion.pose(cam,a,flat,id,6,0,{...conf,seatHeight:height,seatDepth:depth},false,0,car);
  if(tilt){
    cam.fov=49;
    cam.lookAt(steering.position.clone().lerp(tach.position,.62));
  }
  cam.updateProjectionMatrix();
  renderer.render(scene,cam);
  const centres=[speed,tach,steering].map(m=>m.getWorldPosition(v()).project(cam).toArray().map(x=>+x.toFixed(3)));
  const hit=new T.Raycaster(cam.position,cam.getWorldDirection(v()),cam.near,5.);
  const objects=hit.intersectObject(g,true).filter(h=>h.object.visible);
  if(mode!=='detail'&&objects.length)centres.push({obstructed:objects[0].object.material.name,range:objects[0].distance});
  if(mode==='driver'){
    // Verify the angle on the exported pointer itself. The node's origin
    // and quaternion alone would miss a misplaced or reversed mesh.
    // The artwork spans 0.878 of each dial radius at the outer ticks.
    const report={};
    for(const [needle,key] of [[speed,'speed'],[tach,'tach']]){
      const z=v(...rig.needleAxis).normalize(),i=v(1,0,0),j=z.clone().cross(i).normalize();
      const ctr=needle.getWorldPosition(v());
      let tip=v(),radius=0;
      needle.traverse(o=>{
        if(!o.isMesh||!['Ivory','Needle'].includes(o.material.name))return;
        const points=o.geometry.getAttribute('position'),q=v();
        for(let n=0;n<points.count;n++){
          q.fromBufferAttribute(points,n).applyMatrix4(o.matrixWorld).sub(ctr);
          const r=q.length();
          if(r>radius){tip.copy(q);radius=r;}
        }
      });
      const [max,step,units,start,end]=clusters[id-8][key];
      const value=key==='tach'?rpm:velocity*k;
      const phi=(start+(end-start)*value/max)*Math.PI/180;
      const miss=Math.atan2(tip.dot(i),tip.dot(j))-phi;
      if(radius<.028||Math.abs(Math.atan2(Math.sin(miss),Math.cos(miss)))>.064)
        throw Error('Pointer misses dial '+id+' '+key+' '+(miss*180/Math.PI));
      const seen=[];
      const r=.844*(()=>{
        // The vertical diameter passes through the UV midpoints.
        let radius=0;
        body.traverse(o=>{
          if(!o.isMesh||o.material.name!=='Gauges')return;
          const points=o.geometry.getAttribute('position'),q=v();
          for(let n=0;n<points.count;n++){
             q.fromBufferAttribute(points,n).applyMatrix4(o.matrixWorld).sub(ctr);
             const x=Math.abs(q.dot(i)),y=Math.abs(q.dot(j));
             if(x<.003&&y<.077)radius=Math.max(radius,y);
          }
        });
        if(radius<.040)throw Error('No gauge face');
        return radius;
      })();
      const ticks=max/step*(key==='speed'?4:5);
      for(let index=0;index<=ticks;index++){
        const a=(start+(end-start)*index/ticks)*Math.PI/180;
        const sample=ctr.clone().addScaledVector(i,r*Math.sin(a)).addScaledVector(j,r*Math.cos(a));
        const dir=sample.clone().sub(cam.position);
        const ray=new T.Raycaster(cam.position,dir.clone().normalize(),.072,dir.length()-.01);
        let mask=ray.intersectObject(g,true).find(h=>h.object.visible);
        if(mask)seen.push([index,mask.object.material.name]);
      }
      report[key]={ticks:ticks+1,blocked:seen,miss:+(Math.atan2(Math.sin(miss),Math.cos(miss))*180/Math.PI).toFixed(2)};
    }
    centres.push(report);
  }
  seat.update(false,0,0,rpm,0);
  g.traverse(o=>{if(o.isMesh&&o.material.name==='Glass'&&!o.visible)throw Error('Glass remained hidden');});
  return centres;
};
