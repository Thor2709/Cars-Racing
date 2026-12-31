import * as T from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js'
const W=+new URLSearchParams(location.search).get('w'),H=Math.round(W*.6)
let renderer=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true})
renderer.setSize(W,H);renderer.toneMapping=T.ACESFilmicToneMapping;renderer.toneMappingExposure=1.03;
document.body.appendChild(renderer.domElement)
const scene=new T.Scene(),env=new RoomEnvironment()
const pmrem=new T.PMREMGenerator(renderer)
scene.environment=pmrem.fromScene(env,.037).texture;scene.environmentIntensity=.56
scene.background=new T.Color(0xdce1e5)
const cam=new T.PerspectiveCamera(21,W/H,.1,200);
const light=(c,k,x,y,z)=>{let l=new T.DirectionalLight(c,k);l.position.set(x,y,z);scene.add(l)}
light(0xfff3ed,1.92,3,6,-3)
light(0xc5dfff,1.5,-5,3,4)
light(0xfffbf3,.41,4,1,4)
scene.add(new T.HemisphereLight(0xdeeaff,0x948888,.39))
const canvas=document.createElement('canvas');canvas.width=canvas.height=1024
let ctx=canvas.getContext('2d');ctx.fillStyle='#dce1e5';ctx.fillRect(0,0,1024,1024)
function shading(x,z,w,h,k){
 ctx.save();ctx.translate(512+x*64,512+z*64);ctx.scale(w*64,h*64)
 const g=ctx.createRadialGradient(0,0,.07,0,0,1)
 for(let [p,a] of [[0,1],[.52,.80],[.77,.3],[.97,.01],[1,0]])g.addColorStop(p,'rgba(19,22,31,'+a*k+')')
 ctx.fillStyle=g;ctx.fillRect(-1,-1,2,2);ctx.restore()
}
shading(0,0,6,5,.08);shading(-.45,.39,2.04,3.8,.27)
shading(0,0,1.67,3.29,.70);shading(0,0,1.31,2.7,.88)
let map=new T.CanvasTexture(canvas);map.colorSpace=T.SRGBColorSpace;
let floor=new T.Mesh(new T.PlaneGeometry(166,166),new T.MeshBasicMaterial({map,toneMapped:false}))
floor.rotation.x=-Math.PI/2;floor.position.y=-.003;map.repeat.set(166/16,166/16);map.offset.set((1-166/16)/2,(1-166/16)/2)
scene.add(floor)
let prev
const base=ctx.getImageData(0,0,1024,1024)
const lengths=[4.7,4.05,4.5,4.68,4.76,4.35,4.92,5]
window.loadModel=async (i,kind)=>{
 if(prev){scene.remove(prev);prev.traverse(o=>{if(o.isMesh){o.geometry.dispose();for(let t of Object.values(o.material))if(t?.isTexture)t.dispose();o.material.dispose()}});prev=null;renderer.renderLists.dispose()}
 const {scene:g}=await new GLTFLoader().loadAsync('/'+kind+i+'.glb')
 if(kind==='b'){
   g.rotation.y+=i===1?Math.PI/2:Math.PI
   g.updateMatrixWorld(true)
   let b=new T.Box3().setFromObject(g,true),c=b.getCenter(new T.Vector3()),s=lengths[i]/(b.max.z-b.min.z)
   g.scale.multiplyScalar(s);g.position.add(new T.Vector3(-c.x,-b.min.y,-c.z).multiplyScalar(s))
 }
 g.traverse(o=>{if(!o.isMesh)return;let m=o.material;m.side=T.DoubleSide
   if(m.map)m.map.anisotropy=8
   if(kind==='b'&&m.isMeshStandardMaterial){m.metalness=Math.min(m.metalness,.42);m.roughness=Math.max(.26,Math.min(m.roughness,.68));if(m.emissiveIntensity>1)m.emissiveIntensity=1}
 })
 ctx.putImageData(base,0,0)
 g.updateMatrixWorld(true)
 let bounds=new T.Box3().setFromObject(g,true)
 let hubs=[]
 g.traverse(o=>{if(!o.isMesh)return;let v=new T.Vector3()
  for(let j=0;j<o.geometry.attributes.position.count;j+=1){
   o.getVertexPosition(j,v).applyMatrix4(o.matrixWorld)
   if(v.y<.025&&Math.abs(v.x)>.45){
    let ix=(v.x>0?2:0)+(v.z>0?1:0);(hubs[ix]??=new T.Box3()).expandByPoint(v)
   }}
 })
 for (let h of hubs){if(!h)continue;let p=h.getCenter(new T.Vector3());shading(p.x,p.z,.38,.45,.8);shading(p.x,p.z,.27,.25,.86)}
 map.needsUpdate=true
 scene.add(g);prev=g
 return [bounds.min.toArray(),bounds.max.toArray()]
}
window.draw=(i,angle)=>{
 const y=[.82,1.17,1.32,.9,.79,.75,.85,1.04][i];
 let deg=angle==='hero'?[31,31,30,27,-32,31,33,33][i]:+angle
 const a=deg*Math.PI/180
 let el=(angle==='hero'?5.8:deg===89?89:5.5)*Math.PI/180
 if(deg===89)deg=0
 let dist=angle==='89'?10.01:angle==='hero'?[8.64,9.1,10.25,8.80,8.57,8.13,8.55,9.00][i]:[0,180].includes(Math.abs(deg))?[7.59,9.49,10.52,8.04,7.56,7.05,7.4,8.42][i]:9.85
 cam.position.set(Math.cos(el)*Math.sin(a)*dist,y+dist*Math.sin(el),-Math.cos(el)*Math.cos(a)*dist)
 cam.lookAt(0,y-(angle==="hero"?.198:Math.abs(deg)===0?.148:.028),0)
 renderer.render(scene,cam)
 return renderer.domElement.toDataURL('image/jpeg',.962).split(',')[1]
}
