import * as T from "three";
import { mergeGeometries } from "three/addons/utils/BufferGeometryUtils.js";
export const specs = [
  ["Boost", "#97959f", "#c056ff", "Street coupe", "328 kW", "1,260 kg"],
  ["DJ", "#145ac9", "#47efff", "Sound van", "296 kW", "1,450 kg"],
  ["Wingo", "#873bd4", "#aaff25", "Aero coupe", "308 kW", "1,210 kg"],
  ["Snot Rod", "#f35a11", "#ff812d", "Supercharged V8", "410 kW", "1,520 kg"],
  ["McQueen", "#c81716", "#ff3720", "Stock car", "480 kW", "1,480 kg"],
  ["Sally", "#76acdc", "#60d7ff", "Sports coupe", "268 kW", "1,340 kg"],
  ["Doc Hudson", "#184480", "#9ebee0", "Classic racer", "310 kW", "1,650 kg"],
  ["The King", "#22bef7", "#29cafa", "Winged stock car", "445 kW", "1,500 kg"],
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
import pic0 from './packed/0.webp';
import pic1 from './packed/1.webp';
import pic2 from './packed/2.webp';
import pic3 from './packed/3.webp';
import pic4 from './packed/4.webp';
import pic5 from './packed/5.webp';
import pic6 from './packed/6.webp';
import pic7 from './packed/7.webp';
export const cards=[pic0,pic1,pic2,pic3,pic4,pic5,pic6,pic7];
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
document.getElementById("credits").textContent =
  credits
    .map((c) => [c.title, c.author, c.source, c.license].join("\n"))
    .join("\n\n") +
  "\nAdapted for racing: silhouette fit, bodywork, lacquer, tyres, wheel pivots and expressions.";
const assets = [a0, a1, a2, a3, a4, a5, a6, a7];
export async function car(id, data) {
  await prepareLevels();
  const { scene,scenes,parser } = await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).parseAsync(
    data || assets[id].slice().buffer,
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
    wheels.push({ wh, rotor, y:wh.position.y, f: name[0] === "F" ? -1 : 1 });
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
  const car={id,root,body,wheels,lod:reducedFleet(root,id,parser)};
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
  car.driver=install(car);
  return car;
}
