import * as T from "three";
// Generated from the very same cross-sections as the four tyre samples.
// The texture is owned by the running car setup. No network dependency.
export const wetRoad={value:0},filmField={value:null};
export const conditions=[
  ["Dry",0,32,20],["Damp",.5,21,16],["Wet",1,15,13]
];
let last=-1;
export function updateSurface(w,force=false){
 const now=w.surface_epoch();
 const map=filmField.value;
 if(!force&&now>=last&&now-last<8)return;
 if(!map)return;
 const pos=w.surface_map();
 map.image.data.set(new Uint8Array(w.memory.buffer,pos,map.image.data.length));
 map.needsUpdate=true;
 last=now;
}
export function applySurface(w,prefs){
 const [name,wet,road,air]=conditions[prefs.surface]||conditions[0];
 const button=document.getElementById("surface");
 button.dataset.wet=String(wet>0);
 button.textContent=name;
 button.title=name+" asphalt   ·   "+road+"°C road   ·   "+air+"°C air   ·   Change with B";
 button.setAttribute("aria-label","Track surface, "+name+". Cycle conditions");
 w.track_conditions(wet,road,air);
 w.pressure_setup(prefs.frontKpa,prefs.rearKpa);
 w.tyre_preparation(prefs.preparation||0,(prefs.startingWear||0)/100);
 if(!filmField.value){
  const tw=w.water_pitch();
  if(w.water_range_mm()!==4)throw Error("Incompatible water map");
  const tex=new T.DataTexture(new Uint8Array(4*tw*4096),tw,4096,T.RGBAFormat);
  tex.name="Zandvoort · Water, deposited rubber, grit and road heat";
  tex.minFilter=tex.magFilter=T.LinearFilter;
  tex.wrapT=T.RepeatWrapping;
  tex.unpackAlignment=1;
  tex.needsUpdate=true;
  filmField.value=tex;
 }
 wetRoad.value=wet;
 updateSurface(w,true);
}
