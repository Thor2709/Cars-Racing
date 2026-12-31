import * as T from "three";
// In metres at the lip of each exhaust, including the side pipes. The ray integrates
// a cool core, turbulent mixing layer and tip against the opaque scene depth.
const vertexShader = /*glsl*/ `
varying vec3 port;
varying vec3 eye;
void main(){
  port=position;
  eye=(inverse(modelViewMatrix)*vec4(0.,0.,0.,1.)).xyz;
  gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);
}`;
const fragmentShader = /*glsl*/ `
varying vec3 port;
varying vec3 eye;
uniform float phase;
uniform float seed;
uniform vec3 hot, body, veil;
uniform float strength;
uniform float burst;
uniform float rake;
uniform float slender;
float hash(vec3 p) {
  p=fract(p*vec3(.1277,.161,.119));
  p+=dot(p,p.yzx+19.19);
  return fract((p.x+p.y)*p.z);
}
float vapour(vec3 p){
  vec3 i=floor(p),f=fract(p);
  f=f*f*(3.-2.*f);
  vec2 e=vec2(0.,1.);
  return mix(mix(mix(hash(i),hash(i+e.yxx),f.x),mix(hash(i+e.xyx),hash(i+e.yyx),f.x),f.y),
             mix(mix(hash(i+e.xxy),hash(i+e.yxy),f.x),mix(hash(i+e.xyy),hash(i+e.yyy),f.x),f.y),f.z);
}
void main(){
  vec3 ray=normalize(port-eye);
  vec3 f=(mix(vec3(-1.,-1.,0.),vec3(1.),step(vec3(.0),ray))-port)/(ray+vec3(.0000001));
  float exitD=max(.001,min(f.x,min(f.y,f.z)));
  float rate=phase*(2.26+seed*.3);
  float stretch=.87+.035*sin(rate*13.7+seed)+.053*cos(rate*6.3+seed*2.);
  float stepD=exitD/float(SLICES);
  float jitter=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));
  vec3 pos=port+ray*(jitter*stepD);
  vec3 light=vec3(0.);
  float dt=stepD*mix(1.,slender,abs(ray.z));
  float thru=1.;
  for(int i=0;i<SLICES;i++){
    float t=pos.z/stretch;
    vec2 q=pos.xy;
    q.x-=rake*t*t;
    q.y-=.075*t*t;
    vec2 sway=vec2(sin(t*11.5-rate*3.3+seed),cos(t*16.3-rate*3.9+seed));
    q-=sway*(.014+.064*t);
    float r=length(q);
    float waist=(.23+.36*sin(min(1.,t)*2.68))*(1.-.84*smoothstep(.22,1.13,t));
    if(t<1.12 && r<waist*1.71){
      vec3 coord=vec3(q*vec2(6.95,6.54),t*5.17-rate*2.35)+seed;
      coord.xy+=.182*vec2(cos(t*12.74+rate*.56),sin(t*17.05-rate*.36));
      float n=vapour(coord)*.65+vapour(coord*2.48+vec3(-rate*.6,0.,0.))*.26+vapour(coord*4.7)*.09;
      float edge=(n-.48)*(.92+1.41*t);
      float flare=vapour(vec3(q*14.,t*3.-rate*3.4)+seed*.63);
      float seam=abs(fract(flare*2.41+edge*.73+t*.14)-.5);
      float streak=exp(-51.4*seam)*smoothstep(.025,.315,t)*step(flare,.721);
      float shell=r/waist+edge;
      float fade=(1.-smoothstep(.243,1.052,t+.29*edge))*(.784+.349*n);
      float shock=.1*cos(t*33.-rate*3.)*exp(-t*4.);
      float inner=(1.-smoothstep(.31,.78+shock,shell))*(1.-smoothstep(.035,.38,t+.076*edge));
      float tongue=smoothstep(.48,.87,flare)*smoothstep(.038,.31,t);
      float outer=1.-smoothstep(.105,1.21,shell);
      float wisp=exp(-abs(shell-.751)*17.6)*(1.-t*.375);
      float disk=smoothstep(.15,.53,n);
      vec3 gas=body*(outer*.117+disk*wisp*.65)+veil*(.01*outer+.32*wisp+.167*outer*t+1.69*tongue*outer)*disk;
      gas*=.342+smoothstep(.23,.63,n)*.939;
      gas+=hot*inner*(.72+disk*1.37);
      gas+=veil*outer*(streak*(.717+2.38*t)+.69*wisp)*burst;
      gas+=mix(veil,hot,.457)*smoothstep(.63,.91,flare)*(.36+.792*disk)*outer;
      // Keep a blue, nearly cylindrical injection cone just past the lip.
      gas+=hot*.911*(1.-smoothstep(.151,.206,r))*(1.-smoothstep(.079,.26,t));
      #ifdef SIDE_BANK
      // Retain luminous gas between the narrow flame fronts. The envelope
      // is still sampled through the turbulent field and fades at the tip.
      gas+=veil*(.051+.439*t)*outer*(.61+.862*disk);
      #endif
      light+=thru*dt*gas*fade*.79;
      thru*=exp(-dt*fade*outer*1.63);
    }
    pos+=ray*stepD;
  }
  gl_FragColor=vec4(light*strength,1.);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;
const jets=[
  [[.009,1.33,6.7],[1.19,.019,3.4],[3.93,.067,5.]],
  [[.186,3.4,6.5],[.007,.43,4.15],[.037,3.14,5.78]],
  [[.021,3.58,4.8],[.066,3.83,.083],[1.06,4.57,.018]],
  [[6.4,5.93,2.19],[4.88,.598,.002],[5.28,2.36,.003]],
];
const V=T.Vector3;
const forward=new V(0,0,1);
export function flame(body,id,slot,port){
 const [x,y,z,nx,ny,nz,r,l,aspect]=port;
 const [inside,outer,tip]=jets[id];
 const center=new V(x,y,z);
 const u={
   burst:{value:id===2?1.816:id===0?1.12:id===3?1.71:.731},phase:{value:0},seed:{value:slot*2.193+id*.528},
   strength:{value:1},rake:{value:0},slender:{value:1},
   hot:{value:new V(...inside)},body:{value:new V(...outer)},veil:{value:new V(...tip)}
 };
 const mat=new T.ShaderMaterial({
   transparent:true,depthWrite:false,blending:T.AdditiveBlending,
   uniforms:u,vertexShader,fragmentShader,defines:{SLICES:id===3?27:26,...(id===3?{SIDE_BANK:1}:{})}
 });
 const fire=new T.Mesh(new T.BoxGeometry(2,2,1).translate(0,0,.5),mat);
 const normal=new V(nx,ny,nz).normalize(),direction=normal.clone();
 fire.name="Plume "+slot;
 fire.visible=false;
 fire.position.copy(center).addScaledVector(normal,-.012);
 fire.renderOrder=3;
 body.add(fire);
 return function(t,amount,speed,dark,energy=1){
    fire.visible=amount>.022&&(id!==3||energy>.114);
    if(!fire.visible)return;
    const phase=slot*1.227;
    const pulse=1+.058*Math.sin(t*56.37+phase)+.101*Math.sin(t*29.62-phase*.32);
    const side=id===3;
    const length=side?l*Math.pow(amount,1.416)*(.098+1.197*Math.sqrt(energy))*pulse:
             l*Math.pow(amount,.729)*pulse*[1.11,1.04,1.25][id];
    const spread=side?r*(3.16+2.29*amount)*(.72+.28*energy):
             r*[4.65,3.12,5.83][id]*(.52+.48*Math.sqrt(amount));
    fire.scale.set(spread*aspect,spread,length);
    u.slender.value=Math.min(5.9,length/spread);
    u.phase.value=t;
    u.strength.value=(.537+amount*.426)*(1.-.331*dark)*(1.+.11*Math.cos(t*31.+phase));
    if(side){
       u.strength.value*=(1.504-.463*amount)*Math.pow(energy,.61);
       direction.copy(normal);
       direction.y*=.632+.442*amount;
       direction.z+=(.0147-.0036*amount)*speed;
       direction.normalize();
       u.rake.value=Math.sign(-nx)*Math.min(.26,speed*.0069);
    }
    fire.quaternion.setFromUnitVectors(forward,direction);
 };
}
