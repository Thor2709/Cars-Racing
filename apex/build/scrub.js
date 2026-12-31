import * as T from "three";
import source from "./swarf.webp";
const swarf=new T.TextureLoader().load(source);
swarf.wrapS=swarf.wrapT=T.RepeatWrapping;
swarf.anisotropy=4;
const samples=[
  [0,0,0,0],
  [.847,.502,.088,.078],
  [.488,.742,.605,.958]
];
export function demoWear(i){
  return samples[i]||samples[0];
}
// Use local positions ahead of the facial rig so that scratches follow the skin.
// Right hand and left hand doors use independent samples and debris histories.
export function deposit(s,id,residue){
  s.uniforms.swarf={value:swarf};
  s.uniforms.history=residue;
  s.uniforms.seed={value:(id-4)*.19387};
  s.fragmentShader=`uniform vec4 history;
  uniform sampler2D swarf;
  uniform float seed;
  `+s.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
   vec3 shell=pointLocal;
   float erosion=0.;
   if(dot(history,vec4(1.))>.0001){
     float side=smoothstep(-.74,.74,shell.x);
     float frontExposure=1.-smoothstep(-2.23,-1.25,shell.z);
     float furrow=mix(history.z,history.w,side);
     vec3 spray=texture2D(swarf,vec2((shell.x+.055*shell.z)/2.56+.5+seed,(shell.y-.45*shell.z)/1.28)).rgb;
     vec3 flank=texture2D(swarf,vec2(shell.z/2.56+.48*side-seed,(shell.y-.044*shell.z)/1.28)).rgb;
     vec3 marks=mix(flank,spray,frontExposure);
     float low=1.-smoothstep(.18,.97,shell.y);
     float edge=low*.6+pow(max(.0,frontExposure),2.)*.81;
     float rubber=marks.r*clamp(history.x*edge*1.6,0.,.931);
     float chips=marks.g*clamp(history.y*(.23+1.072*frontExposure+.19*low),0.,1.);
     float fines=furrow*(marks.b*.82+.235)*low;
     diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.008,.007,.009),rubber);
     diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.569,.505,.442),chips);
     diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.234,.164,.091),fines);
     erosion=min(1.,rubber+.7*chips+fines);
   }`).replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>
   roughnessFactor=mix(roughnessFactor,.81,erosion);`).replace('#include <metalnessmap_fragment>',`#include <metalnessmap_fragment>
   metalnessFactor*=1.-erosion;`).replace('#include <lights_physical_fragment>',`#include <lights_physical_fragment>
   #ifdef USE_CLEARCOAT
     material.clearcoat*=1.-erosion;
   #endif`);
}
