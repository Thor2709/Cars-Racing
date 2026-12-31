"""Continuous body normals and crease-sensitive panel fairing.
Only the source shell enters the filter. Applied before fitting the accessories.
"""
import numpy as np
from scipy.sparse import csr_matrix
from scipy.interpolate import PchipInterpolator
from sculpt import unit
def ease(t):
 t=np.clip(t,0,1)
 return t*t*(3.-2.*t)
def blend(x,a,b):
 return ease((x-a)/(b-a))
def cap(v,n,f,amount,normalAmount=None,passes=5,reach=.088,maxoff=.016):
 # Keep UV boundaries separate in glTF. Computations on the welded connectivity
 # restore a continuous polished normal across the joins.
 vx,loc,k=np.unique(np.rint(v*2e4).astype(np.int32),axis=0,return_index=True,return_inverse=True)
 F=k[f]
 good=((F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2]))
 F=F[good]
 v0=v[loc].copy()
 verts=v0.copy()
 a,b=np.unique(np.sort(F[:,[0,1,1,2,2,0]].reshape(-1,2),axis=1),axis=0).T
 def sum3(index,x):
  return np.stack([np.bincount(index,weights=q,minlength=len(verts))for q in x.T],1)
 # Preserve hard joins where several independently-shaded sheet folds meet.
 mean=sum3(k,n)/np.maximum(1,np.bincount(k))[:,None]
 C=blend(np.linalg.norm(mean,axis=1),.63,.97)
 original=unit(mean);D=np.linalg.norm(verts[a]-verts[b],axis=1)
 sim=np.sum(original[a]*original[b],1)
 w=(.024+np.exp(-.5*(D/reach)**2))*blend(sim,.14,.736)*np.maximum(.013,D)**-.674
 A=csr_matrix((np.r_[w,w],(np.r_[a,b],np.r_[b,a])),shape=(len(verts),)*2)
 z=A.sum(1).A1
 A=A+csr_matrix((np.maximum(0,1-z),(np.arange(len(z)),)*2),shape=A.shape)
 A=A.multiply(1./A.sum(1).A1[:,None]).tocsr()
 N=original.copy()
 for _ in range(3):
  N=unit(.35*N+.65*(A@N))
 strength=amount[loc]*C
 for step in range(passes):
  deviation=np.sum((A@verts-verts)*N,1)
  offset=np.sum((verts-v0)*N,1)+strength*deviation*.39
  verts=v0+N*np.clip(offset,-maxoff,maxoff)[:,None]
 v+= (verts-v0)[k]
 # Angle-area weighting downweights thin UV slivers.
 p=verts[F]
 tri=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0])
 dots=np.sum(original[F].sum(1)*tri,axis=1)
 tri[dots<0]*=-1
 tri/=np.maximum(np.linalg.norm(tri,axis=1)**.811,1e-9)[:,None]
 field=unit(sum3(F.ravel(),np.repeat(tri,3,axis=0)))
 for _ in range(3):field=unit(.68*(A@field)+.32*field)
 K=(amount if normalAmount is None else normalAmount)*blend((field[k]*n).sum(1),.071,.78)*C[k]
 n[:]=unit(n+(field[k]-n)*K[:,None])
def roundNose(v,n):
 x,y,z=v.T
 u=x-.019
 # From the lip at 0.51m the leading surface curls under, then into
 # the chin. At either side it blends into the raised wheel shoulders.
 XY=np.array([[.174,1.693],[.235,2.04],[.269,2.176],[.321,2.303],[.38,2.394],[.43,2.447],[.481,2.483],[.538,2.497],[.569,2.493],[.594,2.481],[.633,2.444],[.69,2.367],[.743,2.262],[.797,2.119],[.84,1.963],[.9,1.683],[.96,.991]])
 crown=PchipInterpolator(*XY.T)
 def shape(x,y):
  a=x*x
  ridge=(.0061+.012*blend(y,.581,.843))*np.exp(-(x/.067)**2)
  arc=.067*a+.205*a*a+.067*a**5
  scallop=.197*a**2*blend(y,.539,.845)
  curve=.222*a*blend(y,.535,.338)
  return crown(y)-arc-curve+scallop+ridge
 S=shape(u,y);q=abs(u)
 keep=blend(.189-abs(z-S),.035,.141)*blend(y,.252,.355)*blend(y,.906,.821)*blend(q,.904,.676)
 # The central mouth is replaced in reface.py.
 keep*=blend(n[:,2],.039,.369)
 active=(keep>.001)&(z>1.66)
 ix=np.flatnonzero(active)
 k=keep[ix]
 xx=u[ix];yy=y[ix]
 z[ix]+=(S[ix]-z[ix])*k
 eps=.0006
 N=unit(np.c_[(shape(xx-eps,yy)-shape(xx+eps,yy)),(shape(xx,yy-eps)-shape(xx,yy+eps)),2.*eps*np.ones_like(xx)])
 n[ix]=unit(n[ix]+(N-n[ix])*k[:,None])
def king(b):
 _,_,v,n,_,f=b.prime
 x,y,z=v.T
 # Fair the shoulders and the lower quarters. Windows, rain channels and
 # distinct stamped edges retain the original break.
 W=blend(y,.056,.264)*blend(y,1.037,.942)
 W*=.494+.428*blend(z,1.36,2.17)
 W*=1.-.966*(1.-blend(abs(x),.529,.748))*blend(z,1.997,2.187)*blend(y,.58,.471)
 W*=1.-.732*blend(z,-1.757,-2.35)
 cap(v,n,f,W,np.minimum(1.,W*1.8),passes=7)
 roundNose(v,n)


def speedy(b):
 m,w,v,n,t,f=b.prime
 x,y,z=v.T
 # Retain the cut line needed by the annular lip. Soften the fender transition
 # and form the radius below the top edge of the rear bumper.
 a=blend(np.abs(x),.63,.89)*blend(y,.24,.51)*blend(y,1.14,.877)*blend(abs(z),1.45,2.122)
 rear=blend(z,-1.86,-2.23)*blend(y,1.29,1.124)*blend(y,.18,.42)
 strength=np.maximum(a*.62,rear*.45)
 cap(v,n,f,strength,np.maximum(strength,.29*blend(abs(x),.61,.87)),passes=4,reach=.039,maxoff=.0042)
 z-=rear*.013*blend(abs(x),.99,.21)*(1.-.33*blend(y,.52,.68))
 b.panels.clear()
