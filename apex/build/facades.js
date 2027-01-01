import * as T from "three";
import {paint} from "./paint";
import {signage,sampleInk} from "./signage";
import {tiles,add} from "./tiles";
import cityData from "./env/city.bin";
// Surface classes for architectural batches. Individual polygons supply linear diffuse tints.
export const ALLOY=2,GLASS=3,NEON=4,INK=5,DOOR=6,LABEL=7,DIODE=8,SEAT=9,FRAME=10,FABRIC=11,SCREEN=12,PIT=13,LOUVRE=14,SIGNAL=15,DISPLAY=16,LENS=17,HUB=18;
export function squad(n){
 const ids=[0,0,1,1,1,2,2,2,3,3,3,4,4,4,5,6,6,6,7,7,7,8,8,8,9,9,9,10,10,10,11,11,11,11];
 const labels=["FIA","McLAREN","FERRARI","RED BULL","MERCEDES","FOM","ASTON MARTIN","ALPINE","HAAS","RACING BULLS","WILLIAMS","SAUBER"];
 const paints=[0x3c4c7c,0xf6820a,0xdb1f30,0x19315f,0x15cdb9,0x8e9395,0x147963,0x296ecc,0xc23b39,0x3448db,0x0793cf,0x5aba36];
 return [labels[ids[n]],paints[ids[n]]];
}
function letters(){
 return paint(2048,2048,c=>{
   for(let i=0;i<64;i++){
     c.save();c.translate((i%4)*512,Math.floor(i/4)*128);
     if(i<34){
       const [label,tone]=squad(i);
       c.fillStyle="#10131b";c.fillRect(0,0,512,128);
       c.fillStyle="#"+tone.toString(16).padStart(6,"0");c.fillRect(4,8,505,9);c.fillRect(10,18,82,99);
       c.fillStyle="white";c.font="62px Race";c.textAlign="center";
       c.fillText(i===0?"00":i===1?"0":String(i-1).padStart(2,"0"),52,91,75);
       c.font="55px Race";
       c.fillText(label,298,87,370);
     }else if(i<=39){
       c.fillStyle="#151e31";c.fillRect(0,0,512,128);
       c.fillStyle="#f1efea";c.font="104px Race";c.textAlign="center";c.fillText(["PIT ENTRY","PIT EXIT","ZANDVOORT","RACE CONTROL","MEDIA CENTRE","DUTCH GP"][i-34],256,101,479);
      }else if(i===46){
       c.fillStyle="#e8e8e3";c.fillRect(0,0,512,128);
       c.fillStyle="#907746";c.save();c.transform(1,0,-.93,1,102,24);
       for(let j=0;j<3;j++)c.fillRect(42*j,0,j===2?71:35,81);
       c.restore();c.fillStyle="#2d3236";c.font="bold 60px Arial";c.fillText("Paddock",278,58,222);c.fillText("Club",278,116,162);
     }else if(i<58){
       c.fillStyle="#faf9f2";c.fillRect(0,0,512,128);
       c.fillStyle="#0d1019";c.font="bold 128px Arial";c.textAlign="center";c.fillText(["150","100","50","DRS","200","P","SC","16","17","18","20","21","22","23","24","25","26","27"][i-40],258,110,470);
     }else if(i===58){
       c.fillStyle="#161923";c.fillRect(0,0,512,128);
       c.fillStyle="#f3f3ee";c.textAlign='center';c.font='bold italic 74px Arial';
       c.fillText("FIA",106,93,174);
       c.fillStyle="#ef2d24";c.save();c.transform(1,0,-.74,1,280,19);
       c.fillRect(0,0,198,27);c.fillRect(22,36,96,25);c.fillRect(124,36,53,53);c.restore();
     }else{
       c.fillStyle="#0f1c35";c.fillRect(0,0,512,128);c.fillStyle="#efefec";
       c.textAlign="center";c.font="82px Race";c.fillText(["CIRCUIT","TARZAN","SCHEIVLAK","#DutchGP","FINAL LAP"][i-59],256,93,465);
     }
     c.restore();
   }
 });
}
// Geometry-specific diffuse loss. Do not dim the TV, signals or
// illuminants. Near the eye use the full-resolution moving shadows.
const access=/*glsl*/`
 #include <lights_fragment_end>
 float loss=max(0.,1.-skyLightData.x);
 float absorption=loss*(similarHour>.8?.58:.81);
 reflectedLight.indirectDiffuse*=1.-absorption*vec3(1.02,.966,.869);
 reflectedLight.indirectSpecular*=1.-absorption*.809;
 float largeScale=1.;
 #ifdef WIDE_COVERAGE
   // Read the wide shadow cascade boundaries to avoid a dark seam.
   largeScale=smoothstep(.397,.50,max(abs(wideCoord.x-.5),abs(wideCoord.y-.5)));
 #endif
 float skySun=similarHour<.15?skyLightData.y:similarHour<.389?skyLightData.w:
              similarHour<.8?skyLightData.z:1.;
 float gain=1.-.81*largeScale*(1.-skySun);
 reflectedLight.directDiffuse*=gain;
 reflectedLight.directSpecular*=gain;
`;
const vary=`varying vec4 skyLightData; varying vec2 boardUV; varying vec2 typeID; varying vec3 landmark; uniform vec4 session;\n`;
const materialShader=/*glsl*/`
 vec2 uvP=boardUV;
 float id=typeID.x;
 float k=typeID.y;
 float night=similarHour;
 vec3 albedo=diffuseColor.rgb;
 float shine=.742;
 float metal=.037;
 vec3 lit=vec3(0.);
 vec2 ft=fwidth(uvP);
 float bar=smoothstep(.016,.092,uvP.y);
 float dotNoise=fract(52.982*fract(dot(floor(landmark.xz*39.+landmark.y*.087),vec2(.06711056,.00583715))));
 float dirt=mix(1.,.93+.1*dotNoise,1.-smoothstep(16.,92.,length(vViewPosition)));
 albedo*=dirt;
 if(id<.5){
   albedo*=1.-.083*(1.-bar);
 }else if(id<1.5){
   shine=.872;
   albedo*=.78+.19*bar;
 }else if(id<2.5){
   metal=.57;shine=.415;
 }else if(id<3.5){
   // Mirrored blue glazing with narrow coated edges and interior strips.
   metal=.39;shine=.132;
   float bay=fract(sin(k*2.091+3.22)*1634.14);
   float edge=smoothstep(.02,.04,min(min(uvP.x,1.-uvP.x),min(uvP.y,1.-uvP.y)));
   float graz=1.-abs(dot(normalize(vViewPosition),normalize(vNormal)));
   float gleam=smoothstep(.07,.96,uvP.y);
   albedo=mix(albedo,vec3(.071,.085,.099),.42)*(.45+.411*gleam+.38*graz)*(.81+.29*bay);
   float downlight=smoothstep(.64,.678,uvP.y)*(1.-smoothstep(.685,.727,uvP.y));
   lit=albedo*(.139+.49*graz)*edge*(1.-.95*night);
   lit+=vec3(1.,.694,.347)*(.222+.741*downlight)*edge*night*step(.206,bay);
 }else if(id<4.5){
   lit=albedo*mix(.272,k,night);
 }else if(id<5.5){
   // Keep the round star circular even on the long, low start bridge.
   if(k>19.5)albedo=lettering(17.,vec2(clamp((uvP.x-.5)*2.13+.5,.013,.988),uvP.y));
   else albedo=lettering(k,uvP);
   shine=.633;
 }else if(id<6.5){
   // Interior behind a raised shutter, lit ceiling and two receding service bays.
   float edge=max(abs(uvP.x-.5),abs(uvP.y-.5));
   float roll=smoothstep(.69,.7,uvP.y)*(.73+.17*sin(uvP.y*202.));
   float window=step(.02,uvP.x)*step(uvP.x,.98);
   float floorBand=1.-smoothstep(.01,.14,uvP.y);
   float rail=step(.19,uvP.y)*step(uvP.y,.45);
   vec3 base=mix(vec3(.014,.016,.021),albedo*.58,rail*.84);
   base+=vec3(.13,.141,.14)*floorBand;
   base+=vec3(.056)*step(uvP.y,.69)*step(.427,edge);
   vec2 lightStrip=vec2(abs(uvP.x-.5)-.22,uvP.y-.604);
   float led=(1.-smoothstep(.006,.029,abs(lightStrip.y)))*step(abs(lightStrip.x),.155);
   lit+=vec3(.86,.903,.97)*window*(.75+night)*(led+base*.562);
   albedo=mix(base,vec3(.252,.287,.322),roll);
 }else if(id<7.5){
   vec2 row=vec2(mod(k,4.),15.-floor(k*.25));
   albedo=texture2D(markings,(row+clamp(uvP,vec2(.011,.023),vec2(.989,.977)))/vec2(4.,16.)).rgb;
   lit=albedo*night*.47;
 }else if(id<8.5){
   float circle=length(uvP-.5);
   if(circle>.498)discard;
   float on=k>=0.?step(k+.5,session.z):k< -1.5?session.w:1.;
   float pix=.81+.19*step(.2,fract(uvP.y*15.));
   lit=albedo*(2.1+2.4*on)*on*pix*(1.-smoothstep(.389,.489,circle));
   albedo*=.021+.23*on;
 }else if(id<9.5){
   // Narrow polypropylene seats and their cast shadows, visible at the aisle.
   float across=uvP.x*k;
   float d=abs(fract(across)-.5);
   float mask=1.-smoothstep(.38,.45,d);
   float detailed=1.-smoothstep(.21,.584,ft.x*k);
   float top=1.-.208*smoothstep(.193,.481,d);
   if(detailed>.5&&(d>.466||uvP.y>top))discard;
   albedo*=mix(.783,.33+.56*mask+.128*cos(6.28*d),detailed)*(.4+.6*bar);
 }else if(id<10.5){
   albedo*=.6+.4*smoothstep(.08,.35,uvP.y);
   metal=.21;shine=.45;
 }else if(id<11.5){
   float fold=sin((uvP.x*11.+uvP.y)*1.3+session.x*4.+k*.84);
   if(k< -1.5){
     vec2 q=(uvP-.5)*vec2(1.73,1.);
     float ellipse=length(vec2(q.x*.79,q.y));
     float ring=1.-smoothstep(.013,.049,abs(ellipse-.269));
     float blue=step(.494,fract(-k*.475));
     albedo=mix(vec3(.011,.032,.114),vec3(.014,.315,.784),blue);
     albedo=mix(albedo,vec3(.926),ring*.87);
   }else if(k<-.5){albedo=uvP.y>.66666?vec3(.61,.018,.024):uvP.y<.33333?vec3(.013,.073,.396):vec3(.84);}
   else if(k>.5)albedo=lettering(k,uvP);
   albedo*=.871+.153*fold;
   lit=albedo*.087;
 }else if(id<12.5){
   vec2 pixel=floor(uvP*vec2(210.,110.));
   float a=mod(pixel.y,6.);
   float b=fract(sin(dot(vec2(floor(pixel.x*.25),floor(pixel.y/6.)),vec2(21.486,13.513)))*132.2515);
   lit=vec3(.054,.14,.258)*.28;
   lit+=mix(vec3(.74,.914,.92),albedo,step(.74,b))*step(.41,b)*step(1.1,a)*step(a,4.6)*.864;
   albedo*=.014;
 }else if(id<13.5){
   float bat=step(.35,uvP.x)*step(uvP.x,.61);
   albedo*=.62+.38*bat;
   shine=.51;
 }else if(id<14.5){
   float gill=fract(uvP.y*k);
   albedo*=.85+.14*cos(gill*6.283);
   shine=.42;metal=.282;
 }else if(id<15.5){
   int postNumber=clamp(int(k+.5),0,17);
   float flag=signalState[postNumber];
   albedo=vec3(.015,.018,.022);
   float c=length(fract(uvP*vec2(38.,32.))-.5);
   float aa=smoothstep(.006,.044,max(ft.x,ft.y));
   float dotP=mix(1.-smoothstep(.21,.457,c),.691,aa);
   float pattern=mod(floor(uvP.x*6.)+floor(uvP.y*5.),2.);
   vec3 lum=vec3(0.);
   if(flag>.6)lum=vec3(.007,1.,.052);
   if(flag>1.5)lum=vec3(1.,.727,.001)*step(.36,fract(session.x*3.5));
   if(flag>2.5)lum=vec3(pattern);
   lit=lum*dotP*mix(4.989,2.95,night);
   float b=step(.017,uvP.x)*step(uvP.x,.983)*step(.027,uvP.y)*step(uvP.y,.973);
   lit*=b;
   albedo*=.6+.418*dotP;
   metal=.23;shine=.59;
 }else if(id<16.5){
   vec3 tv=texture2D(telecast,uvP).rgb;
   // Screens relay the previous main-camera frame. Never sample their own render target.
   float slot=step(.5,session.w)*liveSignal;
   float stripe=mix(.742+.258*step(.16,fract(uvP.y*189.)),.813,smoothstep(.001,.018,ft.y));
   vec3 fallback=lettering(mod(k,2.)<.5?9.:10.,uvP);
   vec3 vision=mix(fallback,min(tv,vec3(1.035)),slot);
   lit=vision*stripe*1.86;
   albedo=vec3(.012,.015,.019);
   metal=.112;shine=.257;
 }else if(id>17.5){
   vec2 axle=uvP-.5;
   float radius=length(axle);
   if(radius>.5)discard;
   float slip=atan(axle.y,axle.x);
   float screw=step(abs(radius-.112),.021)*smoothstep(.12,.76,cos(9.*slip));
   float disk=smoothstep(.19,.22,radius)*(1.-smoothstep(.238,.264,radius));
   float holes=disk*smoothstep(.03,.44,cos(10.*slip));
   float rim=smoothstep(.277,.288,radius)*(1.-smoothstep(.289,.31,radius));
   vec3 chrome=vec3(.367,.375,.387)*(1.-.937*holes-.354*disk-.696*screw+rim);
   albedo=mix(chrome,albedo*(.79+.227*cos(56.*radius)),smoothstep(.273,.309,radius));
   metal=.717*(1.-smoothstep(.276,.35,radius));
   shine=.76-.358*metal;
 }else{
   float hot=1.-smoothstep(.27,.485,length(fract(uvP*vec2(6.,6.))-.5));
   float fill=mix(hot,.584,smoothstep(.032,.156,ft.y));
   lit=albedo*(.39+fill)*k*smoothstep(.26,.96,night);
   albedo*=.22;
 }
 diffuseColor.rgb=albedo;
`;
export async function architectural(session,signalState,telecast){
 const ink=await signage();
 const tags=letters();
 const m=new T.MeshStandardMaterial({vertexColors:true,side:T.DoubleSide});
 m.name="Circuit architecture and event infrastructure";
 m.customProgramCacheKey=()=>"structures";
 m.onBeforeCompile=s=>{
   Object.assign(s.uniforms,{fascia:{value:ink},markings:{value:tags},session,signalState:{value:signalState},telecast:telecast.source,liveSignal:telecast.live});
   s.vertexShader=vary+"attribute vec4 skyReach; attribute vec2 style;\n"+s.vertexShader
    .replace("#include <begin_vertex>",`#include <begin_vertex>
     skyLightData=skyReach;
     landmark=position;
     boardUV=uv;
     typeID=style;
     if(abs(style.x-11.)<.5){
       float f=sin(position.x*.365+position.z*.459+session.x*3.73+uv.x*6.94+uv.y*.73);
       transformed.x+=.154*uv.x*f;
       transformed.z+=.315*uv.x*f;
       transformed.y+=.139*uv.x*cos(f+session.x*3.64+uv.x*3.19);
     }`);
   s.fragmentShader=vary+sampleInk+"uniform sampler2D markings,telecast;uniform float liveSignal;uniform float signalState[18];\n#define similarHour session.y\n"+s.fragmentShader
    .replace("#include <color_fragment>","#include <color_fragment>\n"+materialShader)
    .replace("#include <roughnessmap_fragment>","float roughnessFactor=shine;")
    .replace("#include <metalnessmap_fragment>","float metalnessFactor=metal;")
    .replace("#include <lights_fragment_end>",access)
    .replace("#include <emissivemap_fragment>","totalEmissiveRadiance+=lit;");
 };
 return m;
}
export async function surroundings(scene){
 const m=new T.MeshStandardMaterial({color:0xffffff,roughness:.81,vertexColors:true,side:T.DoubleSide});
 const list=[];
 await tiles(cityData,12,(g,n,v,id)=>{
   const rgb=new Float32Array(n*3),t=new T.Color();
   for(let j=0;j<n;j++){
     const mode=v[j*12+9],variation=v[j*12+10];
     const dormer=variation%5===2;
     const col=mode===0?(dormer?0x704c40:0x726e69):mode===1?(dormer?0xd3b79a:0xbdb7ae):mode===3?0xbec1bc:mode===4?0x495261:0x9299a3;
     t.setHex(col).multiplyScalar(.754+.011*variation).toArray(rgb,j*3);
   }
   g.setAttribute("color",new T.BufferAttribute(rgb,3));
   list.push(add(scene,g,m,true,true,"3DBAG "+id));
 });
 return (cam,p,high)=>{
   for(let q of list){
     let b=q.geometry.boundingSphere,dist=b.center.distanceTo(cam.position)-b.radius;
     q.visible=dist<(high?772:435);q.castShadow=dist<96;
   }
 };
}
