import * as T from "three";
import guide from "./env/rails.bin";
import {add} from "./tiles";
import {signage,sampleInk} from "./signage";
const vary="varying vec2 localUV; varying vec4 profile;\n";
function custom(m,key,modify){
 m.customProgramCacheKey=()=>key;
 m.onBeforeCompile=shader=>{
   shader.vertexShader=vary+"attribute vec4 details;\n"+shader.vertexShader.replace("#include <begin_vertex>","#include <begin_vertex>\n localUV=uv;profile=details;");
   shader.fragmentShader=vary+shader.fragmentShader;
   modify(shader);
 };
}
function guardMaterial(ink){
 const m=new T.MeshStandardMaterial({color:0xffffff,side:T.DoubleSide,roughness:.81});
 m.name="Galvanized steel, concrete and modular protection";
 custom(m,"crashRail",s=>{
   s.uniforms.fascia={value:ink};
   s.fragmentShader=sampleInk+s.fragmentShader.replace("#include <map_fragment>",/*glsl*/`
    vec2 v=localUV;
    float course=profile.z;
    float style=profile.x;
    float metal=0.;
    float gloss=.83;
    float metalAA=min(.38,.48*fwidth(v.y));
    float alongAA=min(.5,fwidth(v.x));
    float picket=abs(fract(course*.2483+.5)-.5)*4.028;
    float var0=.81+.19*fract(sin(floor(course*.2483)*8.17)*57.654);
    vec3 base=vec3(.4);
    float seam=0.;
    if(style<.5){
      vec2 rib=vec2(picket,mod(v.y-.056,.311));
      float stripe=cos((rib.y-.078)*40.4);
      float bolt=(1.-smoothstep(.016,.032+alongAA*.2,length(vec2(rib.x,rib.y-.155))))*(1.-smoothstep(.02,.17,alongAA));
      float ridge=(.67+.278*stripe)*(1.-smoothstep(.035,.172,metalAA));
      float joint=smoothstep(.001,.014+metalAA,abs(rib.y-.155));
      float shade=mix(.731,ridge+.8*smoothstep(.049,.162,metalAA),.75-.56*profile.y);
      base=vec3(.381,.426,.467)*var0*shade*(.67+.33*joint)+bolt*.36;
      metal=.52;gloss=.435;
    }else if(style<1.5){
      float joint=smoothstep(.001,.016+alongAA*.11,picket);
      float salt=sin(course*7.31+sin(course*6.45))*sin(course*29.);
      float wash=.898+.091*var0+.05*salt;
      base=(profile.y>7.?vec3(.013,.122,.043):vec3(.444,.443,.405))*wash*(.55+.45*joint);
      float strip=abs(v.y-.913);
      base*=.63+.37*smoothstep(.012,.292,v.y);
      base*=.86+.14*smoothstep(.001,.006+metalAA,strip);
    }else if(style<2.5){
      float band=abs(fract(course*.428)-.5)*2.334;
      float belt=1.-smoothstep(.02,.059+alongAA*.15,band);
      float lip=.86+.14*smoothstep(.0,.029,abs(mod(v.y+.019,.292)-.008));
      base=mix(vec3(.019,.021,.024),vec3(.072,.073,.081),belt)*lip;
      base*=.8+.22*smoothstep(.4,1.17,v.y);
      gloss=.66;
    }else if(style<3.5){
      vec2 disc=fract((v+vec2(.33,.118))/.69)-.5;
      float d=length(disc);
      float radius=smoothstep(.204,.244,d)*(1.-smoothstep(.467,.504,d));
      base=vec3(.004,.004,.005)+radius*vec3(.022,.024,.026);
      gloss=.733;
    }else if(style<4.5){
      float joint=abs(fract(course*.6666)-.5)*1.5;
      float pad=mod(floor(course*.6666+.5),4.);
      float dark=1.-smoothstep(.01,.042+alongAA*.21,joint);
      base=mix(vec3(.028,.03,.034),vec3(.613,.026,.013),1.-step(2.,pad));
      base*=1.-.81*dark;
      gloss=.61;
    }else if(style<5.5){
      base=vec3(.257,.293,.316)*(.696+.3*step(.54,profile.y));
      metal=.452;gloss=.487;
    }else if(style<6.5){
      base=(profile.y>1.5?vec3(.085,.376,.138):vec3(.43,.42,.392))*var0;
    }else{
      base=lettering(profile.y,v);
      float eyelet=length(vec2(min(fract(v.x),1.-fract(v.x))*5.,abs(abs(v.y-.5)-.464)));
      float grommet=1.-smoothstep(.014,.021+metalAA,eyelet);
      float hem=smoothstep(.0,.027,min(v.y,1.-v.y));
      float grain=sin(course*3.+sin(v.y*6.28))*sin(course*4.328)*.021;
      base=base*(.923+grain)*(.851+.149*hem)+.18*grommet;
      gloss=.654;
    }
    diffuseColor.rgb=base;
   `).replace("#include <roughnessmap_fragment>","float roughnessFactor=gloss;")
     .replace("#include <metalnessmap_fragment>","float metalnessFactor=metal;");
 });
 return m;
}
function meshFence(){
 const wire=new T.MeshBasicMaterial({color:0xffffff,side:T.DoubleSide,transparent:true,depthWrite:false});
 wire.forceSinglePass=true;
 wire.name="Catch fence and tension lines";
 custom(wire,"galvanizedNet",s=>{
   s.fragmentShader=`
    float meshWire(float coord,float width){
      float f=max(.001,fwidth(coord)*.57);
      float val=1.-smoothstep(max(width-f,0.),width+f,abs(fract(coord+.5)-.5));
      val*=min(1.,width*1.75/f);
      return mix(val,width*2.,smoothstep(.36,1.03,f));
    }
    `+s.fragmentShader.replace("#include <map_fragment>",/*glsl*/`
     vec2 a=localUV;
     float x=meshWire(a.x*6.59,.014);
     float y=meshWire(a.y*11.605,.023);
     float cable=meshWire((a.y-.22)*1.872,.0122);
     float tie=meshWire(a.x*.986,.005);
     float wire=1.-(1.-x)*(1.-y)*(1.-cable)*(1.-tie);
     diffuseColor=vec4(mix(vec3(.028,.032,.034),vec3(.131,.156,.179),.19+cable*.44+y*.15),wire*.912);
    `);
 });
 return wire;
}
function geometry(w,n,pass){
 const count=w.barrier(n,pass);
 if(!count)return;
 const src=new Float32Array(w.memory.buffer,w.barrier_vertices(),count*12);
 const g=new T.BufferGeometry();
 const packed=new T.InterleavedBuffer(src.slice(),12);
 for(const [name,k,off] of [["position",3,0],["normal",3,3],["uv",2,6],["details",4,8]]){
   g.setAttribute(name,new T.InterleavedBufferAttribute(packed,k,off));
 }
 const ix=new Uint16Array((count>>2)*6);
 for(let j=0,k=0;j<count;j+=4){
  ix[k++]=j;ix[k++]=j+1;ix[k++]=j+2;ix[k++]=j;ix[k++]=j+2;ix[k++]=j+3;
 }
 g.setIndex(new T.BufferAttribute(ix,1));
 return g;
}
export async function barriers(scene,w){
 const solid=guardMaterial(await signage()),net=meshFence();
 const g=new DataView(guide.buffer,guide.byteOffset,guide.byteLength);
 const chunks=[];
 for(let i=0;i<guide.byteLength;){
   const n=g.getUint32(i,true);
   i+=4;
   new Float32Array(w.memory.buffer,w.guide_input(),n*12).set(new Float32Array(guide.buffer,guide.byteOffset+i,n*12));
   i+=n*48;
   const id=chunks.length;
   const parts=[0,1,2].map(pass=>{
     const shape=geometry(w,n,pass);
     return shape?add(scene,shape,pass===2?net:solid,pass===0,pass!==2,["Barrier ","Far rail ","Mesh "][pass]+id):null;
   });
   const scope=parts[0].geometry.boundingSphere;
   chunks.push({parts,scope});
 }
 return (cam,p,high)=>{
   for(const {parts,scope} of chunks){
     const distance=scope.center.distanceTo(cam.position)-scope.radius;
     const rich=distance<(high?112:42);
     parts[0].visible=rich;
     parts[1].visible=!rich&&distance<(high?641:405);
     if(parts[2])parts[2].visible=distance<(high?242:134);
   }
 };
}

