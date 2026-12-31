// Identify which real mesh was projected at a given landmark in the paired image.
const {buildSync}=require("esbuild");
let marks=process.argv.slice(2).map(p=>p.split(',').map(Number));
const main=String.raw`
import * as T from "three";
import {collection} from "./construct";
import {pit} from "./pit";
import {paddock} from "./paddock";
import {hospitality} from "./hospitality";
import {stands} from "./stands";
import {officials} from "./posts";
import {gantries} from "./gantry";
let scene=new T.Scene(),m=new T.MeshBasicMaterial({side:T.DoubleSide});
let g=collection(scene);
for(let fn of [pit,paddock,hospitality,gantries,stands,officials])fn(g,m,{stand(){},put(){}});
let cam=new T.PerspectiveCamera(14.66357,1448/968,.32,2400);
cam.position.set(559.55414,18.81021,470.44199);cam.lookAt(506.83574,7.32161,599.62706);cam.rotateZ(-.00107);
cam.updateMatrixWorld();scene.updateMatrixWorld();g.update(cam,null,true);
let cast=new T.Raycaster();
for(let [x,y]of marks){
 cast.setFromCamera(new T.Vector2(2*x/965-1,1-2*y/645),cam);
 let hits=cast.intersectObjects(scene.children,true);
 let hit=hits.find(v=>v.object.visible);
 if(!hit){console.log(x,y,'-');continue;}
 let p=hit.point,dz=p.z-796.777508,dx=p.x-408.710152;
 const pos=[dx*.3917852-dz*.9200567,p.y,dx*.9200567+dz*.3917852];
 console.log(x,y,hit.object.name,pos.map(v=>+v.toFixed(2)),hit.object.geometry.attributes.style.getX(hit.face.a));
}`;
const options={stdin:{resolveDir:require('path').resolve('../build'),contents:main,loader:"js"},
    write:false,platform:"node",bundle:true,loader:{".bin":"empty",".webp":"empty",".glb":"empty"}};
Function("require","marks",buildSync(options).outputFiles[0].text)(require,marks);
