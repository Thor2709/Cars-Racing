import {wetRoad} from "./surface";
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
 // Scheivlak, from the meter grid on the orthophoto. Taper the outer trap
 // to the guard rail and expose the low tongue of sand on the inside bank.
 if(along>1404. && along<2034. && dEdge<53.){
   float local7=amount*smoothstep(1404.,1473.,along)*(1.-smoothstep(2008.,2034.,along));
   float d=abs(localGround.y)-localGround.w;
   float crumb=clamp(.995+1.28*(rock.g-.5)+.24*moisture+shovel*.51+rake-.044*machine*mower,.38,1.54);
   vec3 aggregate=vec3(.371,.333,.278)*crumb;
   float silt=d+.21*moisture+.139*edgeGrain-.044*infield.x;
   float cut7=local7*smoothstep(.21,.41,silt)*(1.-smoothstep(3.91,5.1,silt));
   vec3 olive=mix(vec3(.128,.134,.033),vec3(.059,.076,.019),smoothstep(-.51,.65,hoarfrost));
   olive*=clamp(.946+edgeGrain+.23*infield.y,.361,1.496)*(1.+.072*startCut*mower);
   tint=mix(tint,olive,cut7*.779);
   if(localGround.y<0.){
     float swath=11.3+3.7*smoothstep(1517.,1560.,along)+10.9*smoothstep(1556.,1600.,along)
        +8.1*smoothstep(1614.,1660.,along)-9.*smoothstep(1660.,1760.,along)
        -15.15*smoothstep(1751.,1846.,along);
     float toe=.58-.27*smoothstep(1581.,1635.,along)+1.74*smoothstep(1720.,1749.,along)
        -.95*smoothstep(1806.,1837.,along);
     float lip=smoothstep(1502.,1517.,along)*(1.-smoothstep(1850.,1857.,along))
          *(1.-smoothstep(swath-.14,swath+.41,silt))*smoothstep(toe-.092,toe+.065,silt);
     float second=smoothstep(1965.,1985.,along)*smoothstep(.82,1.18,silt)
          *(1.-smoothstep(17.,22.,silt-1.46*(along-1980.)));
     float fill=local7*max(lip,second);
     tint=mix(tint,aggregate,fill);
     sealed*=1.-fill;pasture*=1.-fill;
     detail=mix(detail,(rock.rb-rock.gg)*1.84,fill*(1.-smoothstep(59.,164.,depth)));
   }else{
     float ridge=smoothstep(1514.,1544.,along)*(1.-smoothstep(1716.,1758.,along))*local7;
     float strip=silt+.78*hoarfrost+.74*sin(along*.115);
     float exposed=smoothstep(4.55,8.32,strip)*(1.-smoothstep(14.83,21.86,strip));
     float brush=smoothstep(.198,.546,hoarfrost+.72*edgeGrain+.148*sin(silt+along*.092));
     vec3 dune=mix(vec3(.384,.303,.187)*crumb,olive*.63,brush);
     tint=mix(tint,dune,ridge*exposed*.934);
     tint*=1.-.26*ridge*smoothstep(15.,23.,strip);
   }
 }
 // At nine, the cut through the outside shoulder opens into the
 // gravel. Quantities below use station and metres from the road edge.
 if(along>1996. && along<2344. && dEdge<42.){
   float nine=smoothstep(1996.,2031.,along)*(1.-smoothstep(2321.,2344.,along))*amount;
   float d=max(0.,abs(localGround.y)-localGround.w);
   float wobble=.467*edgeGrain+.631*moisture+.396*hoarfrost+.458*infield.x;
   float ll=along+.248*wobble;
   float dd=d+.393*wobble;
   float blight=clamp(.52+.42*hoarfrost+1.38*edgeGrain-.36*infield.y,.0,1.);
   vec3 scrub=mix(vec3(.033,.044,.008),vec3(.154,.093,.03),blight);
   scrub*=clamp(.947+edgeGrain*.94+moisture+.24*hoarfrost,.39,1.74);
   vec3 chalk=vec3(.427,.352,.275)*clamp(.937+1.14*(grain.g-.5)+wobble*.44,.25,1.45);
   vec3 ballast=vec3(.317,.293,.271)*clamp(.987+1.221*(rock.g-.5)+.28*moisture+shovel*.55+rake-.027*machine*mower,.38,1.54);
   if(localGround.y<0.){
     float start=2193.2-.59*d;
     float cut=2208.2-.93*d+.013*d*d;
     float heel=2279.-.164*d;
     float boundary=min(ll-start,cut-ll);
     float blur=.077+.559*dS+.226*bandWidth;
     float pitch=smoothstep(-blur,blur,boundary);
     float path=3.02+1.79*smoothstep(2210.,2241.,ll)-.33*smoothstep(2253.,2276.,ll);
     float gritEdge=smoothstep(path-.5,path+.51,dd);
     float entry=smoothstep(2067.,2088.,ll);
     float channel=smoothstep(-blur,blur,min(ll-cut,heel-ll));
     float margin=mix(2.4,.135,smoothstep(2196.,2214.,ll));
     vec3 hardpan=mix(chalk*.87,scrub,smoothstep(margin-.371,margin+.571,dd));
     hardpan=mix(hardpan,tint,smoothstep(10.78,13.87,dd));
     float old=1.-smoothstep(1.726,2.48,dd);
     float seeds=smoothstep(.39,.72,wobble+.23*blight)*(1.-old);
     vec3 run=mix(chalk*(1.-old*.164),scrub,seeds);
     run=mix(run,ballast,gritEdge);
     run*=1.-.168*exp(-3.*abs(dd-path-.484));
     vec3 plane=mix(mix(tint,ballast,beach*.783),hardpan,entry*(1.-smoothstep(2275.,2282.,ll)));
     plane=mix(plane,run,channel);
     vec3 black=vec3(.019,.0195,.024)*clamp(1.+(tram.g-.5)*1.52+.23*hoarfrost,.47,1.62);
     float bend=abs(ll-2204.1+.68*d-.004*d*d);
     black*=1.-.492*exp(-4.6*abs(bend-.839));
     plane=mix(plane,black,pitch);
     float wear=1.-smoothstep(24.,39.,d);
     tint=mix(tint,plane,nine*wear);
     detail=mix(detail,mix(rock.rb-rock.gg,tram.rb-tram.gg,pitch)*1.91,nine*wear*(channel*gritEdge+pitch*(1.-channel*gritEdge)));
   }else{
     float trail=9.34-1.69*smoothstep(2151.,2183.,ll)-1.56*smoothstep(2209.,2225.,ll)+3.34*smoothstep(2270.,2309.,ll);
     float span=1.143+1.148*exp(-.0025*(along-2152.)*(along-2152.));
     float wear=1.-smoothstep(span*.27,span+.41,abs(dd-trail));
     float dip=1.-smoothstep(.43,1.814,abs(dd-trail-.647));
     float slip=1.-smoothstep(.64,2.6,abs(dd-trail-(2152.-ll)*.686));
     wear=max(wear,max(.418*dip,slip*smoothstep(2131.,2141.,ll)));
     float base=1.-smoothstep(6.,10.1,dd);
     vec3 hill=mix(scrub*vec3(1.83,1.65,1.48),scrub,base);
     float shoulder=smoothstep(2082.,2113.,along)*(1.-smoothstep(2321.,2334.,along));
     hill=mix(hill,chalk,wear*clamp(.805+.521*wobble,.284,.98));
     float pad=max(abs(ll-2150.)-2.64,abs(dd-22.4)-2.7);
     hill=mix(hill,vec3(.144,.14,.134)*(.45+tram.g),1.-smoothstep(.14,.871,pad));
     tint=mix(tint,hill,shoulder*nine*(1.-smoothstep(21.,39.,d))*.942);
   }
 }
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
 // The plateau beneath the temporary club is dry and steep. A bulldozed
 // footpath comes up from the gap. Keep it distinct from the mown racing verge.
 if(along>989. && along<1260. && dEdge<29.){
   float crestFade=smoothstep(989.,1015.,along)*(1.-smoothstep(1225.,1260.,along))*amount;
   float side=abs(localGround.y)-localGround.w;
   float harsh=moisture*.69+.423*edgeGrain+.315*infield.x;
   float nearEdge=side+.316*harsh;
   float stripOut=localGround.y>0.?5.46+.66*cos(.034*along+.63):5.73;
   float band=smoothstep(.074,.238,nearEdge)*(1.-smoothstep(stripOut-.36,stripOut+.439,nearEdge));
   vec3 turfMark=vec3(.043,.072,.011)*clamp(1.03+1.644*edgeGrain+.38*hoarfrost,.247,1.95);
   float row=sin(.34*along+.47*side+2.7*harsh);
   float deposit=exp(-6.6*abs(nearEdge-.438-.096*row));
   float flock=1.-smoothstep(.024,.078+bandWidth,abs(nearEdge-1.229-.109*row));
   turfMark*=.939+.216*harsh+.044*row-.312*deposit-.163*flock;
   tint=mix(tint,turfMark,.86*band*crestFade);
   float openFoot=smoothstep(5.45,6.3,nearEdge)*(1.-smoothstep(8.77,9.92,nearEdge));
   if(localGround.y>0.){
     float fall=smoothstep(7.442,10.54,nearEdge)*(1.-smoothstep(13.976,15.652,nearEdge-12.611*smoothstep(697.,702.,xz.x)));
     float heightCut=smoothstep(1008.,1031.,along)*(1.-smoothstep(1111.,1122.,along));
     float corrugation=sin(5.11*along+.67*side+3.42*harsh);
     float opening=1.-smoothstep(.921,2.847,abs(along-1113.24+.23*(nearEdge-5.)+.51*harsh));
     vec3 bankTone=vec3(.061,.031,.01)*clamp(.845+1.383*edgeGrain+.318*hoarfrost+.117*corrugation,.286,1.954);
     tint=mix(tint,bankTone,fall*heightCut*crestFade*(1.-opening)*.948);
     vec3 pathTone=vec3(.069,.053,.042)*(.786+.536*tram.g+.234*infield.y);
     tint=mix(tint,pathTone,crestFade*clamp(.673*openFoot+.442*opening*smoothstep(2.77,4.59,nearEdge),0.,.921));
     detail+=.343*fall*heightCut*(herb.rb-herb.gg);
   }
 }
 // Short course junction. The taper behind the kerb, branch lines
 // and white triangle at the crest are from the PDOK survey and e010.
 if(along>1250. && along<1423. && dEdge<28. && localGround.y>0.){
   float d=localGround.y-localGround.w;
   float boost=amount*smoothstep(1250.,1273.,along)*(1.-smoothstep(1387.,1423.,along));
   float rough=.086*infield.x+.034*edgeGrain;
   float u=along-1347.5;
   float inside=max(.0,1359.6-along);
   float arc=4.817+.00404*inside*inside-.091*max(.0,u);
   float t=1346.421+.09*max(d,0.)-.508*d*d;
   float mark=max(.0,min(8.55,arc-.033));
   float derivative=max(.011,.652*fwidth(d));
   float grassIn=max(smoothstep(.14,.297,d)*(1.-smoothstep(t-.28,t+.25,along))*
     (1.-smoothstep(mark-.32,mark+.162,d)),smoothstep(1374.,1396.,along));
   float endCut=smoothstep(1318.16,1319.278,along)*(1.-smoothstep(1337.877,1338.661,along));
   float padEdge=4.04+.139*cos(.227*along);
   float toe=1.-smoothstep(padEdge-.127,padEdge+.156,d);
   grassIn*=1.-endCut*toe;
   float stripeWidth=1.-smoothstep(.053,.107+derivative,abs(d-arc+.006*edgeGrain));
   float lineStart=smoothstep(1335.,1348.43,along)*(1.-smoothstep(1381.,1389.,along));
   float tip=1.-smoothstep(.026,.067+derivative,abs(along-1349.19+.357*d+.412*d*d));
   float line=clamp(stripeWidth*lineStart+tip*(1.-smoothstep(2.38,3.86,d)),0.,1.);
   float markFade=1.-smoothstep(13.82,18.577,d);
   vec3 grassCold=vec3(.064,.092,.014)*clamp(.916+1.493*edgeGrain+.388*hoarfrost,.28,2.);
   float shoulder=exp(-2.14*abs(d-arc+.244));
   float leftTrack=exp(-15.*abs(d-2.542+.152*(along-1338.)+.0032*u*u));
   float rightTrack=exp(-19.*abs(d-1.229+.312*(along-1339.)-.0041*u*u));
   vec3 branched=vec3(.115,.114,.111)*(.74+.497*tram.g+rough-.179*shoulder-.422*leftTrack-.264*rightTrack);
   float retained=1.-smoothstep(1313.,1319.,along);
   vec3 revise=mix(branched,grassCold,grassIn);
   revise=mix(revise,vec3(.622,.623,.591)*(.941+.238*(tram.g-.5)),line);
   tint=mix(tint,revise,.898*boost*markFade*(1.-retained)*smoothstep(.013,.167,d));
 }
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
 float aerial=smoothstep(81.,308.,cameraPosition.y);
 float highcover=aerial*(1.-smoothstep(570.,801.,max(abs(xz.x-800.),abs(xz.y-800.))));
 tint*=mix(vec3(1.),vec3(.685,.60,.376),highcover*pasture);
 tint=mix(tint,vec3(.002,.010,.047),highcover*shore*.937);
 float outer=max(abs(xz.x-800.),abs(xz.y-800.));
 float fadeOut=smoothstep(654.,798.,outer);
 vec3 beyond=district(xz);
 float beachDistance=xyzShore;
 beyond=mix(beyond,vec3(.51,.452,.335),.755*(1.-smoothstep(24.,116.,beachDistance)));
 tint=mix(tint,beyond,fadeOut);
 diffuseColor.rgb=tint*mix(vec3(1.),vec3(.59,.65,.72),wetApron*mix(.31,1.,sealed)*(1.-shore));
`;
function groundMaterial(cover,thatch,shingle,roughSoil,paving,ecology,ortho,summerPhoto,signs){
 const m=new T.MeshStandardMaterial({color:0xffffff});
 m.name="Zandvoort field, dunes and gravel";
 m.userData.road=true;
 m.customProgramCacheKey=()=>"dune";
 m.onBeforeCompile=s=>{
   Object.assign(s.uniforms,{wetApron:wetRoad,fascia:{value:signs},photo:{value:summerPhoto},ortho:{value:ortho},cover:{value:cover},ecology:{value:ecology},thatch:{value:thatch},shingle:{value:shingle},roughSoil:{value:roughSoil},paving:{value:paving}});
   s.vertexShader=vary+"attribute float shoreDist;attribute float margin;attribute vec4 laneStation;\n"+s.vertexShader.replace("#include <begin_vertex>","#include <begin_vertex>\nxyzShore=shoreDist;fieldXZ=vec3(position.xz,margin);localGround=laneStation;");
   s.fragmentShader=vary+sampleInk+apronCode+"uniform float wetApron;uniform sampler2D photo,ortho,cover,ecology,thatch,shingle,roughSoil,paving;\n"+landTone+s.fragmentShader
    .replace("#include <map_fragment>",shader)
    .replace("#include <roughnessmap_fragment>","float roughnessFactor=mix(.936-(.156+.431*wetApron)*sealed,.181+.35*highcover,shore);")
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
