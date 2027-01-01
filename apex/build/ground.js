import {signage,sampleInk} from './signage';
import {landTone,seabed,beach} from "./coast";
import {apronCode,pitGround,serviceCourt} from "./apron";
import * as T from "three";
import {add,texture,tiles} from "./tiles";
import faces from "./env/land.bin";
import microclimate from "./env/heath.webp";
import summer from './env/reserve.webp';
import habitat from "./env/surface.webp";
import grassMap from "./env/grass.webp";
import gravelMap from "./env/aggregate.webp";
import sandMap from "./env/beach.webp";
const vary=`varying float xyzShore; varying vec3 fieldXZ; varying vec4 localGround;\n`;
const shader=/*glsl*/`
 vec2 xz=fieldXZ.xy;
 vec3 land=texture2D(cover,xz/1600.).rgb;
 vec3 heath=texture2D(ecology,xz/1600.).rgb;
 float depth=length(vViewPosition);
 float dEdge=fieldXZ.z;
 float loose=1.-smoothstep(24.,83.,dEdge);
 vec3 grain=texture2D(roughSoil,xz*.286).rgb;
 vec3 rock=texture2D(shingle,xz*.347).rgb;
 vec3 herb=texture2D(thatch,xz*.2651).rgb;
 vec3 tram=texture2D(paving,xz*.274).rgb;
 float moisture=texture2D(thatch,xz.yx*vec2(.032,.043)).g-.5;
 float bank=mix(land.b,.53,.318*loose);
 float shore=1.-smoothstep(.032,.144,land.b);
 float edgeLife=smoothstep(.091,.798,land.r+.446*(herb.g-.5));
 float lineMask=1.-smoothstep(.41,2.19,dEdge);
 float pasture=mix(edgeLife,smoothstep(.29,.419,land.r+.172*(herb.g-.5)+.068*moisture),lineMask);
 pasture*=smoothstep(.115,.197,dEdge+(.5-herb.g)*.11);
 float beach=smoothstep(.22,.82,land.g+.37*(rock.g-.5))*(1.-pasture);
 beach*=smoothstep(.114,.674,dEdge+.031);
 float sealed=max(0.,1.-pasture-beach);
 float mixThick=smoothstep(.16,.87,heath.g+moisture*.46+(herb.g-.5)*.24);
 vec3 turf=mix(vec3(.219,.147,.059),vec3(.062,.085,.025),mixThick);
 vec3 cut=mix(vec3(.112,.134,.027),vec3(.046,.104,.017),mixThick);
 float nearField=1.-smoothstep(3.,16.,dEdge+8.*moisture);
 turf=mix(turf,cut,nearField*.76+loose*.139);
 turf*=clamp(1.+1.13*(heath.b-.47),.629,1.275);
 turf*=mix(.436,1.04,heath.r);
 vec3 sand=mix(vec3(.472,.387,.285),vec3(.383,.319,.245),loose);
 vec3 asphalt=mix(vec3(.128,.128,.122),vec3(.117,.118,.116),loose);
 vec3 tint=turf*pasture+sand*beach+asphalt*sealed;
 vec3 granular=mix(grain,rock,loose)*beach+herb*pasture+tram*sealed;
 tint*=clamp(.952+.972*(granular.g-.5)+moisture*.29,.45,1.54);
 tint*=clamp(.954+1.38*(bank-.47),.29,1.56);
 vec2 detail=(granular.rb-granular.gg)*1.6;
 // The ponds in the dunes are mapped using their Kadaster boundaries.
 vec2 ripple=(texture2D(roughSoil,xz*vec2(.076,.193)).rb-.5)*.32;
 detail=mix(detail,ripple,shore)*(1.-smoothstep(62.,175.,depth));
 tint=mix(tint,vec3(.016,.046,.049),shore);
 // Survey colours remain visible through the distance transition, including tracks and intrusions in the dunes.
 vec3 coverRGB=texture2D(photo,xz/1600.).rgb;
 float amountFar=smoothstep(18.,166.,depth);
 float replace=mix(.067,.782,amountFar)*smoothstep(5.64,46.,dEdge);
 replace*=1.-shore;
 float gloss=dot(coverRGB,vec3(.23,.644,.126));
 vec3 earthTint=clamp(coverRGB*vec3(.907,.882,.856),vec3(.007),vec3(.46,.423,.362));
 tint=mix(tint,earthTint*(.743+.289*heath.r),replace);
 tint*=1.+(heath.b-.494)*amountFar*.536;
 // Short mown grass, dry stems on the cut edge, a thin hard shoulder and aggregate at its feet.
 float bare=exp(-15.*abs(dEdge-.183-.062*(herb.g-.5)));
 tint=mix(tint,vec3(.161,.121,.063)*(.25+herb.g*1.22),pasture*bare*.689);
 tint*=1.-.164*exp(-8.*abs(dEdge-.124));
 // Across the site, track the grading machines in the gravel and mown
 // shoulders next to the circuit. Use the road coordinate only where the
 // triangulation stays inside a single part of the lap.
 float along=localGround.x;
 float dS=fwidth(localGround.x);
 float bandWidth=fwidth(dEdge);
 float amount=(1.-smoothstep(8.,48.,dS))*(1.-smoothstep(29.,53.,dEdge));
 float edgeGrain=herb.g-.5;
 vec2 infield=texture2D(thatch,xz*vec2(.0625,.0731)).rg-.5;
 float hoarfrost=clamp(3.71*infield.y+1.738*moisture+.377*(heath.b-.5),-.82,.82);
 float fresh=amount*pasture*smoothstep(.21,1.88,dEdge)*(1.-smoothstep(5.,16.,dEdge));
 float startCut=cos(2.557*dEdge+.0026*localGround.x+.12*edgeGrain+.131*infield.x);
 float mower=1.-smoothstep(.341,1.,bandWidth);
 vec3 dryTint=vec3(.207,.136,.047)*clamp(.963+1.08*edgeGrain,.371,1.827);
 float straw=smoothstep(.092,.81,hoarfrost)*(1.-.63*nearField);
 tint=mix(tint,dryTint*mix(.739,1.204,heath.r),.57*pasture*straw);
 tint*=1.+(.088*startCut*mower+.214*hoarfrost)*fresh;
 tint*=1.-pasture*clamp(.48-heath.r,0.,.43);
 // Broad, uneven lanes and much finer grooves left by the rake. Do not
 // let the high frequencies survive into a distant pixel footprint.
 float rippleU=dEdge+.0117*localGround.x+.048*moisture+.019*edgeGrain;
 float rake=.045*sin(66.87*rippleU)*(1.-smoothstep(.026,.101,bandWidth));
 float tread=abs(fract((rippleU+.087*hoarfrost)/2.796+.5)-.5)*2.796;
 float machine=1.-smoothstep(.068,.174+.5*bandWidth,tread);
 float shovel=.052*sin(3.13*rippleU+.61*hoarfrost)+.165*(grain.g-.5);
 tint*=1.+amount*beach*(shovel+rake-.133*machine*mower);
 tint=mix(tint,tint*vec3(.829,.849,.861),.67*beach*amount);
 detail*=1.+amount*beach*.283;
 // A shallow compacted patch connects the foot of the temporary
 // grand wheel to the surveyed terrain. Feather out at its edges.
 vec2 festival=xz-vec2(95.22,1420.77);
 vec2 pad=mat2(.99481,.10147,-.10147,.99481)*festival;
 vec2 corners=abs(pad)-vec2(10.49,4.86);
 float contact=length(max(corners,0.));
 float stage=1.-smoothstep(.0,1.267,contact);
 float court=1.-smoothstep(5.4,11.67,contact+1.6*moisture);
 tint=mix(tint,vec3(.081,.078,.071)*(.541+.886*tram.g),court*.898);
 tint*=1.-stage*.537;
 // Outside of Hugenholtz on the race weekend. A second, flat
 // sponsor strip sits on the sloping tarmac below the vertical wall.
 // The rail narrows by roughly half its setback between the exits.
 if(along>754. && along<848. && localGround.y>0. && dEdge<10.){
   float side=localGround.y-localGround.w;
   float inkWidth=max(.019,.57*fwidth(side));
   float runway=mix(.0,1.,smoothstep(761.,788.,along));
   float rampMark=.814+.202*runway;
   float heightMark=mix(1.629,2.258,runway);
   float across=(side-rampMark)/heightMark;
   float angleMark=along-762.31+.093*side;
   float dInk=max(.018,.52*fwidth(angleMark));
   float gate=smoothstep(-dInk,dInk,angleMark)*(1.-smoothstep(72.71-dInk,72.71+dInk,angleMark));
   float shape=smoothstep(-inkWidth,inkWidth,side-rampMark)*
         (1.-smoothstep(-inkWidth,inkWidth,side-rampMark-heightMark));
   float ragged=clamp(.916+.65*(tram.g-.532)+.41*(rock.g-.459),.356,1.124);
   float marked=shape*gate*amount;
   vec3 paint=alternateInk(vec2(angleMark*(7./72.71),across));
   float skid=exp(-6.5*abs(side-1.7+.954*sin(.167*angleMark)));
   float seam=1.-smoothstep(.006,.019+inkWidth,abs(across-.487));
   vec3 brushed=paint*(.946-.34*skid-.119*seam)*ragged;
   tint=mix(tint,brushed,marked);
   sealed=max(sealed,marked);
 }
 // Race-straight grass is mown in long swathes. Distinguish the
 // thin, worn shoulders on both edges and interrupted brighter turf.
 // Two different maintenance regimes in the first infield.
 // The telephoto view through Gerlach shows a lush narrow green strip,
 // with bare scree behind the fence. Do not recolour the paved exits.
 if(along>453. && along<635. && dEdge<18.){
   float q=smoothstep(454.,504.,along)*(1.-smoothstep(606.,633.,along));
   float side=abs(localGround.y)-localGround.w;
   float outcrop=localGround.y<0.?5.6+.34*sin(.043*along):4.37;
   float cut=smoothstep(outcrop-.81,outcrop+.89,side+.396*hoarfrost);
   float salt=clamp(.78+1.532*edgeGrain+.75*moisture+.37*infield.y,.314,1.727);
   vec3 green=vec3(.046,.104,.012)*salt;
   green*=.89+.161*cos(side*3.71+.141*hoarfrost);
   float scrub=clamp(1.16+2.02*(rock.g-.5)+.44*hoarfrost+.393*edgeGrain,.381,1.61);
   vec3 raw=vec3(.159,.107,.063)*scrub;
   float verge=smoothstep(.28,.64,side)*(1.-smoothstep(8.9,12.79,side));
   tint=mix(tint,mix(green,raw,cut),q*verge*amount*max(pasture*.879,cut*.781));
   // A narrow bare tyre path just behind the fence.
   float beaten=1.-smoothstep(.33,.984,abs(side-6.72+.29*hoarfrost));
   tint=mix(tint,vec3(.248,.183,.108)*scrub,beaten*.66*q*amount*step(localGround.y,0.));
   detail*=1.+.35*q*verge;
   if(along>602. && localGround.y>0.){
     // Finish the low toe in the same turf as the verge.
     float foot=smoothstep(605.,608.91,along)*(1.-smoothstep(623.6,626.1,along));
     tint=mix(tint,green,foot*amount*(1.-smoothstep(1.13,1.35,side)));
   }
 }
 // Hugenholtz. The inside shoulder is stripped almost to earth with
 // a sandier uphill section near the rail. Mix scales so no painted
 // rings continue around the hairpin or onto the next section.
 if(along>716. && along<889. && localGround.y<0. && dEdge<26.){
   float side=-localGround.y-localGround.w;
   float arc=smoothstep(720.,756.,along)*(1.-smoothstep(853.,881.,along));
   float shadowEdge=.102*edgeGrain+.104*moisture;
   float toe=smoothstep(.63,.994,side+shadowEdge)*(1.-smoothstep(12.,24.,side));
   float worn=smoothstep(3.2,8.42,side+1.022*hoarfrost+.282*edgeGrain);
   float patches=clamp(.918+1.328*(grain.g-.473)+1.247*(rock.g-.479)+.66*infield.x+.347*hoarfrost,.287,1.644);
   float grooveA=abs(side-1.37-.187*cos(.27*along)-shadowEdge);
   float grooveB=abs(side-1.81-.236*sin(.13*along)-shadowEdge);
   float furrow=1.-smoothstep(.062,.22+bandWidth,min(grooveA,grooveB));
   vec3 exposed=mix(vec3(.048,.034,.027),vec3(.221,.149,.081),worn)*patches;
   float islands=smoothstep(.54,.843,hoarfrost+.6*edgeGrain+infield.x);
   exposed*=vec3(1.)-vec3(.293,.312,.353)*furrow*mower;
   tint=mix(tint,exposed,amount*toe*arc*(.986-.225*islands));
   detail*=1.+.55*arc*toe;
 }
 if(along>-282. && along<286. && localGround.y<0. && dEdge<17.){
   float side=-localGround.y-localGround.w;
   float run=smoothstep(-282.,-257.,along)*(1.-smoothstep(246.,260.,along));
   float soil=texture2D(thatch,vec2(along*.0417,side*.0971)).g-.5;
   float cutMark=cos(side*2.91+.028*along+.317*soil);
   float wheel=abs(side-.481-.147*sin(along*.141)-.159*soil);
   float verge=smoothstep(.095,.227,side+.13*(herb.g-.5));
   float bald=1.-smoothstep(.086,.437,wheel);
   float rim=1.-smoothstep(.117,1.174,side+.864*soil+.31*(herb.g-.5));
   float erosion=smoothstep(.02,.21,.983*soil+.191*moisture+.12*rim+.111*bald);
   float drain=smoothstep(4.,5.1,side);
   vec3 blades=mix(vec3(.044,.076,.012),vec3(.063,.121,.016),.5+.5*cutMark);
   blades=mix(blades,vec3(.108,.077,.038),.714*erosion);
   blades*=clamp(.89+1.28*(herb.g-.5)+.92*soil+.351*(rock.g-.5),.347,1.64);
   tint=mix(tint,blades,run*pasture*verge*.873*(1.-.87*drain));
   tint*=1.-run*.324*rim*pasture;
 }
 ${serviceCourt}
 ${pitGround}
 // The guest terrace has a narrow asphalt service path and orange safety
 // edge. Survey colours show winter hardstanding without the temporary club.
 if(yard.x>129. && yard.x<271. && yard.y>14.56 && yard.y<24.4){
   float s=yard.x,x=yard.y;
   float t=smoothstep(129.,152.,s)*(1.-smoothstep(250.,267.,s));
   float grade=smoothstep(14.56,15.1,x)*(1.-smoothstep(22.3,24.4,x));
   float grain2=clamp(.87+.851*(tram.g-.5)+.15*moisture,.379,1.171);
   float path=smoothstep(18.94,19.12,x);
   float stripe=inkline(x-22.104,.217,deltaY.y);
   float patches=smoothstep(-.054,.122,moisture+.331*(herb.g-.5));
   vec3 edge=mix(vec3(.048,.089,.024),vec3(.136,.11,.065),patches);
   vec3 pad=mix(edge,vec3(.106,.099,.094),path);
   pad=mix(pad,vec3(.812,.216,.018),stripe*.962);
   pad*=grain2*(1.-.341*smoothstep(20.656,22.73,x));
   tint=mix(tint,pad,t*grade);
   sealed=mix(sealed,path,t*grade);
 }
 // Curved painted runoff on the outside of Tarzanbocht. The surface
 // follows survey elevation, so the lettering also follows the camber.
 if(localGround.x>246. && localGround.x<317. && localGround.y< -6.48 && localGround.y> -37.){
    float s=localGround.x;float v=-localGround.y-localGround.w;
    float e=max(.014,.63*fwidth(v)),aa=max(.012,.63*fwidth(s));
    float u=s-251.11+.39*sin(1.14*v)+.51*smoothstep(1.,4.,v);
    float span=4.01+1.08*cos(s*.147)+.344*smoothstep(19.,42.,u);
    float cut=smoothstep(-aa,aa,u)*(1.-smoothstep(43.-aa,43.+aa,u));
    float rough=clamp(.954+.898*(tram.g-.5)+.213*moisture,.43,1.24);
    float field=smoothstep(.093-e,.093+e,v)*(1.-smoothstep(span-e,span+e,v));
    vec2 desk=vec2(u/43.,1.-v/span);
    vec3 paint=lettering(17.,desk);
    float yellow=dot(paint,vec3(.107,.593,.31));
    vec3 edgeColor=mix(vec3(.078,.266,.057),vec3(.31,.591,.066),smoothstep(.1,.23,yellow));
    float imprint=max(smoothstep(.33,.624,paint.r),smoothstep(.12,.259,paint.b));
    vec3 poster=mix(edgeColor,paint,imprint);
    float rubber=exp(-1.83*abs(v-.658-1.124*sin(s*.092+6.25)))*.291;
    float mat=field*cut;
    tint=mix(tint,poster*rough*(1.-rubber),mat);
    sealed=max(sealed,mat);
    // Farther lettering remains rough over coloured aggregate.
    float start=279.86+v*.392,stop=294.935+v*.403;
    float mask=smoothstep(start-aa,start+aa,s)*(1.-smoothstep(stop-aa,stop+aa,s));
    float floorInk=smoothstep(4.23-e,4.23+e,v)*(1.-smoothstep(23.2-e,23.2+e,v));
    vec2 q=vec2(1.-(v-4.43)/18.571,1.-(s-start)/(stop-start));
    vec3 ink=lettering(1.,vec2(q.x,.248+q.y*.53));
    vec3 green=vec3(.293,.556,.013);
    vec3 red=mix(green,ink,smoothstep(.29,.53,max(ink.r,ink.b))*smoothstep(.111,.39,q.x));
    tint=mix(tint,red*(.78+.357*rock.g)*rough,floorInk*mask);
 }
 float outer=max(abs(xz.x-800.),abs(xz.y-800.));
 float fadeOut=smoothstep(654.,798.,outer);
 vec3 beyond=district(xz);
 float beachDistance=xyzShore;
 beyond=mix(beyond,vec3(.51,.452,.335),.755*(1.-smoothstep(24.,116.,beachDistance)));
 tint=mix(tint,beyond,fadeOut);
 diffuseColor.rgb=tint;
`;
function groundMaterial(cover,thatch,shingle,roughSoil,paving,ecology,ortho,summerPhoto,signs){
 const m=new T.MeshStandardMaterial({color:0xffffff});
 m.name="Zandvoort field, dunes and gravel";
 m.userData.road=true;
 m.customProgramCacheKey=()=>"dune";
 m.onBeforeCompile=s=>{
   Object.assign(s.uniforms,{fascia:{value:signs},photo:{value:summerPhoto},ortho:{value:ortho},cover:{value:cover},ecology:{value:ecology},thatch:{value:thatch},shingle:{value:shingle},roughSoil:{value:roughSoil},paving:{value:paving}});
   s.vertexShader=vary+"attribute float shoreDist;attribute float margin;attribute vec4 laneStation;\n"+s.vertexShader.replace("#include <begin_vertex>","#include <begin_vertex>\nxyzShore=shoreDist;fieldXZ=vec3(position.xz,margin);localGround=laneStation;");
   s.fragmentShader=vary+sampleInk+apronCode+"uniform sampler2D photo,ortho,cover,ecology,thatch,shingle,roughSoil,paving;\n"+landTone+s.fragmentShader
    .replace("#include <map_fragment>",shader)
    .replace("#include <roughnessmap_fragment>","float roughnessFactor=mix(.936-.156*sealed,.181,shore);")
    .replace("#include <normal_fragment_maps>",`
     vec3 rippleN=mat3(viewMatrix)*vec3(detail.x,0.,detail.y);
     normal=normalize(normal+rippleN);
    `);
 };
 return m;
}
export async function ground(scene,binder,ortho){
 const m=groundMaterial(...await Promise.all([texture(habitat,false,4),texture(grassMap),texture(gravelMap),texture(sandMap),binder,texture(microclimate,false,4),ortho,texture(summer,false,3,true),signage()]));
 await tiles(faces,16,(g,n,v,id)=>{
   const edge=new Float32Array(n),shoreDist=new Float32Array(n),xyz=g.attributes.position.array;
   const map=new Float32Array(n*4),short=new Uint16Array(v.buffer,v.byteOffset,n*8);
   for(let i=0;i<n;i++){
     shoreDist[i]=beach(xyz[i*3],xyz[i*3+2]);
     if(shoreDist[i]<58.)xyz[i*3+1]=seabed(xyz[i*3],xyz[i*3+1],xyz[i*3+2]);
     edge[i]=v[16*i+9]/4;
     const zone=v[i*16+14];
     map[i*4]=(short[i*8+5]+65536*(zone&127))/64-660;
     map[i*4+1]=(short[i*8+6]-32768)/256;
     map[i*4+2]=zone>>>7;
     map[i*4+3]=v[i*16+15]/24;
   }
   g.setAttribute('shoreDist',new T.BufferAttribute(shoreDist,1));
   g.setAttribute('laneStation',new T.BufferAttribute(map,4));
   g.setAttribute("margin",new T.BufferAttribute(edge,1));
   add(scene,g,m,false,true,"Dunes "+id);
 });
}
