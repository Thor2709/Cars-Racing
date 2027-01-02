"""1988 951 M44.52. Matched UK front, raised headlamp buckets, a physical
opening in each wing and a common rotary axis for the cover and reflector.
Distances in millimetres from the tip of the nose, floor, and centreline.
"""
from optics import *
from type930 import prism,screw
from upper import region
from transfer import crest
from scipy.interpolate import PchipInterpolator
import shapely

def setup(b):
 b.lift06=True
 b.nose=64.
 b.centres[0]=b.nose
 def local(source,st,meet):
  knots,y=np.float64(st).T
  join=CubicSpline(np.r_[knots,meet],np.r_[y,source(meet)],bc_type=('natural',(1,float(source(meet,1)))))
  return lambda x,nu=0:np.where(x<meet,join(np.minimum(x,meet),nu),source(x,nu))
 b.bon=local(b.bon,[(64.,534.),(103.,564.),(161.,620.),(210.,651.),
   (305.,689.),(445.,723.),(689.,762.),(965.,804.),(1421.,862.)],1660.)
 b.sash=local(b.sash,[(64.,535.),(103.,563.),(161.,615.),(217.,653.),
   (315.,684.),(441.,717.),(659.,775.),(840.,808.),(1040.,837.)],1420.)
 b.half=local(b.half,[(64.,793.),(150.,798.),(292.,818.),(438.,833.),(660.,854.)],879.)
 b.screens=((1529.,2147.,.963,.944,20.,9.,46.),b.screens[1])
 b.wind[:2]=b.screens[0][:2]
 b.rail0+=18.
 b.rock=local(b.rock,[(64.,184.),(199.,181.),(417.,175.)],793.)

def offset(b,x,z):
 t=clamp(z/b.half(x))
 return (40.*t**2+168.*t**10)*soften((458.-x)/394.)

def cut(x):return 649.+62.*soften((x-294.)/1196.)
def surface(b,x,t,ys):
 z=t*b.half(x)
 q=clamp(z/cut(x))
 h=b.bon(x)-q*q*(4.5+8.*soften((x-312.)/286.))
 k=clamp((x-282.)/322.)
 edge=cut(x)
 # Paired pressed lines run back from the inner corners of the light
 # covers, fading into the windscreen scuttle.
 st=398.-63.*soften((x-284.)/1232.)
 profile=soften((z-st+9.)/15.)-soften((z-st+1.)/85.)
 h+=k*(profile*3.1-5.8*soften((z-st)/240.))
 shoulder=b.sash(x)+4.5*np.sin(pi*clamp((x-78.)/550.))
 h=lerp(h,shoulder,soften((z-edge+33.)/98.)*soften((x-201.)/264.))
 a=clamp((z-edge)/(b.half(x)-edge))
 roll=1.-np.sqrt(np.maximum(0.,1.-a*a))
 h-=(33.+38.*soften((x-108.)/419.))*roll
 return lerp(h,ys,soften((x-927.)/547.))

# Parameters before the plan-view curl. The closing perimeter has one
# rounded foot, a straighter rear hinge and a slight taper towards the nose.
def opening():
 p=np.array([[105.,422.],[105.,609.],[136.,623.],[306.,652.],
   [309.,397.],[153.,417.]])
 # Two different corner radii on this asymmetric pressing.
 def corner(i,r):
  a,c,d=p[i-1],p[i],p[(i+1)%len(p)]
  t=np.linspace(0.,1.,7)[:,None]
  return c+(1.-t)**2*r*unit(a-c)+t*t*r*unit(d-c)
 v=np.vstack([corner(i,r)for i,r in enumerate([31.,13.,8.,3.,3.,4.])])
 return refine(np.r_[v,v[:1]],7.)

def forward(b,X,sg):
 # Use the same map as the adjoining panels. Split out the last few
 # degrees of the rolling shoulder for the nearly vertical tangent.
 trim=.878
 zcut=trim*b.half(X)
 hole=shapely.Polygon(opening()).buffer(4.83,quad_segs=4)
 panel=shapely.Polygon(np.r_[np.c_[X,zcut],np.c_[X[::-1],X*0.]])
 def locate(x,z):return b.top(x,sg*z/b.half(x))
 region(b,'Paint',panel-hole,locate,[0,1,0],step=10.8 if b.detail>1 else 14.8)
 # A quarter ellipse with increasing samples as the shoulder rolls over.
 t=trim+(1.-trim)*np.sin(np.linspace(0.,pi/2,15)[:,None])
 b.sheet('Paint',b.top(X,sg*t),[0,1,sg])
 rim=refine(np.asarray(hole.exterior.coords),6.)
 edge=locate(*rim.T)
 # The well opens up behind the shut line. Its previous vertical
 # back wall crossed the swept path of the retracted reflector.
 expansion=P(-7.+57.*soften((edge[:,0]-175.)/102.),0.,sg*5.*(rim[:,1]-520.)/110.)
 shadow=edge+expansion-[0.,19.,0.]
 bottom=P(245.+(edge[:,0]-203.)*1.68,362.,sg*(520.+1.28*(rim[:,1]-520.)))
 b.sheet('Shadow',np.stack([edge,shadow,bottom]),P(220.,530.,sg*521.)-edge,loop=(1,))
 b.tube('Charcoal',edge+[0.,-1.4,0.],1.28,7,True)
 b.sheet('Well',np.stack([bottom,bottom*.001+[210.,360.,sg*520.]]),[0,1,0],loop=(1,))

def covers(b,sg):
 # Skin the cover in the closed position and hinge it once as a rigid
 # assembly to its exported, raised position. The browser applies the
 # inverse rotation to close, keeping the physical cover visible.
 travel=.965
 b.rig['podTravel']=travel
 pivot=P(319.5,688.5,sg*516.)
 b.part='PodL'if sg<0 else 'PodR'
 b.origins[b.part]=pivot
 def raised(x,z):return (b.top(x,sg*z/b.half(x)) - pivot)@rot(2,-travel)+pivot
 contour=opening()
 lid=shapely.Polygon(contour)
 region(b,'Paint',lid,raised,[0,1,0],step=8.4 if b.detail>1 else 11.6)
 rim=raised(*contour.T)
 b.tube('Paint',rim,1.12,7,True)
 inside=rim+[-.2,-1.42,0.]
 b.sheet('Paint',np.stack([rim,inside]),rim-P(283.,697.,sg*522.),loop=(1,))
 b.tube('Charcoal',inside,1.07,7,True)
 region(b,'Charcoal',lid,lambda x,z:raised(x,z)+[-.2,-1.42,0.],[0,-1,0],step=17.)
 # The moulding around the reflector has a slanted brow and two clipped
 # lower corners. A continuous return follows the lid down to the body.
 def support(x,y,d):
  return P(138.+.029*(y-657.)+.019*(x-516.)+8.*soften((611.-y)/54.)-d,y,x*sg)
 F=Field(b,support,[-1.,0.,0.])
 poly=refine(cv([(417.,665.),(418.,775.),(437.,774.),(586.,751.),
      (601.,746.),(614.,679.),(611.,599.),(602.,552.),(438.,552.),(425.,566.)],17.),7.)
 centre=P(516.,657.)
 circle=centre+unit(poly-centre)*89.
 F.strip('Charcoal',poly,circle,1.,-2.2,5)
 F.strip('Well',circle,circle,-2.2,-52.,2)
 F.seam('Charcoal',poly,1.8,.5,9.)
 F.seam('Well',circle,2.6,-2.,7.,7)
 p=F.pts(poly)
 # Shorten the rear of the cowl to meet the curved underside.
 uv=np.linspace(0.,1.,9)[:,None,None]
 t=clamp((poly[:,1]-557.)/218.)
 z=poly[:,0]
 aft=P(220.+58.*t,563.+99.*t,sg*(z-np.sign(z-516.)*4.))
 cowl=lerp(p,aft,uv)
 cowl[...,1]+=12.*np.sin(pi*uv[...,0])
 b.sheet('Charcoal',cowl,cowl-P(261.,644.,sg*516.),loop=(1,))
 for j,(x,y)in enumerate([(514.,755.),(615.,652.),(548.,565.),(581.,589.),(426.,634.)]):
  screw(b,F,x,y,1.5,3.12 if j>=2 else 2.24,'Shadow')
 # The cover overhangs the seal and wraps down to the bucket on either
 # side. Join the side edges with ruled sections behind the face.
 for high,x0,x1,y0,y1 in [(0,419.,399.,778.,686.),(1,606.,650.,750.,682.)]:
  x=np.linspace(114.,303.,33)
  z0=np.interp(x,[109.,140.,303.],[x0+7,622. if high else 418.,x1])
  edge=raised(x,z0)+[-.43,-.57,0.]
  u=np.linspace(0.,1.,33)
  low=P(146.+155.*u,551.+103.*u,sg*(z0+(-10. if high else 10.)))
  low[:,0]=np.maximum(low[:,0],edge[:,0]-5.7)
  mid=lerp(edge,low,.58)
  mid[:,2]+=sg*(.4 if high else -.3)
  b.sheet('Charcoal',np.stack([edge,mid,low]),[0,0,sg*(1 if high else -1)])
 top=raised(105.,np.linspace(452.,595.,48))
 low=F.pts(P(np.linspace(422.,610.,48),np.linspace(774.,742.,48)))
 b.sheet('Charcoal',np.stack([top-[.3,1.,0.],low]),[-1,0,0])
 b.tube('Paint',top-[.15,.48,0.],1.17,8)
 lamp(b,sg)
 b.part='Shell'
def lamp(b,sg):
 # H4 optical stack. The reflector is set back inside the shroud, with
 # a formed steel retainer, a narrow silver edge and a convex front.
 n=unit(P(-1.,.018,sg*.005))
 h=unit(np.cross(n,[0.,0.,1.]))
 w=unit(np.cross(h,n))
 p=P(143.,657.,sg*516.)
 N=86 if b.detail==2 else 64
 def cast(m,section):b.lathe(m,p,n,section,N)
 cast('Shadow',[(-62.,71.),(-44.,90.),(-3.,90.2),(4.,88.3),(5.4,86.7),(4.,83.5)])
 cast('Steel',[(-16.,87.7),(4.,87.9),(6.,86.3),(6.71,85.2),(4.,80.9)])
 cast('Silvered',[(-52.,.001),(-49.,22.),(-33.,52.),(1.,79.4),(4.,82.)][::-1])
 cast('Bright',[(2.,84.),(5.1,85.6),(6.4,85.1),(6.4,84.2),(4.,82.7)])
 cast('Bead',[(4.,83.2),(5.3,82.5),(5.9,81.7),(4.,80.3),(1.,79.8)])
 def loc(x,y,d):
  return p+x[...,None]*w+y[...,None]*h+np.asarray(d)[...,None]*n
 R=80.9
 def depth(x,y):return 4.7+14.8*(1.-(x*x+y*y)/(R*R))
 def face(x,y,d):return loc(np.asarray(x),np.asarray(y),depth(x,y)+d)
 F=Field(b,face,n)
 # Moulded vertical bars break at the lower lenticular beam pattern.
 bars=34 if b.detail>1 else 28
 u,v=uvgrid(bars*4,30 if b.detail>1 else 20)
 xn=np.sin(pi*.998*(u-.5))
 x=xn*R;y=(v*2.-1.)*R*np.sqrt(1.-xn*xn)
 pitch=2*pi*bars*u+.14*np.sin(x*.413)
 spread=.34+.66*soften((y+46.)/34.)
 rays=np.sin(pitch)*spread
 centre=np.exp(-(x/19.)**4-((y+7.)/17.)**4)
 cut=soften((x*sg-16.)/11.)*soften((12.-y)/10.)*soften((y+38.)/12.)
 turn=.158*np.cos(np.arctan2(y-5.,abs(x)+.0001)*48.)
 nx=.0042*x+.31*rays+.04*np.cos(pitch*.519)+.19*centre*np.sin(.44*y)
 ny=.0068*y+.036*np.sin(.159*y+.23*x)*spread+.143*np.sin(pitch+.022*y)+.24*centre*np.cos(.51*x)+cut*turn
 ny+=np.where(y<-42.,-.079,np.where(y<-11.,.21,-.068))
 pos=face(x,y,.19*rays)
 normals=unit(n+nx[...,None]*w+ny[...,None]*h)
 b.sheet('Lamp',pos,n,norm=normals)
 r=np.linspace(86.25,.001,14)
 cast('Clear',list(zip(7.+14.65*(1.-(r/86.25)**2),r)))
 for e in np.linspace(-76.,76.,31 if b.detail==2 else 21):
  bound=np.sqrt(R**2-e*e)-1.
  y=np.linspace(-bound if e*sg<18. else max(-9.,-bound),bound,13)
  x=np.full_like(y,e)
  b.tube('Bead',face(x,y,.37),.42,4)
 for deg in [-29.,-14.,3.,14.]:
  t=np.deg2rad(deg);z=np.linspace(26.,79.,12)
  b.tube('Bright',face(sg*z*np.cos(t),z*np.sin(t)-3.,.51),.42,5)
 F.seam('Light',rect(0.,-2.,30.,12.,2.),.46,.51,6.,5)
 # Small raised H4 mark cast into the front of the lens.
 for path in [[(-8.,2.),(-8.,-6.)],[(-2.,2.),(-2.,-6.)],[(-8.,-1.),(-2.,-1.)],
              [(8.,-6.),(8.,2.),(2.,-3.),(10.,-3.)]]:
  F.seam('Bright',np.array(path)*[-1.,1.],.62,.65,2.2,5)
 a=np.linspace(0.,pi*2.,24)
 for x,y,r in [(0.,-67.,6.6),(-12.,-32.,4.3),(11.,-32.,4.4)]:
  F.seam('Light',P(x+r*np.cos(a),y+r*np.sin(a)),.41,.6,3.,5)
 for k,L in enumerate([31.,24.,36.,20.]):
  F.seam('Bead',[(-L*.5,-40-k*2),(L*.5,-40-k*2)],.37,.53,7.,4)
 wire(b,True,p+n*21.6,.018*sg)
def nose(b):
 # Front bumper moulding. At z=0, x=0 is the forwardmost point of
 # the bracket. Form both long intake slots around a rounded edge.
 def face(z,y,d=0.):
  t=abs(z)/775.
  X=16.4+79.*t*t+10.*t**4+76.*t**10
  base=89.*soften((409.-y)/252.)+3.*soften((y-464.)/26.)
  return P(X+base-d,y+4.6*t**4-2.3*(1.-soften((y-409.)/47.)),z)
 f=Field(b,face,[-1.,0.,0.])
 # Let the upper ledge roll back into the central seam and wrap it
 # onto the two wings without a second body-width overlap.
 Z=723.
 width=2*Z
 z=np.linspace(-Z,Z,155)
 low=184.
 high=490.
 heights=np.linspace(low,high,60)
 border=shapely.box(-Z,low,Z,high)
 def pocket(shape,depth,bevel,outer='Paint',liner='Well',recess='Well'):
  nonlocal border
  hole=shapely.Polygon(shape)
  border=border-hole
  edge=refine(np.asarray(hole.exterior.coords),7.)
  tangent=unit(np.gradient(edge,axis=0))
  tangent[0]=tangent[-1]=unit(edge[1]-edge[-2])
  inside=P(-tangent[:,1],tangent[:,0])*(1 if hole.exterior.is_ccw else -1)
  def ring(a,d):return f.pts(edge+inside*a,d)
  rounded=np.stack([ring(a*bevel,c*bevel)for a,c in [(0.,0.),(.38,-.068),(.704,-.285),(.90,-.605),(1.,-1.)]])
  b.sheet(outer,rounded,[-1.,0.,0.],loop=(1,))
  back=ring(bevel,-depth)
  b.sheet(liner,np.stack([rounded[-1],back]),P(0.,-inside[:,1],-inside[:,0])*-1.,loop=(1,))
  f.fill(recess,shape,-depth-.06,0.,4)
  return shape
 # Main aperture is interrupted by a wide plate bridge. A narrow
 # transverse band separates the two slots at the foot of the apron.
 pocket(rect(0.,386.,540.,192.,31.,8),67.,9.,liner='Paint')
 for h in [225.,265.]:
  pocket(rect(0.,h,1102.,36.,15.,7),77.,4.4,liner='Charcoal')
  for x in [-328.,-126.,126.,328.]:
   f.bar('Charcoal',x,h,4.9,34.,1.,-29.)
  for j in range(5):
   y=h-12.+j*6.
   f.seam('Dash',[(-542.,y),(542.,y)],.79,-59.,21.,4)
 for h in np.arange(303.,472.,8.):
  f.seam('Shadow',[(-252.,h),(252.,h)],1.1,-57.,15.,5)
 for x in [-149.,0.,149.]:f.bar('Charcoal',x,385.,6.9 if x else 32.,179.,2.,-30.)
 f.fill('Paint',rect(0.,383.,531.,96.,7.),-8.,0.,4,24.)
 # The left reference shows the bare European mounting bridge.
 # A small pressed plate bracket leaves both cooling slots unobstructed.
 if getattr(b,'tail951',False):
  G=Field(b,lambda z,y,d:P(2.8-d,y,z),[-1.,0.,0.])
  b.box('Shadow',[14.,380.,0.],[23.,28.,274.],3.7)
  G.plaque('Gunmetal',rect(0.,380.,282.,30.,4.),1.,1.,.92,'Alloy',5)
  for bolt in [-123.,123.]:screw(b,G,bolt,380.,2.5,5.1)
 else:
  G=Field(b,lambda z,y,d:P(3.1-d,y,z),[-1.,0.,0.])
  G.fill('Ink',rect(0.,383.5,520.,110.,6.),2.,.0,6,23.)
  G.seam('Alloy',rect(0.,383.5,519.,109.,5.),.97,2.16,16.,6)
  G.art('front',0.,383.5,514.,105.,3.1,16)
 # Each insert has an upper signal and an optically shared lower
 # cover over two distinct reflectors. No US bumper covers.
 for s in [-1.,1.]:
  pocket(rect(s*492.,458.,322.,53.2,18.,8),27.,5.2,liner='Paint')
  pocket(rect(s*492.,370.,319.,104.,15.,7),48.,5.1,liner='Paint')
  def local(z,y,d):return face(s*(492.+z),y,d)
  A=Field(b,local,[-1.,0.,0.])
  A.fill('Gloss',rect(0.,458.,312.,44.6,15.),-5.8,0.,3,13.)
  A.fill('Amber',rect(0.,458.,305.,39.,14.),-5.,.44,5)
  prism(b,A,'Amber',-144.,144.,441.,475.,-4.25,82 if b.detail>1 else 55,12,1.4,1.1)
  A.seam('Amber',rect(0.,458.,303.,37.,15.),1.53,-2.26,11.,6)
  A.fill('Amber glass',rect(0.,458.,306.,40.,15.),-2.,2.1,6,5.)
  for u in [-116.,116.]:screw(b,A,u,458.,.2,2.44)
  A.fill('Rubber',rect(0.,370.,307.,92.,12.),-12.,1.,5,21.)
  A.fill('Satin',rect(0.,370.,303.,88.,11.),-10.,1.,4)
  A.seam('Steel',rect(0.,370.,303.,87.,12.),1.32,-6.9,11.)
  # Broad inboard reflector. A small cap and a hot centre are visible
  # through the sparse moulding. The outboard glass has stronger prisms.
  A.fill('Full beam',rect(-61.,370.,125.,78.,14.),-8.4,.28,7)
  u,v=uvgrid(49,29)
  x=-61.+(u-.5)*119.
  y=370.+(v-.5)*71.
  d=-7.9+1.5*np.cos(2*pi*u)*np.sin(pi*v)
  g=A.project(x,y,d)
  nx=.55*(2.*u-1.)+.125*np.sin(31.*pi*u)
  ny=.51*(2.*v-1.)+.091*np.cos(2.*pi*v)+.064*np.sin(53.*pi*u)+.023*np.cos(39.*pi*u+2.*pi*v)
  normals=unit(P(-1.,ny,s*(nx+.202)))
  if s<0.:g=g[:,::-1];normals=normals[:,::-1]
  b.sheet('Full beam',g,[-1.,0.,0.],norm=normals)
  A.seam('Bright',rect(-61.,370.,123.,77.,12.),1.6,-4.7,8.,6)
  A.seam('Alloy',rect(-61.,370.,127.,81.,11.),1.32,-4.1,9.)
  p=local(-61.,370.,-4.)
  b.ball('Silvered',p,[6.,16.1,16.6],20,10)
  b.ball('Light',p-[3.12,0.,0.],[1.8,5.6,8.5],12,8)
  A.fill('Fog lamp',rect(67.,370.,127.,78.,9.),-8.55,.84,7)
  prism(b,A,'Fog lamp',3.,131.,333.,407.,-7.6,39 if b.detail>1 else 33,5,2.5,.23)
  for u in np.linspace(4.,131.,23):
   A.seam('Bead',[(u,334.),(u,406.)],.57,-3.5,19.,5)
  for y in [350.,376.]:A.seam('Alloy',[(3.,y),(132.,y)],.62,-3.1,14.,5)
  for x in np.linspace(-119.,-4.,22):
   for y0,y1 in [(335.,348.),(386.,405.)]:
    A.seam('Bead',[(x,y0),(x,y1)],.38,-2.6,10.,4)
  for u in [-139.,141.]:
   prism(b,A,'Alloy',u-6.,u+6.,332.,408.,-5.,6,9,1.5)
   screw(b,A,u,370.,-1.4,2.7,'Steel')
  A.fill('Clear',rect(0.,370.,302.,87.,12.),-2.8,2.7,8,6.)
  A.seam('Clear',rect(0.,370.,299.,85.,11.),1.38,-2.,12.,6)
 # Face strip reaches the rolled upper edge. Use a wider margin than
 # the top of the direction indicator recesses.
 region(b,'Paint',border,face,[-1.,0.,0.],step=15.2 if b.detail>1 else 21.)
 edge=face(z,high)
 back=b.top(b.nose,z/b.half(b.nose))
 def roll(top,bottom,t):
  u=t[...,None]
  corner=P(bottom[...,0]+4.7,bottom[...,1]+(top[...,1]-bottom[...,1])*.85,
      .7*bottom[...,2]+.3*top[...,2])
  return (1.-u)**2*bottom+2.*u*(1.-u)*corner+u**2*top
 top=roll(back,edge,np.linspace(0.,1.,17)[:,None])
 b.sheet('Paint',top,[-1.,1.,0.])
 b.tube('Shadow',back+[-1.,1.,0.],1.77,7)
 returns={}
 for s in [-1.,1.]:
  # Tapered washer nozzle and rubber seating pad on the upper roll.
  p=roll(b.top(b.nose,s*511./b.half(b.nose)),face(s*511.,high),np.array(.42))
  n=unit(P(-.579,.809,s*.099))
  b.lathe('Rubber',p,n,[(-3.,11.3),(.71,13.3),(2.4,12.7),(2.8,10.3),(3.,.02)],23)
  b.lathe('Gloss',p,n,[(1.7,8.7),(5.2,8.3),(7.4,6.8),(8.,2.),(7.,.01)],22)
  for k in [-2.35,2.35]:b.rod('Steel',p+6.9*n+[0,0,k],p+9.2*n+[0,0,k],1.72,9)
  # Wrap the quarter to the actual sill and arch panel. The high
  # station is shared with the edge of the upper roll above.
  t=np.linspace(0.,1.,25)[:,None,None]
  outer=face(Z*s,heights)
  highCurve=top[:,0 if s<0. else -1]
  outer=np.r_[outer,highCurve[1:]]
  lip=b.wall(b.nose,lerp(b.rock(b.nose),b.crown(b.nose),np.r_[np.linspace(0.,.933,len(heights)),np.linspace(.933,1.,len(highCurve))[1:]]),s)
  corner=P(outer[:,0]+(lip[:,0]-outer[:,0])*.44,outer[:,1],lip[:,2])
  fillet=(1.-t)**2*outer+2.*t*(1.-t)*corner+t*t*lip
  end=b.top(b.nose,s*(Z/b.half(b.nose)+(1.-Z/b.half(b.nose))*np.sin(pi/2*t[:,0,0])))
  fillet+=(end-fillet[:,-1])[:,None,:]*soften((np.arange(len(outer))-len(heights))/14.)[None,:,None]
  b.tube('Shadow',end+[-1.,1.,0.],1.77,7)
  returns[s]=fillet[:,0]
  b.sheet('Paint',fillet,[0.,0.,s])
  line=lip[-1]
  stations=np.linspace(b.nose,491.,47)
  height=lerp(line[1],511.,soften((stations-b.nose)/241.))
  b.tube('Shadow',b.wall(stations,height,s,1.),1.41,6)
 lip=np.r_[returns[-1][:0:-1],face(z,low),returns[1][1:]]
 b.sheet('Paint',np.stack([lip,lip+[9.,-3.,0.],lip+[22.,-4.,0.]]),[0.,-1.,0.])
 b.sheet('Rubber',np.stack([lip+[9.,-3.,0.],lip+[10.,-8.,0.],lip+[28.,-15.,0.],
  lip+[44.,-15.,0.]]),[-1.,-1.,0.])
 b.sheet('Well',np.stack([lip+[44.,-15.,0.],P(407.,181.,lip[:,2]*.91)]),[0.,-1.,0.])

def front(b):
 for s in [-1.,1.]:
  covers(b,s)
  side=hood(b,s)
  x=np.linspace(315.,1570.,123)
  side.seam('Shadow',np.c_[x,cut(x)],1.82,.9,9.)
  side.seam('Shadow',[(b.nose,601.),(105.,609.)],1.73,.89,9.)
 z=np.linspace(-391.5,391.5,78)
 hood(b).seam('Shadow',np.c_[309.+.000006*z*z,z],1.63,.7,11.)
 crest(b,207.,81.)
 nose(b)
 if getattr(b,'tail951',False):
  from type951_tail import rear
  return rear(b)
 from weissach import hatch,transaxle_rear
 hatch(b)
 transaxle_rear(b)

def build(path,detail=2):
 from body import Body
 from finish import dress
 from glb import export
 b=Body(8,detail,revision=6)
 setup(b)
 b.panels();b.cabin();dress(b)
 export(b,path)
if __name__=='__main__':
 import sys
 build(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 2)
