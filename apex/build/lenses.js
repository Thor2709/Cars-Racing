// The roads use a single transmissive cover over real reflectors. With
// ordinary straight alpha, blending the tinted cover also attenuates the
// *surface* reflection. Compensate only the specular lobe. No extra
// texture read, framebuffer copy, light source or transparency pass.
const covers=new Set(["Clear","Amber glass","Red glass","Projector glass","Garnet cover"]);
export function lampCover(m){
 if(!m.transparent||!m.isMeshPhysicalMaterial||!covers.has(m.name))return;
 m.metalness=0;
 m.ior=1.51;
 m.roughness=Math.min(m.roughness,.108);
 m.clearcoat=.38;
 m.clearcoatRoughness=.072;
 const compile=m.onBeforeCompile.bind(m),key=m.customProgramCacheKey();
 m.customProgramCacheKey=()=>key+'-lens-surface-1';
 m.onBeforeCompile=(s,renderer)=>{
  compile(s,renderer);
  s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>',`
   // Schlick grazing term for the air/lens boundary. Preserve the
   // existing tint head-on, reducing transmission towards glancing rays.
   float edge = 1.0 - saturate(dot(normal,normalize(vViewPosition)));
   float e2 = edge * edge;
   float reflection = e2*e2*edge;
   float through = (1.0 - diffuseColor.a) * (1.0 - reflection);
   diffuseColor.a = 1.0 - through;
   outgoingLight += totalSpecular * (through / max(.12,diffuseColor.a));
   #include <opaque_fragment>`);
 };
}
