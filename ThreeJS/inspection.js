import {indicator} from "./lamps";
import * as T from 'three';
const $=id=>document.getElementById(id),clamp=T.MathUtils.clamp;
const detail=[
 [-.35,.413,2.04,2.61,.106,3.24],
 [0,1.107,1.51,3.05,.09,4.01],
 [.38,2.16,1.22,2.49,.127,5.24],
 [1.23,.54,-.142,1.98,.1,3.2],
 [-.892,.734,.645,-1.16,.078,4.36],
 [.6,.684,-1.86,.391,.121,2.76],
 [0,.719,-2.42,.193,.069,3.46],
 [.91,.817,-.096,1.32,.045,5.11],
 [.533,.627,-1.83,.491,.243,2.63],
 [.261,.864,1.797,2.54,.252,3.48],
 [.79,.382,-1.203,1.136,.111,2.41],
 [.15,.692,-1.97,.367,.268,3.63],
 [.796,.534,-.83,1.337,.124,3.28],
 [.713,.691,1.395,2.157,.279,3.87],
 [.643,.673,-2.21,.546,.171,3.57],
 [.509,.607,-2.148,.45,.148,3.01],
 [.646,.652,-2.039,.51,.16,3.35]
];
const heights=[.712,1.03,1.26,.844,.772,.705,.803,.918,.663,.681,.733,.73,.684,.681,.743,.754,.764];
const orbit=[8.57,8.28,9.58,9.01,8.47,8.16,8.6,8.97,8.32,8.01,8.52,9.08,8.18,8.65,9.33,9.04,9.36];
export function inspection(refresh,switchTo,remember=()=>{}){
 const s={wear:0,open:false,hidden:false,drag:false,lid:0,travel:0,wardrobe:0,expression:0,demo:0,lights:-1,preset:0,angle:.73,elevation:.116,zoom:1,target:new T.Vector3(),id:0};
 const pointers=new Map();
 const hit=el=>!el.closest("button,input,summary,details,footer,header,#overlay,#hud,#load");
 const show=()=>{
   if($("hud").hidden)$("menu").hidden=s.open;
   $("viewer").hidden=!s.open||s.hidden;
   $("reveal").hidden=!(s.hidden&&s.open);
   $("finish").textContent=["Clean","Race wear","Gravel"][s.wear];
   $("finish").setAttribute("aria-pressed",s.wear?"true":"false");
   $("engine").textContent=s.demo===1?"Revving":s.demo===2?"Braking":s.demo===3?"Reverse":"Idle";
   $("engine").setAttribute("aria-pressed",String(s.demo!==0));
   $("expression").hidden=s.id>=8;
   document.querySelector('[data-view="3"]').textContent=s.id>=8?'Nose':'Face';
   $("expression").textContent=['Auto face','Neutral','Focus','Smile','Blink'][s.expression];
   $("deck").hidden=s.id!==5;
   $("deck").textContent=s.lid?"Spoiler up":"Spoiler down";
   $("deck").setAttribute('aria-pressed',String(!!s.lid));
   $("wardrobe").hidden=s.id!==6;
   $("wardrobe").textContent=['Whitewalls','Red wheels','Hornet 51','Pit chief'][s.wardrobe];
   $("circuit").textContent=indicator[s.lights+1];
   $("panelName").textContent=$("name").textContent;
   $("scene").style.cursor=s.open?"grab":"";
   refresh();
 };
 function set(preset=0){
   let id=s.id;
   s.preset=preset;
   const [x,y,z,angle,elev,dist]=detail[id];
   s.target.set(0,heights[id],0);s.angle=.703;s.elevation=.123;s.zoom=1;s.base=orbit[id];
   if(preset===1){ s.angle=id===3?2.13:2.61;s.elevation=.143;s.base*=id<=3?1.26:1.04;s.target.z=id<3?.76:0; }
   if(preset===2){ s.target.set(x,y,z);s.angle=angle;s.elevation=elev;s.base=dist; }
   if(preset===3){ s.target.y=[.702,.944,.91,.951,.812,.783,.912,.841,.624,.64,.646,.609,.63,.632,.665][id];s.target.z=-1.14;s.angle=id===3?.342:.061;s.base=[4.59,4.54,4.71,5.01,4.88,4.55,5.09,5.04,4.67,4.64,4.76,5.27,4.87,5.23,5.36][id];s.elevation=.088; }
   if(preset===4){s.angle=1.57;s.elevation=1.569;s.base=9.71;}
   if(preset===5){s.angle=1.57;s.elevation=.04;s.base=[8.21,7.67,8.46,8.85,8.43,7.67,9.36,9.43,8.42,8.39,8.92,9.21,8.33,8.68,9.86][id];}
   document.querySelectorAll('[data-view]').forEach(el=>el.setAttribute("aria-pressed",String(+el.dataset.view===s.preset)));
   show();
 }
 s.commit=id=>{s.id=id;s.demo=0;set();};
 s.enter=()=>{s.open=true;s.hidden=false;set();};
 s.leave=()=>{s.open=false;s.hidden=false;s.demo=0;set();};
 s.pose=(cam,frame,id,aspect,lane=0)=>{
   const narrow=aspect<1.;
   const v=s.target;
   // Keep the optic between both rows of catch fencing. Open the lens smoothly
   // as the virtual boom reaches the pit wall so that framing remains consistent.
   const boom=s.base*s.zoom,rx=Math.sin(s.angle)*Math.cos(s.elevation),xz=lane+v.x;
   const space=rx>0?(6.09-xz)/Math.max(.0001,rx):(-10.37-xz)/Math.min(-.0001,rx);
   const d=Math.min(boom,Math.max(.2,space));
   const aim=frame.at(lane).addScaledVector(frame.r,v.x).addScaledVector(frame.u,v.y).addScaledVector(frame.f,-v.z);
   const ahead=Math.cos(s.angle)*Math.cos(s.elevation)*d;
   const lift=Math.max(.138-v.y,Math.sin(s.elevation)*d);
   cam.fov=2*Math.atan(Math.min(1.57,Math.max(.26,.399/aspect)*boom/d))*180/Math.PI;
   cam.up.copy(frame.u);
   cam.position.copy(aim).addScaledVector(frame.r,rx*d).addScaledVector(frame.f,ahead).addScaledVector(frame.u,lift);
   cam.lookAt(aim);
   if(!s.hidden)cam.setViewOffset(innerWidth,innerHeight,0,-innerHeight*(narrow?.035:.024),innerWidth,innerHeight);
 };
 s.effects=()=>{s.demo=(s.demo+1)%(s.id>=8?4:3);show();};
 $("deck").onclick=()=>{
   s.lid=1-s.lid;
   if(s.preset===0||s.preset===2||s.preset===3){
     s.target.set(.06,.813,1.964);s.base=2.43;s.angle=2.852;s.elevation=.264;s.zoom=1;
     s.preset=6;
     document.querySelectorAll('[data-view]').forEach(el=>el.setAttribute("aria-pressed","false"));
   }
   show();
 };
 s.slide=dt=>{
   const delta=s.lid-s.travel;
   if(!delta)return false;
   s.travel+=Math.sign(delta)*Math.min(Math.abs(delta),dt/(s.lid?1.26:1.54));
   if(Math.abs(s.lid-s.travel)<1e-6)s.travel=s.lid;
   return true;
 };
 $("finish").onclick=()=>{s.wear=(s.wear+1)%3;show()};
 $("wardrobe").onclick=()=>{s.wardrobe=(s.wardrobe+1)%4;show();};
 $("expression").onclick=()=>{s.expression=(s.expression+1)%5;show();};
 s.toggle=()=>{s.hidden=!s.hidden;show();};
 s.lamp=()=>{s.lights=(s.lights+2)%indicator.length-1;remember(s.lights);show();};
 document.querySelectorAll('[data-view]').forEach(el=>el.onclick=()=>set(+el.dataset.view));
 $("inspect").onclick=s.enter;
 $("back").onclick=s.leave;
 $("reveal").onclick=$("hide").onclick=s.toggle;
 $("engine").onclick=s.effects;
 $("circuit").onclick=s.lamp;
 $("prev").onclick=()=>switchTo(s.id-1);$("next").onclick=()=>switchTo(s.id+1);
 function zoom(f){s.zoom=clamp(s.zoom*f,.28,1.64);refresh();}
 $("in").onclick=()=>zoom(.84);$("out").onclick=()=>zoom(1.19);
 addEventListener("wheel",e=>{
   if(!s.open||!hit(e.target))return;
   e.preventDefault();zoom(Math.exp(clamp(e.deltaY,-128,128)*.0017));
 },{passive:false});
 addEventListener("pointerdown",e=>{
   if(!s.open||!hit(e.target))return;
   pointers.set(e.pointerId,[e.clientX,e.clientY]);s.drag=true;
   $("scene").setPointerCapture(e.pointerId);
   $("scene").style.cursor="grabbing";
 });
 addEventListener("pointermove",e=>{
   if(!s.open||!pointers.has(e.pointerId))return;
   const [x,y]=pointers.get(e.pointerId);pointers.set(e.pointerId,[e.clientX,e.clientY]);
   if(pointers.size>1){
     let [a,b]=Array.from(pointers.entries()).find(([id])=>id!==e.pointerId)[1];
     zoom(Math.hypot(a-x,b-y)/Math.max(1,Math.hypot(a-e.clientX,b-e.clientY)));
   }else if(e.shiftKey||e.buttons===2){
     const d=s.zoom*s.base*.00069;
     s.target.y=clamp(s.target.y+(e.clientY-y)*d,.12,2.93);
     s.target.x=clamp(s.target.x+(e.clientX-x)*Math.cos(s.angle)*d,-2,2);
     s.target.z=clamp(s.target.z+(e.clientX-x)*Math.sin(s.angle)*d,-3,3);
   }else{
     s.angle+=(e.clientX-x)*.009;
     s.elevation=clamp(s.elevation+(e.clientY-y)*.007,-.18,1.569);
   }
   refresh();
 });
 addEventListener("contextmenu",e=>{if(s.open)e.preventDefault()});
 function release(e){pointers.delete(e.pointerId);if(!pointers.size){s.drag=false;$("scene").style.cursor=s.open?"grab":"";}}
 for(let key of ['pointerup','pointercancel','lostpointercapture'])addEventListener(key,release);
 return s;
}
