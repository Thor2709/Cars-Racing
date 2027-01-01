// Driver's eye in metres in the coordinate frame of the sprung body.
// Film models use the centre of the pair of eyes just ahead of the windscreen.
import * as T from "three";
const front=[.913,1.085,1.106,.97,.749,.801,.919,.716];
const height=[.982,1.228,1.177,1.318,1.221,1.102,1.306,1.13];
const {clamp}=T.MathUtils;
const vec=a=>new T.Vector3().fromArray(a);
export function controls(body,id) {
 const rig=body.userData.rig,c=rig?.cockpit;
 if(!c){
    const y=Math.max(rig?.gaze?.[1]||0,height[id]||1.17);
    return {point:new T.Vector3(0,y,-(front[id]||.935)),interior:false};
 }
 const point=vec(c.eye),steer=vec(c.steeringAxis).normalize(),axis=vec(c.needleAxis).normalize();
 const steering=body.getObjectByName("Steering"),
       speed=body.getObjectByName("SpeedHand"),
       tach=body.getObjectByName("TachHand");
 if(!(steering&&speed&&tach))throw Error("Incomplete controls for car "+id);
 const surfaces=[],mat=new Set();
 body.traverse(o=>{
   if(!o.isMesh)return;
   const name=o.material.name;
   if(name==="Glass"||name==="Privacy")surfaces.push(o);
   if(["Needle","Ivory","Gauges","Halo"].includes(name))mat.add(o.material);
 });
 const factor=c.speed[2]==="MPH"?3600/1609.344:3.6;
 const angle=(v,m)=>-m[1]*clamp(v/m[0],0,1);
 let inside=null;
 function update(inner,rack,ms,rpm,dark){
   if(inside!==inner){
     // Exterior glass includes the reflected sky and is double sided for
     // the studio cameras. From the seat the tint would be applied twice.
     for(const panel of surfaces)panel.visible=!inner;
     inside=inner;
   }
   steering.quaternion.setFromAxisAngle(steer,-rack*c.ratio);
   speed.quaternion.setFromAxisAngle(axis,angle(ms*factor,c.speed));
   tach.quaternion.setFromAxisAngle(axis,angle(rpm,c.tach));
   for(const m of mat){
      m.emissiveIntensity=m.name==="Gauges"?(id>=13?.46:.20)+.74*dark:
       m.name==="Halo"?.11+.55*dark:.16+.77*dark;
   }
 }
 return {point,interior:true,update,steering,speed,tach};
}
