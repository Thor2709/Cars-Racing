"""Fit sample curves in the tooling surface, without using the render as a texture.

The same physical perimeter is projected into all the cameras. Both sides
share a curve. The residual is the robust symmetric chamfer distance in the
source images (trim, patches of occlusion and broad reflections are expected).
Only a design aid. The acceptance checks read the exported GLB from scratch.
"""
import numpy as np
from am6_check import observed,read,root,project
from am6_view import xyz
from body import Body
from pressing import Press
from scipy.optimize import minimize
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
import json,sys

def samples(curve,n):
 a=np.asarray(curve,dtype=float)
 if np.linalg.norm(a[-1]-a[0])<1.e-6:a=a[:-1]
 a=np.vstack([a,a[:1]])
 d=np.linalg.norm(np.diff(a,axis=0),axis=1).cumsum()
 t=np.r_[0,d]
 return np.stack([np.interp(np.arange(n)*d[-1]/n,t,v) for v in a.T],axis=-1)
def fit(p,tag,contour,n,reg=.03):
 c=read(root.parent/'docs/AM6Cameras.json')['views']
 frames=[]
 for k,v in observed.items():
  for j,edge in enumerate(v.get(tag,[])):
   if not edge:continue
   pts=samples(edge,132)
   frames.append((c[k]['lens'],1 if not j else -1,pts,cKDTree(pts),1./max(1.,np.ptp(pts,axis=0).max()/117.)))
 # A periodic cubic basis interpolated at equidistant parameter steps.
 count=146
 eye=np.eye(n)
 M=CubicSpline(np.arange(n+1),np.vstack([eye,eye[:1]]),bc_type='periodic')(n*np.arange(count)/count)
 indices=np.r_[np.arange(1,n),0]
 laplacian=eye[indices]+eye[indices].T-2.*eye
 start=samples(contour,n)
 D=laplacian.T@laplacian
 def value(x):
  a=x.reshape(-1,2)
  points=M@a
  v=p.sample(*points.T)
  du,dv=p.gradients(*points.T)
  fac=reg*len(frames)*count/n
  bias=a-start
  result=fac*(.14*np.sum(bias**2)+np.sum((laplacian@bias)**2))
  gradient=2.*fac*(.14*bias+D@bias)
  for lens,sg,ref,tree,w in frames:
   skin=np.hstack([v,v+.08*du,v+.08*dv]).reshape(-1,3)*[1,1,sg]
   a0=project(xyz(skin),lens).reshape(-1,3,2)
   q=a0[:,0]
   jac=(a0[:,1:]-q[:,None])/.08
   eidx=tree.query(q)[1];ridx=cKDTree(q).query(ref)[1]
   r=np.vstack([q-ref[eidx],q[ridx]-ref])
   a1=np.sqrt((r*r).sum(1)*w*w+4.)
   result+=np.sum(a1)
   g=r*w*w/a1[:,None]
   np.add.at(g[:count],ridx,g[count:])
   gradient+=M.T@np.einsum('ij,ikj->ik',g[:count],jac)
  return result,gradient.ravel()
 opt=minimize(value,start.ravel(),jac=True,method='L-BFGS-B',bounds=[(2,p.max-9),(p.lo+8,p.hi-14)]*n,options={'maxiter':65})
 out=opt.x.reshape(-1,2)
 print(tag,round(opt.fun),[(round(x,1),round(y,1))for x,y in out.tolist()])
 return out
if __name__=='__main__':
 from am6 import setup,lamp,taillamp,front,back
 from shapely.geometry import Polygon
 b=Body(13,2,revision=6)
 setup(b)
 b.panels()
 b.rig={'jets':[],'lamps':[],'stops':[]}
 front(b)
 back(b)
 for i,k,n,reg in [(0,'three LED headlight',19,.004),(0,'front brake duct',18,.007),(1,'rear quarter outlet',14,.004)]:
  press=b.press[i]
  shape=next(poly for poly,*etc,label in press.pockets if label==k and poly.centroid.x>0)
  name={'three LED headlight':'clear','front brake duct':'duct','rear quarter outlet':'rearVent'}[k]
  outline=fit(press,name,np.asarray(shape.exterior.coords),n,reg)
  assert Polygon(outline).is_valid
