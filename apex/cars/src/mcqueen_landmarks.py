"""Body-space points used to compare the two exported race bodies.
Evaluate the UV marks *on* the geometry. Sidewall, bonnet and gaze stay
independent so no lighting thresholds are involved.
"""
from pathlib import Path
import numpy as np,json
from details import create
from cage import use
from scipy.interpolate import LinearNDInterpolator
def points():
 b=create(4,False)
 P=b.surface(2,-1)
 def joint(k,lower):
  x=k*.331
  h=(1.21 if abs(k)==2 else 1.144) if lower else 1.431
  c=P(x,h)
  return c+.036*np.array([0,.16,-1])/np.hypot(1,.16)
 from cage import move
 ctrl=np.asarray(json.loads(Path('align/match4.json').read_text())['ctrl'])
 def tr(p):return move(4,np.array(p),np.zeros(len(p),'i'),{},ctrl)
 aperture=P(.49,1.119,.023)
 use(b)
 def art(name,*q):
  _,_,v,n,uv,f=b.part(name)
  ok=(v[:,2]<-2.1)&(v[:,1]>.5)
  return LinearNDInterpolator(uv[ok],v[ok])(np.array(q))
 pairs=list(range(2,-3,-1))
 return {k:np.asarray(v).round(7).tolist() for k,v in {
  'studs':tr([joint(k,0)for k in pairs]),
  'links':tr([joint(k,1)for k in pairs]),
  'lamps':[*art('Rear foil Plain',[1.-.1915,.423]),*art('Rear foil 95',[.1915,.423]),*tr([aperture])],
  'band':art('Bumper ribbon',[.0148,.887],[.9852,.887],[.5,.182]),
  'box':tr([[k*.249,.408,-2.127]for k in (1,0,-1)]),
  'script':art('Trunk swash',[.10,.75],[.887,.618],[.475,.151]),
  'centres':tr([[-1.077,.279,-.67],[-1.077,.231,-.46]]),
 }.items()}
if __name__=='__main__':print(json.dumps(points(),indent=1,allow_nan=False))
