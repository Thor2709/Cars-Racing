import * as T from 'three';
import {roadSpill} from './spill';
// The small, coloured sources share the body pivot with their actual lenses.
// Evaluate in body space so rolling wheels, steering and suspension all agree.
// Each term represents an extended source with a short, smooth cutoff.
const illumination=/*glsl*/`
 uniform mat4 shellSpace;
 uniform int fixtureCount;
 #ifdef PROJECTOR_COVER
 uniform vec3 projectorA,projectorB;
 #endif
 uniform vec4 fixturePos[14],fixtureTint[14],fixturePower;
 vec3 reflectedLamps(vec3 posV,vec3 nV,vec3 pigment,float metal,float r){
   if(fixtureCount==0)return vec3(.0);
   vec3 posW=cameraPosition-posV*mat3(viewMatrix);
   vec3 Q=(shellSpace*vec4(posW,1.)).xyz;
   vec3 N=normalize(mat3(shellSpace)*(nV*mat3(viewMatrix)));
   vec3 V=normalize(mat3(shellSpace)*(posV*mat3(viewMatrix)));
   float side=Q.x>=0.?1.:-1.;
   vec3 rays=vec3(0.);
   vec3 bounce=vec3(.07)+min(pigment*1.24,vec3(.883));
   float finish=1.-r*.76;
   for(int k=0;k<14;k++){
      if(k>=fixtureCount)break;
      vec4 tone=fixtureTint[k];
      float power=tone.a<.5?fixturePower.x:(tone.a<1.5?fixturePower.y:(tone.a<2.5?fixturePower.z:fixturePower.w));
      if(power<.01)continue;
      vec4 mount=fixturePos[k];
      vec3 C=mount.xyz;
      if(mount.w<0.)C.x*=side;
      vec3 d=C-Q;
      float z=dot(d,d);
      float a=z/(mount.w*mount.w);
      if(a>=2.18)continue;
      float falloff=(1.-smoothstep(.0,2.18,a))/(1.+3.26*a);
      vec3 L=d*inversesqrt(z+.0000115);
      float incidence=dot(N,L);
      float broad=clamp(.41+.72*incidence,.047,1.);
      float highlight=max(0.,dot(reflect(-V,N),L));
      float specular=falloff*finish*pow(highlight,5.+19.*finish)*(1.37+.97*metal);
      rays+=tone.rgb*(power*(bounce*broad*falloff+specular));
   }
   #ifdef STACKED_WING
    // Diffuse return from the full width of the boot panel, softly cut
    // off at the fences. Treat the underside separately from the top.
    if(Q.z>1.27 && Q.y>1.35){
      float taper=smoothstep(1.25,1.74,Q.z);
      float underside=.22+.78*smoothstep(.0,.73,-N.y);
      float along=1.-smoothstep(.42,.68,abs(Q.x));
      float fall=1./(1.+1.18*(Q.y-1.4)*(Q.y-1.4));
      rays+=vec3(.13,.87,.21)*bounce*(.31*fixturePower.x*fall*underside*along*(.18+.82*taper));
    }
   #endif
   #ifdef PROJECTOR_COVER
    // Transmitted light scattered in the outer glazing. Distance to the
    // bulb along the sightline keeps the patch on the correct lens as the
    // head turns. Side windows use the same material and receive no light.
    if(Q.z < -1.55 && fixturePower.y>0. && V.z<-.31){
      vec3 origin=Q.x>0.?projectorA:projectorB;
      vec3 ray=Q-origin;
      vec3 plane=ray-dot(ray,V)*V;
      float r2=dot(plane,plane)*381.;
      float facing=smoothstep(.44,.966,-V.z);
      float scatter=19.7*exp(-r2)+.91*exp(-.194*r2);
      rays+=vec3(.89,1.,.941)*(fixturePower.y*facing*scatter);
    }
   #endif
   return rays;
 }
`;
const vec=()=>({value:Array.from({length:14},()=>new T.Vector4())});
export function illuminate(body,id){
  if(id>=8)return roadSpill(body,id);
  const rig=body.userData.rig;
  if(!rig.lamps.length&&!rig.neon.length&&!rig.stops.length&&!rig.jets.length)return null;
  const props={fixturePower:{value:new T.Vector4()},fixturePos:vec(),fixtureTint:vec(),fixtureCount:{value:0},shellSpace:{value:new T.Matrix4()}};
  let n=0;
  const fit=(x,y,z,range,hex,gain,channel=0,mirror=true)=>{
    if(n>=14)throw Error("Vehicle emitter limit");
    const c=new T.Color(hex);
    props.fixtureTint.value[n].set(c.r*gain,c.g*gain,c.b*gain,channel);
    props.fixturePos.value[n++].set(x,y,z,mirror?-range:range);
  };
  for(const [x,y,z,h,r,g] of rig.neon){
    if(x<0||Math.abs(x)<.045)continue;
    const speaker=id===1&&h==='b20efb';
    fit(x,y,z+(z>1.1?.032:0.),r*(speaker?1.35:1.26),'#'+h,g*(speaker?.846:.53));
  }
  if(id===0){
    fit(.436,1.023,1.337,.575,0xd93dff,.619);
    fit(.603,1.238,2.176,.287,0xfa0bff,.581);
    fit(.725,1.035,.48,.255,0xcb0bff,.44);
  }
  if(id===1){
    fit(.037,.763,1.511,.311,0xc60dff,.54);
    fit(.931,1.966,1.496,.513,0x00eaff,.68);
  }
  if(id===2){
    fit(.553,2.459,1.283,.591,0x33ee72,.289);
    fit(.534,1.493,1.264,.513,0x19ef6f,.36);
    fit(.541,2.052,1.422,.544,0x32cd6f,.337);
    fit(.426,.337,-2.14,.876,0xa827ff,.203);
    fit(.947,.365,-1.246,.61,0x09ff67,.443);
    fit(.978,.358,1.122,.59,0x0bff71,.457);
  }
  if(rig.lamps.length){
    const [x,y,z,dx,dy,dz]=rig.lamps[0];
    fit(x+dx*.057,y+dy*.057,z+dz*.057,.249,id===3||id===6||id>=8&&id<=11?0xffd28a:id===2?0xe7fffa:0xb8d8ff,.546,1);
  }
  if(rig.stops.length){
    const [x,y,z]=rig.stops[0];
    fit(x,y,z+.056,.325,0xff2409,.745,2);
  }
  if(rig.jets.length){
    const [x,y,z]=rig.jets[0];
    if(id===3){
       // Give the paint a soft reflection above the collectors and let
       // the rear sidewalls pick up light from behind each bank.
       fit(x+.167,y+.171,z-.17,.908,0xff8727,1.29,3);
       fit(x+.074,y-.093,z-.177,.684,0xffd270,.647,3);
       fit(x-.074,y+.143,z+.271,.816,0xffae50,1.074,3);
    }else fit(x,y,z+.117,.574,[0xad1bff,0x20c7ff,0x15ff78][id],.973,3,rig.jets.length>1);
  }
  function attach(m){
     // Screen and gauge overlays are unlit. Only the metal/roughness shaders
     // define the surface terms and view-space position used by the spill.
     if(!m.isMeshStandardMaterial)return;
     if(m.name==='Gaze'||m.name==='Eyelid assembly'||m.name==='Windshield portrait')return;
     const hook=m.onBeforeCompile.bind(m),key=m.customProgramCacheKey();
     const lens=id===2 && m.name==='Glass' && rig.lamps.length===2;
     m.customProgramCacheKey=()=>key+(lens?"-spill-projector":id===2?"-spill-stacked":"-spill");
     m.onBeforeCompile=(s,r)=>{
       hook(s,r);Object.assign(s.uniforms,props);
       if(lens){
         const A=rig.lamps.find(p=>p[0]>0),B=rig.lamps.find(p=>p[0]<0);
         s.uniforms.projectorA={value:new T.Vector3().fromArray(A)};
         s.uniforms.projectorB={value:new T.Vector3().fromArray(B)};
       }
       s.fragmentShader=(lens?'#define PROJECTOR_COVER\n':id===2?'#define STACKED_WING\n':'')+illumination+s.fragmentShader.replace("#include <opaque_fragment>",`
       outgoingLight+=reflectedLamps(vViewPosition,normal,diffuseColor.rgb,metalnessFactor,roughnessFactor);
       #include <opaque_fragment>`);
     };
  }
  function update(t,near,amp,dark){
    props.fixtureCount.value=near?n:0;
    if(!near)return;
    props.shellSpace.value.copy(body.matrixWorld).invert();
    props.fixturePower.value.set(amp.x*(.234+.962*dark),amp.y*(.21+.82*dark),amp.z*(.816+.43*dark)+amp.y*.23,amp.w*(.963+.141*Math.sin(47*t)));
  }
  return {attach,update};
}
