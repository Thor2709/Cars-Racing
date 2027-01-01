import * as T from "three";
// Generated from the very same cross-sections as the four tyre samples.
// The texture is owned by the running car setup. No network dependency.
export const wetRoad={value:0},filmField={value:null};
export const conditions=[
  ["Dry",0,32,20],["Damp",.5,21,16],["Wet",1,15,13]
];
export function applySurface(w,prefs){
 const [name,wet,road,air]=conditions[prefs.surface]||conditions[0];
 const button=document.getElementById("surface");
 button.dataset.wet=String(wet>0);
 button.textContent=name;
 button.title=name+" asphalt   ·   "+road+"°C road   ·   "+air+"°C air   ·   Change with B";
 button.setAttribute("aria-label","Track surface, "+name+". Cycle conditions");
 w.track_conditions(wet,road,air);
 w.pressure_setup(prefs.frontKpa,prefs.rearKpa);
 if(!filmField.value){
  const tw=w.water_pitch();
  const tex=new T.DataTexture(new Uint8Array(tw*4096),tw,4096,T.RedFormat);
  tex.name="Zandvoort water depth (0–2 mm)";
  tex.minFilter=tex.magFilter=T.LinearFilter;
  tex.wrapT=T.RepeatWrapping;
  tex.unpackAlignment=1;
  tex.needsUpdate=true;
  filmField.value=tex;
 }
 if(wet!==wetRoad.value){
  const map=filmField.value;
  // Copy the data out of the WASM memory. A memory growth cannot orphan it.
  map.image.data.set(new Uint8Array(w.memory.buffer,w.water_map(),map.image.data.length));
  map.needsUpdate=true;
  wetRoad.value=wet;
 }
}
