import {landTone,seabed,beach} from "./coast";
import {apronCode,pitGround,serviceCourt} from "./apron";
import * as T from "three";
import {add,texture,tiles} from "./tiles";
import faces from "./env/land.bin";
import microclimate from "./env/heath.webp";
import summer from './env/reserve.webp';
import habitat from "./env/surface.webp";
import grassMap from "./env/grass.webp";
import gravelMap from "./env/aggregate.webp";
import sandMap from "./env/beach.webp";
const vary=`varying float xyzShore; varying vec3 fieldXZ; varying vec4 localGround;\n`;
const shader=/*glsl*/`
 vec2 xz=fieldXZ.xy;
 vec3 land=texture2D(cover,xz/1600.).rgb;
 vec3 heath=texture2D(ecology,xz/1600.).rgb;
 float depth=length(vViewPosition);
 float dEdge=fieldXZ.z;
 float loose=1.-smoothstep(24.,83.,dEdge);
 vec3 grain=texture2D(roughSoil,xz*.286).rgb;
 vec3 rock=texture2D(shingle,xz*.347).rgb;
 vec3 herb=texture2D(thatch,xz*.2651).rgb;
 vec3 tram=texture2D(paving,xz*.274).rgb;
 float moisture=texture2D(thatch,xz.yx*vec2(.032,.043)).g-.5;
 float bank=mix(land.b,.53,.318*loose);
 float shore=1.-smoothstep(.032,.144,land.b);
 float edgeLife=smoothstep(.091,.798,land.r+.446*(herb.g-.5));
 float lineMask=1.-smoothstep(.41,2.19,dEdge);
 float pasture=mix(edgeLife,smoothstep(.29,.419,land.r+.172*(herb.g-.5)+.068*moisture),lineMask);
 pasture*=smoothstep(.115,.197,dEdge+(.5-herb.g)*.11);
 float beach=smoothstep(.22,.82,land.g+.37*(rock.g-.5))*(1.-pasture);
 beach*=smoothstep(.114,.674,dEdge+.031);
 float sealed=max(0.,1.-pasture-beach);
 float mixThick=smoothstep(.16,.87,heath.g+moisture*.46+(herb.g-.5)*.24);
 vec3 turf=mix(vec3(.219,.147,.059),vec3(.062,.085,.025),mixThick);
 vec3 cut=mix(vec3(.112,.134,.027),vec3(.046,.104,.017),mixThick);
 float nearField=1.-smoothstep(3.,16.,dEdge+8.*moisture);
 turf=mix(turf,cut,nearField*.76+loose*.139);
 turf*=clamp(1.+1.13*(heath.b-.47),.629,1.275);
 turf*=mix(.436,1.04,heath.r);
 vec3 sand=mix(vec3(.472,.387,.285),vec3(.383,.319,.245),loose);
 vec3 asphalt=mix(vec3(.128,.128,.122),vec3(.117,.118,.116),loose);
 vec3 tint=turf*pasture+sand*beach+asphalt*sealed;
 vec3 granular=mix(grain,rock,loose)*beach+herb*pasture+tram*sealed;
 tint*=clamp(.952+.972*(granular.g-.5)+moisture*.29,.45,1.54);
 tint*=clamp(.954+1.38*(bank-.47),.29,1.56);
 vec2 detail=(granular.rb-granular.gg)*1.6;
 // The ponds in the dunes are mapped using their Kadaster boundaries.
 vec2 ripple=(texture2D(roughSoil,xz*vec2(.076,.193)).rb-.5)*.32;
 detail=mix(detail,ripple,shore)*(1.-smoothstep(62.,175.,depth));
 tint=mix(tint,vec3(.016,.046,.049),shore);
 // Survey colours remain visible through the distance transition, including tracks and intrusions in the dunes.
 vec3 coverRGB=texture2D(photo,xz/1600.).rgb;
 float amountFar=smoothstep(18.,166.,depth);
 float replace=mix(.067,.782,amountFar)*smoothstep(5.64,46.,dEdge);
 replace*=1.-shore;
 float gloss=dot(coverRGB,vec3(.23,.644,.126));
 vec3 earthTint=clamp(coverRGB*vec3(.907,.882,.856),vec3(.007),vec3(.46,.423,.362));
 tint=mix(tint,earthTint*(.743+.289*heath.r),replace);
 tint*=1.+(heath.b-.494)*amountFar*.536;
 // Short mown grass, dry stems on the cut edge, a thin hard shoulder and aggregate at its feet.
 float bare=exp(-15.*abs(dEdge-.183-.062*(herb.g-.5)));
 tint=mix(tint,vec3(.161,.121,.063)*(.25+herb.g*1.22),pasture*bare*.689);
 tint*=1.-.164*exp(-8.*abs(dEdge-.124));
 ${serviceCourt}
 ${pitGround}
 float outer=max(abs(xz.x-800.),abs(xz.y-800.));
 float fadeOut=smoothstep(654.,798.,outer);
 vec3 beyond=district(xz);
 float beachDistance=xyzShore;
 beyond=mix(beyond,vec3(.51,.452,.335),.755*(1.-smoothstep(24.,116.,beachDistance)));
 tint=mix(tint,beyond,fadeOut);
 diffuseColor.rgb=tint;
`;
function groundMaterial(cover,thatch,shingle,roughSoil,paving,ecology,ortho,summerPhoto){
 const m=new T.MeshStandardMaterial({color:0xffffff});
 m.name="Zandvoort field, dunes and gravel";
 m.userData.road=true;
 m.customProgramCacheKey=()=>"dune";
 m.onBeforeCompile=s=>{
   Object.assign(s.uniforms,{photo:{value:summerPhoto},ortho:{value:ortho},cover:{value:cover},ecology:{value:ecology},thatch:{value:thatch},shingle:{value:shingle},roughSoil:{value:roughSoil},paving:{value:paving}});
   s.vertexShader=vary+"attribute float shoreDist;attribute float margin;attribute vec4 laneStation;\n"+s.vertexShader.replace("#include <begin_vertex>","#include <begin_vertex>\nxyzShore=shoreDist;fieldXZ=vec3(position.xz,margin);localGround=laneStation;");
   s.fragmentShader=vary+apronCode+"uniform sampler2D photo,ortho,cover,ecology,thatch,shingle,roughSoil,paving;\n"+landTone+s.fragmentShader
    .replace("#include <map_fragment>",shader)
    .replace("#include <roughnessmap_fragment>","float roughnessFactor=mix(.936-.156*sealed,.181,shore);")
    .replace("#include <normal_fragment_maps>",`
     vec3 rippleN=mat3(viewMatrix)*vec3(detail.x,0.,detail.y);
     normal=normalize(normal+rippleN);
    `);
 };
 return m;
}
export async function ground(scene,binder,ortho){
 const m=groundMaterial(...await Promise.all([texture(habitat,false,4),texture(grassMap),texture(gravelMap),texture(sandMap),binder,texture(microclimate,false,4),ortho,texture(summer,false,3,true)]));
 await tiles(faces,16,(g,n,v,id)=>{
   const edge=new Float32Array(n),shoreDist=new Float32Array(n),xyz=g.attributes.position.array;
   const map=new Float32Array(n*4),short=new Uint16Array(v.buffer,v.byteOffset,n*8);
   for(let i=0;i<n;i++){
     shoreDist[i]=beach(xyz[i*3],xyz[i*3+2]);
     if(shoreDist[i]<58.)xyz[i*3+1]=seabed(xyz[i*3],xyz[i*3+1],xyz[i*3+2]);
     edge[i]=v[16*i+9]/4;
     map[i*4]=short[i*8+5]/64-400;
     map[i*4+1]=(short[i*8+6]-32768)/256;
     map[i*4+2]=v[i*16+14]/255;
     map[i*4+3]=v[i*16+15]/24;
   }
   g.setAttribute('shoreDist',new T.BufferAttribute(shoreDist,1));
   g.setAttribute('laneStation',new T.BufferAttribute(map,4));
   g.setAttribute("margin",new T.BufferAttribute(edge,1));
   add(scene,g,m,false,true,"Dunes "+id);
 });
}

