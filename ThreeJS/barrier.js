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
      float grainZinc=fract(sin(7.11*floor(course*96.)+19.13*floor(v.y*95.))*32621.);
      float zinc=1.+(grainZinc-.5)*.134*(1.-smoothstep(.011,.051,alongAA));
      // Two rows of pressings near the splice and an oxidized edge.
      float seamX=abs(picket-.113);
      float trough=abs(rib.y-.155);
      float radial=length(vec2(seamX,trough-.079));
      float sharp=1.-smoothstep(.016,.113,alongAA);
      float washer=1.-smoothstep(.013,.028+.24*alongAA,radial);
      float fixing=(.41-.31*smoothstep(.005,.018,radial))*washer;
      zinc*=1.-.158*(1.-smoothstep(.004,.012+.231*alongAA,abs(picket-.182)))*sharp;
      base=vec3(.525,.528,.518)*zinc*var0*shade*(.67+.33*joint)+bolt*.36+fixing*sharp;
      metal=.348;gloss=.478+.126*trough;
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
      if(abs(profile.y-6.)<.01){
        base=alternateInk(v);
      }
      float eyelet=length(vec2(min(fract(v.x),1.-fract(v.x))*5.,abs(abs(v.y-.5)-.464)));
      float grommet=1.-smoothstep(.014,.021+metalAA,eyelet);
      float hem=smoothstep(.0,.027,min(v.y,1.-v.y));
      float grain=sin(course*3.+sin(v.y*6.28))*sin(course*4.328)*.021;
      base=base*(.923+grain)*(.851+.149*hem)+.18*grommet;
      gloss=.654;
    }
    // Dirt kicked off the shoulder, salt on joint edges and deflected
    // steel. Use physical barrier distance, including at strip joins.
    float onSurface=1.-smoothstep(.062,.391,alongAA);
    float stain=sin(course*.63+.16)*.034+sin(course*1.54-.87)*.017;
    float spray=1.-smoothstep(-.036,.321+stain,v.y);
    float seamLight=1.-smoothstep(.0,.027+.42*alongAA,picket);
    float weathered=fract(53.16*fract(dot(floor(vec2(course*62.,v.y*114.)),vec2(.06711056,.00583715))));
    if(style<6.5){
      float scuff=1.-smoothstep(.018,.077+metalAA,abs(v.y-.429-stain-.021*sin(course*1.21)));
      float mark=smoothstep(.21,.916,sin(course*.367+stain*5.));
      base*=.963+stain+.14*(weathered-.5)*onSurface-.096*seamLight*onSurface;
      base*=vec3(1.)-spray*vec3(.241,.331,.439)-.243*mark*scuff;
      gloss=clamp(gloss+.153*spray+stain+.073*(weathered-.5)*onSurface,.29,.976);
    }else{
      // Slack panels are pulled towards the eyelets and carry a dark
      // bottom hem. Nearby colour still responds to the directional sun.
      float pull=cos(11.*course+.7*sin(course*2.93)+.47*cos(6.28*v.y));
      float fold=sin(2.67*course-3.4*v.y+.38*pull);
      base*=.926+.044*fold+.037*pull*onSurface-.271*spray;
      base*=1.-.211*seamLight*onSurface;
      gloss+=.073*fold;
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
     // Every four metres, a second narrow binding at a straining post.
     float wrapWire=meshWire((a.x+.046)*.2483,.0023);
     float tie=max(meshWire(a.x*.986,.005),wrapWire);
     float wire=1.-(1.-x)*(1.-y)*(1.-cable)*(1.-tie);
     float oxide=.5+.5*sin(.29*a.x+.88*sin(.4*a.x));
     vec3 darkSteel=mix(vec3(.022,.023,.022),vec3(.053,.024,.014),oxide*.468);
     diffuseColor=vec4(mix(darkSteel,vec3(.115,.128,.136),.19+cable*.44+y*.15),wire*.912);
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
