"""Sample the new surface under hand-traced pixels, with a depth prior.
This is a diagnostic for the panel builder. It never adjusts a camera.
"""
from body import Body
from datum import Datum
from pressing import Press
from scipy.optimize import least_squares
import numpy as np,sys,json
def explore(i,points):
 b=Body(i);D=Datum(i)
 for j,seq in enumerate(points):
  if not seq:continue
  a=Press(b,j)
  view=int((abs(D.cameras[0,0])<90)==bool(j))
  for label,s,h,*px in seq:
   def pixel(u):
    p=a.sample(*u)
    if len(px)==2:
     return D.paint(view,*p)[0]
    v=D.paint(view,p[0],p[1],np.array([-p[2],p[2]]));return v[np.argsort(v[:,0])].reshape(-1)
   def fn(u):return np.r_[pixel(u)-np.float64(px),.041*(u-[s,h])]
   w=least_squares(fn,[s,h],bounds=([-a.max,a.lo],[a.max,a.hi]))
   print(label,'stations',np.round(w.x).astype(int).tolist(),'body',np.round(a.sample(*w.x)).astype(int).tolist(),'err',np.rint(pixel(w.x)-px).astype(int).tolist())
if __name__=='__main__':explore(int(sys.argv[1]),json.loads(sys.argv[2]))
