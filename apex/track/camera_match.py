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
 # The hospitality block is seasonal. Give it a lower weight than the permanent track.
 a.bind('east gallery front',[[242.2,17.93,20.87],[242.2,13.5,20.87],[242.2,4.83,20.87]],[[104,26],[105,178],[105,480]],.12)
 a.bind('flagship roof',[[179.8,19.42,20.87],[179.8,13.5,20.87]],[[260,47],[262,180]],.15)
 a.prior=lambda c:(c-np.array([372.,19.,7.,.024,-.104,0.,1660.]))/[4.2,1.0,1.6,.014,.007,.0012,59.]
 return a

