"""Body shell with four cut arches, an open passenger cell and an
independent glazed upper body. All surface functions take millimetres.
"""
from forms import *
import forming,upper
from scipy.interpolate import PchipInterpolator,CubicSpline
class Body(Forms):
 def __init__(self,slot,detail=1,revision=5):
  self.revision=revision
  if slot==9 and revision>=6:self.atlas='9r6'
  super().__init__(slot,detail)
  self.a=slot-8
  self.spinewidth=[.817,.729,.789,.828,.77,.776,.824][self.a]
  self.shoulder_drop=np.array([69.,76.,91.,53.,84.,89.,59.])[self.a]
  self.rail0,self.rail1,self.crown_drop=self.ref['glass']
  if self.slot in (8,9,11):self.rail1-=[0,34,0,15][self.slot-8]
  if self.slot==14:self.rail0+=22
  if self.slot==12:self.rail0+=19
  self.centres=np.array([self.nose,self.tail])
  if detail:
   forming.sections(self)
   upper.init(self)
 def hood(self,x,t):
  if self.detail:return forming.bonnet(self,x,t)
  # The inboard edge is a little lower than the side peaks. A gentle
  # transverse crown is maintained even on nearly level bonnets.
  a=np.abs(t)
  u=clamp(a/self.spinewidth)
  x=clamp(x,self.nose,self.tail)
  low=self.sash(x);r=self.bon(x);taper=soften(u)
  y=r+(low-r)*taper-9.7*np.sin(u*pi)**2
  nose=1-soften((x-self.fa-45)/(self.wind[0]-self.fa))
  rear=soften((x-self.wind[3]+105)/335.)
  if self.slot in (8,9,10,11):
   y-=np.exp(-((u-.65)/.165)**2)*nose*[12,23,14,5][self.a]
  if self.slot in (10,11):
   y+=(1.-soften((a-.14)/.13))*[27,30][self.a-2]*nose*soften((x-self.nose-118)/245)
  if self.slot in (12,13):
   y+=14.*(1-soften((a-.381)/.194))*nose+7.*np.sin(u*pi)*rear
  if self.slot==14:
   y+=nose*7.8*np.exp(-((a-.43)/.057)**2)
  # Elliptic corner with a horizontal tangent at the wing.
  k=clamp((a-self.spinewidth)/(1-self.spinewidth))
  y-=self.shoulder_drop*(1.-np.sqrt(np.maximum(0.,1.-k*k)))
  return y
 def crown(self,x):
  if (self.slot==9 and self.revision>=6) or getattr(self,'lift06',False) or getattr(self,'vh43',False) or getattr(self,'am6',False):return self.hood(x,1.)
  return self.sash(clamp(x,self.nose,self.tail))-self.shoulder_drop
 def underside(self,x):
  base=self.rock(clamp(x,self.nose,self.tail))
  for r,b,k in zip(self.arch,self.axles,self.rad):
   d=np.abs(x-b)
   lip=(k+np.sqrt(np.maximum(0,r*r-d*d)))
   base=np.maximum(base,base+(lip-base)*soften((r+7.-d)/7.))
  return base
 def flank(self,x,y):
  if self.detail:return forming.flank(self,x,y)
  # Coordinate at the outer skin. Curvature changes continuously from
  # fender to door and bends in below the swage at the rocker.
  x=clamp(x,self.nose,self.tail)
  top=self.crown(x);span=top-self.rock(x)
  t=clamp((top-y)/span)
  w=self.half(x)
  flare=np.zeros_like(t)
  for r,b,k in zip(self.arch,self.axles,self.rad):
   d=np.hypot(x-b,np.maximum(y-k,0.))
   flare=np.maximum(flare,1-soften((d-r-15.)/122.))
  inset=self.ref['hips'][0]*t**1.45+self.ref['hips'][1]*t**4
  crease=0
  if self.slot==8:
   crease=11*soften((t-.26)*19)+9*np.exp(-((t-.48)/.037)**2)+11*soften((t-.861)/.096)
  if self.slot==9:
   inset*=.835;crease=8*soften((t-.11)*3.)
  if self.slot==10:inset=84*t**2.3
  if self.slot==11:crease=9*soften((t-.161)*19)-7*soften((t-.804)*22)
  if self.slot==12:
   crease=12*soften((t-.204)*7)-13*soften((t-.68)*4)
  if self.slot==13:
   along=soften((x-self.fa-247)/323)*(1.-soften((x-self.ra+911)/597))
   crease=along*(47*soften((t-.11-x*.000012)*9)-32*soften((t-.32)*3.2)+14*soften((t-.833)*30))
  if self.slot==14:
   crease=14*soften((t-.067)*35)-7*soften((t-.456)*4)+18*soften((t-.741)*14)
  margin=soften((self.rock(x)+200-y)/220.)
  roll=.94-.69*margin
  w=w-inset*(1.-roll*flare)-crease*(1.-flare)
  return w
 def wrap(self,x,y,z):
  # Deform at the overhangs only. The exact opening at each wheel is
  # preserved, including when the pillar projects beyond an axle.
  x,y,z=np.broadcast_arrays(x,y,z)
  if self.detail:return P(forming.overhang(self,x,y,z),y,z)
  h=self.half(clamp(x,self.nose,self.tail))
  frac=np.abs(z)/h
  def tangent(a,k):return a*(.28*k*k+.72*k**6)
  a,b=self.ref['corners']
  front=clamp(1-(x-self.nose)/(self.fa-self.arch[0]-self.nose-12))
  back=clamp(1-(self.tail-x)/(self.tail-self.ra-self.arch[1]-13))
  x=x+front**2*tangent(a,frac)-back**2*tangent(b,frac)
  if self.slot==14:x=x+front**2*93.
  if self.slot==13:x=x+front**2*62.
  if self.slot==12:x=x+front**2*66*(1.-.18*frac**4)-back**2*(38.+69.*frac**2)
  return P(x,y,z)
 def top(self,x,t,rise=0):
  x=clamp(x,self.nose,self.tail)
  y=self.hood(x,t)+rise
  z=t*self.half(x)
  if getattr(self,'tail951',False):
   from type951_fit import deck_width
   z=deck_width(self,x,t,y)
  return self.wrap(x,y,z)
 def wall(self,x,y,side=1,rise=0):
  xx=clamp(x,self.nose,self.tail)
  q=clamp(1.-(self.sash(xx)-y)/self.shoulder_drop)
  v=1.-(1.-self.spinewidth)*(1.-np.sqrt(np.maximum(0.,1.-q*q)))
  w=np.where(y>self.crown(xx),v*self.half(xx),self.flank(xx,y))
  return self.wrap(xx,y,side*(w+rise))
 def end(self,front,z,y,rise=0):
  xx=self.nose if front else self.tail
  d=-1 if front else 1
  pt=self.wrap(xx,y,z)
  # Lowest surface is slightly tucked under the bumper strip.
  low=self.rock(xx);high=self.sash(xx)
  u=clamp((y-low)/(high-low))
  offset=(self.nose if front else self.L-self.tail)
  overhang=offset*np.exp(-((u-.419)/.238)**2)
  if self.slot in (8,9,10,11):
   overhang=0
  pt[...,0]+=d*(overhang+rise-44*(1.-soften(u*2.9)))
  return pt
 def opening(self,i):
  r=self.arch[i];b=self.axles[i];k=self.rad[i]
  theta=np.linspace(-pi/2,pi/2,49 if not self.detail else 79 if self.detail<2 else 113)
  stations=b+r*np.sin(theta)
  # Add samples beyond the lip to avoid turning a large part of the sidewall at the opening.
  return np.r_[b-r-np.array([54,32,19,11,7]),stations,b+r+np.array([7,11,19,32,54])]
 def panels(self):
  dense=self.detail>1
  sl=np.linspace(self.nose,self.tail,[66,108,163][self.detail])
  # Include the boundaries of the cockpit cut in the grid so the
  # dashboard, deck and windows all share a common perimeter.
  lo,hi=self.wind[0]+154.,self.wind[-1]-164.
  xi=np.unique(np.r_[sl,lo,hi,self.opening(0),self.opening(1)])
  keep=~(((np.abs(xi-self.fa)<self.arch[0]+7)|(np.abs(xi-self.ra)<self.arch[1]+7))&np.isin(xi,sl))
  xi=xi[keep]
  if getattr(self,'nose06',False) or getattr(self,'lift06',False):
   xi=np.r_[np.linspace(self.nose,438.,46 if dense else 31),xi[xi>439.]]
  if getattr(self,'tail951',False):
   pressure=self.tail-np.float64([2.6,6.,15.,26.,34.,47.,52.,56.,62.,69.,78.,96.,112.,144.,176.])
   xi=np.unique(np.r_[xi[xi<self.tail-179.],pressure,self.tail])
  if hasattr(self,'rear5'):
   # Resolve the narrow transverse roll on the DB5 lid.
   extra=np.arange(3690.,3962.,9. if dense else 13.)
   xi=np.sort(np.r_[xi,extra[np.min(abs(extra[:,None]-xi),axis=1)>1.]])
  import pressing
  bounds=pressing.joints(self)
  if bounds:xi=np.unique(np.r_[bounds,xi[(xi>bounds[0]+.12)&(xi<bounds[1]-.12)]])
  theta=np.linspace(0,pi/2,[5,8,11][self.detail])
  cut=.54
  t=np.unique(np.r_[np.linspace(0,self.spinewidth,self.bands),cut,self.spinewidth+(1-self.spinewidth)*np.sin(theta)])
  self.flanges={}
  for side in [-1,1]:
   for X,T in [(xi,t[t>=cut]),(xi[xi<=lo],t[t<=cut]),(xi[xi>=hi],t[t<=cut])]:
    if self.detail:forming.top_sheet(self,X,T,side)
    else:
     u,v=np.meshgrid(X,T*side)
     self.sheet("Paint",self.top(u,v),[0,1,0])
   x,g=np.meshgrid(xi,np.linspace(0,1,[10,17,26][self.detail]))
   y=lerp(self.crown(x),self.underside(x),g)
   g=self.wall(x,y,side)
   dx=self.wall(x+1,y,side)-self.wall(x-1,y,side)
   dh=self.wall(x,y+1,side)-self.wall(x,y-1,side)
   normals=np.cross(dx,-dh)
   if self.detail:
    # Match the wing edge normal to the first row of the sidewall.
    normals[0]=P(forming.flank_gradient(self,x[0])*side,0,-1)
   if getattr(self,'tail951',False):
    from type951_fit import rail_normal
    normals[0]=-side*rail_normal(self,x[0],side)
   self.flanges[side]=len(self.geo['Shell','Paint'])
   self.sheet('Paint',g,[0,0,side],norm=normals)
   # Carry the undertray outward to the returns at both sills.
   mid=xi[(xi>self.fa+self.arch[0]+8)&(xi<self.ra-self.arch[1]-8)]
   s=self.wall(mid,self.rock(mid)+3,side)
   self.sheet('Well',np.stack([s,s*P(1.,1.,.603)+P(0,22,0)]),[0,-1,0])
   if self.detail:
    from tubs import tub,threshold
    threshold(self,xi,side)
   else:
    pts=self.wall(xi,self.underside(xi),side)
    self.sheet('Rubber',np.stack([pts,pts-P(0.,0.,side*42.)]),[0,-1,0])
   # Body returns inside the wheel arches, wheel-house liners and the
   # lips themselves are separate from the rotating wheel meshes.
   for j in range(2):
    if self.detail:
     forming.wing_lip(self,j,side)
     tub(self,j,side)
     continue
    a=self.opening(j);b=self.underside(a)
    curve=self.wall(a,b,side,-self.ref['lip'][0]*.31)
    self.tube('Paint',curve,self.ref['lip'][0]*.462,7,axis=[0,0,1])
    liner=curve.copy();liner[:,2]=side*(self.track[j]*.5-self.tyres[j,0]*.58-78)
    self.sheet("Rubber",np.stack([curve,liner]),[0,-1,0])
    inside=liner.copy();inside[:,1]=np.minimum(self.rock(a),b-10)
    self.sheet("Well",np.stack([liner,inside]),[0,0,side])
   A=xi[(xi>=lo)&(xi<=hi)] if self.detail else np.linspace(lo,hi,24)
   U=np.full_like(A,cut*side)
   sill=forming.deck(self,A,U) if self.detail else self.top(A,U)
   base=sill.copy();base[:,2]=side*(self.rail0-45);base[:,1]=447
   if self.detail:
    op=sill-P(0.,10.4,side*3.5)
    self.sheet('Paint',np.stack([sill,op]),[0,0,-side])
    sill=op
    forming.padding(self,side,A,sill)
   # Subdivide before pulling trim around the wheelhouses. A single
   # straight chord from the new sill to the floor crosses the tyre.
   u=np.linspace(0.,1.,17 if self.detail else 2)[:,None,None]
   self.sheet('Leather',lerp(sill,base,u),[0,0,-side])
   self.tube('Leather',sill- [0,12,0],7.6,6)
  length=min(hi,self.ra-self.arch[1]-119.) if self.detail else hi
  self.box('Leather',[(lo+length)*.5,416,0],[length-lo+93,72,self.rail0*1.804],18)
  for xx,sign in ((lo,1),(hi,-1)):
   v=np.r_[-t[(t<=cut)&(t>0)][::-1],t[t<=cut]]
   edge=forming.deck(self,xx,v) if self.detail else self.top(xx,v)
   if self.detail:
    folded=edge+P(4.*sign,-5.,0.)
    lip=edge+P(4.*sign,-16.,0.)
    self.sheet('Paint',np.stack([edge,folded,lip]),[sign,1,0])
    edge=lip+P(-4.*sign,-.2,0.)
   base=edge.copy();base[:,1]=431
   self.sheet('Leather',lerp(edge,base,u),[sign,0,0])
   self.tube('Leather',edge,11,6)
  if getattr(self,'tail951',False):
   self.box("Well",[(self.tail+self.nose)*.5-73.,285,0],[self.tail-self.nose-699,51,self.W*.483],19)
  else:self.box('Well',[(self.tail+self.nose)*.5,265,0],[self.tail-self.nose-537,67,self.W*.495],18)
  # The undertray can sit above the visible sill. Keep its top attached
  # to the floorpan when adjusting the return depth for an individual car.
  floor=getattr(self,'tray_floor',189.)
  self.box('Well',[self.axis,(329.+floor)*.5,0],[self.wb-self.rad.sum()-131,329.-floor,self.W*.699],21)
  if bounds:
   pressing.attach(self,t)
   if not pressing.front_only(self):return
  for front in [True,False]:
   if front and pressing.front_only(self):continue
   if front and getattr(self,'lift06',False):continue
   if not front and getattr(self,'tail951',False):continue
   xx=self.nose if front else self.tail;d=-1 if front else 1
   lo=self.rock(xx)
   tau=np.r_[-t[1:][::-1],t]
   z,h=np.meshgrid(tau,np.linspace(0,1,14))
   y=lerp(self.hood(xx,z),lo,h)
   Z=self.flank(xx,y)*z
   g=self.end(front,Z,y)
   # Stitch the sides, lower lip and bonnet continuously to the end cap.
   g[0]=self.top(xx,tau)
   for ix,sign in [(0,-1),(-1,1)]:g[:,ix]=self.wall(xx,y[:,ix],sign)
   self.sheet("Paint",g,[d,0,0])
   bottom=g[-1].copy();bottom[:,0]-=d*288;bottom[:,1]+=6
   if self.detail:
    from tubs import tray
    bottom=tray(self,bottom,int(not front))
   self.sheet('Well',np.stack([g[-1],bottom]),[0,-1,0])


 def arc_shift(self,x):
  if self.detail:return upper.sweep(self,x)
  # A raked screen advances toward its centre, and recedes toward the
  # corner post. Bound the shift so even a short upright screen is monotone.
  a,b,c,d=self.wind
  return (1-soften((x-a)/(b-a)))*min(88.,(b-a)*.245)-soften((x-c)/(d-c))*min(84.,(d-c)*.23)
 def top_rail(self,x):
  if getattr(self,'tail951',False):return self.roof_skin(x,1.)[...,1]
  u=clamp(x,self.roofStart,self.roofEnd)
  return self.roof(u)-self.crown_drop
 def rail_floor(self,x):
  return np.minimum(self.hood(x,self.rail0/self.half(x))-18,self.sash(x)-16.)
 def pane_side(self,x,y,sg=1,out=0):
  if self.detail:return upper.waist(self,x,y,sg,out)
  # A gentle barrel to the side glass, pulled in toward the roof.
  level=clamp((y-900)/(self.H-965.),-.35,1.22)
  width=self.rail0-(self.rail0-self.rail1)*(.852*level+.148*level*level)
  width-=.013*np.square((x-self.axis)/180.)*12.
  return P(x,y,sg*(width+out))
 def roof_skin(self,x,t,rise=0):
  if self.detail:return upper.skin(self,x,t,rise)
  zz=x+self.arc_shift(x)*abs(t)**2.5
  y=np.minimum(self.H,self.roof(x))-self.crown_drop*(.51*t*t+.49*t**8)
  w=self.pane_side(zz,self.top_rail(x))[...,2]
  return P(zz,y+rise,t*w)
 def edge_top(self,x):return np.maximum(self.rail_floor(x)+2,self.top_rail(self.unroll(x)))
 def cabin(self):
  if self.detail:return upper.cabin(self)
  xx=np.linspace(self.roofStart,self.roofEnd,280)
  self.unroll=PchipInterpolator(xx+self.arc_shift(xx),xx)
  a,b,c,d=self.wind
  hi=self.detail>1
  self.front_lt=left=max(a+21.,self.roofStart+48)
  self.back_lt=right=min(d-14.,self.roofEnd-54.)
  rail='Bright' if self.slot in [10,11,12] else 'Gloss'
  # Seam profiles in the front and rear glass, rubber channels and brightwork.
  for x0,x1,m in [(self.roofStart,left,'Paint'),(left,b,'Glass'),(b,c,'Paint'),(c,right,'Glass'),(right,self.roofEnd,'Paint')]:
   if x1<=x0:continue
   T,X=np.meshgrid(np.linspace(-1,1,47 if hi else 31),np.linspace(x0,x1,max(4,round((x1-x0)/(22 if hi else 35)))))
   pane='Privacy' if x0==c and self.slot in (8,12,13,14) else m
   self.sheet(pane,self.roof_skin(X,T),[0,1,0])
   if x0==b:
    self.sheet('Suede',self.roof_skin(X,T,-18.),[0,-1,0])
   if m=='Glass':
    for i in [x0,x1]:
     p=self.roof_skin(i,T[0],1)
     self.tube('Rubber',p,8.8,7)
     if self.slot in (10,11):self.tube(rail,p+[0,7.,0],4.2,7)
    if x0==c and self.detail:
     for h in np.linspace(.16,.9,10):
      self.tube('Heater',self.roof_skin(lerp(x0,x1,h),np.linspace(-.91,.91,28),.44),.473,3)
  # Pillars and lights in the door surround. Split the skin at the
  # actual opening, so the interior remains visible through real holes.
  u=xx+self.arc_shift(xx);begin=u[0];end=u[-1]
  self.window_curves=[]
  for side in [-1,1]:
   def blade(xs,bottom,top,m='Paint',steps=5,rise=0):
    T=np.linspace(0,1,steps+1)[:,None]
    g=self.pane_side(xs[None,:],lerp(bottom,top,T),side,rise)
    self.sheet(m,g,[0,0,side]);return g
   def pillar(x0,x1):
    if x1<=x0:return
    xx=np.linspace(x0,x1,max(3,round((x1-x0)/22)))
    blade(xx,self.rail_floor(xx),self.edge_top(xx))
   last=begin
   for j,poly in enumerate(self.windows):
    crv=smooth_loop(poly,6,True,24.0)
    xs,ys=crv.T
    l=max(begin+2,np.min(xs));r=min(end-2,np.max(xs))
    pillar(last,l);last=r
    stations=np.unique(np.r_[np.linspace(l+.023,r-.023,33 if hi else 21),xs[(xs>=l)&(xs<=r)]])
    # Intersect the rounded side window outline with each vertical.
    yy=[];uu=[]
    for x in stations:
     at=(np.minimum(xs[1:],xs[:-1])<=x)&(np.maximum(xs[:-1],xs[1:])>=x)&(np.abs(np.diff(xs))>1e-7)
     if not at.any():continue
     heights=(ys[:-1][at]+(x-xs[:-1][at])*np.diff(ys)[at]/np.diff(xs)[at])
     yy.append([np.min(heights),np.max(heights)]);uu.append(x)
    s=np.array(uu);bottom,top=self.rail_floor(s),self.edge_top(s)
    press=np.minimum(bottom+16.,top-4)
    peak=np.maximum(press,top-16)
    floor,ceiling=np.clip(np.asarray(yy).T,press,peak)
    blade(s,bottom,floor,steps=3)
    blade(s,ceiling,top,steps=3)
    glass=blade(s,floor,ceiling,'Privacy' if j and self.slot in (8,12,13,14) else 'Glass',7)
    q=np.vstack([glass[0],glass[-1,::-1]])
    q=q[np.r_[True,mag(np.diff(q,axis=0))>.3]]
    if side==1:self.window_curves.append(q)
    self.tube('Gloss',q,11 if self.slot==14 else 8,8,True,[0,0,1])
    self.tube(rail,q+[0,0,side*6],5.6 if self.slot!=13 else 3.8,7,True,[0,0,1])
   pillar(last,end)
   # The cantrail connects bonnet, glass, roof and C pillar.
   X=xx[::3] if hi else xx[::5]
   self.tube('Paint',self.roof_skin(X,side),7.6,8,axis=[0,0,1])
   for l,r in [(left,b),(c,right)]:
    self.tube(rail,self.roof_skin(np.linspace(l,r,32),side,3),9.6 if self.slot!=8 else 14.,7,axis=[0,0,1])
   # Outer sill approach to windscreen.
   q=np.linspace(left,b,18)
   self.tube("Paint",self.roof_skin(q,side)+[0,-9,side*6],15.4,8,axis=[0,0,1])
   # The inner dashboard below the windscreen.
   if self.detail:forming.cards(self,side,begin,end)
   else:
    edge=np.linspace(begin,end,80)
    p=self.pane_side(edge,self.rail_floor(edge),side)
    p1=p.copy();p1[:,1]=410;p1[:,2]*=.874
    self.sheet('Leather',np.stack([p,p1]),[0,0,-side])
  # Join the forward cowl and rear window to deck.
  for x,sign in ((self.roofStart,-1),(self.roofEnd,1)):
   arc=self.roof_skin(x,np.linspace(-1,1,39));q=arc.copy()
   q[:,1]=np.minimum(q[:,1],self.hood(q[:,0],q[:,2]/self.half(q[:,0])))-16
   self.sheet('Paint',np.stack([arc,q]),[sign,0,0])
