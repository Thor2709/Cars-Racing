"""Common space for design tools. Metres east, south on a right-handed Y-up scene."""
import numpy as np, cv2
from scipy.spatial import cKDTree
from pathlib import Path
from functools import lru_cache
from course import normalize,ramp
cv2.setNumThreads(2)
def arr(name):
 return np.load('cache/'+name+'.npy',mmap_mode='r')
data=np.load('cache/game.npz')
road=data['road']
p=road[:,:2]
r=data['r']
s=data['s']
L=float(data['L'])
N=len(s)
tree=cKDTree(p)
ds=L/N
def sample(im,xz):
 g=xz.reshape(-1,2).astype('f')*(len(im)/1600)-.5
 k=(-len(g))%4096
 if k:g=np.pad(g,((0,k),(0,0)),mode='edge')
 out=cv2.remap(im,g.reshape(-1,4096,2),None,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
 return out.reshape((-1,*im.shape[2:]))[:xz.size//2].reshape((*xz.shape[:-1],*im.shape[2:]))
def station(q):
 id=tree.query(q,workers=3)[1]
 delta=q-p[id]
 # Station is a parameter of the centre, so adjust for the length of an offset curve.
 u=(delta*r[id]).sum(-1)
 f=(delta[...,0]*r[id,1]-delta[...,1]*r[id,0])/np.maximum(.25,1-u*road[id,4])
 f=f.clip(-.53*ds,.53*ds)
 t=s[id]+f
 return t%L,u
def interp(t,a):
 # Supports arbitrary shapes of station samples with common trailing dimensions.
 f=np.array(t)/ds
 i=np.floor(f).astype('i')
 frac=f-i
 v=a[i%N]
 return v+frac.reshape(frac.shape+(1,)*(a.ndim-1))*(a[(i+1)%N]-v)
def line(t):
 return interp(t,p),normalize(interp(t,r))
def point(t,x=0):
 a,b=line(t)
 return a+b*np.asarray(x)[...,None]
def projected(q):
 t,x=station(q)
 return t,x,np.abs(x)-interp(t,road[:,5])
def height(t,x):
 a=interp(t,road)
 h=a[...,5]
 u=(x/h).clip(-1,1)
 v=x-u*h
 return a[...,2]+x*a[...,3]+u*u*(a[...,6]+u*(a[...,7]+u*a[...,8]))+v*(u/h)*(2*a[...,6]+u*(3*a[...,7]+4*u*a[...,8]))
@lru_cache(maxsize=1)
def terrain():
 return cv2.GaussianBlur(arr('terrain'),(9,9),1.085)
def ground(q,projection=None):
 t,x,d=projection if projection is not None else projected(q)
 ks=interp(t,road[:,9:11])
 curb=np.where(x<0,ks[...,0],ks[...,1])
 y=height(t,x)
 # Restore the top of the deck over the service tunnel, where the ground class lies below.
 soffit=ramp(np.abs(t-3970.2),14,6)*ramp(d,7.4,3.)
 w=np.maximum(soffit,ramp(d-curb,2.2,.16))
 a=sample(terrain(),q)
 return (1-w)*a+w*(y-.014)
def xyz(xz,y):
 return np.stack([xz[...,0],np.broadcast_to(y,xz.shape[:-1]),xz[...,1]],-1)
def path(t,x,dy=0,ref=None):
 q=point(t,x)
 y=ground(q) if ref is None else ref
 return xyz(q,y+dy)
def inside_zone(station,sections):
 mask=np.zeros_like(station,dtype=bool)
 for x,y in sections:mask|=((station-x)%L)<((y-x)%L)
 return mask

