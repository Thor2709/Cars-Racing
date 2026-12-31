"""Reproject individual hand traces through the frozen pairs of lenses.
Coordinates are in the original 800 px-wide photographic observations. The
depth prior is always necessary for a single view. A pair of points with
the same depth and height are interpreted as symmetrical when requested.
"""
from lightcheck import camera_pair,project,Trace,np,sys
from scipy.optimize import least_squares

class Datum:
 def __init__(self,slot):
  self.b=Trace(slot);self.cameras=camera_pair(slot)
 def paint(self,index,x,y,z):
  x,y,z=np.broadcast_arrays(x,y,z)
  pos=np.c_[-z.ravel(),y.ravel(),self.b.axis-x.ravel()]*.001
  return project(pos,self.cameras[index])
 def place(self,index,sample,prior):
  sample=np.array(sample).reshape(-1,2)
  X,H,Z=prior
  def residual(k,withprior=True):
   x,y,z=k
   v=self.paint(index,x,y,z if len(sample)==1 else np.array([-z,z]))
   if len(sample)==2:v=v[np.argsort(v[:,0])]
   px=(v-sample).ravel()
   if withprior:px=np.r_[px,(k-prior)*[.032,.006,.01]]
   return px
  s=least_squares(residual,prior)
  return np.rint(s.x).astype(int),np.round(residual(s.x,False),1)
 def back(self,index,samples,depth):
  # Image to constant X plane intersected by each camera ray.
  out=[]
  for (a,b),x in zip(samples,np.broadcast_to(np.asarray(depth),len(samples))):
   s=least_squares(lambda k:self.paint(index,x,*k)[0]-[a,b],[617,431])
   out.append([x,*s.x])
  return np.rint(out).astype(int)
if __name__=='__main__':
 import json
 m=Datum(int(sys.argv[1]))
 for name,index,prior,px in json.loads(sys.argv[2]):
  q,r=m.place(index,px,prior)
  print(name,q.tolist(),r.tolist())
