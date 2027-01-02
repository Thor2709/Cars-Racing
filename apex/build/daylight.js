import {casterLayer} from "./road-batches";
import * as T from "three";
import {floodlights} from "./pools";
import day from "./env/sun0.webp";
import evening from "./env/sun1.webp";
import morning from "./env/sun2.webp";
import {astronomy,nightFragment,skyAssets,celestial} from './nightsky';
import rays from "./env/sun.json";
import {texture} from "./tiles";
export async function skies(){
 const distant=skyAssets();
 const envs=await Promise.all([day,evening,morning].map(async url=>{
   const dome=await texture(url,false,1,true,true);
   dome.wrapS=T.RepeatWrapping;
   const canvas=document.createElement("canvas");
   canvas.width=1024;canvas.height=512;
   const ctx=canvas.getContext("2d");
   ctx.drawImage(dome.image,0,0,1024,512);
   const env=new T.CanvasTexture(canvas);
   env.mapping=T.EquirectangularReflectionMapping;
   env.colorSpace=T.SRGBColorSpace;
   return {dome,env};
 }));
 const pano=document.createElement("canvas");pano.width=512;pano.height=256;
 const ctx=pano.getContext("2d"),hue=ctx.createLinearGradient(0,0,0,256);
 for(const [k,s] of [[0,"#28366b"],[.37,"#425587"],[.476,"#88738c"],[.5,"#e3b777"],[.526,"#5b5574"],[1,"#26223a"]])hue.addColorStop(k,s);
 ctx.fillStyle=hue;ctx.fillRect(0,0,512,256);
 const night=new T.CanvasTexture(pano);
 night.mapping=T.EquirectangularReflectionMapping;night.colorSpace=T.SRGBColorSpace;
 envs.push({env:night,dome:envs[0].dome});
 envs.night=await distant;
 return envs;
}
const presets=[
 // sun hue, power, x y z, sky, ground, hemi, environment, haze, density, exposure
 [0xffefde,3.087,...rays[0],0xd8eeff,0xb29881,.878,.771,0xc3d1e1,.000439,1.014],
 [0xffb56b,2.36,...rays[1],0xb6caff,0xb17c72,.579,.48,0xd19472,.000936,1.14],
 [0xcbdcff,.417,...astronomy.moon.direction,0x7487b8,0x53557f,.614,.343,0x231f38,.00271,1.198],
 [0xff9a6c,2.02,...rays[2],0xb2d0ff,0xb77a78,.756,.547,0xe0b1a0,.001227,1.189]
];
const grade=[0,.427,1,.353];
const V=T.Vector3;
export const hours=["Day","Sunset","Night","Dawn"];
export function atmosphere(renderer,scene,envs){
 const env=envs[0].dome,stadium=floodlights(scene);
 scene.fog=new T.FogExp2();
 const sun=new T.DirectionalLight(),skyLight=new T.HemisphereLight(),rim=new T.DirectionalLight();
 scene.add(sun,sun.target,skyLight,rim);
 sun.castShadow=true;
 // Keep ordinary scene casters on layer zero alongside rigid vehicle shadows.
 sun.shadow.camera.layers.enable(casterLayer);
 sun.shadow.mapSize.set(2048,2048);
 Object.assign(sun.shadow.camera,{left:-25,right:25,top:25,bottom:-25,near:1,far:181});
 sun.shadow.camera.updateProjectionMatrix();
 sun.shadow.normalBias=.011;
 sun.shadow.bias=-.000128;
 renderer.shadowMap.enabled=true;
 renderer.shadowMap.type=T.PCFShadowMap;
 renderer.toneMapping=T.ACESFilmicToneMapping;
 const u={...T.UniformsUtils.clone(T.UniformsLib.fog),dome:{value:env},stage:{value:0},ray:{value:new V()}};
 const stars=celestial(scene,envs.night,u);
 const sky=new T.Mesh(new T.SphereGeometry(1420,40,18),new T.ShaderMaterial({
  uniforms:u,fog:true,side:T.BackSide,depthWrite:false,
  vertexShader:'varying vec3 dir; void main(){dir=position;gl_Position=projectionMatrix*vec4(mat3(viewMatrix)*position,1.);}',
  fragmentShader: /*glsl*/ `
  ${nightFragment}
  uniform vec3 fogColor;
  uniform sampler2D dome;
  uniform vec3 ray;
  uniform float stage;
  varying vec3 dir;
  void main(){
    vec3 v=normalize(dir);
    vec2 uv=vec2(atan(v.z,v.x)*.159154943+.5,asin(clamp(v.y,-1.,1.))*.31830989+.5);
    float y=clamp(v.y,0.,1.);
    // Longitude jumps from one edge of the photograph to the other in
    // the west. Keep the filtering footprint on the short arc at this seam.
    vec2 dx=dFdx(uv),dy=dFdy(uv);
    dx.x-=floor(dx.x+.5);
    dy.x-=floor(dy.x+.5);
    vec3 c=textureGrad(dome,uv,dx,dy).rgb;
    float d=length(v-ray);
    if(stage<.2){
      c*=vec3(1.02,1.11,1.26);
      c+=vec3(3.,2.85,2.21)*exp(-32.*d);
      c=mix(c,vec3(.65,.73,.856),.52*exp(-36.*y));
    }else if(stage<.38){
      vec3 overcast=c*vec3(.99,1.09,1.33);
      float pearl=smoothstep(.06,.83,c.r);
      vec3 rimlight=vec3(1.,.46,.257)*exp(-y*4.15);
      c=overcast*(vec3(.57,.63,.75)+pearl*.45)+rimlight*(.174+.61*pearl);
      c+=vec3(2.45,.934,.283)*exp(-9.*d)+vec3(.883,.241,.13)*exp(-2.46*d);
    }else if(stage<.8){
      float silver=smoothstep(.19,.88,c.g);
      vec3 zenith=mix(vec3(.98,.349,.121),vec3(.079,.129,.286),smoothstep(.0,.49,y));
      c=zenith*(.32+.78*c.r)+silver*vec3(1.02,.423,.197)*exp(-y*2.3);
      c+=vec3(3.1,1.24,.48)*exp(-3.83*d)+vec3(1.5,.62,.17)*exp(-17.*d);
    }else{
      c=starlight(v);
    }
    if(stage<.8)c+=vec3(6.,5.95,5.1)*(1.-smoothstep(.0045,.0063,d));
    gl_FragColor=vec4(c,1.);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
    // At the edge of the surveyed coast the distance fog reaches the same colour as the sky.
    float horizon=1.-smoothstep(-.023,stage<.2?.078:.103,v.y);
    gl_FragColor.rgb=mix(gl_FragColor.rgb,fogColor,horizon);
  }`
 }));
 sky.frustumCulled=false;
 sky.renderOrder=-1000;
 scene.add(sky);
 let current=-1;
 const light=(time,p,cam,inspect)=>{
    let [col,strength,x,y,z,high,low,hemi,environment,fog,density,exposure]=presets[time];
    if(current!==time){
      current=time;
      const maps=envs[[0,1,3,2][time]];scene.environment=maps.env;u.dome.value=maps.dome;u.stage.value=grade[time];u.ray.value.set(x,y,z).normalize();
      sun.color.setHex(col);sun.intensity=strength;
      skyLight.color.setHex(high);skyLight.groundColor.setHex(low);
      skyLight.intensity=hemi;
      scene.environmentIntensity=environment;
      renderer.toneMappingExposure=exposure;
      scene.fog.color.setHex(fog);
      scene.fog.density=density;
      rim.color.setHex(time===2?0x8676fa:0x94b4fa);
      rim.position.set(-.46,.56,.76);
      rim.intensity=[.196,.342,.455,.31][time];
    }
    const humidity=T.MathUtils.smoothstep(cam.position.y,12.,136.);
   scene.fog.density=density*(1.-humidity*(time===2?.256:time===1?.507:time===0?.724:.391));
   const far=cam.position.y>199?6720:4720;
   if(cam.far!==far){cam.far=far;cam.updateProjectionMatrix();}
   stars(time===2,cam,renderer);
   stadium(p,grade[time]);
    sky.position.copy(cam.position);
    sun.position.set(x,y,z).setLength(86).add(p);
    sun.target.position.copy(p);
    const range=inspect?6.4:29.;
    let s=sun.shadow.camera;
    if(s.top!==range){
       s.top=s.right=range;s.left=s.bottom=-range;
       s.updateProjectionMatrix();sun.shadow.normalBias=inspect?.0027:.015;
    }
    return grade[time];
 };
 light.ray=u.ray.value;return light;
}
