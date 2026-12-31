import * as T from "three";
import shapes from "./lamp-shapes.json";

// Derive each light from its visible filament. The scene's short range point
// proxy still lights the road, walls and other cars. Remove its contribution
// on the originating car to prevent a single specular spot in the boot lid.
const lighting=/*glsl*/`
uniform mat4 lensSpace;
uniform int sourceCount;
uniform vec4 lensCentre[14],lensAxis[14],ownBrake;
uniform vec3 lensEnergy[14];
vec3 lampReturn(vec3 toEye,vec3 normalView,vec3 pigment,float metal,float rough){
 if(sourceCount==0)return vec3(0.);
 vec3 world=cameraPosition-toEye*mat3(viewMatrix);
 vec3 P=(lensSpace*vec4(world,1.)).xyz;
 // Even the largest light cannot reach the middle of the passenger cell.
 if(abs(P.z)<1.06)return vec3(0.);
 vec3 N=normalize(mat3(lensSpace)*(normalView*mat3(viewMatrix)));
 vec3 V=normalize(mat3(lensSpace)*(toEye*mat3(viewMatrix)));
 if(P.x<0.){P.x=-P.x;N.x=-N.x;V.x=-V.x;}
 vec3 reflected=reflect(-V,N);
 float gloss=1.-.72*rough;
 vec3 base=vec3(.041)+min(pigment*1.18,vec3(.82))*(1.-.48*metal);
 vec3 bounce=vec3(0.);
 for(int i=0;i<14;i++){
    if(i>=sourceCount)break;
    vec4 C=lensCentre[i],span=lensAxis[i];
    if(P.z*C.z<0.)continue;
    vec3 D=C.xyz-P;
    // Closest point on the mirrored light segment. A zero half-vector
    // makes a circular bulb. span.w holds the guarded inverse square length.
    D+=span.xyz*clamp(-dot(D,span.xyz)*span.w,-1.,1.);
    float r2=dot(D,D);
    float d=r2*C.w;
    if(d>=2.6)continue;
    float attenuation=(1.-smoothstep(.16,2.6,d))/(1.+3.38*d);
    vec3 L=D*inversesqrt(.000048+r2);
    float incident=clamp(.147+.861*dot(N,L),.016,1.);
    // A strip has a broader highlight than a point. Use the intersection
    // closest to the reflection ray, then integrate a finite apparent width.
    vec3 perp=span.xyz-reflected*dot(span.xyz,reflected);
    vec3 toCentre=C.xyz-P;
    float t=clamp(-dot(perp,toCentre)/(dot(perp,perp)+.00008),-1.,1.);
    vec3 R=toCentre+t*span.xyz;
    float lobe=max(0.,dot(reflected,R)*inversesqrt(.00024+dot(R,R)));
    float spec=gloss*pow(lobe,4.+8.*gloss)*(.37+.45*metal);
    bounce+=lensEnergy[i]*(base*incident+vec3(spec))*attenuation;
 }
 return bounce;
}
`;
const info="getPointLightInfo( pointLight, geometryPosition, directLight );";
const fragment=T.ShaderChunk.lights_fragment_begin;
if(!fragment.includes(info))throw Error("Check light integration against the installed Three.js revision");
const filtered=fragment.replace(info,info+`
  if(ownBrake.w>.0 && distance(pointLight.position,(viewMatrix*vec4(ownBrake.xyz,1.)).xyz)<.005){
    directLight.visible=false;
    directLight.color=vec3(0.);
  }`);
const array=ctor=>({value:Array.from({length:14},()=>new ctor())});
export function brakeProxy(rig,dst){
 const p=rig.stops[0];
 return dst.set(0,p[1]-.141,p[2]+.851);
}
export function roadSpill(body,id){
 const rig=body.userData.rig;
 const props={lensSpace:{value:new T.Matrix4()},ownBrake:{value:new T.Vector4(0,0,0,0)},
  sourceCount:{value:0},lensCentre:array(T.Vector4),lensAxis:array(T.Vector4),lensEnergy:array(T.Vector3)};
 const mounts=shapes[id-8].map(([name,x,y,z,a,b,c,r,centre])=>{
    const mid=new T.Vector4(x*.001,y*.001,z*.001,1e6/(r*r));
    const dir=new T.Vector4(a*.001,b*.001,c*.001,1e6/Math.max(16,a*a+b*b+c*c));
    return {name,mid,dir,mat:null,gain:(centre===2?.66:1)*(name==="Plate lamp"?.042:name==="Brake"?.207:.158)};
 });
 const proxy=brakeProxy(rig,new T.Vector3()),point=new T.Vector3();
 function attach(m){
   for(const lamp of mounts)if(lamp.name===m.name)lamp.mat=m;
   if(!m.isMeshStandardMaterial)return;
   const old=m.onBeforeCompile.bind(m),cache=m.customProgramCacheKey();
   m.customProgramCacheKey=()=>cache+"-strip-lights-1";
   m.onBeforeCompile=(s,r)=>{
     old(s,r);Object.assign(s.uniforms,props);
     s.fragmentShader=lighting+s.fragmentShader.replace("#include <lights_fragment_begin>",filtered)
       .replace("#include <opaque_fragment>",`
        outgoingLight+=lampReturn(vViewPosition,normal,diffuseColor.rgb,metalnessFactor,roughnessFactor);
        #include <opaque_fragment>`);
   };
 }
 function update(t,near,amp,dark){
   let count=0;
   props.ownBrake.value.w=0;
   if(near){
     props.lensSpace.value.copy(body.matrixWorld).invert();
     if(amp.z>.013){
       point.copy(proxy).applyMatrix4(body.matrixWorld);
       props.ownBrake.value.set(point.x,point.y,point.z,1);
     }
     for(const lens of mounts){
       const mat=lens.mat;
       if(!mat?.emissive||mat.emissiveIntensity<=.0001)continue;
       const c=mat.emissive;
       const energy=lens.gain*(.28+.86*dark)*Math.sqrt(mat.emissiveIntensity);
       props.lensEnergy.value[count].set(c.r*energy,c.g*energy,c.b*energy);
       props.lensCentre.value[count].copy(lens.mid);
       props.lensAxis.value[count].copy(lens.dir);
       count++;
     }
   }
   props.sourceCount.value=count;
 }
 return {attach,update};
}

