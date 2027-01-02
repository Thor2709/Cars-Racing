"""Projection helpers for panel cuts, running lights and curved badges."""
from forms import *
def squircle(cx,cy,W,H,n=32,t=1.,slope=0):
 a=np.linspace(0,2*pi,n+1);v=np.stack([np.cos(a),np.sin(a)],axis=1)
 v=np.sign(v)*np.abs(v)**t
 v*=P(W*.5,H*.5);v[:,1]+=slope*v[:,0]
 return v+[cx,cy]
def rect(x,y,w,h,r=8,m=4):
 p=np.array([[-1,-1],[1,-1],[1,1],[-1,1]],float)*[w/2,h/2]+[x,y]
 return smooth_loop(p,m,True,min(r,w/2.1,h/2.1)) if r else np.vstack([p,p[:1]])
def cv(points,rad=15):return smooth_loop(points,5,True,rad)
def open_cv(points,rad=12):return smooth_loop(points,5,False,rad)
def dash(a,p,q,width=1.):
 v=np.array(q)-p;n=unit(v)*width*.5;perp=np.array([-n[1],n[0]])
 return np.array([p+perp,q+perp,q-perp,p-perp,p+perp])
def hood(b,side=1):
 def project(x,z,lift):return b.top(x,z*side/b.half(x),lift)
 return Field(b,project,[0,1,0])
def flank(b,side):
 return Field(b,lambda x,y,d:b.wall(x,y,side,d),[0,0,side])
def cap(b,front,side=1):
 return Field(b,lambda z,y,d:b.end(front,z*side,y,d),[-1 if front else 1,0,0])
class Field:
 def __init__(self,b,project,normal):
  self.b=b;self.project=project;self.normal=normal
 def pts(self,curve,d=0):
  return self.project(curve[...,0],curve[...,1],d)
 def seam(self,m,coords,r=2,d=1,step=14,k=6):
  xy=refine(np.asarray(coords,dtype='d'),step)
  pts=self.pts(xy,d)
  if np.linalg.norm(xy[0]-xy[-1])<1e-5 and np.linalg.norm(xy[0]-xy[-2])<1e-5:pts=pts[:-1]
  self.b.tube(m,pts,r,k,mag(pts[0]-pts[-1])<.01,self.normal)
 def strip(self,m,curve1,curve2,d=1,d2=None,N=2):
  p=np.array(curve1);q=np.array(curve2)
  f=np.linspace(0.,1.,N+1)[:,None,None]
  g=lerp(p,q,f)
  delta=lerp(np.asarray(d),d2 if d2 is not None else np.asarray(d),f[:,:,0])
  self.b.sheet(m,self.pts(g,delta),self.normal)
 def fill(self,m,curve,d=1,elevation=0,steps=4,bleed=0,samples=34):
  # Convex lens or panel. Subdivide across the insert to follow the
  # local body curvature. Pull the edge into the body when desired.
  vals=np.array(curve,dtype='d')
  if mag(vals[0]-vals[-1])>.01:vals=np.vstack([vals,vals[0]])
  cen=(np.max(vals,axis=0)+np.min(vals,axis=0))*.5
  xy=refine(vals,samples)
  s=np.linspace(.00001,1,steps+1)[:,None,None]
  uv=cen+(xy-cen)*s;h=d+elevation*(1-s[:,:,0]**2)
  if bleed:
   uv=np.concatenate([uv,uv[-1:]],axis=0);h=np.vstack([h,h[-1:]-bleed])
  self.b.sheet(m,self.pts(uv,h),self.normal,loop=(1,))
 def plaque(self,m,curve,d=3,bevel=0,r=4,trim='Gloss',fine=6):
  self.fill(m,curve,d,bevel,steps=fine,bleed=max(min(d,15),1))
  if r:self.seam(trim,curve,r,d+.3,23)
 def bar(self,m,u,v,w,h,r=4,d=5,k=2):
  self.fill(m,rect(u,v,w,h,r),d,1.3,steps=k,bleed=min(d,12))
 def slats(self,u,v,width,height,num,weight,depth,m='Steel',shape=None):
  for j,y in enumerate(np.linspace(-1,1,num)):
   w=width*(shape(y) if shape else 1.)
   self.seam(m,[(u-w/2,v+y*height/2),(u+w/2,v+y*height/2)],weight,depth,step=49,k=5)
 def art(self,name,x,y,w,h,depth=4,div=12):
  if not hasattr(self.b,'art'):return
  u,v=uvgrid(div,max(1,int(div*h/w)))
  p=self.project(x+(u-.5)*w,y+(v-.5)*h,depth)
  self.b.art(name,p,self.normal)
def wire(b,front,centre,dx=0):
 p=list((np.array(centre)-b.origins['Shell'])[[2,1,0]]*.001)
 # Lamps are stored in outside pairs for the scene's beam and spill controls.
 if front:b.rig['lamps'].append([*p,dx,-.077,-.997,.085])
 else:b.rig['stops'].append([*p,dx,.043,.999,.115])
def exterior(b):
 from fittings import handle,marker,fuel
 from gills import intakes
 idx=b.slot;slot=b.a;bright='Bright' if idx in (10,11,12,14) else 'Gloss'
 # Cut lines follow the door outlines traced in each source elevation.
 for sg in (-1,1):
  s=flank(b,sg)
  for j,p in enumerate(b.sides):
   p=p.copy();p[[0,-1],1]=np.minimum(b.sash(p[[0,-1],0])-3,p[[0,-1],1])
   c=open_cv(p,[20,29,28,19,39,32,24][slot])
   if j:c=c[len(c)//3:]
   s.seam('Shadow',c,2.45 if idx<=11 else 2.04,1.37,9)
   # Door grips sit proud of the painted shell. Keep these projections
   # distinct from the body datum for the dimensional inspection.
   b.origins['Fittings']=b.origins['Shell']
   b.part='Fittings'
   handle(b,s,sg,j)
   b.part='Shell'
  # Belt moulding, door sills and lower returns.
  u,v=b.axles
  ta=b.arch[0]+15;tb=b.arch[1]+15
  x=np.linspace(u+ta,v-tb,72);y=b.rock(x)
  if getattr(b,'nose06',False):
   from type930_nose import rocker
   rocker(b,sg)
  elif idx in (9,11,12,13,14):
   d=[0,81,0,97,66,58,78][slot];G=d if idx!=14 else 137
   k=11 if idx in (9,11) else 24
   h=np.linspace(.051,1.,8)[:,None]
   coord=y-5+h*G
   line=b.wall(x,coord,sg,4.5+k*(1-h)**1.7)
   mat='Bright' if idx==11 else 'Gloss' if idx==9 else 'Paint'
   b.sheet(mat,line,[0,0,sg]);b.tube('Gloss' if idx in (9,13,14) else 'Steel',line[0],8,6,axis=[0,0,1])
   b.tube('Shadow',line[-1],2,5,axis=[0,0,1])
   if idx==13:b.tube("Gloss",line[0]+[0,-3,sg*5],4,7,axis=[0,0,1])
   if idx==14 and not getattr(b,'g11_optics',False):
    s.seam('Bright',np.c_[x,y+91],7.6,12,23,6)
    s.seam('Gloss',np.c_[x,y+77],6.,11.,23,6)
  if getattr(b,'lift06',False):
   y=546.
   for l,r in [(1386.,1550.),(1560.,2636.),(2644.,2770.)]:
    s.fill('Shadow',rect((l+r)*.5,y,r-l,25.,6.),4.6,.2,4,8.)
    s.fill('Paint',rect((l+r)*.5,y+1.,r-l-2.,21.,6.),9.1,1.55,5,8.)
   s.seam('Shadow',[(1546.,302.),(2627.,304.)],2.,1.,12.)
  elif idx==8:
   y=b.y(86)
   s.plaque('Paint',rect(b.axis+46,y,b.wb-931,31,10),10,3,2.7,'Shadow')
   s.seam('Bright',[(b.fa+529,y+3),(b.ra-470,y+3)],3.4,14)
  intakes(b,sg)
  marker(b,sg)
  fuel(b,sg)
  if getattr(b,'tail951',False) or getattr(b,'vh43',False):continue
  x=np.linspace(b.wind[0]+60,b.wind[-1]-119,60)
  b.tube(bright,b.wall(x,b.sash(x)-26,sg,2),4.9 if idx in (11,14) else 3.,7,axis=[0,0,1])
 # Bonnet panel divisions.
 if hasattr(b,'press') or getattr(b,'nose06',False) or getattr(b,'lift06',False):return
 for sg in (-1,1):
  m=hood(b,sg);x=np.linspace(b.nose+12,b.wind[0]+3,43)
  r=[.59,.61,.648,.65,.796,.82,.7][slot]
  t=r-.05*soften((x-b.fa)/(b.wind[0]-b.fa))
  t-=.09*(1.-soften((x-b.nose)/(b.fa-b.nose)))
  m.seam('Shadow',np.c_[x,b.half(x)*t],1.92,1,17)
  u=np.linspace(b.wind[-1]+16,b.tail-19,24)
  if idx!=8 and not (idx==9 and b.revision>=6) and u[-1]>u[0]:m.seam('Shadow',np.c_[u,b.half(u)*(.675-.09*(u-u[0])/np.ptp(u))],1.91,1.4,16)
