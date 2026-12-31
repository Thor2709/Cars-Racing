
// Local, box-projected image-based lighting for the vehicle lacquer, glass and brightwork.
// In motion we draw one face at a time into a second cube. The front texture is never read
// and written at once. The two maps are small and independent of the 4K paint option.
import * as T from 'three';

const sample=/*glsl*/`
 uniform samplerCube circuitProbe;
 uniform vec4 probePoint;
 uniform mat3 enclosure;
 uniform vec3 limits;
 uniform vec3 mirrorGain;

 vec3 trackReflection(vec3 dir, vec3 sky, float rough){
   if(probePoint.w<.001||rough>.82)return sky;
   vec3 v=cameraPosition-vViewPosition*mat3(viewMatrix)-probePoint.xyz;
   vec3 a=v*enclosure;
   float reflectWeight=(1.-smoothstep(7.,58.,length(v)))*probePoint.w;
   if(reflectWeight<.001)return sky;
   vec3 d=dir*enclosure;
   // The floor is the actual banked road plane. A wider virtual box represents
   // the surrounding spectator side and pit structures. Clamp for distant rivals.
   vec3 q=clamp(a,vec3(-limits.x*.8,-.906,-12.),vec3(limits.y*.8,3.7,12.));
   vec3 signD=step(vec3(.0),d);
   vec3 extent=mix(vec3(-limits.x,-1.16,-limits.z),vec3(limits.y,15.,limits.z),signD);
   vec3 hit=(extent-q)/(d+mix(vec3(-.000001),vec3(.000001),signD));
   float dist=min(hit.x,min(hit.y,hit.z));
   vec3 coord=enclosure*(q+d*dist);
   float width=clamp(rough*.84+rough*rough*.46,.0,1.);
   float lod=clamp(6.879*width+.24,0.,7.);
   vec3 sceneColor=textureLod(circuitProbe,coord,lod).rgb*mirrorGain;
   float mixRatio=reflectWeight*(1.-smoothstep(.24,.82,rough))*.951;
   return mix(sky,min(sceneColor,vec3(8.)),mixRatio);
 }
`;
const reflections=sample+T.ShaderChunk.envmap_physical_pars_fragment
 .replace("return envMapColor.rgb * envMapIntensity;","return trackReflection(reflectVec,envMapColor.rgb*envMapIntensity,roughness);");
export function reflectionsOnCircuit(renderer,scene,grounds){
 const cube=()=>new T.WebGLCubeRenderTarget(192,{
    type:renderer.extensions.has("EXT_color_buffer_float")?T.HalfFloatType:T.UnsignedByteType,
    generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter,magFilter:T.LinearFilter});
 const maps=[cube(),cube()];
 const camera=new T.CubeCamera(.085,1780,maps[0]);
 camera.coordinateSystem=renderer.coordinateSystem;
 camera.updateCoordinateSystem();
 const spot=new T.Vector4(),basis=new T.Matrix3(),box=new T.Vector3(),bright=new T.Vector3();
 const next=new T.Vector3(),last=new T.Vector3(1e4,1e4,1e4);
 const basisDst=new T.Matrix3(),boxDst=new T.Vector3();
 const props={
   circuitProbe:{value:maps[0].texture},probePoint:{value:spot},
   enclosure:{value:basis},limits:{value:box},mirrorGain:{value:bright}
 };
 const rotate=new T.Matrix4(),skip=[];
 grounds.traverse(o=>{
   if(!o.isMesh)return;
   if(o.name==="Mown verge"||o.name==="Dune grass"||o.name.startsWith('Kerbs '))skip.push(o);
 });
 const seen=new WeakSet();
 function install(root){
   root.traverse(o=>{
     const m=o.material;
     if(!m?.isMeshStandardMaterial||seen.has(m))return;
     seen.add(m);
     if(m.name==='Gaze'||m.name==='Moulded sidewall'||m.emissiveMap)return;
     const key=m.customProgramCacheKey(),before=m.onBeforeCompile.bind(m);
     m.customProgramCacheKey=()=>key+"Mirror";
     m.onBeforeCompile=(s,r)=>{
       before(s,r);
       Object.assign(s.uniforms,props);
       s.fragmentShader=s.fragmentShader.replace('#include <envmap_physical_pars_fragment>',reflections);
     };
   });
 }
 const order=[0,1,4,5,2,3];
 const hide=[];
 let stage=-1,slot=-1,age=0,index=0,slotMenu=false;
 function update(f,p,lane,high,hour,instant,fleet){
   if(!high){spot.w=0;stage=-1;slot=-1;return;}
   age++;
   const ready=hour===slot && instant===slotMenu;
   const first=!ready;
   if(first){stage=-1;slot=hour;slotMenu=instant;}
   if(stage<0){
     const d=last.distanceToSquared(p);
     if(ready && d<(instant?.364:49.))return;
     if(!instant&&ready&&age<8)return;
     age=0;stage=0;
     next.copy(p).addScaledVector(f.u,1.16);
     basisDst.setFromMatrix4(rotate.makeBasis(f.r,f.u,f.f));
     boxDst.set(Math.max(7.,12.86+lane),Math.max(7.,10.97-lane),26.);
     camera.position.copy(next);camera.updateMatrixWorld(true);
     last.copy(p);
   }
   // Re-use the near shadow map once for all six views. Do not bake the player into their own bodywork.
   let target=renderer.getRenderTarget(), auto=renderer.shadowMap.autoUpdate;
   const dst=maps[1-index];
   renderer.shadowMap.autoUpdate=false;
   if(first)renderer.shadowMap.needsUpdate=true;
   const n=(first||instant)?6:1;
   for(const o of skip)if(o.visible){o.visible=false;hide.push(o);}
   for(const car of fleet)if(car?.root.visible){car.root.visible=false;hide.push(car.root);}
   try{
     for(let i=0;i<n&&stage<6;i++){
       let face=order[stage++];
       dst.texture.generateMipmaps=stage===6;
       renderer.setRenderTarget(dst,face);
       renderer.render(scene,camera.children[face]);
     }
   }finally{
     for(let q of hide)q.visible=true;
     hide.length=0;
     renderer.setRenderTarget(target);
     renderer.shadowMap.autoUpdate=auto;
   }
   if(stage>=6){
     index=1-index;
     props.circuitProbe.value=maps[index].texture;
     basis.copy(basisDst);box.copy(boxDst);
     spot.set(next.x,next.y,next.z,1.);
     bright.setScalar([1.53,1.29,1.87,1.44][hour]);
     stage=-1;
   }
 }
 return {update,install};
}

