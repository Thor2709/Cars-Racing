"""Parametric coachwork in millimetres. Internal axes run tailwards, up
and to the right. Use positive desired normals for either side of a panel.
"""
import numpy as np, math
from scipy.interpolate import CubicSpline
from collections import defaultdict
from traces import clamp,soften,Trace,root
pi=np.pi
def P(*xyz):return np.stack(np.broadcast_arrays(*xyz),axis=-1)
def mag(v):return np.sqrt(np.sum(v*v,axis=-1))
def unit(v):return v/np.maximum(mag(v)[...,None],1e-14)
def lerp(a,b,u):return a+(b-a)*u
def dot(a,b):return np.sum(a*b,axis=-1)
def uvgrid(du,dv,closed=False):return np.meshgrid(np.linspace(0,1,du+1),np.linspace(0,1,dv+1))
def normal_frame(v):
 d=unit(np.array(v,dtype='d'));a=np.eye(3)[np.argmin(abs(d))]
 b=unit(np.cross(d,a));return d,b,np.cross(d,b)
def smooth_loop(pts,steps=4,closed=False,rounding=0):
 p=np.asarray(pts,dtype='d')
 if closed and np.linalg.norm(p[0]-p[-1])>1e-8:p=np.vstack([p,p[0]])
 if rounding:
  q=[p[0]] if not closed else []
  for j in range(0 if closed else 1,len(p)-1):
   a,b,c=p[j-1 if j else -2],p[j],p[j+1]
   r=min(rounding,mag(a-b)*.45,mag(c-b)*.45)
   l=b+unit(a-b)*r;u=b+unit(c-b)*r
   for t in np.linspace(0,1,steps+1):q.append((1-t)**2*l+2*t*(1-t)*b+t*t*u)
  return np.array(q+[q[0] if closed else p[-1]])
 s=np.r_[0,np.cumsum(mag(np.diff(p,axis=0)))]
 curve=CubicSpline(s,p,bc_type='periodic' if closed else 'natural')
 return curve(np.interp(np.linspace(0,len(p)-1,steps*(len(p)-1)+1),np.arange(len(p)),s))
def refine(path,delta=16):
 result=[]
 for a,b in zip(path,path[1:]):
  m=int(np.ceil(mag(a-b)/delta))
  if m>0:result.append(np.linspace(a,b,m,endpoint=False))
 return np.vstack(result+[path[-1:]])
def rot(axis,angle):
 c,s=np.cos(angle),np.sin(angle);A=np.eye(3)
 i,j=(axis+1)%3,(axis+2)%3
 A[i,i]=A[j,j]=c;A[i,j]=s;A[j,i]=-s
 return A

class Forms(Trace):
 def __init__(self,slot,detail=1):
  super().__init__(slot)
  self.geo=defaultdict(list);self.part="Shell";self.detail=detail
  self.origins={'Shell':np.array([self.axis,0.,0.])}
  for i,name in enumerate(['FL','FR','RL','RR']):
   j=i//2;self.origins[name]=np.array([self.axles[j],self.rad[j],self.track[j]*(i%2-.5)])
  self.draw=1;self.bands=26 if detail>1 else 18 if detail else 12
 def add(self,mat,v,n,ix,uv=None):
  v=v.reshape(-1,3);n=n.reshape(-1,3);ix=ix.reshape(-1,3)
  if uv is None:uv=np.c_[.16+v[:,0]*.000125,.42-v[:,1]*.0002+v[:,2]*.000052]
  uv=uv.reshape(-1,2)
  assert len(v)==len(n)==len(uv),(mat,len(v),len(n),len(uv))
  assert np.isfinite(v).all() and np.isfinite(n).all(),mat
  self.geo[self.part,mat].append((v,n,uv,ix))
 def sheet(self,mat,g,facing=None,uv=None,norm=None,loop=(),flip=False):
  h,w,_=g.shape
  q=np.arange(w*h,dtype=np.int32).reshape(h,w)[:-1,:-1].ravel()
  ix=(q[:,None]+[0,1,w,w,1,w+1]).reshape(-1,3)
  if norm is None:
   u=np.gradient(g,axis=1);v=np.gradient(g,axis=0)
   if 1 in loop:u[:,0]=u[:,-1]=g[:,1]-g[:,-2]
   if 0 in loop:v[0]=v[-1]=g[1]-g[-2]
   norm=np.cross(u,v)
  if facing is not None:
   flip=(dot(norm,np.asarray(facing))).sum()<0
  norm=unit(norm)
  if flip:ix=ix[:,::-1];norm=-norm
  # At collapsed end rows use the nearest valid normal.
  bad=dot(norm,norm)<.9
  if np.any(bad):
   for axis in [0,1]:
    for j in [-1,1]:
     norm[bad]=np.roll(norm,j,axis=axis)[bad];bad=dot(norm,norm)<.9
   norm[bad]=[0,1,0]
  self.add(mat,g,norm,ix,uv)
 def lathe(self,mat,origin,axis,path,N=32,uv=None,inside=False,start=0,stop=2*pi,basis=None):
  d,a,b=normal_frame(axis)
  if basis is not None:a=unit(np.asarray(basis));b=np.cross(d,a)
  t=np.linspace(start,stop,N+1)
  x,r=np.asarray(path).T;ring=a*np.cos(t[:,None])+b*np.sin(t[:,None])
  points=np.asarray(origin)+x[:,None,None]*d+r[:,None,None]*ring
  self.sheet(mat,points,uv=uv,loop=([1] if stop-start>2*pi-.01 else [])+([0] if np.allclose(path[0],path[-1]) else []),flip=inside)
 def tube(self,mat,path,radius,k=6,closed=False,axis=None):
  q=np.array(path,dtype='d')
  if closed and mag(q[0]-q[-1])>1e-5:q=np.vstack([q,q[0]])
  d=np.gradient(q,axis=0)
  if closed:d[0]=d[-1]=q[1]-q[-2]
  d=unit(d)
  if axis is None:axis=np.eye(3)[np.argmin(np.max(abs(d),axis=0))]
  b=unit(np.cross(d,axis));a=unit(np.cross(b,d))
  t=np.linspace(0,2*pi,k+1)
  n=a[:,None,:]*np.cos(t[None,:,None])+b[:,None,:]*np.sin(t[None,:,None])
  pts=q[:,None,:]+np.asarray(radius)[...,None,None]*n
  self.sheet(mat,pts,norm=n,loop=[0,1])
 def rod(self,mat,p,q,r,n=12,bevel=.13):
  axis=np.asarray(q)-p;l=mag(axis)
  if l<1e-3:return
  e=min(r*bevel,l*.3)
  self.lathe(mat,p,axis,[(0,.001),(0,r-e),(e,r),(l-e,r),(l,r-e),(l,.001)],n)
 def ball(self,mat,p,size,n=16,b=8,R=None,pow=1.):
  u,v=uvgrid(n,b)
  u*=2*pi;v=(v-.5)*(pi-.00015)
  pt=P(np.cos(u)*np.cos(v),np.sin(v),np.sin(u)*np.cos(v))
  a=np.sign(pt)*np.abs(pt)**pow
  g=a*np.asarray(size)*.5
  if R is not None:g=g@R
  self.sheet(mat,g+p,g,loop=(1,))
 def box(self,mat,p,size,r=0,R=None,cuts=1):
  size=.5*np.array(size);r=min(r,min(size)*.99)
  for axis in range(3):
   row=(axis+1)%3;col=(axis+2)%3
   def split(d):
    if not r:return np.array([-d,d])
    a=np.linspace(d-r,d,cuts+1);return np.r_[-a[::-1],a]
   m,n=np.meshgrid(split(size[row]),split(size[col]))
   for sign in [-1,1]:
    pos=np.empty((*m.shape,3))
    pos[...,row]=m;pos[...,col]=n;pos[...,axis]=size[axis]*sign
    if r:
     c=np.clip(pos,-size+r,size-r);pos=c+unit(pos-c)*r
    if R is not None:pos=pos@R
    self.sheet(mat,pos+p,pos)
 def flatten(self):
  for (part,mat),parts in self.geo.items():
   v,n,uv,f=zip(*parts);offsets=np.cumsum([0]+list(map(len,v[:-1])))
   yield (part,mat,np.vstack(v),np.vstack(n),np.vstack(uv),np.vstack([a+b for a,b in zip(f,offsets)]))

