#version 330
uniform sampler2D base,orm,emit;
uniform vec4 factor,surf;
uniform vec3 emiss;
uniform vec3 eyeShift;
uniform int gaze,roadCar;
in vec2 tex;
in vec3 norm,Eye;
in float altitude,visibility;
out vec4 color;
float panel(vec3 d,vec3 c,vec3 scale,float r){
 vec3 q=abs((d-c)/scale);
 float m=max(q.x,max(q.y,q.z));
 return (1.-smoothstep(1.-r,1.+r,m))/(1.+1.5*r*r);
}
vec3 display(vec3 a){
 // A shoulder with a gradual transition to white. Keep midtone chroma intact.
 vec3 c=max(vec3(0.),a);
 float peak=max(max(c.r,c.g),c.b);
 float y=dot(c,vec3(.26,.65,.09));
 float head=max(0.,peak-.62);
 float mapped=peak-head+.38*(1.-exp(-head*2.63158));
 vec3 t=c*mapped/max(.0001,peak);
 return pow(mix(t,vec3(mapped),.56*smoothstep(.845,3.27,y)),vec3(.45454545));
}
void main(){
 vec2 uv=tex;
 if(gaze==1){
    uv.x+=(uv.y-.5)*eyeShift.y+eyeShift.x;
    uv.y=.5+(uv.y-.5)*eyeShift.z;
 }
 vec4 b=texture(base,uv);
 vec3 a=pow(b.rgb,vec3(2.2))*factor.rgb;
 float alpha=b.a*factor.a;
 if(surf.a==1.&&alpha<.47)discard;
 vec3 N=normalize(norm),V=normalize(Eye);
 if(dot(N,V)<0.)N=-N;
 vec3 R=reflect(-V,N);
 vec3 mr=texture(orm,tex).rgb;
 float m=mr.b*surf.x,rough=clamp(mr.g*surf.y,.098,1.);
 float soft=rough*rough*2.04+.036;
 float fres=pow(1.-clamp(dot(N,V),0.,1.),4.);
 vec3 F=mix(vec3(.037),a,m);
 vec3 spec=F+(1.-F)*fres*.86;
 float coat=surf.z;
 float air=visibility;
 float y=N.y*.5+.5;
 vec3 diff=mix(vec3(.093,.101,.123),vec3(.52,.566,.64),pow(y,1.5));
 float key=max(dot(N,normalize(vec3(-.54,.88,.66))),0.);
 float fill=max(dot(N,normalize(vec3(.86,.44,-.18))),0.);
 vec3 reflection=vec3(.087,.099,.114);
 reflection+=vec3(.182,.188,.225)*smoothstep(-.225,.456,R.y);
 reflection+=vec3(.183,.197,.216)*(1.-smoothstep(-.81,-.22,R.y));
 // Rectangular daylight softboxes and two narrow curved edge lights.
 float overhead=panel(R,vec3(-.11,.898,.22),vec3(.736,.31,.235),soft);
 float right=panel(R,vec3(.856,.48,-.18),vec3(.325,.094,.97),soft);
 float left=panel(R,vec3(-.83,.316,-.252),vec3(.28,.106,.944),soft);
 float card=panel(R,vec3(-.411,.605,-.688),vec3(.652,.092,.337),soft);
 float side=panel(R,vec3(.919,.06,.366),vec3(.172,.61,.125),soft);
 float brow=panel(R,vec3(-.493,.214,.771),vec3(.31,.052,.28),soft);
 float floor=panel(R,vec3(.31,-.35,.68),vec3(.666,.18,.49),soft);
 vec3 sky=vec3(.87,.929,1.04)*(overhead*2.21+left*3.52+side*1.73);
 sky+=vec3(1.02,.986,.933)*(right*3.84+card*3.37+brow*1.71+floor*.451);
 diff+=vec3(.63,.615,.586)*key;
 diff+=vec3(.284,.325,.38)*fill;
 diff+=vec3(.169,.166,.159)*max(N.z,0.);
 if(roadCar==1){
   // Large wrap and bounce cards, with narrower grazing highlights on
   // chrome and a darker strip at the horizon. Keep lens glass readable.
   float horizon=exp(-pow(abs(R.y+.079)*11.,2.));
   reflection*=1.-.62*horizon;
   reflection+=vec3(.05,.061,.073)*smoothstep(-.07,.07,R.y);
   float keyStrip=panel(R,vec3(.04,.69,-.759),vec3(.88,.055,.17),.48*soft);
   float seam=panel(R,vec3(-.739,.592,.041),vec3(.127,.032,.846),.31*soft);
   float longCard=panel(R,vec3(.599,.357,.51),vec3(.51,.031,.482),.52*soft);
   sky=sky*mix(.67,1.47,m)+vec3(1.,.952,.901)*(.704*keyStrip+1.45*seam+.859*longCard);
   // Glass has the large ceiling source reflected over the cabin.
   if(surf.a==2.&&alpha>.41){
     sky=sky*.367+vec3(.151,.169,.202)*smoothstep(.13,.71,R.y);
     alpha=min(.883,alpha+fres*.22);
   }
   diff+=vec3(.06,.054,.05)*max(0.,N.x-.21);
 }
 float foot=mix(.673,1.,smoothstep(.03,.54,altitude));
 float litOcc=smoothstep(.021,.995,air);
 vec3 lit=max(diff,.08)*a*(1.-.826*m)*air*foot;
 float glossOcc=mix(.223,1.,litOcc);
 lit+=(reflection+sky)*spec*glossOcc*(1.-rough*.568);
 lit+=coat*(.025+.288*fres)*(sky+reflection)*glossOcc;
 if(gaze==1){
   vec3 white=vec3(1.023,1.007,.986)*a*min(1.,.692+.276*air+.087*key);
   lit=mix(white,lit,.122)+.007*sky;
 }
 if(roadCar==1){
   // Attenuate broad reflection on matte rubber. Give polished wheels a
   // separate card angled in from each end of the studio.
   float edge=panel(R,vec3(-.087,.36,.89),vec3(.89,.283,.333),soft);
   lit+=spec*(.264+.641*edge)*glossOcc*max(0.,m-.33);
   lit*=1.-.25*smoothstep(.52,.78,rough);
 }
 lit+=emiss*pow(texture(emit,tex).rgb,vec3(2.2));
 color=vec4(display(lit),surf.a==2.?alpha:1.);
}
