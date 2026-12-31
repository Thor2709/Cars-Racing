import * as T from "three"
import {OrbitControls} from "three/addons/controls/OrbitControls.js"
import {GLTFLoader} from "three/addons/loaders/GLTFLoader.js"
import {RoomEnvironment} from "three/addons/environments/RoomEnvironment.js"
import b0 from '../../grid8/models/0.glb'
import b1 from '../../grid8/models/1.glb'
import b2 from '../../grid8/models/2.glb'
import b3 from '../../grid8/models/3.glb'
import b4 from '../../grid8/models/4.glb'
import b5 from '../../grid8/models/5.glb'
import b6 from '../../grid8/models/6.glb'
import b7 from '../../grid8/models/7.glb'
const base=[b0,b1,b2,b3,b4,b5,b6,b7]
const names=['Boost','DJ','Wingo','Snot Rod','Lightning McQueen','Sally','Doc Hudson','The King']
const $=id=>document.getElementById(id)
const r=new T.WebGLRenderer({canvas:$('stage'),antialias:true})
r.setPixelRatio(Math.min(devicePixelRatio,1.75))
r.toneMapping=T.ACESFilmicToneMapping
const scene=new T.Scene(),cam=new T.PerspectiveCamera(28,1,.025,130)
scene.background=new T.Color(0xdbe1e6)
const pm=new T.PMREMGenerator(r)
scene.environment=pm.fromScene(new RoomEnvironment(),.03).texture;scene.environmentIntensity=.59
const light=new T.DirectionalLight(0xfff3ea,1.85);light.position.set(3,6,-4)
scene.add(light,new T.HemisphereLight(0xe8efff,0x887d71,.82))
const ctl=new OrbitControls(cam,r.domElement);ctl.minDistance=.32;ctl.maxDistance=26
const clay=new T.MeshStandardMaterial({color:0xabafb5,roughness:.46,side:T.DoubleSide})
const wire=new T.MeshBasicMaterial({color:0x27364a,wireframe:true})
const files=new Map()
let before,after,isAfter=false,index=0,ticket=0
function draw(){ r.render(scene,cam) }
function resize(){const c=$('stage');cam.aspect=c.clientWidth/c.clientHeight;cam.updateProjectionMatrix();r.setSize(c.clientWidth,c.clientHeight,false);draw()}
function view(deg){
 const a=deg*Math.PI/180,t=[.77,1.24,1.38,.86,.79,.73,.81,1][index]
 ctl.target.set(0,t,0)
 const d=Math.max(7.4,11.9/cam.aspect)
 if(deg===360)cam.position.set(0,d+3,-.01)
 else cam.position.set(d*Math.sin(a),t+1.21,-d*Math.cos(a))
 ctl.update();draw()
}
ctl.addEventListener('change',draw)
addEventListener('resize',resize)
function clear(g){
 if(!g)return
 scene.remove(g)
 const disposed=new Set()
 g.traverse(o=>{if(o.isMesh){o.geometry.dispose();const m=o.original||o.material
 for(const v of Object.values(m))if(v?.isTexture&&!disposed.has(v)){disposed.add(v);v.dispose();v.image?.close?.()}
 m.dispose()}})
}
function toggle(on){
 isAfter=on&&!!after
 $('new').disabled=!after
 $('old').setAttribute('aria-pressed',!isAfter)
 $('new').setAttribute('aria-pressed',isAfter)
 for(const g of [before,after])if(g){
  g.visible=(g===after)===isAfter
  g.traverse(o=>{if(o.isMesh)o.material=[o.original,clay,wire][+$('shader').value]})
 }
 const g=isAfter?after:before
 if(!g)return
 const size=new T.Box3().setFromObject(g,true).getSize(new T.Vector3())
 $('dims').textContent=size.toArray().map(n=>n.toFixed(2)).join(' × ')+' m'
 $('tip').textContent=after?(isAfter?'4K revision':'Original import'):'Choose the GLBs in Masters to unlock After'
 draw()
}
async function load(i){
 const mine=++ticket
 index=i;$('car').value=i
 clear(before);clear(after);before=after=null
 $('new').disabled=true;$('tip').textContent='Loading '+names[i]+'…'
 view(i===4?-35:35)
 for(const high of [false,true]){
  const f=files.get(names[i]+'.glb')
  if(high&&!f)break
  const data=high?await f.arrayBuffer():base[i].slice().buffer
  if(ticket!==mine)return
  const {scene:g}=await new GLTFLoader().parseAsync(data,'')
  if(ticket!==mine){clear(g);return}
  if(!high){
   g.rotation.y+=i===1?Math.PI/2:Math.PI;g.updateMatrixWorld(true)
   const b=new T.Box3().setFromObject(g,true),c=b.getCenter(new T.Vector3()),s=[4.7,4.05,4.5,4.68,4.76,4.35,4.92,5][i]/(b.max.z-b.min.z)
   g.scale.multiplyScalar(s);g.position.add(new T.Vector3(-c.x,-b.min.y,-c.z).multiplyScalar(s))
  }
  g.traverse(o=>{if(!o.isMesh)return;const m=o.material;o.original=m;m.side=T.DoubleSide
    if(m.map)m.map.anisotropy=4
    if(!high&&m.isMeshStandardMaterial){m.metalness=Math.min(m.metalness,.42);m.roughness=T.MathUtils.clamp(m.roughness,.26,.68)}
  })
  scene.add(g)
  if(high)after=g;else before=g
  toggle(high)
  if(!high&&f)$('tip').textContent='Reading 4K materials…'
 }
}
function update(i){load(i).catch(err=>{$('tip').textContent='Unable to load this GLB. '+err.message})}
function receive(input){
 let first=-1
 for(const f of input){
  const i=names.findIndex(n=>n+'.glb'===f.name)
  if(i!==-1){files.set(f.name,f);if(first<0)first=i}
 }
 if(first<0){$('tip').textContent='Choose the .glb files from the Masters folder.';return}
 update(files.has(names[index]+'.glb')?index:first)
}
$('files').onchange=e=>{receive(e.target.files);e.target.value=''}
document.ondragover=e=>e.preventDefault()
document.ondrop=e=>{e.preventDefault();receive(e.dataTransfer.files)}
$('open').onclick=()=>$('files').click()
names.forEach((n,i)=>$('car').add(new Option(n,i)))
$('car').onchange=e=>update(+e.target.value)
$('shader').onchange=()=>toggle(isAfter)
$('old').onclick=()=>toggle(false)
$('new').onclick=()=>toggle(true)
document.querySelectorAll('[data-angle]').forEach(b=>b.onclick=()=>view(+b.dataset.angle))
resize();update(0)
