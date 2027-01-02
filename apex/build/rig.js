import * as T from "three";
import {lampCover} from "./lenses";
import {headlight,roadLights} from "./lamps";
import {deposit} from "./scrub";
import {flame} from "./afterfire";
import {illuminate} from "./emitters";
import {brakeProxy} from './spill';
const clamp=T.MathUtils.clamp;
const color=(hex)=>new T.Color(hex);
const Vec=T.Vector3;
const neon=[0xd000ff,0x00ccff,0x15ff79,0xff7114,0xff4000,0xe4e7ff,0xffe8ca,0x47bcff];
const lamp=[0xc9dfff,0xa7d3ff,0xeafff9,0xffcf81,0xffffff,0xf4f6ff,0xffdd91,0xffffff,0xffd892,0xffd497,0xffc581,0xffda9b,0xfff8ee,0xe0f0ff,0xe2ecff,0xffedcf,0xf1f5ff];
const film=[0xbb16ff,0x226bff,0x63ff12,0xff721a];
const rake=[1.66,.463,1.45,.646,.904,1.16,.668,.857];

function circuit(mat,key,modify){
 mat.customProgramCacheKey=()=>key;
 mat.onBeforeCompile=modify;
}
function equalizer(mat,clock){
 circuit(mat,"speaker",s=>{
   s.uniforms.dial=clock;
   s.vertexShader="varying vec2 bars;\n"+s.vertexShader.replace("#include <begin_vertex>",`#include <begin_vertex>
   float cell=floor(uv.y*80.);
   bars=vec2(floor(cell/16.),(mod(cell,16.)+.5)/16.);`);
   s.fragmentShader="varying vec2 bars; uniform float dial;\n"+s.fragmentShader.replace("#include <emissivemap_fragment>",`#include <emissivemap_fragment>
   float j=bars.x;
   float h=.44+.114*cos(dial*7.-j*1.37)+.169*sin(dial*6.71+j*1.07)+.24*pow(.5+.5*cos(dial*13.57),3.)+.13*cos(dial*11.3+j);
   float lit=step(floor(bars.y*16.),floor(h*16.));
   totalEmissiveRadiance*=lit;
   diffuseColor.rgb*=.024+.976*lit;`);
 });
}
function gaze(mat,offset){
 circuit(mat,"portrait",s=>{
   s.uniforms.look=offset;
   s.vertexShader="uniform vec4 look;\n"+s.vertexShader.replace("#include <uv_vertex>",`#include <uv_vertex>
   vMapUv.x+=look.x+(vMapUv.y-.5)*look.y;
   vMapUv.y=.5+(vMapUv.y-.5)*look.z+look.w;`);
 });
}
// Clear lacquer over diffuse paint, with a second flake highlight visible at short range.
function metallic(mat,glow,id,residue){
 circuit(mat,"two-stage",s=>{
   s.uniforms.luminous=glow;
   s.vertexShader="varying vec3 pointLocal;\n"+s.vertexShader.replace("#include <project_vertex>","#include <project_vertex>\n pointLocal=position;");
   s.fragmentShader="varying vec3 pointLocal;\nuniform vec4 luminous;\n"+s.fragmentShader.replace("#include <aomap_fragment>",`#include <aomap_fragment>
     vec3 p=pointLocal;
     float fade=clamp(1.-length(fwidth(p))*212.,0.,1.);
     vec3 m=fract(floor(p*597.)*.1031);
     m+=dot(m,m.yzx+33.33);
     float grain=fract((m.x+m.y)*m.z);
     reflectedLight.directSpecular*=1.+fade*(grain-.5)*.237;
     reflectedLight.indirectSpecular*=1.+fade*(grain-.5)*.186;
     vec3 bounce=luminous.rgb*exp(-max(.03,p.y)*6.3);
     totalEmissiveRadiance+=bounce*(.057+diffuseColor.rgb*.46);
     float ledge=max(0.,.43-p.y)*smoothstep(1.51,2.,p.z);
     totalEmissiveRadiance+=luminous.rgb*ledge*luminous.w;
   `);
   deposit(s,id,residue);
 });
}

// Keep this view separate from the chassis stride. The engine owns the
// firing order and pulse envelope, and both preview and race sample it.
let headerPulses;
export function connectHeaders(w){
 if(typeof w.header_output!=="function")throw Error("Missing header cycle model");
 let sample;
 headerPulses=(phase,hz,flash)=>{
   const ptr=w.header_output(phase,hz,flash);
   if(!sample||sample.buffer!==w.memory.buffer)sample=new Float32Array(w.memory.buffer,ptr,8);
   return sample;
 };
}

export function install({body,id,wheels,root}){
 const rig=body.userData.rig;
 if(!rig?.jets || !rig?.lamps)throw Error("Please use the matching Apex Run masters");
 const lampColor=color(lamp[id]),jetColor=color(film[id]||0),trim=color(neon[id]||0);
 const residue={value:new T.Vector4(0,0,0,0)};
 const clock={value:0},offset={value:new T.Vector4(0,0,1,0)},glow={value:new T.Vector4()};
 const wiring=illuminate(body,id);
 const morphs=[],eyelids=new Set(),materials=new Map();
 root.traverse(o=>{
   if(!o.isMesh)return;
   if(o.morphTargetInfluences?.length>=2)morphs.push(o.morphTargetInfluences);
   const m=o.material;
   if(m.name==='Eyelid assembly')eyelids.add(o.morphTargetInfluences);
   if(!materials.has(m.name))materials.set(m.name,new Set());
   if(materials.get(m.name).has(m))return;
   materials.get(m.name).add(m);
   if(m.name==="Equalizer")equalizer(m,clock);
   if(m.name==="Gaze"){gaze(m,offset);m.roughness=.50;m.clearcoat=0;m.specularIntensity=.38;}
   if(m.name==="Pearl base and lacquer")metallic(m,glow,id,residue);
   if(id>=8)lampCover(m);
   wiring?.attach(m);
   if(m.transparent){m.depthWrite=false;m.forceSinglePass=true;}
 });
 // Ordinary road cars may carry exhaust positions for sound and thermal
 // effects. Only the four tuners have an afterfire shader and colour set.
 const flames=id<4?rig.jets.map((o,j)=>flame(body,id,j,o)):[];
 const lid=body.getObjectByName("Deck"),hinge=body.getObjectByName("Inlay");
 const air=body.getObjectByName("Butterflies"),pulley=body.getObjectByName("Blower_pulley");
 const pods=["PodL","PodR"].map(n=>body.getObjectByName(n)).filter(Boolean);
 let rise=-1,lastTime=-1;
 const light=(name,power)=>{ const set=materials.get(name);if(set)for(const mat of set)mat.emissiveIntensity=power; };
 const eye=new Vec(),amp=new T.Vector4();
 const driver={trim,lampColor,jetColor,rig,amp,full:false,reverse:false,fog:false};
 driver.update=(cam,t,dark,a,d,preview,demo,near,lights,expression=0,deployed=0,deposits,fog=false)=>{
    residue.value.fromArray(deposits);
    const brake=preview?(demo===2?1.:0):a[14];
    const gas=preview?(demo===1?.98:demo===2?.24:0):d[0];
    const flash=id>=4?0:preview?(demo===1?.94+.05*Math.sin(20*t):0):d[3];
    driver.full=lights===2;
    driver.reverse=id>=8&&(preview?demo===3:a[15]<0);
    let bulbs=headlight(id,lights,dark);
    if(pods.length){
      const open=+(bulbs>0);
      if(lastTime<0||lastTime>t||!near)rise=open;
      else rise+=clamp(open-rise, -Math.min(.24,(t-lastTime)/.58),Math.min(.24,(t-lastTime)/.51));
      lastTime=t;
      driver.moving=rise!==open;
      driver.raised=rise;
      for(const pod of pods){
        // The newer 951 carries its painted cover on the hinge. It
        // stays visible at both limits, closing the opening in the wing.
        pod.rotation.x=-(rig.podTravel??.931)*(1-rise*rise*(3.-2.*rise));
        pod.visible=!!rig.podTravel||rise>.004;
      }
      bulbs*=T.MathUtils.smoothstep(rise,.64,.991);
    }
    const strip=lights===0?0:.52+.48*dark;
    driver.fog=!!(fog&&bulbs&&!driver.full&&materials.has("Fog lamp"));
    const glowStop=id<8?brake:+(brake>.013);
    amp.set(id<3?strip:0,rig.lamps.length?bulbs:0,rig.stops.length?glowStop:0,flash);
    if(id>=8)roadLights(id,lights,dark,bulbs,brake,driver.reverse,driver.fog,light);
    else{
      light("Headlamps",bulbs*(2.8+4.3*dark)*(driver.full?1.39:1));
      light("Tail and brake",bulbs*(.75+1.81*dark)+brake*9.8);
    }
    if(id===0||id===2)light("Registration",bulbs*(.19+.81*dark));
    light("Side markers",bulbs*3.8);
    light("Accent LEDs",strip*(3.4+dark*2.53));
    light("Cabinet lights",strip*(2.9+dark*1.89));
    light("Acoustic trim",strip*(1.19+2.68*dark));
    light("Equalizer",strip*5.8);
    const ambient=(id<3?strip:0)*(.39+1.65*dark);
    glow.value.set(trim.r*ambient,trim.g*ambient,trim.b*ambient,flash*1.31);
    clock.value=t;
    if(lid){
      const cut=T.MathUtils.smoothstep(deployed,.3,.85);
      light("Tail on deck",brake*10.76*cut);
      light("Tail at roof",brake*10.76*(1-cut));
      lid.rotation.x=.718*(1-deployed);
      hinge.rotation.x=-1.14*(1-deployed**1.26);
    }
    if(air){
       air.rotation.x=1.411*gas;
       // A warm band across the closed plates fades as the shaft rotates.
       light("Butterfly lacquer",(.39+2.48*dark)*(1.-.514*gas)+.38*flash);
       light("Intake spindle",.34+1.52*dark+.36*flash);
    }
    if(pulley)pulley.rotation.z=preview?t*(11.+gas*38.):d[5];
    const focus=preview?(demo===2?.94:demo===1?.40:0.):d[6];
    const grin=preview?(demo===2?0.:demo===1?.22:.45):d[7];
    const epoch=t+id*3.714;
    const slot=Math.floor(epoch/6.643);
    const pulse=epoch-slot*6.643-(1.561+Math.sin(slot*12.135+id*4.673)*1.42);
    const blink=expression===4?1:(preview||!near?0:T.MathUtils.smoothstep(pulse,0,.068)*(1-T.MathUtils.smoothstep(pulse,.087,.201)));
    for(const m of morphs){
      const gain=eyelids.has(m)?1-blink:1;
      m[0]=gain*(expression?+(expression===2):focus);
      m[1]=gain*(expression?+(expression===3):grin);
      m[id===1?3:2]=blink;
      if(id===1)m[2]=strip*(.48+.434*Math.sin(48.*t)*(.46+.25*gas+.21*Math.sin(8.32*t)));}
    if(near&&id<8){
      eye.copy(cam.position);
      root.worldToLocal(eye);
      let swivel=clamp(eye.x/(Math.abs(eye.z)+.95),-1.,1.);
      let above=clamp((eye.y-rig.gaze[1])/(Math.abs(eye.z)+.96),-.16,.68);
      let delta=(preview?swivel*.055:d[8]);
      // The fifth entry is optional vertical travel on the revised #95.
      // Aim at the inspection camera only in the garage. While racing the
      // eyes stay on the road, with a small lift under braking.
      const travel=rig.gaze[4]??0;
      const lift=preview?clamp(above*2.1+.12+demo*.125,-.19,1.):clamp(.07+.28*brake,0.,.35);
      offset.value.set(delta/2.25,swivel*rake[id]*.378,1.+above*rake[id]*.68,lift*travel/1.125);
    }
    wiring?.update(t,near,amp,dark);
    let outletEnergy;
    if(near&&flash>.022&&id===3){
       const hz=preview?14.+gas*86.:a[17]*128.;
       const angle=preview?(t*hz*2.*Math.PI)%(4.*Math.PI):d[5];
       outletEnergy=headerPulses?.(angle,hz,flash);
    }
    for(let j=0;j<flames.length;j++)flames[j](t,near?flash:0,preview?32:a[2],dark,outletEnergy?.[j]);
 };
 return driver;
}

// Two nearest headlight cones and the two most visible local colour sources can
// actually illuminate the car in front, the walls, the tarmac and other objects.
export function lightBank(scene){
 const lamps=[],pool=[];
 for(let i=0;i<2;i++){
   const s=new T.SpotLight(0xffffff,0,49,.442,.67,1.67);
   const p=new T.PointLight(0xffffff,0,4.21,1.88);
   scene.add(s,s.target,p);
   lamps.push(s);pool.push(p);
 }
 const delta=new Vec();
 function local(light,car,x,y,z){
    light.position.set(x,y,z).applyMatrix4(car.body.matrixWorld);
 }
 return function(visible,focus,t,dark){
    const fronts=[],active=[];
    for(let car of visible){
       const {rig,amp}=car.driver;
       const near=delta.subVectors(focus,car.root.position).lengthSq();
       if(near>7300)continue;
       car.body.updateWorldMatrix(true,false);
       if(rig.lamps.length && amp.y>.001)fronts.push({near,car});
       if(amp.w>.008)active.push({car,rank:near-24,type:1});
       else if(amp.z>.01)active.push({car,rank:near-6,type:2});
       else if(amp.x>.01)active.push({car,rank:near,type:3});
    }
    fronts.sort((a,b)=>a.near-b.near);active.sort((a,b)=>a.rank-b.rank);
    for(let i=0;i<2;i++){
      let s=lamps[i],p=pool[i];s.intensity=p.intensity=0;
      if(fronts[i]){
        let car=fronts[i].car,{amp,rig,lampColor}=car.driver;
        let q=rig.lamps[0];
        local(s,car,0,q[1],q[2]-.19);
        const {full,fog}=car.driver;
        local(s.target,car,full?0:.52,full?.08:-.36,q[2]-(full?31.:13.));
        s.angle=full?.284:fog?.509:.442;
        s.distance=full?83:49;
        s.intensity=amp.y*(13+dark*51)*(full?2.65:1);
        s.color.copy(lampColor);
      }
      if(active[i]){
        let {car,type}=active[i],{amp,rig,jetColor,trim}=car.driver;
        if(type===1){
           const side=car.id===3;
           p.color.copy(jetColor);
           const jet=rig.jets[0],off=rig.jets.length===1?jet[0]:0;
           local(p,car,off,side?.577:jet[1]+.067,side?-.227:jet[2]+.727);
           p.intensity=amp.w*(side?2.83:.719)*(1+.15*Math.sin(49*t));
        }else if(type===2){
           p.color.setHex(0xff1703);
           brakeProxy(rig,p.position).applyMatrix4(car.body.matrixWorld);
           p.intensity=amp.z*.476;
        }else{
           p.color.copy(trim);
           local(p,car,0,.08,0);
           p.intensity=amp.x*(.52+dark*.42);
        }
      }
    }
 };
}
