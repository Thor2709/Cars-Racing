// Camera motion is fed by the car and contact patch telemetry only.
// The surveyed ground and guardrail constrain the boom, never the steering.
import * as T from "three";

const V=T.Vector3,{clamp,damp,smoothstep,lerp,degToRad,radToDeg}=T.MathUtils;
const up=new V(0,1,0),unit=new V(),axis=new V(),binormal=new V(),centre=new V(),focus=new V(),eye=new V(),forward=new V(),reverse=new V(),u=new V(),offset=new V();
const deck=[1.06,1.52,1.29,1.38,1.12,1.04,1.35,1.08,1.01,1.01,1.12,1.08,1.01,.99,1.16];
const nose=[2.35,2.02,2.21,2.3,2.31,2.24,2.32,2.43,2.04,2.05,2.12,2.31,2.17,2.25,2.44];
export const angles=["Chase","Close","Bonnet","Bumper","Front","Aerial","Driver"];
// Exact step of a critically damped spring, stable across refresh rates.
class Spring{
 constructor(){this.y=0;this.v=0;}
 update(target,w,dt,reset){
   if(reset){this.y=target;this.v=0;return target;}
   const e=Math.exp(-w*dt),x=this.y-target,m=this.v+w*x;
   this.y=target+(x+m*dt)*e;this.v=(this.v-w*m*dt)*e;
   return this.y;
 }
}
export function chase(w){
 const roof=new V(),head=new V();
 let first=true,previous=-1,lookBack=false,nearWall=1,orbitAngle=0;
 const heading=new V(),horizon=new V(),old=new V();
 const surge=new Spring(),roll=new Spring(),turn=new Spring(),pitch=new Spring(),surface=new Spring(),height=new Spring(),fov=new Spring();
 function pose(camera,s,f,id,mode,dt,conf,back=false,orbit=0,car=null){
   const v=Math.abs(s[2]),fast=smoothstep(v,13.,76.),side=s[3],yaw=s[5];
   const close=mode===1,seated=mode===6,low=mode===2||mode===3||seated,front=mode===4;
   const dtSafe=clamp(dt||0,0,.115);
   centre.copy(f.at(s[1],.01));
   const reset=first||mode!==previous||lookBack!==back||centre.distanceToSquared(old)>22*22;
   first=false;previous=mode;lookBack=back;old.copy(centre);
   const phi=s[4],c=Math.cos(phi),m=Math.sin(phi);
   axis.copy(f.f).multiplyScalar(c).addScaledVector(f.r,m).normalize();
   binormal.copy(f.r).multiplyScalar(c).addScaledVector(f.f,-m).normalize();
   const lon=surge.update(clamp(s[7]/10.,-1.36,1.1),9.7,dtSafe,reset);
   const g=roll.update(clamp(s[8]/10.,-1.45,1.45),10.,dtSafe,reset);
   const r=turn.update(clamp(yaw,-1.,1.),13.,dtSafe,reset);
   const tilt=pitch.update(clamp(s[10],-.071,.071),11.,dtSafe,reset);
   const jounce=surface.update(clamp(s[11],-.05,.05),15,dtSafe,reset);
   const inertia=conf.motion/100;
   const spring=conf.damping/100;
   // The pursuit camera blends travel direction with the body's attitude.
   // No sample along the centreline is used to aim it.
   const slip=clamp(Math.atan2(side,Math.max(v,5.)),-.50,.50);
   unit.copy(axis).addScaledVector(binormal,slip*.41).normalize();
   if(reset||low||unit.dot(heading)<.3)heading.copy(unit);
   else heading.lerp(unit,1-Math.exp(-dtSafe*lerp(23,6,spring))).normalize();
   if(reset)horizon.copy(f.u);
   else horizon.lerp(f.u,1-Math.exp(-dtSafe*(low?19:10))).normalize();
   orbitAngle=reset?orbit:damp(orbitAngle,orbit,11.,dtSafe);
   if(low)forward.copy(axis);else forward.copy(heading);
   if(back)forward.negate();
   else if(!low&&Math.abs(orbitAngle)>.001)forward.applyAxisAngle(f.u,-orbitAngle);
   reverse.copy(forward).negate();
   u.copy(up).lerp(horizon,conf.bank/100).normalize();
   let requested=conf.fov+(conf.dynamic?fast*10.5:0);
   if(seated&&!back){
      // The camera, cluster and steering all follow the sprung body. Aim
      // from the car's own frame, never along a preview of the racing line.
      const pilot=car?.seat;
      if(pilot){
        const M=car.body.matrixWorld;
        eye.copy(pilot.point).applyMatrix4(M);
        head.set(0,0,-1).transformDirection(M);
        roof.set(0,1,0).transformDirection(M);
      }else{
        eye.copy(centre).addScaledVector(f.u,1.15);
        head.copy(axis);roof.copy(f.u);
      }
      eye.addScaledVector(binormal,-.016*g*inertia)
         .addScaledVector(axis,-.019*lon*inertia)
         .addScaledVector(roof,(conf.seatHeight||0)*.01);
      if(pilot?.interior)eye.addScaledVector(axis,(conf.seatDepth||0)*.01);
      forward.copy(head).lerp(axis,.45*(1.-inertia)).normalize();
      forward.applyAxisAngle(roof,-clamp(orbitAngle,-1.,1.)*(pilot?.interior?1.22:.61));
      u.lerp(roof,.86).normalize();
      const dip=pilot?.interior?(id===13?.071:id===12?.098:.121):.071;
      focus.copy(eye).addScaledVector(forward,18.)
        .addScaledVector(roof,-18.*dip-inertia*.17*lon);
      requested=conf.fov+4+(conf.dynamic?fast*4.5:0);
   }else if(low&&!back){
      const bonnet=mode===2;
      const cameraH=bonnet?deck[id]-.64*jounce+.51*tilt:.475;
      const longitudinal=bonnet?Math.min(nose[id]-0.45,id===3?1.64:1.12):nose[id]+.38;
      eye.copy(centre).addScaledVector(axis,longitudinal).addScaledVector(f.u,cameraH+.025*inertia);
      focus.copy(eye).addScaledVector(forward,19).addScaledVector(f.u,-.67+inertia*(tilt*6.2-.14*lon));
      u.lerp(f.u,bonnet?.69:.44).addScaledVector(binormal,-inertia*.23*s[9]).normalize();
      requested+=bonnet?4:7;
   }else if(mode===5&&!back){
      eye.copy(centre).addScaledVector(reverse,13.65).addScaledVector(up,16.4);
      focus.copy(centre).addScaledVector(forward,8.1);
      requested-=9.;
   }else{
      const sign=front&&!back?-1:1;
      const chaseScale=close?.776:1.;
      const radius=(conf.distance/100)*chaseScale;
      const boom=(6.73+(nose[id]-2.25)*.66+fast*.68+.31*lon*inertia)*radius;
      const extra=id===2?.6:id===1?.34:id===3?.13:0;
      const lift=(close?1.93:2.5)+extra+.13*fast+conf.lift/100-.09*lon*inertia;
      offset.copy(reverse).multiplyScalar(sign*boom).addScaledVector(binormal,-inertia*.22*g);
      // Sample the ground behind or beside the car to stop the camera
      // clipping through rails or descending into the banking.
      const land=s[0]+offset.dot(f.f)/(Math.max(.62,1.-s[1]*f.k));
      const lane=s[1]+offset.dot(f.r);
      const wall=w.rail(land,lane)-.42;
      const shift=Math.abs(lane-s[1]);
      const factor=shift>.05&&wall>1.&&Math.abs(lane)>wall?
        clamp((wall-Math.sign(lane)*s[1])/shift,.44,1.):1.;
      nearWall=reset?factor:Math.min(factor,damp(nearWall,factor,4.5,dtSafe));
      eye.copy(centre).addScaledVector(offset,nearWall).addScaledVector(u,lift+.66*(1.-nearWall));
      const z=w.level(land,lane);
      const bump=height.update(clamp(z+1.14-eye.y,0,2.1),18.,dtSafe,reset);
      eye.y+=bump;
      const look=(front||back)?1.42:3.15+2.75*fast;
      focus.copy(centre).addScaledVector(forward,sign*look)
           .addScaledVector(binormal,back?0:inertia*(.15*g+.77*r))
           .addScaledVector(f.u,.945+extra*.4+inertia*(.042*lon-.32*jounce+.58*tilt));
      requested+=6.*(1.-nearWall);
   }
   camera.position.copy(eye);camera.up.copy(u);camera.lookAt(focus);
   // A consistent vertical field on wide displays. On phones maintain
   // enough horizontal field to see both edges of the car.
   const base=fov.update(requested,7.,dtSafe,reset);
   const floor=radToDeg(2*Math.atan(Math.tan(degToRad(42)/2)/camera.aspect));
   camera.fov=clamp(Math.max(floor,base),36,104);
 }
 return {pose,reset(){first=true;}};
}
