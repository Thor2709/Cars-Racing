
// Temporary game-night floodlights. Not part of the surveyed daytime circuit.
// The narrow highlight on a fender is from a nearby real spot, not a screen overlay.
import * as T from "three";
import eventMap from "./env/event.json";
import {frame} from "./coords";
const V=T.Vector3;
export function floodlights(scene){
 const layout=eventMap.items.filter(d=>d.type==="tower").map(d=>{
    const socket=new V(...d.xyz).add(new V(0,d.h-.337,0));
    const target=frame(d.t+4).at(-d.sign*1.52,.15);
    const tone=new T.Color([0xffecde,0xdeeaff,0xdce7ff,0xf6f7ff,0xe3ebff][d.id%5]);
    return {socket,target,tone,dist:0};
 });
 const spots=[];
 for(let i=0;i<4;i++){
    const light=new T.SpotLight(0xffffff,0,63,1.024,.827,1.896);
    scene.add(light,light.target);
    spots.push(light);
 }
 return (p,dark)=>{
   if(dark<.361){
     for(let light of spots)light.intensity=0;
     return;
   }
   for(let rec of layout)rec.dist=rec.socket.distanceToSquared(p);
   layout.sort((x,y)=>x.dist-y.dist);
   const next=Math.min(4450,layout[4].dist);
   for(let i=0;i<4;i++){
     let light=spots[i],datum=layout[i],fall=1.-T.MathUtils.smoothstep(datum.dist,.643*next,next);
     light.position.copy(datum.socket);
     light.target.position.copy(datum.target);
     light.color.copy(datum.tone);
     light.intensity=(dark<.72?91.:594.)*fall;
   }
 };
}

