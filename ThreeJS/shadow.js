// Static geometry gets its own wider shadow field. It moves in large steps, with a stable
// light-space pixel grid. Dynamic cars keep Three's high resolution per-frame shadow.
import * as T from "three";
const declaration=`
 #if defined(USE_SHADOWMAP) && (NUM_DIR_LIGHT_SHADOWS > 0)
   #define WIDE_COVERAGE
   varying vec3 wideCoord;
 #endif
`;
const coverage=declaration+/*glsl*/`
#if defined(USE_SHADOWMAP) && (NUM_DIR_LIGHT_SHADOWS > 0)
 uniform sampler2D terrainDepth;
 uniform vec2 wideStep;
 float staticSun(vec4 nearCoord,float primary){
   vec2 q=abs(nearCoord.xy-.5);
   float frac=smoothstep(.412,.497,max(q.x,q.y));
   if(frac<=.001)return primary;
   vec3 p=wideCoord;
   float fade=1.-smoothstep(.396,.499,max(abs(p.x-.5),abs(p.y-.5)));
   if(fade<=.002)return primary;
   vec2 cell=p.xy/wideStep-.5;
   vec2 f=fract(cell);
   vec2 a=(floor(cell)+.5)*wideStep;
   float d=p.z-.000094;
   float aa=step(d,texture2D(terrainDepth,a).r);
   float ba=step(d,texture2D(terrainDepth,a+vec2(wideStep.x,0.)).r);
   float ab=step(d,texture2D(terrainDepth,a+vec2(0.,wideStep.y)).r);
   float bb=step(d,texture2D(terrainDepth,a+wideStep).r);
   float value=mix(mix(aa,ba,f.x),mix(ab,bb,f.x),f.y);
   return mix(primary,.086+.914*value,frac*fade);
 }
#endif
`;
export function widerShadows(renderer,scene,weather){
 const size=Math.min(2048,renderer.capabilities.maxTextureSize);
 const target=new T.WebGLRenderTarget(size,size,{
   minFilter:T.NearestFilter,magFilter:T.NearestFilter,format:T.RedFormat,
   depthTexture:new T.DepthTexture(size,size,T.UnsignedIntType)
 });
 const cast=new T.Scene(),camera=new T.OrthographicCamera(-174,174,174,-174,2,1260);
 const depth=new T.MeshDepthMaterial({side:T.DoubleSide,colorWrite:false});
 const matrix=new T.Matrix4();
 const uniforms={terrainDepth:{value:target.depthTexture},wideMatrix:{value:matrix},wideStep:{value:new T.Vector2(1/size,1/size)}};
 const patched=new WeakSet();
 const lighting=T.ShaderChunk.lights_fragment_begin.replace(/getShadow\( directionalShadowMap.+? \)/g,
     match=>'staticSun(vDirectionalShadowCoord[ i ], '+match+')');
 function install(root){
   root.traverse(o=>{
     const m=o.material;
     if(!m?.isMeshStandardMaterial||patched.has(m))return;
     patched.add(m);
     const compile=m.onBeforeCompile.bind(m),key=m.customProgramCacheKey();
     m.customProgramCacheKey=()=>key+"wide";
     m.onBeforeCompile=(s,r)=>{
       compile(s,r);
       Object.assign(s.uniforms,uniforms);
       s.vertexShader=declaration+'uniform mat4 wideMatrix;\n'+s.vertexShader.replace('#include <shadowmap_vertex>',`
        #include <shadowmap_vertex>
        #if defined(USE_SHADOWMAP) && (NUM_DIR_LIGHT_SHADOWS > 0)
        wideCoord=(wideMatrix*vec4(worldPosition.xyz+shadowWorldNormal*.106,1.)).xyz*.5+.5;
        #endif`);
       s.fragmentShader=coverage+s.fragmentShader.replace('#include <lights_fragment_begin>',lighting);
     };
   });
 }
 scene.updateMatrixWorld(true);
 scene.traverse(o=>{
   if(!o.isMesh||(!o.castShadow&&!o.name.startsWith("Dunes ")))return;
   if(o.material?.transparent||o.geometry.isInstancedBufferGeometry)return;
   const copy=new T.Mesh(o.geometry,depth);
   copy.matrixAutoUpdate=false;
   copy.matrix.copy(o.matrixWorld);
   cast.add(copy);
 });
 install(scene);
 let slot=-1;
 const center=new T.Vector3(),sun=new T.Vector3(),gx=new T.Vector3(),gy=new T.Vector3();
 function update(p,hour,high){
   if(!high||slot===hour&&center.distanceToSquared(p)<3400)return;
   slot=hour;
   center.copy(p);
   sun.copy(weather.ray);
   gx.set(sun.z,0,-sun.x).normalize();
   gy.crossVectors(sun,gx).normalize();
   const height=Math.min(174,174*Math.abs(sun.y)+32);
   camera.top=height;camera.bottom=-height;
   camera.updateProjectionMatrix();
   for(const [axis,du] of [[gx,348/size],[gy,height*2/size]]){
     const d=center.dot(axis);
     center.addScaledVector(axis,Math.round(d/du)*du-d);
   }
   camera.position.copy(center).addScaledVector(sun,632);
   camera.lookAt(center);
   camera.updateMatrixWorld(true);
   matrix.multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse);
   const hold=renderer.getRenderTarget(),auto=renderer.shadowMap.enabled;
   renderer.shadowMap.enabled=false;
   renderer.setRenderTarget(target);
   renderer.render(cast,camera);
   renderer.setRenderTarget(hold);
   renderer.shadowMap.enabled=auto;
 }
 return {install,update};
}
