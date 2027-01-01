import {wetRoad,filmField} from "./surface";
import * as T from "three";
import {L,control} from "./coords";
import {add,texture} from "./tiles";
import main from "./env/track.webp";
import pit from "./env/access.webp";
import launch from "./env/launch.webp";
import weathering from "./env/lineage.webp";
// Longitudinal and lateral distances in metres. The paint and rubber are part of the surface,
// so all of them see the same shadows, headlamps, underglow and filtering as the base material.
const vary=`
 varying vec2 lane;
 varying vec4 course;
 varying vec3 border;
`;
const source=/*glsl*/`
 uniform sampler2D chips, binder, deposits, takeoff;
 uniform vec2 lap;
 uniform sampler2D filmField;
 uniform float wetRoad;
 float secHash(vec2 x){
   vec3 q=fract(vec3(x.xyx)*vec3(.1031,.1030,.0973));
   q+=dot(q,q.yzx+33.33);
   return fract((q.x+q.y)*q.z);
 }
 float stripe(float x,float w,float aa){
   return 1.-smoothstep(max(w-aa,0.),w+aa,abs(x));
 }
 float stain(float x){return exp(-x*x);}
 float boxPaint(vec2 p,vec2 edge,vec2 aa){
   return stripe(p.x,edge.x,aa.x)*stripe(p.y,edge.y,aa.y);
 }
 vec3 markings(vec2 p,vec2 aa,float wear){
   // p.y is centred at the start stripe. Control line is upstream by the measured offset.
   float white=stripe(p.y,.103,aa.y);
   float checker=0.;
   float gold=0.;
   if(p.y<1. && p.y>-340.){
     vec2 t=vec2(p.x,p.y-lap.y);
     float box=stripe(t.y,.375,aa.y);
     vec2 cell=floor(t/.209);
     float check=mix(mod(cell.x+cell.y,2.),.42,smoothstep(.056,.31,max(aa.x,aa.y)));
     check*=1.-smoothstep(.179,.242,abs(t.y));
     white=max(white,box*(1.-check));
     checker=box*check;
     float i=clamp(floor((-p.y+1.47)/8.),0.,39.);
     float side=mod(i,2.)*2.-1.;
     vec2 q=vec2(p.x+.325-side*2.915,p.y+2.53+8.*i);
     float front=boxPaint(q,vec2(1.39,.057),aa);
     float tab=boxPaint(vec2(abs(q.x)-1.334,q.y+1.126),vec2(.052,1.158),aa);
     white=max(white,max(front,tab*.89));
     gold=boxPaint(vec2(q.x+side*1.871,q.y+.361),vec2(1.691,.049),aa);
   }
   // DRS and light panel crossing lines.
   float loopmark=max(stripe(p.y-166.6,.043,aa.y),stripe(p.y-1425.3,.041,aa.y));
   loopmark=max(loopmark,stripe(p.y+lap.x-2877.3,.041,aa.y));
   float drs=max(stripe(p.y+lap.x-2570.,.109,aa.y),stripe(p.y+lap.x-3560.8,.109,aa.y));
   white=max(white,drs*.982);
   return vec3(max(white,loopmark*.55),checker,gold)*wear;
 }
`;
const street=/*glsl*/`
 vec2 p=lane;
 float x=p.x,s=p.y;
 if(s>lap.x*.5)p.y-=lap.x;
 vec2 aa=max(fwidth(lane)*.578,vec2(.0015));
 float range=length(vViewPosition);
 float close=1.-smoothstep(32.,119.,range);
 // 2.55 m scanned tile plus a second, larger aggregate scale running across the first.
 vec2 tex=vec2(x*.39,s*(1663./lap.x));
 vec3 top=texture2D(chips,tex).rgb;
 vec3 stone=texture2D(binder,vec2(s*(711./lap.x),-x*.164)).rgb;
 float tide=texture2D(binder,vec2(x*.22,s*(47./lap.x))).g-.5;
 float speck=top.g-.5,grit=stone.g-.5;
 vec2 grain=(top.rb-top.gg)*1.16+(stone.rb-stone.gg).yx*vec2(.44,-.44);
 float chipsV=clamp(.992+speck*1.12+grit*.59+tide*.37,.42,1.65);
 float worn=clamp(.941+speck*.27+grit*.14+tide*.22,0.,1.);
 float edge=course.x-abs(x);
 vec3 pigment=vec3(.084,.084,.085);
 float finish=.774;
 if(isCurb){
   float t=border.x;
   float cm=(t-.5)*border.y;
   // Interpolate the unwrapped number of orange / white pairs from
   // the physical arc fit. Filter before wrapping to avoid false seams.
   float phase=fract(border.z);
   float foot=.578*fwidth(border.z);
   float da=clamp(foot+.0007,.0001,.22);
   float orange=stripe(phase-.5,.246,da);
   orange=mix(orange,.5,smoothstep(.104,.516,foot));
   float halfPanel=clamp(.5*aa.y/max(.0001,foot),.52,3.11);
   float saw=abs(fract(phase*2.)-.5)*halfPanel;
   float joint=stripe(saw,.011,aa.y);
   float ridges=stripe(fract(s*2.54)-.5,.077,aa.y*2.54)*(1.-smoothstep(.04,.334,aa.y));
   float used=smoothstep(.31,.87,1.-t)*(.15+.27*abs(sin(s*.362+6.*cm))+grit*.5);
   float defect=smoothstep(.22,.43,speck+grit*.52);
   pigment=mix(vec3(.73,.738,.69),vec3(.93,.221,.009),orange);
   pigment=mix(pigment,vec3(.15,.147,.143),clamp(.08+used+defect,.0,1.));
   // The race livery terminates in the national tricolour. Its
   // colours and end treatment come from the Gerlach exit camera.
   if(x<0. && s>538. && s<598.){
     pigment=mix(vec3(.78,.776,.73),pigment,smoothstep(541.72,542.37,s));
     float bandAA=max(.022,aa.y);
     float mark=stripe(s-592.72,.338,bandAA);
     pigment=mix(pigment,vec3(.719,.021,.024),mark);
     pigment=mix(pigment,vec3(.81,.818,.774),stripe(s-593.408,.342,bandAA));
     pigment=mix(pigment,vec3(.013,.031,.249),stripe(s-594.098,.336,bandAA));
     pigment=mix(pigment,vec3(.753,.762,.691),smoothstep(594.437-bandAA,594.437+bandAA,s));
   }
   if(x>0. && s>606. && s<643.){
     // The white lead-in widens progressively in the aerial and in e005.
     float threshold=626.21+2.66*t+.82*t*t+.016*(grit+speck);
     float aaToe=aa.y+aa.x*3.24;
     float coat=smoothstep(threshold-aaToe-.026,threshold+aaToe+.026,s);
     pigment=mix(vec3(.739,.741,.708),pigment,smoothstep(629.82-aa.y,630.13+aa.y,s));
     // A worn green event finish over the low concrete shoulder.
     vec3 grassToe=vec3(.036,.074,.011)*clamp(.91+1.184*speck+.621*grit+.37*tide,.41,1.84);
     float bareToe=smoothstep(.067,.289,tide+.51*grit+.46*speck);
     grassToe=mix(grassToe,vec3(.136,.117,.082),.53*bareToe);
     float drain=.146+.038*sin(.893*s)+.047*speck;
     vec3 inlet=mix(vec3(.084,.08,.078)*(.865+.107*grit),grassToe,smoothstep(drain-aa.x-.021,drain+aa.x+.024,t*border.y));
     pigment=mix(inlet,pigment,coat);
     joint*=coat;
     ridges*=coat;
   }
   if(x>0. && s>1317. && s<1352.){
     // E010 has a broad white entry, then smaller orange panels.
     // Angle the red, white and blue blocks across the far end.
     float spanAA=max(.02,aa.y+.26*aa.x);
     float q=s-.27*t+.019*speck;
     float bandStart=1343.334;
     pigment=mix(vec3(.735,.737,.708),pigment,smoothstep(1323.023-spanAA,1323.118+spanAA,q));
     pigment=mix(pigment,vec3(.665,.012,.025),stripe(q-bandStart,.439,spanAA));
     pigment=mix(pigment,vec3(.73,.734,.699),stripe(q-bandStart-.88,.441,spanAA));
     pigment=mix(pigment,vec3(.018,.044,.236),stripe(q-bandStart-1.76,.434,spanAA));
     pigment=mix(pigment,vec3(.708,.714,.697),smoothstep(1345.53-spanAA,1345.64+spanAA,q));
     float acrossTyre=abs(t*border.y+.167*(q-1334.487));
     float wornTyre=stripe(acrossTyre,.129,aa.x+aa.y*.148+.037);
     pigment*=1.-wornTyre*(.193+.177*grit);
   }
   if(x<0. && s>1197. && s<1243.){
     pigment=mix(vec3(.661,.665,.638),pigment,smoothstep(1200.82-aa.y,1201.58+aa.y,s));
     pigment*=1.-.084*smoothstep(1210.,1221.,s)*(1.-smoothstep(1228.,1237.,s));
   }
   // The outside lead-in has a chalked rib and a darker joint over
   // the bridge to gravel. The inside end is bounded by a pale tail.
   if(x<0. && s>2021. && s<2197.){
     vec3 face=vec3(.619,.614,.568)*clamp(.93+grit*.516+speck*.682,.418,1.12);
     pigment=mix(pigment,face,.874-.128*defect);
     pigment*=1.-.096*ridges-.182*stripe(t-.885,.022,aa.x);
   }
   if(x>0. && s>2186. && s<2224.){
     float nick=smoothstep(.139,.292,grit*1.143+speck+.097*sin(14.15*cm+3.72*s));
     pigment=mix(pigment,vec3(.636,.623,.592),.84*smoothstep(2216.27-aa.y,2216.29+aa.y,s));
     pigment*=1.-nick*.516-.093*t;
   }
   if(x<0. && s>2276. && s<2318.)pigment*=.889+.117*grit;
   if(s>1443. && s<1887.){
     if(x<0. && s>1742. && s<1812.){
       // Long blocks at the exit unlike the short ones at the apex.
       float span=(s-1753.3)/11.7;
       orange=stripe(fract(span)-.5,.246,clamp(aa.y/11.7,.0001,.223));
       orange*=smoothstep(1750.,1754.,s)*(1.-smoothstep(1804.,1806.,s));
       joint=stripe(fract(span*2.+.5)-.5,.002,aa.y/5.85);
     }
     float scuff=clamp(.098+used*.816+.61*defect+.119*sin(s*.633+2.17*t),.051,.78);
     vec3 fresh7=mix(vec3(.728,.711,.685),vec3(.905,.248,.039),orange);
     pigment=mix(fresh7,vec3(.187,.183,.176),scuff);
     if(s>1834.)pigment*=.892+.144*grit+.076*speck;
   }
   if(x>0. && s>1960. && s<1990.){
     float u8=s-.29*t+.038*speck;
     float w8=.022+aa.y+.27*aa.x;
     float rail8=smoothstep(1969.7,1970.4,u8)*(1.-smoothstep(1980.9,1981.6,u8));
     float rib8=rail8*stripe(t-.776,.183,.047+aa.x);
     float rubber8=stripe(t-.701-.123*sin(u8*.425),.137,.041+aa.x);
     vec3 wash8=mix(vec3(.961,.193,.018),vec3(.352,.178,.065),.63*rubber8);
     pigment=mix(pigment,wash8,rib8*(1.-.734*defect));
     pigment*=1.-.227*rubber8*rail8+.074*grit;
     pigment+=vec3(.147,.091,.041)*stripe(t-.836,.036,aa.x)*rail8;
     pigment=mix(pigment,vec3(.731,.015,.031),stripe(u8-1981.93,.394,w8));
     pigment=mix(pigment,vec3(.716,.697,.666),stripe(u8-1982.72,.391,w8));
     pigment=mix(pigment,vec3(.018,.047,.287),stripe(u8-1983.5,.391,w8));
     pigment=mix(pigment,vec3(.676,.659,.641),smoothstep(1983.91-w8,1983.93+w8,u8));
   }
   float touched=1.-smoothstep(48.,126.,range);
   float hairline=1.-smoothstep(.006,.019+aa.x,abs(cm+.029*sin(s*.723)+.018*speck));
   float chipsEdge=1.-smoothstep(.025,.068+aa.y,saw);
   float skip=smoothstep(.087,.243,speck+.514*grit);
   pigment*=1.-.34*joint-.077*ridges;
   pigment*=1.-touched*(.196*chipsEdge*skip+.099*hairline*skip);
   grain+=touched*(vec2(.012,.069)*joint+vec2(.041,.027)*ridges);
   pigment*=.91+.17*worn;
   finish=.657;
 }else{
   // Each of eight rows is a continuous piece of one lap. Sixteen-pixel
   // overlaps preserve anisotropy and gradients across atlas boundaries.
   float strip=fract(s/lap.x)*8.;
   vec2 local=vec2((fract(strip)*4064.+16.)/4096.,(floor(strip)*192.+96.+80.*x/course.x)/1536.);
   vec2 footprint=vec2(s*(32512./(4096.*lap.x)),80.*x/course.x/1536.);
   float mapped=textureGrad(deposits,local,dFdx(footprint),dFdy(footprint)).g-.5;
   mapped*=1.-.42*smoothstep(80.,292.,range);
   float laneError=x-course.y;
   float flex=sin(.0471*s+.97)+.37*sin(.1217*s);
   float brake=course.z;
   float corner=clamp(68.*abs(course.w),0.,1.);
   // Polished line, individual tyre paths and the occasional lock-up.
   float line=stain((laneError+.18*flex)*.43);
   float twins=stain((abs(laneError+.19*flex)-.91)*2.39);
   float heat=line*(.076+.139*brake+.132*corner)+twins*(.047+.095*brake+.049*corner);
   float skids=0.;
   for(int k=0;k<4;k++){
     float j=float(k);
     float cycle=(s+9.6*j)/(45.71-3.1*j);
     float random=secHash(vec2(floor(cycle),j+4.671));
     float fade=smoothstep(.02,.35,fract(cycle))*(1.-smoothstep(.61,.99,fract(cycle)));
     float delta=laneError+3.95*(random-.49)+.39*sin(s*.055+j*2.)+(.83-1.66*random)*fract(cycle);
     float skid=stripe(abs(delta)-.851,.089+random*.044,aa.x+.039);
     float centre=stripe(abs(delta)-.851,.019,aa.x+.014);
     skids+=skid*(1.-.39*centre)*fade*(.05+.29*brake+.139*corner)*(.38+random);
   }
   if(s>1216. && s<1452.){
     // Black sweeps from several different lines through the short course junction.
     // Two wheels follow each arc. A few spin marks run against the racing line.
     float region=smoothstep(1216.,1289.,s)*(1.-smoothstep(1390.,1452.,s));
     float approach=-4.592+8.573*smoothstep(1256.,1341.,s)-6.731*smoothstep(1342.,1420.,s);
     float f=s-1328.719;
     heat*=1.-.36*region;skids*=1.-.54*region;
     for(int i=0;i<5;i++){
       float tag=float(i);
       float shift=.836*tag-2.428;
       float trail=approach+shift+.911*sin(f*.038+tag*.765)-.000043*f*f;
       float wearSide=abs(x-trail)-.796;
       float bite=.71+.138*sin(f*.48+tag*3.)+.254*grit;
       float grip=smoothstep(-61.+tag*4.76,-33.+tag*4.59,f)*(1.-smoothstep(3.+tag*6.11,22.+tag*7.562,f));
       skids+=region*grip*bite*(.118*stripe(wearSide,.071+.006*tag,aa.x+.021)+.066*stripe(wearSide,.109,aa.x+.056));
     }
     float sweepA=x-3.187+.267*f+.001128*f*f;
     float sweepB=x-.237-.354*f+.002181*f*f;
     float spinA=stripe(abs(sweepA)-.837,.123,aa.x+aa.y*.316+.029);
     float spinB=stripe(abs(sweepB)-.789,.093,aa.x+aa.y*.318+.048);
     skids+=(spinA*.277+spinB*.211)*region*(1.-smoothstep(16.,28.,abs(f)))*clamp(.841+.171*speck+.231*tide,.08,1.093);
   }
   if(s>523. && s<683.){
     // Longer sweeps through Gerlach, with four different braking points.
     float run=smoothstep(523.,568.,s)*(1.-smoothstep(642.,683.,s));
     float v=s-604.;
     float pairing=-3.95+8.34*smoothstep(568.,629.,s);
     for(int i=0;i<4;i++){
       float j=float(i),st=.51*j;
       float trackLane=pairing+1.182*cos(.048*v+st)-.214+.496*sin(.12*v+4.36*j);
       float tyre=abs(x-trackLane)-.826;
       float broad=stripe(tyre,.133,aa.x+.079);
       float slick=stripe(tyre,.089,aa.x+.042);
       float gum=.752+.195*sin(v*.78+st)+.183*grit;
       skids+=run*(broad*.036+slick*.057)*gum;
     }
     skids*=1.-.29*run;
     heat*=1.-.237*run;
   }
   if(s>504. && s<658.){
     float fadeIn=smoothstep(504.,548.,s)*(1.-smoothstep(621.,658.,s));
     // The two racing grooves overlap rather than ending as black lines.
     skids*=1.-.412*fadeIn;
     float ridgePair=exp(-.49*abs(x-course.y+.741*sin(s*.091)));
     heat=heat*(1.-.416*fadeIn)+.084*ridgePair*fadeIn;
   }
   // Braking rubber extends around the wide first turn. Laid-down
   // arcs differ from the short dark skid pair produced by each lock-up.
   float first=smoothstep(161.,214.,s)*(1.-smoothstep(334.,395.,s));
   if(first>.0001){
     float mainLine=-4.74+9.065*smoothstep(257.,306.,s)-8.296*smoothstep(310.,366.,s);
     float arc=(s-270.)*.131;
     for(int k=0;k<8;k++){
       float j=float(k);
       float l=mainLine-.94+mod(j,4.)*1.03+sin(1.79*j)*.562+.433*cos(arc+.931*j);
       float v=abs(x-l)-.816;
       float m=stripe(v,.105,.053+aa.x);
       float change=.049+.116*smoothstep(.03,.872,sin(.122*s+.733*j));
       skids+=first*(m*.638+.277*stain(v*3.82))*change;
     }
     heat+=first*(.093*stain(.384*(x-mainLine))+.019);
   }
   // Separate launch and race rubber atlas. The affine derivatives (rather
   // than differences of the wrapped UVs) keep the gutters stable in motion.
   vec2 tangent=vec2(p.y*(38./3072.),x*(14./2048.));
   vec2 dirX=dFdx(tangent),dirY=dFdy(tangent);
   float tracks=0.;
   if(p.y>=-248. && p.y<392.){
      float row=(p.y+248.)/80.;
      vec2 pos=vec2((fract(row)*3040.+16.)/3072.,(256.*floor(row)+128.+14.*x)/2048.);
      tracks=textureGrad(takeoff,pos,dirX,dirY).r;
      // Bleed the pore texture through the deposit, including the locked wheels.
      tracks*=clamp(.984+.35*grit+.68*speck,.52,1.25);
   }
   float lineTint=texture2D(chips,vec2(x*.072,s*(713./lap.x))).g-.5;
   float textureLoss=grit*.661+lineTint*.516+.31*speck;
   float puncture=clamp(.934+textureLoss,.42,1.163);
   heat*=.863+puncture*.377;
   float rubber=min(.731,(heat+skids*(.917+speck*.631))*(1.-.295*first)+.834*tracks*(1.-.963*heat));
   // Slightly different ages of asphalt, transverse patches, cold joints, and loose rubber near the margins.
   float batch=floor((s+57.)/109.);
   float batchTint=secHash(vec2(batch,10.))*.101+.916;
   float seam=stripe(fract((s+57.)/109.+.5)-.5,.00027,aa.y/109.);
   float belt=stripe(fract((x+tide*.01+1.78)/3.41)-.5,.0035,(aa.x+.016)/3.41);
   float scatter=(1.-smoothstep(.22,2.71,edge))*smoothstep(1.55,3.66,abs(laneError))*(.29+.71*corner);
   float ball=step(.945,secHash(floor(lane*49.7)))*(1.-smoothstep(.003,.023,max(aa.x,aa.y)));
   float marbles=(ball*.54+max(0.,-speck)*.87)*scatter;
   pigment=(pigment+.031*grit+.029*tide)*batchTint*(1.-.186*seam-.067*belt-rubber-marbles);
   pigment*=clamp(1.+mapped*.925,.583,1.29);
   finish-=.167*heat+.081*corner*line-.234*mapped+.235*tracks;
   if(s>1558. && s<2024.){
     bool masters=s>1884.;
     float ds7=masters?s-1971.:s-1670.;
     float curvature7=masters?.0061:.00108;
     float path7=x-(masters?4.5:3.701)+curvature7*ds7*ds7;
     float mark7=stripe(abs(path7)-.858,.139,.042+aa.x+abs(2.*curvature7*ds7)*aa.y);
     float tyre7=1.-smoothstep(7.,10.,curvature7*ds7*ds7);
     pigment*=1.-tyre7*(.148*exp(-.179*path7*path7)+.283*mark7*clamp(.746+speck+grit,.21,1.));
     finish-=.048*mark7*tyre7;
   }
   if(s>2036. && s<2360.){
     float active9=smoothstep(2036.,2102.,s)*(1.-smoothstep(2322.,2360.,s));
     float arc=(s-2206.)*.024;
     float route=x-4.4+2.061*arc*arc-.364*arc;
     float drag=stripe(abs(route)-.861,.127,.058+aa.x+.117*abs(arc)*aa.y);
     float sweep=exp(-.245*route*route);
     pigment*=mix(vec3(1.),vec3(.862,.937,1.012)*(1.-.186*sweep-.223*drag*(1.-smoothstep(1.54,2.118,abs(arc)))),active9);
     float mark=stripe(s-2277.+.244*x,.067,aa.y+.244*aa.x);
     pigment=mix(pigment,vec3(.552,.386,.071)*worn,mark*clamp(.758+grit+speck,.216,.911));
   }
   float edgePaint=stripe(edge,.076,aa.x+.002);
   if(x>0. && p.y>-275. && p.y<449.){
     // Dashed convergence line on the straight and the tapered return lane past Tarzanbocht.
     float join=smoothstep(-275.,-264.,p.y)*(1.-smoothstep(-211.,-202.,p.y));
     float split=smoothstep(369.,377.,p.y)*(1.-smoothstep(427.,439.,p.y));
     float t=(p.y+270.)/3.33;
     float broken=1.-smoothstep(.229,.279,abs(fract(t)-.5));
     float returnDash=stripe(x-6.34+.031*(p.y-367.),.078,aa.x+.002)*split*broken;
     float guide=stripe(x-1.34-.0942*(p.y+272.3),.085,aa.x+.002)*join*broken;
     edgePaint=max(edgePaint,max(guide,returnDash));
   }
   vec3 paint=markings(p,aa,worn);
   float fade=1.-.58*smoothstep(.32,.41,abs(speck)+grit*.41);
   float ink=max(paint.r,edgePaint*.994*worn)*fade;
   pigment=mix(pigment,vec3(.787,.805,.773),ink);
   pigment=mix(pigment,vec3(.017,.018,.021),paint.g);
   pigment=mix(pigment,vec3(.841,.611,.103),paint.b*.89);
   finish=mix(finish,.591,ink);
   // Wheelspin etches newly painted boxes too. Break up the plain
   // blanket of white using aggregate here without changing the line width.
   float coat=clamp(.993+.31*grit+.46*speck,.413,1.);
   pigment*=mix(1.,coat*(1.-.776*tracks),max(ink,paint.b));
   grain*=1.-.46*ink;
 }
 vec2 uvFilm=vec2((clamp(.5+x*.05,0.,1.)*64.+.5)/65.,s/lap.x+.5/4096.);
 vec4 pathSample=texture2D(filmField,uvFilm);
 float trackRubber=pathSample.g*clamp(1.+speck*.83+grit*.14,.58,1.32);
 float gritPickup=clamp(pathSample.b*(1.+grit*.55),0.,.72);
 pigment=mix(pigment,pigment*vec3(.42,.435,.49),min(trackRubber,.91));
 pigment=mix(pigment,vec3(.29,.24,.17)*(.92+.29*grit),gritPickup);
 finish=clamp(finish-.057*trackRubber+.068*gritPickup,.32,.985);
 float sheen=0.;
 if(wetRoad>0.){
    float film=pathSample.r*4.;
    // Water fills the deeper gaps first. Retain rough patches and
    // the existing texture at driving distance. Low sections of the
    // road carry a wider sheen at shallow viewing angles.
    float d=film+.137*tide-.064*grit-.059*speck;
    float soaked=smoothstep(.08,.86,d);
    sheen=mix(.212*soaked,.88, smoothstep(.26,1.48,d));
    if(isCurb)sheen=mix(sheen,.84*soaked,.35);
    pigment*=mix(vec3(1.),isCurb?vec3(.76,.80,.84):vec3(.43,.495,.566),soaked);
    grain*=1.-.69*sheen;
    chipsV=mix(chipsV,1.,.49*sheen);
 }
 diffuseColor.rgb=pigment*mix(1.,chipsV,.62+.38*close);
`;
function material(chips,binder,deposits,kerb,grid){
 const m=new T.MeshStandardMaterial({color:0xffffff});
 m.name=kerb?"Profiled orange and white kerbs":"Rubber, aggregate and paint";
 m.userData.road=true;
 m.customProgramCacheKey=()=>kerb?"curb":"circuit";
 m.onBeforeCompile=shader=>{
   Object.assign(shader.uniforms,{wetRoad,filmField,chips:{value:chips},binder:{value:binder},deposits:{value:deposits},takeoff:{value:grid},lap:{value:new T.Vector2(L,control)}});
   shader.vertexShader=vary+"attribute vec4 visit; attribute vec3 kerb;\n"+shader.vertexShader.replace("#include <begin_vertex>","#include <begin_vertex>\nlane=uv;course=visit;border=kerb;");
   shader.fragmentShader=vary+source+"const bool isCurb="+kerb+";\n"+shader.fragmentShader
      .replace("#include <map_fragment>",street)
      .replace("#include <roughnessmap_fragment>","float roughnessFactor=mix(clamp(finish+.094*speck,.365,.947),.125+.075*abs(tide),sheen);")
      .replace("#include <normal_fragment_maps>",`
         vec2 dx=dFdx(lane),dy=dFdy(lane);
         vec3 across=normalize((dFdy(vViewPosition)*dx.y-dFdx(vViewPosition)*dy.y)*sign(dx.x*dy.y-dx.y*dy.x));
         vec3 along=normalize(cross(normal,across));
         normal=normalize(normal+(across*grain.x+along*grain.y)*(.26+.42*close));`);
 };
 return m;
}
export async function roadMesh(scene,w){
 const [fine,chips,wear,grid]=await Promise.all([texture(main,true,8),texture(pit,true,6),texture(weathering,false,8),texture(launch,false,8)]);
 const track=material(fine,chips,wear,false,grid),curb=material(fine,chips,wear,true,grid);
 for(let sector=0;sector<32;sector++){
   for(let sign of [0,1,-1]){
     const n=w.build_sector(sector,sign);
     if(!n)continue;
     const rows=129*w.sector_pitch(sector,sign),g=new T.BufferGeometry();
     const v=new T.InterleavedBuffer(new Float32Array(w.memory.buffer,w.vertices(),rows*15).slice(),15);
     for(let [name,size,offset] of [["position",3,0],["normal",3,3],["uv",2,6],["visit",4,8],["kerb",3,12]])
        g.setAttribute(name,new T.InterleavedBufferAttribute(v,size,offset));
     g.setIndex(new T.BufferAttribute(new Uint16Array(w.memory.buffer,w.indices(),n).slice(),1));
     add(scene,g,sign?curb:track,false,true,(sign?"Kerbs ":"Asphalt ")+sector);
   }
 }
 return chips;
}
