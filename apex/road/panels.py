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
 idx=b.slot;slot=b.a;bright='Bright' if idx in (10,11,12,14) else 'Gloss'
 # Cut lines follow the door outlines traced in each source elevation.
 for sg in (-1,1):
  s=flank(b,sg)
  for j,p in enumerate(b.sides):
   p=p.copy();p[[0,-1],1]=np.minimum(b.sash(p[[0,-1],0])-3,p[[0,-1],1])
   c=open_cv(p,[20,29,28,19,39,32,24][slot])
   if j:c=c[len(c)//3:]
   s.seam('Shadow',c,2.45 if idx<=11 else 2.04,1.37,9)
   x,y=b.grips[j]
   y=min(y,b.sash(x)-40)
   w=151 if idx!=10 else 107
   if idx in (8,9,10,11,14):
    if idx in (8,9,11,14):s.fill('Gloss',squircle(x,y,w*.904,39,24,.77),1.8)
    s.plaque('Bright' if idx in (10,11) else 'Paint' if idx==14 else 'Gloss',rect(x,y+3,w,22 if idx==14 else 13,6),14.,8.,1.6,bright,3)
    if idx<=11:s.plaque('Steel',squircle(x+64,y-8,15,15,12),10.,2.,1.9,'Bright',2)
   else:s.plaque('Paint',rect(x,y,w,23,11),3,4,2.4,'Shadow',3)
  # Belt moulding, door sills and lower returns.
  u,v=b.axles
  ta=b.arch[0]+15;tb=b.arch[1]+15
  x=np.linspace(u+ta,v-tb,72);y=b.rock(x)
  if idx in (9,11,12,13,14):
   d=[0,81,0,97,66,58,78][slot];G=d if idx!=14 else 137
   k=11 if idx in (9,11) else 24
   h=np.linspace(.051,1.,8)[:,None]
   coord=y-5+h*G
   line=b.wall(x,coord,sg,4.5+k*(1-h)**1.7)
   mat='Bright' if idx==11 else 'Gloss' if idx==9 else 'Paint'
   b.sheet(mat,line,[0,0,sg]);b.tube('Gloss' if idx in (9,13,14) else 'Steel',line[0],8,6,axis=[0,0,1])
   b.tube('Shadow',line[-1],2,5,axis=[0,0,1])
   if idx==13:b.tube("Gloss",line[0]+[0,-3,sg*5],4,7,axis=[0,0,1])
   if idx==14:
    s.seam('Bright',np.c_[x,y+91],7.6,12,23,6)
    s.seam('Gloss',np.c_[x,y+77],6.,11.,23,6)
  if idx==8:
   y=b.y(86)
   s.plaque('Paint',rect(b.axis+46,y,b.wb-931,31,10),10,3,2.7,'Shadow')
   s.seam('Bright',[(b.fa+529,y+3),(b.ra-470,y+3)],3.4,14)
   s.fill('Amber',rect(b.fa+410,y-4,61,23,8),5.,5)
  if idx==9:
   # The vented Special Wishes quarter has a recessed opening and
   # three horizontal guide vanes in place of the stone-guard decal.
   x=b.ra-433
   m=cv([(x-187,293),(x-164,630),(x-103,657),(x+24,620),(x+71,554),(x+15,339),(x-12,283)],31)
   s.plaque('Well',m,6.4,0.,4.6,'Paint')
   for n in range(3):
    y=380.+91.*n
    u=np.linspace(-1,1,17)
    q=x-65+u*(99.+(2-n)*5)
    p=b.wall(q,y+8*u+7*(1-u*u),sg,11.)
    g=b.wall(q+9,y+6*u,sg,38.+10.*(1.-u**2))
    blade=np.stack([p+[0,-8,0],g+[0,-3,0],g+[0,2,0],p+[0,8,0]])
    b.sheet('Gloss',blade,[0,0,sg])
    b.tube('Gunmetal',g+[0,3,0],2.2,5)
   s.fill('Amber',rect(b.fa+349,639,63,23,7),6.,4)
  if idx in (10,11,12,13):
   start=b.fa+b.arch[0]+43
   end=b.sides[0][0,0]-53
   if idx==13:end+=270
   data={10:(669,88,320),11:(672,65,379),12:(711,80,375),13:(724,147,433)}
   y,h,w=data[idx];x=start+w*.5
   if idx==10:
    s.plaque("Steel",squircle(x,y,w,h,36,.586),6.,2.,5.8,'Bright')
    for i in [-1,1]:s.seam('Shadow',[(x-w*.41,y+i*17),(x+w*.41,y+i*17)],6.6,13.)
   if idx==11:
    s.plaque('Gloss',cv([(start-55,y-h*.5),(start+w-35,y-h*.5),(start+w+35,y+h*.5),(start+14,y+h*.5)],11),3.,0.,3.,'Gloss')
   if idx>=12:
    f=cv([(start-10,y+h*.3),(start+33,y-h*.54),(start+w*.61,y-h*.52),(start+w,y+h*.52),(start+45,y+h*.43)],16)
    s.plaque('Gloss',f,6.,2.,4.,'Gloss')
    s.fill('Well',f,8.2)
   s.seam('Gloss' if idx==13 else 'Bright',[(start-48,y),(start+50,y+3),(start+w+34,y+6)],9.2,17.8,13,8)
   if idx==12:s.plaque('Bright',squircle(start+1,y-153,39,36,16),4.,4.,3.1,'Gloss')
  if idx==14:
   A=b.fa+b.arch[0]+43
   s.plaque('Gloss',cv([(A,338),(A+82,388),(A+118,614),(A+64,641),(A+24,522)],18),6,2,4,'Steel')
   s.seam('Bright',[(A+21,376),(A+64,450),(A+99,598)],6.1,12)
  x=np.linspace(b.wind[0]+60,b.wind[-1]-119,60)
  b.tube(bright,b.wall(x,b.sash(x)-26,sg,2),4.9 if idx in (11,14) else 3.,7,axis=[0,0,1])
  if (sg==1 and idx in (8,11,12,14))or(sg==-1 and idx in (9,10,13)):
   xx=b.fa if idx==9 else b.ra
   x0=xx+(-91 if idx==9 else 188)
   y0=b.sash(x0)-118
   shape=rect(x0,y0,189,141,31) if idx in (8,14) else squircle(x0,y0,129,118,31)
   s.seam('Shadow',shape,2,1.,11)
   if idx==10:s.fill('Bright',shape,4.,6.)
 # Bonnet panel divisions.
 if hasattr(b,'press'):return
 for sg in (-1,1):
  m=hood(b,sg);x=np.linspace(b.nose+12,b.wind[0]+3,43)
  r=[.59,.61,.648,.65,.796,.82,.7][slot]
  t=r-.05*soften((x-b.fa)/(b.wind[0]-b.fa))
  t-=.09*(1.-soften((x-b.nose)/(b.fa-b.nose)))
  m.seam('Shadow',np.c_[x,b.half(x)*t],1.92,1,17)
  u=np.linspace(b.wind[-1]+16,b.tail-19,24)
  if idx!=8 and u[-1]>u[0]:m.seam('Shadow',np.c_[u,b.half(u)*(.675-.09*(u-u[0])/np.ptp(u))],1.91,1.4,16)

