import * as T from "three";
import { mergeGeometries } from "three/addons/utils/BufferGeometryUtils.js";
import production from './production.json';
export {production};
export const specs = [
  ["Boost", "#97959f", "#c056ff", "Street coupe", "328 kW", "1,260 kg"],
  ["DJ", "#145ac9", "#47efff", "Sound van", "296 kW", "1,450 kg"],
  ["Wingo", "#873bd4", "#aaff25", "Aero coupe", "308 kW", "1,210 kg"],
  ["Snot Rod", "#f35a11", "#ff812d", "Supercharged V8", "410 kW", "1,520 kg"],
  ["McQueen", "#c81716", "#ff3720", "Stock car", "480 kW", "1,480 kg"],
  ["Sally", "#76acdc", "#60d7ff", "Sports coupe", "268 kW", "1,340 kg"],
  ["Doc Hudson", "#184480", "#9ebee0", "Classic racer", "310 kW", "1,650 kg"],
  ["The King", "#22bef7", "#29cafa", "Winged stock car", "445 kW", "1,500 kg"],
  ...production.map(c=>[c.name,c.hex,["#ff3924","#ff3924","#dfe4f0","#afc4da","#d9e5ec","#2aebae","#a1b0c2","#8bc9ff","#ff6351"][c.id-8],c.make,c.power+" "+c.unit,c.weight.toLocaleString("en-US")+" kg"]),
];
export function combine(g) {
  const groups = new Map();
  g.children.slice().forEach((m) => {
    if (!m.isMesh || m.userData.keep) return;
    m.updateMatrix();
    let a = m.geometry.index ? m.geometry.toNonIndexed() : m.geometry.clone();
    a.applyMatrix4(m.matrix);
    for (let k in a.attributes)
      if (!["position", "normal", "uv"].includes(k)) a.deleteAttribute(k);
    let ar = groups.get(m.material) || [];
    ar.push(a);
    groups.set(m.material, ar);
    g.remove(m);
  });
  groups.forEach((arr, mat) => {
    const m = new T.Mesh(mergeGeometries(arr), mat);
    g.add(m);
    m.castShadow = m.receiveShadow = true;
  });
}
import { MeshoptDecoder } from "meshoptimizer";
import {prepareLevels,reducedFleet} from "./distance";
import { install } from "./rig";
import { controls } from './seat';
import { dashboard } from './dashboard';
import pic0 from './packed/0.webp';
import pic1 from './packed/1.webp';
import pic2 from './packed/2.webp';
import pic3 from './packed/3.webp';
import pic4 from './packed/4.webp';
import pic5 from './packed/5.webp';
import pic6 from './packed/6.webp';
import pic7 from './packed/7.webp';
import pic8 from './packed/8.webp';
import pic9 from './packed/9.webp';
import pic10 from './packed/10.webp';
import pic11 from './packed/11.webp';
import pic12 from './packed/12.webp';
import pic13 from './packed/13.webp';
import pic14 from './packed/14.webp';
import pic15 from './packed/15.webp';
import pic16 from './packed/16.webp';
export const cards=[pic0,pic1,pic2,pic3,pic4,pic5,pic6,pic7,pic8,pic9,pic10,pic11,pic12,pic13,pic14,pic15,pic16];
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import credits from "./models/credits.json";
import a0 from "./packed/0.glb";
import a1 from "./packed/1.glb";
import a2 from "./packed/2.glb";
import a3 from "./packed/3.glb";
import a4 from "./packed/4.glb";
import a5 from "./packed/5.glb";
import a6 from "./packed/6.glb";
import a7 from "./packed/7.glb";
import a8 from "./packed/8.glb";
import a9 from "./packed/9.glb";
import a10 from "./packed/10.glb";
import a11 from "./packed/11.glb";
import a12 from "./packed/12.glb";
import a13 from "./packed/13.glb";
import a14 from "./packed/14.glb";
import a15 from "./packed/15.glb";
import a16 from "./packed/16.glb";
document.getElementById("credits").textContent =
  credits
    .map((c) => [c.title, c.author, c.source, c.license].join("\n"))
    .join("\n\n") +
  "\nAdapted for racing: silhouette fit, bodywork, lacquer, tyres, wheel pivots and expressions.";
const assets = [a0, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, a16];
if (assets.length !== specs.length || cards.length !== assets.length) throw Error('Incomplete car catalogue');
export async function car(id, data) {
  const raceAsset=!data;
  await prepareLevels();
  // The web launcher already holds every packet. Restore the local GLB for this slot.
  if (!data) {
    const bytes = typeof assets[id]==="function" ? await assets[id]() : assets[id];
    data = bytes.byteOffset === 0 && bytes.byteLength === bytes.buffer.byteLength
      ? bytes.buffer : bytes.slice().buffer;
  }
  const { scene,scenes,parser } = await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).parseAsync(
    data,
    "",
  );
  const root = new T.Group(),
    body = scene.getObjectByName("Shell"),
    wheels = [];
  root.add(body);
  const extras=id===6&&scenes[1],parts=[],wardrobe=[];
  if(extras){
    for(const key of ['Fabulous','Headset']){
      const kit=extras.getObjectByName(key);
      body.add(kit);wardrobe.push(kit);
    }
  }
  for (const name of ["FL", "RL", "FR", "RR"]) {
    const original = scene.getObjectByName(name),rotor=new T.Group(),
      wh = new T.Group();
    wh.position.copy(original.position);
    original.position.set(0,0,0);rotor.add(original);
    if(extras){
      const red=extras.getObjectByName('Red'+name);
      red.position.set(0,0,0);rotor.add(red);
      parts.push({red,original});
    }
    const upright=body.getObjectByName('Upright'+name);
    if(upright){upright.position.set(0,0,0);wh.add(upright);}
    wh.add(rotor);
    root.add(wh);
    wheels.push({ wh, rotor, x:wh.position.x, y:wh.position.y, f: name[0] === "F" ? -1 : 1 });
  }
  root.traverse((o) => {
    if (!o.isMesh) return;
    const record=parser.associations.get(o);
    if(record?.primitives!=null&&o.morphTargetInfluences){
       const prim=parser.json.meshes[record.meshes].primitives[record.primitives];
       // glTF morph weights belong to a node, even for its static submeshes.
       // Skip creating GPU morph textures where every displacement is zero.
       if(prim.targets?.every(set=>Object.values(set).every(ix=>!parser.json.accessors[ix].sparse&&!('bufferView' in parser.json.accessors[ix])))){
          o.geometry.morphAttributes={};
          delete o.morphTargetInfluences;delete o.morphTargetDictionary;
       }
    }
    if(o.material.map)o.material.map.anisotropy=8;
    if(o.material.name==='Metal and rubber'||o.material.name==='Eyelid assembly'||o.material.emissiveMap)for(const t of [o.material.map,o.material.roughnessMap,o.material.emissiveMap])if(t){t.anisotropy=1;t.generateMipmaps=false;t.minFilter=T.NearestFilter;}
    o.castShadow = o.receiveShadow = true;
  });
  const car={id,root,body,wheels,lod:reducedFleet(root,id,parser,raceAsset)};
  if(extras){
   car.outfit=n=>{
     if(n===car.suit)return;
     car.suit=n;
     for(const {red,original} of parts){original.visible=!n;red.visible=!!n;}
     wardrobe[0].visible=n>=2;
     wardrobe[1].visible=n===3;
   };
   car.outfit(0);
  }
  car.display=dashboard(body,id);
  car.driver=install(car);
  car.seat=controls(body,id);
  return car;
}
