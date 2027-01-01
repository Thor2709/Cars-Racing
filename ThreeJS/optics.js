import * as T from 'three';
import {contactField,shading} from './occlusion';
// Linear-light render path. Mip radii loosely model diffusion in a camera lens.
const vertexShader=/*glsl*/ `
varying vec2 tex;
void main(){
 tex=uv;
 gl_Position=vec4(position.xy,0.,1.);
}`;
const reduce=/*glsl*/ `
varying vec2 tex;
uniform sampler2D src;
uniform vec2 stepUV;
uniform float knee;
vec3 exposure(vec2 coord){
 vec3 c=texture2D(src,coord).rgb;
 if(knee>0.){
  float peak=max(max(c.x,c.y),c.z);
  float excess=clamp(peak-knee+.58,0.,1.16);
  c*=max(peak-knee,excess*excess*.431)/max(peak,.00001);
  c=min(c,vec3(12.));
 }
 return c;
}
void main(){
 vec2 d=stepUV*.636;
 vec3 c=exposure(tex)*4.;
 c+=exposure(tex+d)+exposure(tex-d)+exposure(tex+vec2(d.x,-d.y))+exposure(tex+vec2(-d.x,d.y));
 gl_FragColor=vec4(c*.125,1.);
}`;
const blur=/*glsl*/ `
varying vec2 tex;
uniform sampler2D src;
uniform vec2 stepUV;
void main(){
 vec3 c=texture2D(src,tex).rgb*.227027;
 c+=(texture2D(src,tex+stepUV*1.384615).rgb+texture2D(src,tex-stepUV*1.384615).rgb)*.3162162;
 c+=(texture2D(src,tex+stepUV*3.230769).rgb+texture2D(src,tex-stepUV*3.230769).rgb)*.07027027;
 gl_FragColor=vec4(c,1.);
}`;
const finish=shading+/*glsl*/ `
varying vec2 tex;
uniform sampler2D sceneBuffer,band0,band1,band2,band3,band4;
uniform float spread;
uniform float grade;
uniform vec2 stepUV;
void main(){
 vec3 c=texture2D(sceneBuffer,tex).rgb;
 float shade=bounceLoss(tex);
 c*=mix(vec3(shade),vec3(1.),smoothstep(vec3(1.12),vec3(4.22),c));
 vec3 bounce=texture2D(band0,tex).rgb*.34+texture2D(band1,tex).rgb*.294;
 bounce+=texture2D(band2,tex).rgb*.217+texture2D(band3,tex).rgb*.205+texture2D(band4,tex).rgb*.16;
 c+=bounce*spread;
 vec2 m=(tex-.5)*vec2(1.24,1.);
 float v=dot(m,m);
 c*=1.-smoothstep(.06,.87,v)*.254;
 gl_FragColor=vec4(c,1.);
 #include <tonemapping_fragment>
 // Preserve saturated tail light and nitrous colours at the top of the curve.
 vec3 sr=gl_FragColor.rgb;
 float lum=dot(sr,vec3(.21,.72,.07));
 gl_FragColor.rgb=max(vec3(0.),mix(vec3(lum),sr,1.07+.057*grade));
 #include <colorspace_fragment>
 float jitter=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));
 gl_FragColor.rgb+=(jitter-.5)/255.;
}`;
const V=T.Vector2;
const sampler=()=>({value:null});
function filter(fragmentShader,uniforms){
 return new T.ShaderMaterial({vertexShader,fragmentShader,uniforms,depthTest:false,depthWrite:false});
}
export const broadcast=()=>({source:{value:null},live:{value:0}});
export function optics(renderer,tv){
 const available=renderer.extensions.has('EXT_color_buffer_float');
 const scene=new T.Scene(),quad=new T.Mesh(new T.PlaneGeometry(2,2)),cam=new T.OrthographicCamera();
 const rt=(depthBuffer=false)=>new T.WebGLRenderTarget(1,1,{
   type:T.HalfFloatType,depthBuffer,stencilBuffer:false,
   minFilter:T.LinearFilter,magFilter:T.LinearFilter,
   samples:depthBuffer&&renderer.capabilities.maxSamples>=4?4:0});
 const base=rt(true),levels=Array.from({length:5},()=>[rt(),rt()]);
 quad.frustumCulled=false;
 scene.add(quad);
 const box=filter(reduce,{src:sampler(),stepUV:{value:new V()},knee:{value:0}});
 const gauss=filter(blur,{src:sampler(),stepUV:{value:new V()}});
 // A previous-frame display bus makes the 11 large screens function without rendering
 // additional world views. It is bypassed in the fast mode and the inspection area.
 const screen=rt(),frameCopy=filter(/*glsl*/`
  varying vec2 tex;
  uniform sampler2D src;
  uniform vec2 aspect;
  void main(){
    vec2 q=(tex-.5)*aspect+.5;
    vec3 c=texture2D(src,q).rgb;
    gl_FragColor=vec4(c/(vec3(.84)+c*.67),1.);
  }
 `,{src:{value:base.texture},aspect:{value:new V()}});
 screen.setSize(384,216);
 const ao=contactField(base,filter);
 const output=filter(finish,{
   ...ao.uniforms,
   sceneBuffer:{value:base.texture},grade:{value:0},spread:{value:.51},stepUV:{value:new V()},
   ...Object.fromEntries(levels.map(([m],j)=>['band'+j,{value:m.texture}]))
 });
 let w=0,h=0;
 function pass(mat,dst){
   quad.material=mat;
   renderer.setRenderTarget(dst);
   renderer.render(scene,cam);
 }
 const pixel=new V();
 return (world,camera,dark,enable,relay=false)=>{
   if(!relay||!enable||!available)tv.live.value=0;
   if(!available || !enable){
     renderer.setRenderTarget(null);
     renderer.render(world,camera);
     return;
   }
   renderer.getDrawingBufferSize(pixel);
   if(w!==pixel.x||h!==pixel.y){
     w=pixel.x;h=pixel.y;
     base.setSize(w,h);
     output.uniforms.stepUV.value.set(1/w,1/h);
     levels.forEach((passes,j)=>passes.forEach(dst=>dst.setSize(Math.max(1,w>>(j+1)),Math.max(1,h>>(j+1)))));
   }
   renderer.setRenderTarget(base);
   renderer.render(world,camera);
   ao.draw(pass,camera);
   let source=base;
   for(const [lo,hi] of levels){
     box.uniforms.src.value=source.texture;
     box.uniforms.knee.value=source===base?1.41-.766*dark:-1.;
     box.uniforms.stepUV.value.set(1/source.width,1/source.height);
     pass(box,lo);
     gauss.uniforms.src.value=lo.texture;
     gauss.uniforms.stepUV.value.set(1/lo.width,0);
     pass(gauss,hi);
     gauss.uniforms.src.value=hi.texture;
     gauss.uniforms.stepUV.value.set(0,1/lo.height);
     pass(gauss,lo);
     source=lo;
   }
   output.uniforms.grade.value=dark;
   output.uniforms.spread.value=.185+.34*dark;
   if(relay){
     const ratio=w/h*9/16;
     frameCopy.uniforms.aspect.value.set(Math.min(1,1/ratio),Math.min(1,ratio));
     pass(frameCopy,screen);
     tv.source.value=screen.texture;tv.live.value=1;
   }
   pass(output,null);
 };
}

