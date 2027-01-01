
// Small-scale occlusion in camera space. The depth neighbourhood is sampled in
// *metres*, so the radius is stable while inspecting a wheel or crossing a bank.
import * as T from 'three';
const linearize=/*glsl*/`
uniform sampler2D eyeDepth;
uniform vec2 pixel;
uniform mat4 undo;
float depthAt(vec2 uv){
 float depth=texture2D(eyeDepth,uv).x;
 return 1./max(0.0001,(2.*depth-1.)*undo[2].w+undo[3].w);
}
`;
const measure=linearize+/*glsl*/`
varying vec2 tex;
vec3 readPoint(vec2 uv){
 return vec3((uv*2.-1.)*vec2(undo[0].x,undo[1].y)+undo[3].xy,-1.)*depthAt(uv);
}
vec3 along(vec2 uv,vec2 delta,vec3 pos){
 vec3 a=pos-readPoint(uv-delta);
 vec3 b=readPoint(uv+delta)-pos;
 return abs(a.z)<abs(b.z)?a:b;
}
void main(){
 vec2 uv=(floor(tex/pixel)+.5)*pixel;
 vec3 p=readPoint(uv);
 float depth=-p.z;
 float value=0.;
 if(depth<130.){
   vec3 dx=along(uv,vec2(pixel.x,0.),p);
   vec3 dy=along(uv,vec2(0.,pixel.y),p);
   vec3 n=normalize(cross(dx,dy));
   // A short spiral covers both panel seams and the larger cues where
   // people, buildings and cars contact the surface. No temporal noise.
   float rot=6.2831853*fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));
   vec2 v=vec2(cos(rot),sin(rot));
   float scale=1./(2.*depth*pixel.y*undo[1].y);
   float extent=clamp(.105+depth*.16,.135,3.2);
   float radius=clamp(extent*scale,5.,54.);
   float bias=depth*.00024;
   for(int i=0;i<15;i++){
     float t=(float(i)+.5)/15.;
     vec2 q=uv+floor(v*(2.+t*t*radius)+.5)*pixel;
     vec3 d=readPoint(q)-p;
     float dd=dot(d,d);
     float line=max(0.,(dot(n,d)-bias)*inversesqrt(max(.00000001,dd))-.076);
     value+=line*max(0.,1.-dd/(extent*extent));
     v=mat2(-.73736887,.67549029,-.67549029,-.73736887)*v;
   }
   value*=.16*(1.-smoothstep(74.,130.,depth));
 }
 gl_FragColor=vec4(clamp(value,0.,.86),depth,0.,1.);
}
`;
export const shading=linearize+/*glsl*/`
 uniform sampler2D occlusion;
 uniform vec2 stepHalf;
 float bounceLoss(vec2 p){
   float total=0.,den=.038;
   float d=depthAt(p);
   if(d>=130.)return 1.;
   vec2 origin=floor(p/stepHalf)+.5;
   for(int i=-1;i<=1;i++){
     for(int j=-1;j<=1;j++){
       vec2 q=(origin+vec2(float(i),float(j)))*stepHalf;
       vec2 m=texture2D(occlusion,q).rg;
       float distance=(d-m.y)/(.014*d+.009);
       vec2 u=(q-p)/stepHalf;
       float w=1./(1.+1.31*dot(u,u)+distance*distance);
       total+=m.x*w;
       den+=w;
     }
   }
   return max(.29,1.-total/den*.92);
 }
`;
export function contactField(base,filter){
 base.depthTexture=new T.DepthTexture(1,1,T.UnsignedIntType);
 const field=new T.WebGLRenderTarget(1,1,{
    type:T.HalfFloatType,format:T.RGFormat,depthBuffer:false,stencilBuffer:false,
    minFilter:T.NearestFilter,magFilter:T.NearestFilter});
 const uniforms={eyeDepth:{value:base.depthTexture},occlusion:{value:field.texture},
    pixel:{value:new T.Vector2()},stepHalf:{value:new T.Vector2()},undo:{value:new T.Matrix4()}};
 const mat=filter(measure,uniforms);
 return {
   uniforms,
   draw(pass,camera){
     const w=Math.ceil(base.width*.5),h=Math.ceil(base.height*.5);
     field.setSize(w,h);
     uniforms.undo.value.copy(camera.projectionMatrixInverse);
     uniforms.pixel.value.set(1/base.width,1/base.height);
     uniforms.stepHalf.value.set(1/w,1/h);
     pass(mat,field);
   }
 };
}

