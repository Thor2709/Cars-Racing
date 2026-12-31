"""Parametric detail tooling. Units metres. Local front is +Z before glTF export."""
from sculpt import unit
from survey import *
from math import sin,cos,tau,pi
import cv2
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.interpolate import CubicSpline
from collections import defaultdict
from functools import lru_cache
cv2.setNumThreads(1)
F=np.array([0.,0.,1.]);B=-F;U=np.array([0.,1.,0.]);R=np.array([1.,0.,0.])
def frame(normal,up=U):
 a=unit(np.array(normal,float))
 if abs(np.dot(up,a))>.997:up=-F
 x=unit(np.cross(up,a))
 return x,np.cross(a,x),a
def spline(path,count=49,closed=False):
 p=np.array(path,float)
 if closed and not np.allclose(p[0],p[-1]):p=np.vstack([p,p[0]])
 s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
 return CubicSpline(s,p,bc_type='periodic' if closed else 'natural')(np.linspace(0,s[-1],count))
@lru_cache(None)
def gridfaces(n,m):
 k=np.arange(n*m).reshape(n,m)[:-1,:-1].ravel()
 return np.r_[np.c_[k,k+1,k+m+1],np.c_[k,k+m+1,k+m]]
def normals(v,f):
 tri=v[f]
 N=unit(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]))
 return unit(np.stack([np.bincount(f.ravel(),weights=np.repeat(a,3),minlength=len(v)) for a in N.T],1))
# Maps arbitrary points onto a particular panel. Multiple overlapping regions use the outer envelope.
class Surface:
 def __init__(self,v,f,d=2,sign=1,selection=None,box=None,step=.003,sigma=.45,hole=.018):
  self.d=d;self.h,self.k=[i for i in range(3) if i!=d];self.sign=sign
  if selection is not None:f=f[selection]
  q=v[f][:,:,[self.h,self.k,self.d]]
  if box is not None:
   x,y,w,h=box
   q=q[(q[:,:,0].max(1)>=x)&(q[:,:,1].max(1)>=y)&(q[:,:,0].min(1)<x+w)&(q[:,:,1].min(1)<y+h)]
   self.offset=np.array([x,y]);sz=np.array([w,h])
  else:
   self.offset=q[:,:,:2].min((0,1))-.01;sz=q[:,:,:2].max((0,1))-self.offset+.01
  self.step=step
  q[:,:,:2]=(q[:,:,:2]-self.offset)/step
  q[:,:,2]*=sign
  w,h=np.ceil(sz/step).astype(int)+2
  # vectorized triangle scan via a small native routine when available
  self.D=np.full((h,w),-100.,dtype=np.float32)
  if Path('tmp/scan.so').exists():
   import ctypes
   lib=ctypes.CDLL(str(Path('tmp/scan.so').resolve()))
   tri=np.ascontiguousarray(q,dtype=np.float64)
   lib.scan(ctypes.c_void_p(tri.ctypes.data),len(tri),ctypes.c_void_p(self.D.ctypes.data),int(w),int(h))
  else:
   for (x,y,z),(x1,y1,z1),(x2,y2,z2) in q:
    X0=max(0,int(min(x,x1,x2)));X1=min(w,int(max(x,x1,x2))+1);Y0=max(0,int(min(y,y1,y2)));Y1=min(h,int(max(y,y1,y2))+1)
    dx,dy,ex,ey=x1-x,y1-y,x2-x,y2-y;det=dx*ey-ex*dy
    if abs(det)<1e-9 or X0>=X1 or Y0>=Y1:continue
    X=np.arange(X0,X1)[None,:]-x;Y=np.arange(Y0,Y1)[:,None]-y
    s=(X*ey-Y*ex)/det;t=(Y*dx-X*dy)/det
    cell=self.D[Y0:Y1,X0:X1]
    np.maximum(cell,np.where((s>=0)&(t>=0)&(s+t<=1),z+s*(z1-z)+t*(z2-z),-100.),out=cell)
  self.valid=self.D>-99
  if hole:
   n=max(1,round(.5*hole/step))*2+1
   self.D=cv2.morphologyEx(self.D,cv2.MORPH_CLOSE,np.ones((n,n),'uint8'))
  if not self.valid.all():
   _,idx=cv2.distanceTransformWithLabels((self.D<-99).astype('uint8'),cv2.DIST_L2,3,labelType=cv2.DIST_LABEL_PIXEL)
   V=self.D>-99
   self.D=np.r_[0,self.D[V]][idx]
  if sigma:self.D=cv2.GaussianBlur(self.D,(0,0),sigma)
  self.D*=sign
 def sample(self,x,y,valid=False):
  a,b=np.broadcast_arrays(x,y)
  p=(np.array([a.ravel(),b.ravel()]).T-self.offset)/self.step
  return map_coordinates(self.valid if valid else self.D,p.T[::-1],order=0 if valid else 1,mode='nearest').reshape(a.shape)
 def normal(self,x,y,span=.009):
  # Estimate a mounting axis in the physical tangent plane of this panel.
  a,b=np.broadcast_arrays(x,y)
  dx=(self.sample(a+span,b)-self.sample(a-span,b))/(2*span)
  dy=(self.sample(a,b+span)-self.sample(a,b-span))/(2*span)
  k=np.zeros(a.shape+(3,))
  k[...,self.d]=1
  k[...,self.h]=-dx
  k[...,self.k]=-dy
  return unit(k*self.sign)
 def __call__(self,x,y,h=0):
  a,b,h=np.broadcast_arrays(x,y,h)
  p=np.empty(a.shape+(3,))
  p[...,self.h]=a;p[...,self.k]=b;p[...,self.d]=self.sample(a,b)+h*self.sign
  return p
class Build:
 def __init__(self,i,hi,geo):
  self.i=i;self.hi=hi;self.geo=list(geo);self.w=0
  self.extra=dict(lamps=[],jets=[],neon=[],stops=[],markers=[])
  self.new={};self.decals={};self.node=0
  self.prime=self.part([3,3,3,0,0,0,0,1][i])
  self.panels={}
 def surface(self,d,s):
  if (d,s) not in self.panels:
   _,_,v,_,_,f=self.prime
   # Exclude tall wings, roof gear and wheels from body decal projection.
   self.panels[d,s]=Surface(v,f,d,s)
  return self.panels[d,s]
 def part(self,m,w=0):
  return next(p for p in self.geo if p[0]==m and p[1]==w)
 def spec(self,name,color,r=.28,m=.44,lum=None,power=1):
  self.new[name]=(color,r,m,lum,power)
  return name
 def seq(self,n):return n if self.hi else max(6,int(n*.55))
 def add(self,name,v,n,f,uv=None):
  A=np.asarray(v).reshape(-1,3);Q=unit(np.asarray(n).reshape(-1,3))
  F=np.asarray(f).reshape(-1,3)
  self.geo.append((name,self.w,A,Q,np.zeros((len(A),2)) if uv is None else uv.reshape(-1,2),F))
 def sheet(self,name,P,uv=None,flip=False,N=None,closed=False):
  n,m=P.shape[:2];ix=gridfaces(n,m)
  if N is None:
   a=np.gradient(P,axis=1)
   if closed:a[:,0]=a[:,-1]=P[:,1]-P[:,-2]
   N=unit(np.cross(a,np.gradient(P,axis=0)))
   # Handle singularities at the poles of a lathe
   for k,h in [(0,1),(-1,-2)]:
    if np.max(np.abs(a[k]))<1e-9:N[k]=unit(N[h].mean(0))
  self.add(name,P,-N if flip else N,ix[:,::-1] if flip else ix,uv)
 def lathe(self,name,c,normal,profile,n=40,ang=(0,tau),up=U,aspect=1,shape=1):
  # profile = [radius, axial station] from back outside to front inside
  x,y,a=frame(normal,up)
  phi=np.linspace(*ang,self.seq(n)+1)
  def powr(z):return np.sign(z)*np.abs(z)**shape
  radial=np.outer(powr(np.cos(phi)),x*aspect)+np.outer(powr(np.sin(phi)),y)
  r,d=np.array(profile,float).T
  P=c+r[:,None,None]*radial+d[:,None,None]*a
  self.sheet(name,P,closed=abs(ang[1]-ang[0]-tau)<1e-5)
 def ring(self,name,c,normal,rad,thick,n=56,ang=(0,tau),sides=8,**kw):
  t=np.linspace(0,tau,sides+1 if self.hi else max(5,sides-2))
  self.lathe(name,c,normal,np.c_[rad+thick*np.cos(t),thick*np.sin(t)],n,ang,**kw)
 def disc(self,name,c,normal,r,h=0,n=36,**kw):
  prof=[(r,-h),(r,-.05*h),(.94*r,0),(0,0)] if h else [(r,0),(0,0)]
  self.lathe(name,c,normal,prof,n,**kw)
 def tube(self,name,path,r,steps=None,sides=8,up=U,closed=False):
  p=spline(path,steps,closed) if steps else np.array(path,float)
  a=unit(np.gradient(p,axis=0))
  if closed:a[0]=a[-1]=unit(p[1]-p[-2])
  if abs(np.dot(a[0],up))>.95:up=F
  # Minimal rotation transport avoids twisting trim at sharp body corners
  x=unit(np.cross(up,a[0]));xs=[x]
  for t in a[1:]:
   x=unit(x-np.dot(t,x)*t);xs.append(x)
  xs=np.array(xs);ys=np.cross(a,xs)
  if closed:
   t=np.linspace(0,np.arctan2(np.dot(ys[-1],xs[0]),np.dot(xs[-1],xs[0])),len(p))[:,None]
   xs=xs*np.cos(t)+ys*np.sin(t);ys=np.cross(a,xs)
  phi=np.linspace(0,tau,sides+1 if self.hi else max(5,sides-1))[None,:,None]
  self.sheet(name,p[:,None,:]+np.array(r).reshape(-1,1,1)*(np.cos(phi)*xs[:,None,:]+np.sin(phi)*ys[:,None,:]),closed=True)
 def bolt(self,c,a,r=.005):
  self.disc('Platinum',c,a,r,.5*r,6)
  if self.hi:self.disc('Carbon',c+unit(a)*.0004,a,r*.45,0,6)
 def bar(self,name,p,q,r,normal):
  p=np.array(p);q=np.array(q);m=unit(q-p)
  x,y,a=frame(normal,m)
  # plano-convex rounded light bar aligned along pq
  d=np.linalg.norm(q-p)
  t=np.linspace(0,pi,10 if self.hi else 6)
  T=np.r_[t,t+pi,2*pi]
  edge=np.cos(T)[:,None]*x+np.sin(T)[:,None]*y
  P=np.array([q]*len(t)+[p]*len(t)+[q])
  H=np.array([P+edge*r*.98-a*r*.45,P+edge*r,P+edge*r*.81+a*r*.35,P+edge*r*.001+a*r*.52])
  self.sheet(name,H,closed=True)
 def jet(self,c,a,r,L,ratio=1):
  self.extra['jets'].append([*c,*unit(a),r,L,ratio])
 def glow(self,c,col,size,amp=1):self.extra['neon'].append([*c,col,size,amp])
 def head(self,c,n,r):self.extra['lamps'].append([*c,*unit(n),r])
 def stop(self,c,n,r):self.extra['stops'].append([*c,*unit(n),r])
 def tri(self,name,vertices,normal):
  # convex polygon
  v=np.array(vertices);a=unit(np.array(normal));f=np.array([[0,j,j+1] for j in range(1,len(v)-1)])
  if np.dot(np.cross(v[1]-v[0],v[2]-v[0]),a)<0:f=f[:,::-1]
  self.add(name,v,np.tile(a,(len(v),1)),f)

