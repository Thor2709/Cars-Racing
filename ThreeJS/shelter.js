import {texture} from './tiles';
import firstRay from './env/first-light.webp';
import transmission from './env/shelter.webp';

// Light map for large-scale structures and terrain. Matching solar positions
// and colour temperatures live in daylight.js. The camera shadow maps take
// precedence over the broad ground mask at driving distances.
const variation=/*glsl*/`
  vec3 atten=texture2D(terrainShelter,projectedTerrain).rgb;
  float isDusk=smoothstep(.07,.39,sunPhase.x);
  float lightsOut=smoothstep(.451,.824,sunPhase.x);
  float shadowLoss=mix(atten.g,atten.b,isDusk);
  if(sunPhase.x>.26&&sunPhase.x<.38)shadowLoss=texture2D(dawnShelter,projectedTerrain).r;
  float farCamera=smoothstep(93.,165.,length(vViewPosition));
  float coverDistance=mix(1.,farCamera,sunPhase.y);
  float direct=shadowLoss*coverDistance*(1.-lightsOut);
  vec3 warmth=mix(vec3(.473,.415,.312),vec3(.545,.397,.28),isDusk);
  diffuseColor.rgb*=1.-warmth*direct;
  diffuseColor.rgb*=1.-.47*atten.r;
`;
export const horizonShade=()=>Promise.all([texture(transmission,false,2),texture(firstRay,false,2)]);
export function receive(scene,[tex,first]){
  let edited=new WeakSet();
  const state={value:[0,1]},shelter={value:tex};
  scene.traverse(obj=>{
     const material=obj.material;
     if(!material?.userData?.road||edited.has(material))return;
     edited.add(material);
     const old=material.onBeforeCompile.bind(material),key=material.customProgramCacheKey();
     material.customProgramCacheKey=()=>key+"shelter";
     material.onBeforeCompile=(s,r)=>{
       old(s,r);
       s.uniforms.terrainShelter=shelter;s.uniforms.dawnShelter={value:first};s.uniforms.sunPhase=state;
       const token='varying vec2 projectedTerrain;\n';
       s.vertexShader=token+s.vertexShader.replace('#include <begin_vertex>',`
        #include <begin_vertex>
        projectedTerrain=position.xz*(1./1600.);
       `);
       s.fragmentShader=token+'uniform sampler2D terrainShelter,dawnShelter; uniform vec2 sunPhase;\n'
        +s.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\n'+variation);
     };
  });
  return (phase,high)=>{state.value[0]=phase;state.value[1]=high?1:0;};
}
