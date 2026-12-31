"""Match vantage points to the measured circuit using station, tracking and architecture ties.
All units metres, angles in radians. S offsets are fixed tangents, T offsets follow curvature.
"""
import json,math
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from field import *
U=(r[0,1],-r[0,0])
def signed(q):
 v=q-p[0]
 return np.stack([v@U,v@r[0]],-1)
def toWorld(local):
 s,y,t=np.array(local).T
 a,b=(p[0]+s[...,None]*U+t[...,None]*r[0]).T
 return np.stack((a,y,b),-1)
def around(t,x=0,h=0):
 t,x,h=np.broadcast_arrays(np.asarray(t,dtype=float),np.asarray(x,dtype=float),np.asarray(h,dtype=float))
 a,z=signed(point(t,x)).T
 y=height(t,x)+h
 return np.stack((a,y,z),-1)
def lineAt(t,x=0,h=0):
 t,x,h=np.broadcast_arrays(np.asarray(t,dtype=float),np.asarray(x,dtype=float),np.asarray(h,dtype=float))
 a,z=signed(point(t,x)).T
 y=height(t,np.zeros(t.shape))+h
 return np.stack((a,y,z),-1)
def edge(t,side,extra=0.):
 return around(t,side*(interp(t,road[:,5])+extra))
class Camera:
 def __init__(self,width,height,c0):
  self.w,self.h=width,height
  self.X,self.Y=width*.5,height*.5
  self.wire=[]
  self.ties=[]
  self.c0= np.array(c0,dtype=float)
 def basis(self,a):
  x,y,z,yaw,tilt,roll,f=a
  c,s=np.cos(yaw),np.sin(yaw);ct,st=np.cos(tilt),np.sin(tilt)
  # Camera aiming down -S sees +X to the left.
  ray=np.array([-c*ct,st,s*ct]);right=np.array([-s,0,-c])
  up=np.cross(right,ray)
  B=np.array([right*np.cos(roll)+up*np.sin(roll),right*np.sin(roll)-up*np.cos(roll),ray])
  return B
 def uv(self,a,p):
  pix=(np.array(p)-a[:3])@self.basis(a).T
  return pix[...,:2]/np.maximum(1.,pix[...,2:])*a[6]+[self.X,self.Y]
 def line(self,name,p,q,weight=1.):
  self.wire.append((name,np.array(p),np.array(q),weight))
 def bind(self,name,p,q,weight=1.):
  self.ties.append((name,np.array(p),np.array(q),weight))
 def err(self,a,verbose=False):
  errors=[]
  for name,p,q,w in self.wire:
   uv=self.uv(a,p)
   if not np.isfinite(uv).all():raise ValueError()
   # Distance to a polyline segment with a continuous foot point.
   u=uv[:-1];d=uv[1:]-u
   v=q[:,None,:]-u
   t=((v*d).sum(-1)/np.maximum((d*d).sum(-1),1.e-7)).clip(0.,1.)
   e=v-d*t[...,None]
   l=(e*e).sum(-1)
   nearest=e[np.arange(len(q)),l.argmin(1)]
   errors.append((nearest*w).flatten())
   if verbose:print(name,'line med/max',np.round(np.percentile(np.linalg.norm(nearest,axis=1),[50,100]),2))
  for name,p,q,w in self.ties:
   fit=self.uv(a,p)
   e=fit-q
   if verbose:print(name,'pixel offsets',e.round(1).tolist())
   errors.append(np.ravel(e*w))
  if hasattr(self,'prior'):errors.append(self.prior(a))
  return np.concatenate(errors)
 def solve(self,printout=True):
  a=self.c0
  for scale in [54.,20.,8.]:
   res=least_squares(self.err,a,loss='soft_l1',f_scale=scale,x_scale='jac',max_nfev=320)
   a=res.x
  self.a=a
  if printout:
   print('camera',a.round(5));self.err(a,True)
   print('parameters',self.args())
  return self
 def args(self):
  a=self.a
  t=toWorld(a[:3]);g=toWorld(a[:3]+self.basis(a)[2]*140)
  fov=2*np.arctan2(self.Y,a[6])*180/np.pi
  return [round(float(t0),5) for t0 in [*t,*g,fov,a[5]]]

def startend():
 # C3 resampled to 965px wide. Fit the two continuous road lines, plus
 # the outside Tarzan kerb, independent of temporary sponsor fixtures.
 a=Camera(965,639,[372.,19.,7.,.024,-.104,0.,1660.])
 t=np.linspace(-288.,301.,561)
 for sign,coords in [
  (-1,[[623,204],[675,236],[741,280],[827,336],[913,397],[961,426]]),
  (1,[[559,243],[571,283],[591,344],[611,398],[630,443]])]:
  a.line('straight '+str(sign),edge(t,sign,-.083),coords,1.)
 q=np.linspace(245,407,298)
 a.line('Tarzan outside shoulder',edge(q,-1),[[7,610],[137,597],[263,585],[411,569],[563,547],[721,522],[845,493],[949,466]],.68)
 # Blue city-side cantilever and finish signals are surveyed structures.
 a.bind("cantilever",[[ -100.55,23.88,-16.97],[-21.95,23.88,-16.97],[-21.95,20.84,-41.61]],[[673,89],[704,81],[875,109]],.72)
 a.bind("start gantry",[[31.09,12.63,8.117],[31.09,12.63,-14.14],[31.09,11.02,-14.14]],[[543,158],[708,159],[708,175]],.96)
 a.prior=lambda c:(c-np.array([372.,19.,7.,.024,-.104,0.,1660.]))/[4.2,1.0,1.6,.014,.007,.0012,59.]
 return a


def back(cam,coords,level=4.85,axis=1):
 q=np.array(coords,dtype=float)
 a=cam.a
 b=np.c_[(q-[cam.X,cam.Y])/a[-1],np.ones(len(q))]@cam.basis(a)
 return a[:3]+b*((level-a[axis])/b[:,axis,None])
def drone():
 a=Camera(927,626,[-132.,47.,99.,3.44,-.314,0.,674.])
 # Permanent control tower. Account for the perspective of the rear stairs.
 a.bind("tower",[
 [-57.35,15.15,17.95],[-57.35,15.15,26.38],[-45.86,15.15,26.38],
 [-57.35,4.8,17.95],[-57.35,4.8,26.38],[-45.86,4.8,26.38]
 ], [[186,388],[225,397],[264,379],[197,442],[227,457],[265,437]],.59)
 a.bind('paddock roof',[
 [-26.,16.013,23.6],[-26.,16.013,43.8],[128.,16.013,43.8],
 [-26.,4.7,43.8],[128.,4.7,43.8]],[[341,334],[432,345],[601,249],[432,409],[605,279]],.8)
 a.bind('start span',[[31.09,12.6,-14.141],[31.09,12.6,8.117]],[[341,289],[409,295]],1)
 a.bind("start stripe",[[-55.65,5.18,-6.56],[-55.65,5.,6.56]],[[93,417],[145,429]],1.)
 q=np.linspace(380.,785.,420)
 a.line("Gerlach outside",edge(q,-1,-.2),[[233,606],[324,577],[520,533],[694,494],[821,457],[883,419],[839,372],[754,317],[738,280],[751,244]],.5)
 a.line("Gerlach inside",edge(q,1,-.28),[[319,493],[469,462],[651,436],[756,413],[805,387],[743,329],[713,300],[702,275],[710,247]],.64)
 a.prior=lambda c:(c-a.c0)/[34.,8.,13.,.12,.033,.0012,87.]
 return a

