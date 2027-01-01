import {conditions} from "./surface";
import {modes} from "./lamps";
import {angles} from "./chase";

const $=id=>document.getElementById(id);
const key="apex-setup-4";
const saved=()=>{try{return JSON.parse(localStorage.getItem(key))||{}}catch{return {}}};
const n=(x,lo,hi)=>Math.max(lo,Math.min(x,hi));
const buttons=(title,items,def=0,desc)=>({title,items,def,desc});
const range=(title,def,min,max,step=1,unit="%",desc)=>({title,def,min,max,step,unit,desc});
const toggle=(title,def,desc)=>({title,def,desc});
export const wheelPages=["Load","Pressure","Brakes","Grip","Travel","Tread","Water","Braking","Energy","Asphalt","Dampers","Airflow","Tread heat","Rim and gas","Road heat"];
const race={
 laps:range("Race distance",1,1,72,1," laps","One to 72 laps. The grid starts behind the timing line."),
 strength:buttons("Opponent pace",["Rookie","Club","Pro","Expert"],1,"Changing the pace affects your opponents only."),
 time:buttons("Time of day",["Midday","Sunset","Night","Dawn"],0,"Press T to cycle. Sunset gives warm golden-hour light. The sky viewer opens with N from the grid."),
 wind:buttons("Wind",["Calm","Westerly","Gusts","Easterly"],0,"Westerly and easterly blow at 5 m/s. Gusts move in from the southwest. Each car feels the wind along its own path. Press Y for Airflow. Yaw is the angle of incoming air. Lift or load is the total vertical force. F shows the front axle."),
 surface:buttons("Track surface",conditions.map(q=>q[0]),0,"B cycles the surface on the grid. Damp and wet asphalt also lower the road and air temperatures. Light is set independently."),
 lamps:buttons("Headlights",modes,0,"Press L to switch. Automatic uses low beam at sunset, night and dawn."),
 fog:toggle("Front fog lamps",false,"With low beam on the 944, 930, 1977 Vantage and BMW."),
 hints:toggle("Brake hints",true,"Shows a suggested entry speed. Steering stays manual."),
 imperial:toggle("Show mph",false),
 map:toggle("Track map",true),
 splits:toggle("Live splits",true),
 telemetry:toggle("Live telemetry",false,"Press Y while driving to turn the data panel on, cycle views and hide it."),
 channel:buttons("Live data",wheelPages,0,"Change with Y or the heading. Braking shows torque capacity and clamp force. Energy shows elastic energy and tyre loss. Asphalt shows surface temperature and water removed. Dampers shows oil temperature and shaft speed in metres per second. Tread heat shows the centre, then left and right edges. Rim and gas shows the rim above the gas. Road heat shows transfer into the ground, then the local surface temperature."),
};
const drive={
 steering:range("Steering sensitivity",100,50,160,5,"%","Set the amount of lock available at speed."),
 response:range("Steering response",100,50,180,5,"%","Higher values turn the wheels faster."),
 speedFilter:range("Speed sensitivity",100,0,150,5,"%","At zero you get full steering lock at all speeds."),
 touch:buttons("Touch steering",["Slide","Arrows"],0,"On a touchscreen, drag horizontally or hold the arrows."),
 dead:range("Stick dead zone",10,0,35),
 brakes:range("Brake pressure",100,50,125,5),
 preparation:buttons("Starting tyres",["Warm","Cold","Overheated"],0,"Your car only. Warm starts at 69°C, cold follows the air temperature and overheated starts at 112°C. The brakes stay the same. Press Y for tread heat."),
 startingWear:range("Starting wear",0,0,100,5,"%","Your car only. 0% uses new tyres. 100% leaves 1.6 mm of tread. Wear changes water clearance, response and thermal capacity."),
 frontKpa:range("Front pressure",0,-30,30,1," kPa","Cold gauge pressure at 20°C. The slider adjusts this car’s reference value. Air inside the tyre warms as you drive."),
 fourC:buttons("Volvo Four-C",["Comfort","Sport","Advanced"],1,"V70 R only. Changes the simulated damper valves. Comfort favours body isolation. Advanced favours body control."),
 rearKpa:range("Rear pressure",0,-30,30,1," kPa","The setting applies to both rear tyres. Each corner heats independently."),
 bias:range("Brake bias",0,-10,10,1," pts","Positive values move braking effort to the front."),
 abs:toggle("ABS",true,"Reduces pressure as a wheel approaches lock-up."),
 tc:toggle("Traction control",true,"Limits wheelspin under power."),
 esp:toggle("Stability control",true,"Individual brake intervention during a slide."),
};
const camera={
 angle:buttons("Starting camera",angles,0,"Driver looks out from the seat or the character’s eyes. Use C to cycle."),
 seatHeight:range("Driver eye height",0,-4,4,1," cm","Adjust the Driver view above or below its neutral height."),
 seatDepth:range("Driver seat position",0,-3,7,1," cm","Move the road-car camera forward to see more of the windscreen."),
 fov:range("Vertical field of view",55,40,82,1,"°"),
 distance:range("Follow distance",100,78,145,1,"%"),
 lift:range("Camera height",0,-62,105,1," cm"),
 damping:range("Follow smoothing",58,0,100,1,"%"),
 bank:range("Follow track banking",54,0,100,1,"%","Zero keeps the horizon level on banked corners."),
 motion:range("Body motion",47,0,100,1,"%","Movement under braking, load transfer and bumps."),
 dynamic:toggle("Widen view at speed",true),
};
const display={
 quality:buttons("Graphics",["Adaptive","Fine","Fast"],0,"Adaptive changes the render scale and effects to protect frame rate."),
 render:range("Maximum render scale",100,50,125,5),
 rate:buttons("Target frame rate",["30","45","60"],2),
 fps:toggle("Frame counter",false),
 audio:toggle("Engine and tyres",false),
 volume:range("Master volume",44,0,100),
 motor:range("Your engine",96,0,100),
 tyres:range("Tyres and suspension",90,0,100),
 rivals:range("Other engines",61,0,100),
};
const panels=[race,drive,camera,display],titles=["Race","Driving","Camera","Display & audio"];
export const pace=[.79,.92,1.,1.025];
export function setup(w, handlers){
 const box=$("settings"),list=$("prefBody"),tabs=$("prefTabs");
 const all={...race,...drive,...camera,...display};
 const prefs={},bindings=new Map();
 let page=0;
 const defaults=saved();
 for(const [name,o] of Object.entries(all)){
   const v=defaults[name];
   prefs[name]=o.def;
   if(name==="audio")continue;
   if(typeof o.def==="boolean"?typeof v==="boolean":Number.isInteger(v)&&(o.items?o.items[v]!==undefined:v>=o.min&&v<=o.max))prefs[name]=v;
 }
 function engine(){
   const p=prefs;
   w.wind_mode(p.wind);
   w.chassis_mode(p.fourC);
   w.controls(p.steering/100,p.response/100,p.speedFilter/100,p.brakes/100,p.bias/100,+p.abs+2*p.tc+4*p.esp);
 }
 function update(){
    const x=prefs.laps,tag=x===1?"1 lap":x+" laps";
    $("lapText").textContent=tag;
    $("laps").textContent=String(x).padStart(2,"0");
    $("lapMinus").disabled=x<=1;
    $("lapPlus").disabled=x>=72;
    $("level").textContent=race.strength.items[prefs.strength];
    $("km").textContent=(4.259*x).toFixed(3)+" km";
    $("steerPad").hidden=prefs.touch!==0;
    for(const name of ["ArrowLeft","ArrowRight"])document.querySelector('[data-k="'+name+'"]').hidden=prefs.touch===0;
    $("speedUnit").textContent=prefs.imperial?"mph":"km/h";
    $("map").hidden=!prefs.map;
    $("carTelemetry").hidden=!prefs.telemetry;
    $("wheelPage").textContent=wheelPages[prefs.channel];
    $("fps").hidden=!prefs.fps;
    $("graphics").textContent=["Adaptive","Fine","Fast"][prefs.quality];
    $("graphics").title="Graphics · "+display.quality.items[prefs.quality]+" (G)";
    for(const [name,fn] of bindings)fn(prefs[name]);
 }
 function set(name,val,notify=true){
   const def=all[name];if(!def)return;
   if(def.items)val=n(Math.round(val),0,def.items.length-1);
   else if(def.min!=null)val=n(Math.round(val),def.min,def.max);
   else val=Boolean(val);
   if(name==="channel"&&notify&&document.activeElement?.id==="opt-channel")prefs.telemetry=true;
   prefs[name]=val;engine();
   try{localStorage.setItem(key,JSON.stringify(prefs));$("settingsSaved").textContent="Saved on this device";}catch{$("settingsSaved").textContent="For this session";}
   if(notify)handlers.changed(name,val);
   update();
 }
 function changePage(i){
   page=i;
   [...tabs.children].forEach((el,j)=>el.setAttribute("aria-pressed",String(i===j)));
   bindings.clear();list.replaceChildren();
   for(const [name,s] of Object.entries(panels[i])){
     if(name==="fourC"&&handlers.vehicle()!==15)continue;
     const id="opt-"+name;
     const tile=document.createElement("div");
     const locked=handlers.racing()&&["laps","strength","surface","wind","frontKpa","rearKpa","preparation","startingWear"].includes(name);
     tile.className="setting"+(locked?" locked":"");
     const label=document.createElement("label");label.htmlFor=id;
     label.append(s.title);tile.append(label);
     if(s.desc||locked){
       let note=document.createElement("small");
       note.textContent=locked?"Change on the starting grid":s.desc;label.append(note);
     }
     let control;
     if(s.items){
       control=document.createElement("select");
       s.items.forEach((t,j)=>control.add(new Option(t,j)));
       control.onchange=()=>set(name,+control.value);
       bindings.set(name,v=>control.value=v);
       tile.append(control);
     }else if(s.min!=null){
       control=document.createElement("input");control.type="range";
       Object.assign(control,{min:s.min,max:s.max,step:s.step});
       const slot=document.createElement("div");slot.className="slider";
       const output=document.createElement("output");output.htmlFor.add(id);slot.append(control,output);tile.append(slot);
       control.oninput=()=>set(name,+control.value);
       bindings.set(name,v=>{
        control.value=v;
        const pressure=name==="frontKpa"||name==="rearKpa";
        const reference=pressure?w.reference_pressure(handlers.vehicle(),name==="frontKpa"?0:2):0;
        output.textContent=pressure?Math.round(reference+v)+" kPa":v===1&&name==="laps"?"1 lap":(s.min<0&&v>0?"+":"")+v+s.unit;
        control.style.setProperty("--fraction",((v-s.min)/(s.max-s.min)*100)+"%");
       });
     }else{
       control=document.createElement("input");control.type="checkbox";control.setAttribute('role','switch');
       control.onchange=()=>set(name,control.checked);tile.append(control);
       bindings.set(name,v=>control.checked=v);
     }
     control.id=id;control.disabled=locked;
     list.append(tile);
   }
   list.scrollTop=0;
   update();
 }
 titles.forEach((s,i)=>{
    const b=document.createElement("button");b.textContent=s;
    b.onclick=()=>changePage(i);tabs.append(b);
 });
 function show(i=page){
   if(!box.open){handlers.before();box.showModal();}
   changePage(i);
 }
 $("prefs").onclick=$("pausePrefs").onclick=()=>show();
 $("level").onclick=()=>show(0);
 $("lapPlus").onclick=()=>set("laps",prefs.laps+1);
 $("lapMinus").onclick=()=>set("laps",prefs.laps-1);
 $("laps").onclick=()=>show(0);
 $("closePrefs").onclick=()=>box.close();
 $("resetPage").onclick=()=>{
   for(const [name,s] of Object.entries(panels[page]))if($(("opt-"+name))&&!$(("opt-"+name)).disabled)set(name,s.def);
 };
 box.onclose=()=>{handlers.after();};
 box.onclick=e=>{
    let rect=box.getBoundingClientRect();
    if(e.target===box&&(e.clientX<rect.left||e.clientY<rect.top||e.clientX>rect.right||e.clientY>rect.bottom))box.close();
 };
 engine();update();
 return {prefs,set,show,update,get open(){return box.open}};
}
