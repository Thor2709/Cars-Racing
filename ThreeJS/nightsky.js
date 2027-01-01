// J2000 celestial data converted once to track axes by astro/ephemeris.cjs.
// The background, stars and nebulae all share the same world basis. Small
// angular sizes matter for a clean horizon and a detailed long-lens view.
import * as T from "three";
import {texture} from './tiles';
import heavens from "./env/gaia.webp";
import lroc from "./env/lroc.webp";
import lola from "./env/lola.webp";
import m31 from "./env/m31.webp";
import m42 from "./env/m42.webp";
import m33 from "./env/m33.webp";
import m1 from "./env/m1.webp";
import catalog from "./env/hip.bin";
import obs from "./env/ephemeris.json";
import sizes from "./env/observation.json";
export const astronomy=obs;
const V=T.Vector3,rad=Math.PI/180;
const data=v=>({value:v}),vec=p=>new V().fromArray(p);
export const nightFragment=/*glsl*/`
uniform mat3 equatorial,lunar;
uniform vec3 toMoon,phaseSun;
uniform sampler2D starMap,lroc,lola;
uniform float moonRadius,tele;
const float PI_ASTRO=3.141592654;
vec3 lunarSurface(vec3 n,float zoom){
  vec3 q=lunar*n;
  vec2 uv=vec2(.5+atan(q.y,q.x)/(2.*PI_ASTRO),.5+asin(clamp(q.z,-1.,1.))/PI_ASTRO);
  // The WAC albedo mosaic is a globe, with the prime meridian at u=.5.
  vec3 albedo=texture2D(lroc,uv).rgb;
  vec2 ix=vec2(1./1024.,0.);
  vec2 iy=vec2(0.,1./512.);
  float dx=texture2D(lola,uv+ix).r-texture2D(lola,uv-ix).r;
  float dy=texture2D(lola,uv+iy).r-texture2D(lola,uv-iy).r;
  vec3 tangent=normalize(vec3(-q.y,q.x,.00001));
  vec3 slope=tangent*dx+cross(q,tangent)*dy;
  float heat=dot(phaseSun,n);
  float oblique=dot(lunar*phaseSun,normalize(q-slope*.48*zoom));
  float shade=pow(max(0.,mix(heat,oblique,.75)),.61);
  float day=smoothstep(-.048,.044,oblique)*(.26+.85*shade);
  float fill=.023+.047*max(0.,-dot(n,toMoon));
  vec3 c=albedo*(fill*vec3(.64,.74,1.12)+vec3(1.06,1.,.865)*day*mix(6.3,1.12,zoom));
  return c+.0025;
}
vec3 starlight(vec3 d){
  float alt=clamp(d.y,0.,1.);
  float air=exp(-.18/max(.076,alt));
  float region=exp(-alt*5.8);
  vec3 eq=equatorial*d;
  vec2 uv=vec2(.5-atan(eq.y,eq.x)/(2.*PI_ASTRO),.5+asin(clamp(eq.z,-1.,1.))/PI_ASTRO);
  // Correct derivatives along the wrap at transit through RA 12h.
  vec2 ux=dFdx(uv),uy=dFdy(uv);
  ux.x-=floor(ux.x+.5);uy.x-=floor(uy.x+.5);
  vec3 sky=textureGrad(starMap,uv,ux,uy).rgb;
  vec3 base=textureLod(starMap,uv,4.).rgb;
  float rho=length(d-toMoon);
  float sep=smoothstep(.01,.326,rho);
  vec3 s=mix(sky*sky,base*base*.206,tele);
  vec3 radiance=s*vec3(2.04,2.15,2.47)*air*mix(.19,1.,sep);
  // Coastal airglow. The main source of horizon glow lies inland.
  float town=pow(max(0.,dot(d.xz,vec2(.936,.351))),4.);
  vec3 night=vec3(.0046,.0075,.0178)+vec3(.034,.025,.024)*region;
  night+=vec3(.046,.024,.006)*town*exp(-alt*6.);
  vec3 c=radiance+night*mix(1.,.39,tele);
  vec3 aureole=vec3(.63,.773,1.0)*(.039*exp(-rho*4.6)+.121*exp(-rho*59.)+.58*exp(-rho*256.));
  c+=aureole*mix(1.,.016,tele);
  // Sphere intersection in the plane of the lunar limb. The distance,
  // illumination vector, libration and pole orientation are topocentric.
  float pixel=max(.00000019,length(fwidth(d))*.32);
  if(rho<moonRadius+2.*pixel){
    vec3 r=(d-toMoon*dot(d,toMoon))/moonRadius;
    float z=sqrt(max(0.,1.-dot(r,r)));
    vec3 normal=normalize(r-toMoon*z);
    float visible=1.-smoothstep(moonRadius-pixel,moonRadius+pixel,rho);
    c=mix(c,lunarSurface(normal,tele)+aureole*.056,visible);
  }
  return c;
}
`;
const additive={
 depthTest:false,depthWrite:false,blending:T.CustomBlending,transparent:false,
 blendSrc:T.OneFactor,blendDst:T.OneFactor,blendEquation:T.AddEquation,
 side:T.DoubleSide
};
export async function skyAssets(){
 const [map,albedo,dem,...objects]=await Promise.all([heavens,lroc,lola,m31,m42,m33,m1].map((url,i)=>texture(url,false,1,i===1||i>2,true)));
 for(const t of [map,albedo,dem])t.wrapS=T.RepeatWrapping;
 return {map,albedo,dem,objects};
}
export function celestial(scene,assets,uniforms){
 const {moon,basis,deep}=obs;
 const eq=new T.Matrix3().set(...basis.flat());
 const sphere=new T.Matrix3().set(...moon.meridian,...moon.east,...moon.pole);
 const zoom=data(0);
 Object.assign(uniforms,{
  starMap:data(assets.map),lroc:data(assets.albedo),lola:data(assets.dem),
  toMoon:data(vec(moon.direction)),phaseSun:data(vec(moon.sun)),
  moonRadius:data(Math.sin(moon.size*.5)),equatorial:data(eq),lunar:data(sphere),tele:zoom
 });
 const group=new T.Group();group.name="Zandvoort • celestial sphere";scene.add(group);
 const points=new T.BufferGeometry();
 let view=catalog.byteOffset%4?catalog.slice():catalog;
 const buf=new T.InterleavedBuffer(new Float32Array(view.buffer,view.byteOffset,view.byteLength/4),8);
 points.setAttribute("position",new T.InterleavedBufferAttribute(buf,3,0));
 points.setAttribute("temperature",new T.InterleavedBufferAttribute(buf,3,3));
 points.setAttribute("strength",new T.InterleavedBufferAttribute(buf,2,6));
 const frac=data(1);
 const sparkles=new T.Points(points,new T.ShaderMaterial({...additive,
  uniforms:{toMoon:uniforms.toMoon,tele:zoom,fraction:frac},
  vertexShader:/*glsl*/`
  attribute vec3 temperature;
  attribute vec2 strength;
  uniform vec3 toMoon;
  uniform float fraction,tele;
  varying vec3 colorFlux;
  void main(){
    vec3 v=position;
    float density=clamp(strength.x,.078,30.);
    float gap=length(v-toMoon);
    float a=exp(-.149/max(.01,v.y))*smoothstep(.022,.145,v.y);
    a*=smoothstep(.005,.029,gap);
    colorFlux=temperature*(a*(.048+.722*density))*fraction;
    vec3 coord=mat3(viewMatrix)*(v*1180.);
    gl_Position=projectionMatrix*vec4(coord,1.);
    gl_PointSize=(1.73+1.67*pow(density,.374))*sqrt(fraction)*(1.+tele*.48);
  }`,
  fragmentShader:/*glsl*/`
   varying vec3 colorFlux;
   void main(){
     vec2 q=gl_PointCoord*2.-1.;
     float d=dot(q,q);
     if(d>1.)discard;
     gl_FragColor=vec4(colorFlux*(exp(-6.65*d)+exp(-2.*d)*.064),0.);
     #include <tonemapping_fragment>
     #include <colorspace_fragment>
   }`
 }));
 sparkles.name="Hipparcos stars and planets";sparkles.frustumCulled=false;
 sparkles.renderOrder=-930;group.add(sparkles);
 for(const [i,obj] of deep.entries()){
  const image=assets.objects[i];
  const rec=sizes[obj.id.toLowerCase()];
  const width=2*Math.tan(obj.width*rad*.5);
  const patch=new T.PlaneGeometry(1,1);
  const anchor=obj.id==='M31'?[.46,.51]:[.5,.5];
  const img=new T.Mesh(patch,new T.ShaderMaterial({...additive,
   uniforms:{target:data(vec(obj.direction)),ex:data(vec(obj.x)),ey:data(vec(obj.y)),
    extent:data(new T.Vector2(width,width*rec.height/rec.width)),origin:data(new T.Vector2(...anchor)),
    captured:data(image),gain:data(obj.gain),tele:zoom},
   vertexShader:/*glsl*/`
    uniform vec3 target,ex,ey;
    uniform vec2 extent,origin;
    varying vec2 coords;
    void main(){
      coords=uv;
      vec2 t=(uv-origin)*extent;
      vec3 dir=target+ex*t.x+ey*t.y;
      gl_Position=projectionMatrix*vec4(mat3(viewMatrix)*(1200.*dir),1.);
    }`,
   fragmentShader:/*glsl*/`
    varying vec2 coords;
    uniform sampler2D captured;
    uniform float gain,tele;
    void main(){
      vec3 light=texture2D(captured,coords).rgb;
      vec2 near=min(coords,1.-coords);
      float edge=1.-smoothstep(.56,.989,length((coords-.5)*2.));
      float border=edge*smoothstep(.0,.10,min(near.x,near.y));
      float exposure=mix(.159,1.,tele);
      gl_FragColor=vec4(light*exposure*gain*border,0.);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }`
  }));
  img.name=obj.id+" • "+obj.label;
  img.frustumCulled=false;img.renderOrder=-944;group.add(img);
 }
 group.visible=false;
 return (enabled,camera,renderer)=>{
  group.visible=enabled;
  zoom.value=enabled?1.-T.MathUtils.smoothstep(camera.fov,2.8,16.):0;
  frac.value=T.MathUtils.clamp(renderer.domElement.height/910,.72,1.47);
 };
}

