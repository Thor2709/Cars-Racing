
// Longitudinal stations are registered to the laser mesh, so the white line over the
// pit entry and both return lanes follows the bank as it blends back into turn 1.
export const apronCode=/*glsl*/`
float inkline(float d,float width,float aa){
 return (1.-smoothstep(max(0.,width-aa),width+aa,abs(d)))*min(1.,2.*width/aa);
}
float filletRamp(float t,float a,float b){
 float q=clamp((t-a)/(b-a),0.,1.);
 return q+.36*q*(1.-q)*(2.*q-1.);
}
vec3 serviceLane(float t,float x,float hr,float edge,vec2 aa,float grit,out float amount){
 // Paint run measured on the PDOK orthophoto. The outer side fans out into the garage boxes.
 float entry=filletRamp(t,-272.3,-154.1);
 float narrow=filletRamp(t,-154.1,-111.);
 float split=filletRamp(t,-154.1,-103.2);
 float bypass=filletRamp(t,229.,298.);
 float merge=filletRamp(t,298.,350.);
 float taper=filletRamp(t,361.,443.);
 float inside=1.34+11.148*entry-3.4*narrow+1.053*bypass-3.58*merge-2.05*taper;
 float outside=inside+4.969+.49*split-.82*bypass+.41*merge+1.223*filletRamp(t,51.,113.)*(1.-filletRamp(t,130.,149.));
 float wall=inside-1.263;
 float start=filletRamp(t,-281.,-261.);
 float exit=filletRamp(t,293.,340.);
 float laneFront=mix(hr-1.,wall,1.-exit);
 float stop=1.-smoothstep(436.,446.,t);
 float shopFront=smoothstep(-84.,-59.,t)*(1.-smoothstep(177.,217.,t));
 float apronEdge=max(outside+.686,22.7*shopFront);
 float wet=smoothstep(inside-1.36,inside-.91,x)*(1.-smoothstep(outside+.42,outside+.89,x));
 amount=start*stop*(1.-smoothstep(apronEdge-.17,apronEdge+.09,x));
 amount*=smoothstep(min(hr+.035,laneFront)-.26,min(hr+.035,laneFront)+.11,x);
 // White border of the transit lane and pit speed limit line.
 float white=max(inkline(x-inside,.091,aa.y),inkline(x-outside,.087,aa.y));
 float parallel=inkline(x-inside-.231,.053,aa.y)*smoothstep(-143.,-104.,t)*(1.-smoothstep(187.,203.,t));
 float speed=max(inkline(t+129.1,.118,aa.x),inkline(t-129.63,.092,aa.x));
 white=max(white,max(parallel,speed*wet));
 float worn=exp(-3.9*pow(abs(abs(x-(inside+outside)*.5)-.91),2.));
 float bayTint=step(.65,x-outside)*shopFront;
 vec3 tar=mix(vec3(.097,.104,.109),vec3(.087,.126,.156),bayTint);
 tar*=1.-worn*.268*wet;
 float limit=smoothstep(-81.,-70.,t)*(1.-smoothstep(150.,167.,t));
 float red=inkline(x-outside-.302,.204,aa.y)*limit;
 // F1 configuration of the pit exit. The clock is substantially upstream
 // from the ordinary track-day speed line. Extend only the relevant lane paint.
 float before=smoothstep(-75.,-69.,t)*(1.-smoothstep(126.6,129.6,t));
 float trackpad=max(.0,step(outside+.427,x)-step(21.633,x))*before;
 float oil=exp(-2.17*abs(x-17.859+.134*sin(t*1.671)));
 float kernel=clamp(1.+.719*grit+.091*sin(t*.763+x*13.)*sin(t*3.166),.481,1.32);
 vec3 pad=vec3(.215,.21,.207)*kernel*(1.-.387*oil-.161*exp(-2.*abs(19.251-x)));
 tar=mix(tar,pad,trackpad);
 float deck=inkline(x-outside-.277,.371,aa.y+.002);

 float vdeck=1.-clamp((x-outside+.097)/.736,0.,1.);
 vec3 band=lettering(6.,vec2((t+45.52)/4.96,vdeck));
 tar=mix(tar,band*.877+vec3(.042),deck*before);
 white=max(white,inkline(t-129.81,.123,aa.x)*wet);
 float drain=inkline(x-19.38,.097,aa.y)*before;
 float grille=smoothstep(.188,.232,fract(t*22.71))*(1.-smoothstep(.015,.045,aa.x));
 tar=mix(tar,vec3(.113-.084*grille),drain);
 float atExit=smoothstep(243.39,253.16,t)*(1.-smoothstep(318.,328.,t));
 float diverge=filletRamp(t,251.,289.);
 float paintEdge=hr+.49+2.7*diverge;
 float run=step(hr-.16,x)*(1.-smoothstep(paintEdge-.07,paintEdge+.049,x))*atExit;
 float edgeLine=inkline(x-hr-.046,.102,aa.y+.003);
 float hatch=smoothstep(.383,.611,fract((t-.231*x)*.444))*(1.-smoothstep(.36,.798,aa.x));
 float layers=.334+.365*grit+.38*clamp(sin(t*38.1+x*19.)*sin(t*9.5-x*29.4),-.42,.42);
 vec3 grass=mix(vec3(.018,.183,.076),vec3(.411,.469,.387),hatch*clamp(.57*layers,0.,.625));
 tar=mix(tar,grass*kernel,run);
 white=max(white,run*edgeLine);
 amount=max(amount,run);
 // Slender white return-lane line, widening into orange apex blocks.
 float blend=smoothstep(281.,288.,t)*(1.-smoothstep(310.,317.,t));
 float blocks=inkline(x-hr-.267,.261,aa.y)*blend;
 tar=mix(tar,mix(vec3(.68,.67,.61),vec3(.918,.18,.019),smoothstep(.441,.497,fract((t-.17)*.279))),blocks);
 // Box outlines, short centre alignment bars and anti-slip crew marks.
 float i=(t+45.75-step(112.045,t)*6.31)/5.64;
 float v=fract(i);
 float bay=step(0.,i)*(1.-step(34.,i))*(1.-step(112.045,t)*step(t,118.355));
 float pair=mod(floor(i),3.);
 float duty=step(1.5,pair);
 float u=(v-.5)*5.64;
 float across=inkline(abs(x-17.6)-1.472,.076,aa.y)*step(abs(u),2.632);
 float back=inkline(u-2.631,.064,aa.x)*step(abs(x-17.6),1.478);
 float tag=inkline(x-17.6,.075,aa.y)*step(abs(u+.68),.62);
 float gold=bay*duty*max(max(across,back),tag);
 white=max(white,inkline(u+2.71,.043,aa.x)*bay*step(abs(x-20.61),1.52));
 // Checkered control stripe across the fast lane.
 float timing=inkline(t+55.74,.417,aa.x)*wet;
 float checker=mod(floor((t+55.74)/.209)+floor(x/.209),2.);
 tar=mix(tar,mix(vec3(.711),vec3(.028),checker),timing*(1.-smoothstep(.09,.33,aa.x)));
 tar=mix(tar,vec3(.739,.762,.706),white*.943);
 tar=mix(tar,vec3(.701,.027,.012),red*(1.-before));
 tar=mix(tar,vec3(.865,.658,.085),gold);
 tar*=.958+.648*grit;
 return tar;
}
`;
export const pitGround=/*glsl*/`
 vec2 filterArea=max(fwidth(localGround.xy)*.61,vec2(.002));
 if(localGround.z>.965 && localGround.y>4.4 && localGround.y<24. && localGround.x>-284. && localGround.x<450.){
    float amount;
    vec3 color=serviceLane(localGround.x,localGround.y,localGround.w,dEdge,filterArea,tram.g-.5,amount);
    tint=mix(tint,color,amount);
    sealed=mix(sealed,1.,amount);
    detail=mix(detail,tram.rb-tram.gg,amount);
 }
`;


// The service yard has its own orthogonal grid. It is outside the pit-lane spline.
// Locations from the summer overhead image and the Dutch GP construction aerial.
export const serviceCourt=/*glsl*/`
 vec2 origin=xz-vec2(408.710152,796.777508);
 vec2 yard=vec2(dot(origin,vec2(.3917852,-.9200567)),dot(origin,vec2(.9200567,.3917852)));
 vec2 deltaY=max(.641*fwidth(yard),vec2(.0023));
 if(yard.x> -48.1 && yard.x<180.28 && yard.y>37.86 && yard.y<98.4){
  float s=yard.x,x=yard.y;
  float low=max(-47.,x-95.);
  float high=min(96.,max(69.1,112.3-.507*s));
  float clear=smoothstep(low,low+1.,s)*(1.-smoothstep(high-1.,high,x))*smoothstep(38.,42.,x);
  float stall=mod(s+45.75,5.64);
  float strip=inkline(stall-2.812,.041,deltaY.x)*step(s,124.9)*step(x,64.54);
  float path=max(inkline(x-64.53,.055,deltaY.y),inkline(x-44.792,.069,deltaY.y));
  float div=inkline(s-55.298,.59,deltaY.x)*step(64.55,x);
  float divider=inkline(s-55.298,.185,deltaY.x)*step(61.,x);
  float slope=step(141.14,s)*step(s,177.3);
  float crossway=inkline(x-59.23,1.823,deltaY.y)*slope;
  float hatch=step(136.67,s)*step(s,156.42)*inkline(x-59.23,1.63,deltaY.y);
  float bars=inkline(fract(s*.804)-.5,.205,.804*deltaY.x)*hatch;
  float paint=clamp(max(max(max(path,strip),divider),bars),.0,1.);
  float scar=1.-smoothstep(.03,.115,abs(abs(x-68.551)-.82));
  vec3 tarmac=vec3(.094,.096,.103)*clamp(.907+(tram.g-.5)*.983+.133*moisture,.32,1.47);
  tarmac*=1.-.241*scar;
  tarmac=mix(tarmac,vec3(.351,.023,.028),crossway*.82);
  tarmac=mix(tarmac,vec3(.579,.583,.565)*(tram.g+.519),.832*paint);
  float grate=(1.-smoothstep(.092,.14,abs(x-63.981)))*step(s,120.36);
  float slots=step(.476,fract(s*15.01))*(1.-smoothstep(.002,.039,deltaY.x));
  tarmac=mix(tarmac,vec3(.048-.036*slots),grate);
  // Short ambient contacts under the transporters remain visible from high cameras.
  float fleet=mod(s+34.607,17.014)-8.507;
  float swap=step(19.,s)*step(s,27.);
  float shadows=exp(-.245*fleet*fleet)*smoothstep(45.58,48.,x)*(1.-smoothstep(58.43,64.,x))*step(-31.,s)*step(s,101.);
  tarmac*=1.-.511*shadows;
  tint=mix(tint,tarmac,clear);
  sealed=mix(sealed,1.,clear);
 }
`;
