"""Long-roof vehicle surfaces. x increases aft from the front bumper, y is
height, z is lateral distance to the right. The curved top and both ends
share their entire boundary curves with the wings. Millimetres here.
"""
import numpy as np, shapely, json
from forms import *
from upper import region
from scipy.interpolate import PchipInterpolator
from shapely.geometry import Polygon,box
def fit(rows):
 rows=np.asarray(rows,dtype='d')
 return PchipInterpolator(rows[:,0],rows[:,1])
def rounded(loop,radius=6):
 return Polygon(smooth_loop(loop,4,True,rounding=radius))
def panel(x0,y0,x1,y1,r=6):
 return box(x0+r,y0+r,x1-r,y1-r).buffer(r,quad_segs=6)
def trace(sh,delta=13):
 return refine(np.array(sh.exterior.coords),delta)
def ring(g):
 return np.concatenate((g,g[:1]))
def samples(mid,rx,ry,n=48):
 t=np.arange(n+1)*(2*pi/n)
 return P(mid[0]+rx*np.sin(t),mid[1]+ry*np.cos(t),0.)[:,:2]
def span(v):
 return np.linalg.norm(np.diff(v,axis=0),axis=-1).sum()
def symmetry(shape,s):
 from shapely.affinity import scale
 return scale(shape,xfact=s,origin=(0.,0.))
class Surface:
 """Work in profile coordinates on a curved panel. Positive depth is
 outwards. Recesses cut the panel first, then line the complete opening."""
 def __init__(self,b,project,facing,name):
  self.b=b;self.f=project;self.axis=np.float64(facing);self.name=name
 def pos(self,p,offset=0):
  a=np.asarray(p,dtype='d')
  return self.map(a[...,0],a[...,1],offset)
 def normal(self,x,y):
  d=.18
  n=unit(np.cross(self.f(x+d,y)-self.f(x-d,y),self.f(x,y+d)-self.f(x,y-d)))
  return -n if np.mean(dot(n,self.axis))<0 else n
 def map(self,x,y,offset=0.):
  v=self.f(x,y)
  if np.isscalar(offset) and not offset:return v
  return v+self.normal(x,y)*np.asarray(offset)[...,None]
 def line(self,mat,pts,r,offset=0.,k=6,step=12.,closed=False,smooth=False):
  pts=np.asarray(pts,dtype='d')
  if smooth:pts=smooth_loop(pts,4,closed)
  if closed and mag(pts[-1]-pts[0])>.01:pts=ring(pts)
  self.b.tube(mat,self.pos(refine(pts,step),offset),r,k,closed)
 def outline(self,mat,shape,r,offset=0.,k=6,step=14.):
  self.line(mat,np.asarray(shape.exterior.coords),r,offset,k,step,True)
 def fill(self,mat,shape,offset=0.,step=31.):
  if shape.is_empty:return
  assert shape.is_valid,(self.name,shapely.is_valid_reason(shape))
  return region(self.b,mat,shape,lambda x,y:self.map(x,y,offset),self.axis,step=step*(.72 if self.b.detail>1 else 1.))
 def border(self,mat,shape,near,far,step=12.):
  pts=trace(shape,step)
  self.b.sheet(mat,np.stack([self.pos(pts,near),self.pos(pts,far)]),loop=[1])
 def solid(self,mat,shape,top,base=-1.,r=0.,step=19.):
  self.fill(mat,shape,top,step)
  self.border(mat,shape,top,base)
  if r:self.outline(mat,shape,r,top-r*.55,6)
 def glazing(self,shape,material,seal=9.5,inset=8.):
  pane=shape.buffer(-seal,quad_segs=4)
  assert pane.geom_type=='Polygon'and not pane.is_empty
  self.border('Paint',shape,0.,-inset-3.)
  self.fill('Rubber',shape.difference(pane),-inset*.44,19.)
  self.outline('Gloss',shape,2.75,.54)
  self.outline('Rubber',pane,3.52,-inset*.76)
  self.border('Rubber',pane,-inset*.44,-inset-2.)
  self.fill(material,pane,-inset,32.)
  self.b.glass_mm.append(dict(face=self.name,material=material,areaPlanMm2=round(pane.area),revealMm=inset,sealMm=seal))
 def shell(self,outer,holes,step=28.):
  area=outer
  for name,hole in holes.items():
   if not area.contains(hole):raise ValueError((self.name,name,'out of panel',hole.difference(area).bounds))
   area=area.difference(hole)
  self.fill('Paint',area,step=step)
class Estate(Forms):
 def __init__(self,spec,detail):
  self.spec=spec
  self.slot=spec['id'];self.detail=detail
  self.L,self.W,self.H,self.wb,self.fa,self.tf,self.tr=spec['dimensions']
  self.ra=self.fa+self.wb;self.axis=.5*(self.fa+self.ra)
  self.track=np.array([self.tf,self.tr],float)
  self.tyres=np.array(self.spec['tyres']).reshape(2,3)
  self.rim=self.tyres[:,2]*12.7
  self.rad=self.rim+self.tyres[:,0]*self.tyres[:,1]*.01
  self.axles=np.array([self.fa,self.ra])
  self.geo=defaultdict(list);self.part='Shell';self.draw=1
  self.origins={'Shell':np.array([self.axis,0.,0.])}
  for i,name in enumerate(['FL','FR','RL','RR']):
   j=i//2;self.origins[name]=np.array([self.axles[j],self.rad[j],self.track[j]*(i%2-.5)])
  self.rig={'lamps':[],'stops':[],'jets':[]}
  self.glass_mm=[]
 def light(self,field,p,*other):
  self.rig[field].append([*((np.asarray(p)-self.origins['Shell'])[::-1]*.001).tolist(),*other])
 def badge(self,tag,o,u,v):
  if tag!='hub':raise KeyError(tag)
  # Centre cap carrier. Full lettering is a separate layer.
  self.rod('Satin',o,o+P(0.,0.,np.sign(u[0])*1.37),.43*abs(u[0]),32)
 def surface_setup(self):
  self.F=self.profile[0][0];self.R=self.profile[-1][0]
  self.ridge=fit([(x,h) for x,h,c,s in self.profile])
  self.crown=fit([(x,c)for x,h,c,s in self.profile])
  self.sweep=fit([(x,s)for x,h,c,s in self.profile])
  self.upper=Surface(self,self.top,[0,1,0],'canopy')
  self.ends=[Surface(self,lambda z,y,i=i:self.face(i,z,y),[i*2-1,0,0],('front','rear')[i]) for i in range(2)]
  self.sides={s:Surface(self,lambda x,y,s=s:P(x,y,self.breadth(x,y)*s),[0,0,s],('left','right')[int(s>0)])for s in (-1,1)}
 def bend(self,i,t):
  a,b,p=self.return_shape[i]
  return a*t**2+b*t**4+(1-a-b)*np.abs(t)**p
 def cross(self,t):
  # Pack extra stations into the last few degrees of the end return.
  return t*(1.+.95*t**12*(1-abs(t)))
 def face(self,i,z,y):
  s=[self.F,self.R][i]
  t=z/self.end_width[i]
  axis=self.end_curve[i](y)
  return P(lerp(axis,s,self.bend(i,t)),y,self.breadth(s,y)*self.cross(t))
 def top(self,x,z):
  u=z/700.
  level=self.ridge(x)
  h=level+(self.crown(x)-level)*(1-.62*u*u-.38*u**12)
  first=soften((self.F+490.-x)/490.)
  last=soften((x-self.R+180.)/180.)
  t=(1.-first-last)*u*u+first*self.bend(0,u)+last*self.bend(1,u)
  xx=x+self.sweep(x)*(1.-t)
  k=first+last
  return P(xx,h,self.breadth(x,level)*lerp(u,self.cross(u),k))
 def canopy(self):
  d=self.upper;rect=box(self.F,-700.,self.R,700.)
  holes={str(i):sh for i,sh in enumerate(self.screens)}
  d.shell(rect,holes,21.)
  for j,p in enumerate(self.screens):
   d.glazing(p,['Glass','Privacy'][j],13.,7.)
  self.rooftrim(d)
 def wheelarch(self,j):
  x=self.axles[j];r=self.arch[j];h=self.rad[j]
  a=np.linspace(pi,0.,69 if self.detail>1 else 49)
  xx=x+r*np.cos(a);yy=h+(r+self.arch_lift[j])*np.sin(a)
  return np.vstack(([[x-r-6.,65.],[x-r-2.,h-75.]],np.c_[xx,yy],[[x+r+2.,h-75.],[x+r+6.,65.]]))
 def tub_wall(self,j):
  # At full lock the inside of the front tread sweeps past the
  # straight-ahead sidewall by almost 200 mm. Keep a vertical return
  # inboard of that arc. The rear only needs roll and camber travel.
  return self.track[j]*.5-(341. if j==0 else 190.)
 def wells(self,side,d,silhouette):
  for j,x in enumerate(self.axles):
   arch=self.wheelarch(j)
   hole=Polygon(arch)
   g=shapely.LineString(arch).intersection(silhouette)
   pts=refine(np.asarray(g.coords),13.)
   a=d.pos(pts)
   lip=d.pos(pts,-11.)
   # Flare the liner upwards inside the painted lip for bump travel.
   # The opening and its folded paint retain their traced positions.
   shoulder=lip.copy()
   shoulder[:,2]-=side*28.
   shoulder[:,1]+=31.*soften((lip[:,1]-self.rad[j])/224.)
   shoulder[:,0]+=np.clip((lip[:,0]-x)/self.arch[j],-1.,1.)*21.
   back=shoulder.copy();back[:,2]=side*self.tub_wall(j)
   self.sheet('Paint',np.stack([a,lip]))
   self.tube('Paint',a,2.8,6)
   corner=lerp(lip,shoulder,.20)
   corner[:,1]=lerp(lip[:,1],shoulder[:,1],.53)
   self.sheet('Well',np.stack([lip,corner,shoulder,back]),P(x,self.rad[j],side*750.)-lip)
   c=np.tile(P(x,self.rad[j],back[0,2]),(len(back),1))
   self.sheet('Well',np.stack([back,c]),[0,0,side])
   self.sheet('Well',np.stack([c[:2],np.array([back[0],back[-1]])]),[0,0,side])
   silhouette=silhouette.difference(hole)
  return silhouette
 def side_panels(self):
  xx=np.linspace(self.F,self.R,280)
  outer=Polygon(np.vstack([np.c_[xx,self.ridge(xx)],self.floorline[::-1]]))
  assert outer.is_valid
  for s,d in self.sides.items():
   main=self.wells(s,d,outer)
   holes={str(i):g for i,g in enumerate(self.openings)}
   self.sidecuts(s,holes)
   d.shell(main,holes,25.)
   for j,g in enumerate(self.openings):d.glazing(g,'Glass' if j==0 else 'Privacy',9.2,7.9)
   self.sidetrim(s,d,holes)
 def endplate(self,i):
  w=self.end_width[i];s=[self.F,self.R][i]
  return box(-w,self.floorline[-1 if i else 0][1],w,self.ridge(s))
 def underpan(self):
  # Exact width at each bottom station. Wheel openings are inset on the
  # floor as well as on the painted panels.
  for s,d in self.sides.items():
   pts=refine(np.array(self.floorline),16.)
   for a,b in [(self.F,self.fa-self.arch[0]-4),(self.fa+self.arch[0]+4,self.ra-self.arch[1]-4),(self.ra+self.arch[1]+4,self.R)]:
    x=np.linspace(a,b,96);y=np.interp(x,pts[:,0],pts[:,1])
    edge=d.map(x,y);inner=edge.copy();inner[:,2]=s*450.
    self.sheet('Well',np.stack([edge,inner]),[0,-1,0])
  for i,d in enumerate(self.ends):
   y=self.floorline[-1 if i else 0][1]
   z=np.linspace(-self.end_width[i],self.end_width[i],109)
   edge=d.map(z,y);inner=edge.copy();inner[:,0]=self.R if i else self.F
   self.sheet('Well',np.stack([edge,inner]),[0,-1,0])
  self.box('Well',[self.L*.485,241,0],[self.L-918.,113.,2.*self.tub_wall(0)],35)
  for s in [-1,1]:
   for j,x in enumerate(self.axles):
    p=P(x,220.,s*self.tub_wall(j))
    for k in [-1,1]:
     q=P(x+k*172.,217.,s*287.)
     self.rod('Steel',q,p,24.,10)
 def cabin_floor(self,front,rear):
  # End the wide floor at the tub bulkheads. The narrower pieces carry
  # the footwells and load floor inboard of the wheelhouses.
  a=self.fa+self.arch[0]+42.
  b=self.ra-self.arch[1]-44.
  for l,r,w in [(front,a,self.tub_wall(0)),(a,b,728.),(b,rear,self.tub_wall(1))]:
   self.box('Dash',[(l+r)*.5,366,0],[r-l,110,2*w],26)
  for s in (-1,1):
   self.box('Dash',[(a+b)*.5,687,718*s],[b-a,408,84],28)
   self.box('Leather',[self.ra,843,698*s],[1207,200,119],36)
   self.box('Leather',[self.ra,561,(self.tub_wall(1)-40.)*s],[928,394,79],27)
 def uprights(self):
  # A spindle belongs to the steered, non-spinning upright. A fixed
  # cross-car rod through the hub would sweep through the moving rotor.
  for i,key in enumerate(('FL','FR','RL','RR')):
   self.part='Upright'+key
   axis=P(0.,0.,1. if i%2 else -1.)
   wheel=self.rolling[key]
   # The bell projects 24 mm behind the inner disc in brakes.rotor.
   z=wheel['discFrontMM']-wheel['discWidthMM']-28.
   end=-self.track[i//2]*.5+self.tub_wall(i//2)-6.
   self.lathe('Gunmetal',self.origins[key],axis,
     [(end,22.),(-121.,22.),(-108.,34.),(-67.,37.),(z,47.),(z,.01)],20)
  self.part='Shell'

 def build(self):
  self.surface_setup()
  self.canopy();self.side_panels()
  self.front();self.rear()
  self.underpan();self.interior()
  from running import running
  running(self)
  self.uprights()
  return self
