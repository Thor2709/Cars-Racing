import * as T from 'three';
import {astronomy as sky} from './nightsky';
const dom=id=>document.getElementById(id);
const {clamp,degToRad:rad,radToDeg:deg}=T.MathUtils;
const winter=[-.716,.367,.59];
const destinations=[
 ['Circuit','Zandvoort at night',winter,71,'18 Dec 2026   •   23:00 CET   •   NASA SVS and ESA Gaia'],
 ['Moon','Waxing gibbous',sky.moon.direction,.886,'NASA LRO   •   67% illuminated   •   376,338 km'],
 ...sky.deep.map(o=>[o.id,o.label,o.direction,o.field*1.38,(o.id==="M31"?"GALEX ultraviolet":"NASA / ESA Hubble")+"   •   "+o.credit.replace(/^NASA, ESA, /,'')]),
 ['North','Northern sky',sky.basis[2],78,'North celestial pole   •   XHIP and ESA Gaia'],
 ['Milky Way','The winter Milky Way',new T.Vector3().fromArray(sky.basis[2]).multiplyScalar(.755).addScaledVector(new T.Vector3().fromArray(sky.basis[1]),.655).normalize().toArray(),67,'NASA Scientific Visualization Studio   •   Gaia DR2']
];
export function stargaze(refresh,getHour,setHour){
 const q={open:false,hidden:false,preset:0},up=new T.Vector3(0,1,0);
 const root=dom('lookout'),links=dom('destinations'),surface=dom('scene');
 let heading=0,elevation=0,field=1,prior=0,focus;
 const pointers=new Map(),view=new T.Vector3();
 const refreshHUD=()=>{
   const az=((deg(heading)-.6698)%360+360)%360;
   dom("bearing").textContent=az.toFixed(1)+'° AZ     '+deg(elevation).toFixed(1)+'° ALT     '+field.toFixed(field<2?2:1)+'° FOV';
   dom('skyIn').disabled=field<=.07;dom('skyOut').disabled=field>=98;
   refresh();
 };
 function aim(){
   let [,label,dir,f,caption]=destinations[q.preset];
   heading=Math.atan2(dir[0],-dir[2]);elevation=Math.asin(dir[1]/Math.hypot(...dir));
   field=f*(f<3&&innerWidth<innerHeight?Math.min(innerHeight/innerWidth*1.2,3.6):1.);
   dom('opticName').textContent=label;dom('opticNote').textContent=caption;
   [...links.children].forEach((b,i)=>b.setAttribute("aria-pressed",i===q.preset?'true':'false'));
   refreshHUD();
 }
 q.select=i=>{q.preset=(i+destinations.length)%destinations.length;aim()};
 destinations.forEach(([title],i)=>{
   let el=document.createElement('button');el.textContent=title;el.onclick=()=>q.select(i);links.append(el);
 });
 function zoom(factor){
   field=clamp(field*factor,.07,98);refreshHUD();
 }
 q.enter=()=>{
   if(q.open)return;
   prior=getHour();setHour(2);q.open=true;q.hidden=false;
   focus=document.activeElement;root.hidden=false;dom('menu').hidden=true;
   surface.style.cursor='grab';dom('closeSky').focus({preventScroll:true});q.select(0);
 };
 q.leave=()=>{
   if(!q.open)return;
   pointers.clear();q.open=q.hidden=false;setHour(prior);
   root.hidden=true;dom('smallSky').hidden=true;dom('menu').hidden=false;surface.style.cursor='';
   focus?.focus?.({preventScroll:true});refresh();
 };
 q.toggle=()=>{q.hidden=root.hidden=!q.hidden;dom('smallSky').hidden=!q.hidden;refresh()};
 dom('smallSky').onclick=q.toggle;
 dom('skyIn').onclick=()=>zoom(.625);
 dom('skyOut').onclick=()=>zoom(1.6);
 dom('centreSky').onclick=aim;dom('hideSky').onclick=q.toggle;dom('closeSky').onclick=q.leave;
 q.key=(k,event)=>{
   if((k==="Space"||k==="Enter")&&document.activeElement.tagName==='BUTTON'){document.activeElement.click();return}
   if(k==="ArrowRight"||k==="ArrowLeft")q.select(q.preset+(k==="ArrowRight"?1:-1));
   if(k==="Equal"||k==="ArrowUp")zoom(.625);
   if(k==="Minus"||k==="ArrowDown")zoom(1.6);
   if(k==="KeyH")q.toggle();
   if(k==="KeyR")aim();
   if(k==="Escape"||k==="KeyN")q.leave();
   if(k!=="Tab"&&!event.ctrlKey&&!event.metaKey)event.preventDefault();
 };
 surface.addEventListener("pointerdown",e=>{
   if(!q.open)return;
   surface.setPointerCapture(e.pointerId);
   pointers.set(e.pointerId,[e.clientX,e.clientY]);surface.style.cursor='grabbing';
 });
 surface.addEventListener("pointermove",e=>{
   if(!q.open||!pointers.has(e.pointerId))return;
   const [x,y]=pointers.get(e.pointerId);
   pointers.set(e.pointerId,[e.clientX,e.clientY]);
   if(pointers.size===2){
      const [,p]=Array.from(pointers.entries()).find(([id])=>id!==e.pointerId);
      const r=Math.hypot(x-p[0],y-p[1]),s=Math.hypot(e.clientX-p[0],e.clientY-p[1]);
      if(Math.min(r,s)>6)zoom(r/s);
      return;
   }
   const rate=2*Math.tan(rad(field)*.5)/innerHeight;
   heading-=(e.clientX-x)*rate/Math.max(.011,Math.cos(elevation));
   elevation=clamp(elevation+(e.clientY-y)*rate,rad(-16),rad(89.95));
   refreshHUD();
 });
 for(const type of ['lostpointercapture','pointerup','pointercancel'])surface.addEventListener(type,e=>{
  if(!q.open)return;
  pointers.delete(e.pointerId);if(!pointers.size)surface.style.cursor='grab';
 });
 surface.addEventListener("wheel",e=>{
   if(!q.open)return;
   e.preventDefault();zoom(Math.exp(clamp(e.deltaY*(e.deltaMode===1?.038:.00186),-.54,.54)));
 },{passive:false});
 q.pose=(cam,frame)=>{
  cam.clearViewOffset();cam.up.copy(up);cam.fov=field;
  cam.position.copy(frame.at(1.2,4.7,0));
  const ce=Math.cos(elevation);
  view.set(ce*Math.sin(heading),Math.sin(elevation),-ce*Math.cos(heading)).add(cam.position);
  cam.lookAt(view);cam.updateProjectionMatrix();
 };
 return q;
}
