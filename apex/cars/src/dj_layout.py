"""Speaker locations in the pre-export DJ body. Distances are metres.
Slot indices on the sides go front, upper, lower, back. Tail rows go
left of raster, centre, right of raster under a rear-facing camera.
"""
import numpy as np
from math import pi
R,U,F=np.eye(3)
B=-F
def normal(v):return v/np.linalg.norm(v)
def axis_for(s):return normal(s*R+.414*U+.018*F)
old=[(-.227,1.327,.155),(-.502,1.423,.09),(-.506,1.235,.073),(-.802,1.382,.154)]
revised=[old[0],(-.528,1.433,.09),(-.506,1.261,.076),old[-1]]
oldRear=[(.345,1.55,.053,-1.195),(.51,1.481,.094,-1.203),(.59,1.322,.077,-1.267),(.631,1.205,.046,-1.303),(.649,1.124,.034,-1.327)]
revisedRear=list(oldRear)
def sidepos(z,h,s):return np.array([s*(.737-(h-1.28)*.409-z*.018+.023)-.002,h,z])
def side(s,new=False,layout=None):
 specs=layout or (revised if new else old)
 return [(sidepos(z,h,s),axis_for(s),r,s*(.705 if new else .54))for z,h,r in specs]
def upper(s,new=False):
 return [(np.array([s*x-.004,h,z-.005+.004*s]),normal(B+.41*U+s*.117*R),r,(pi/4+.05*s if new else .2*s))for x,h,r,z in (revisedRear if new else oldRear)]
def lower(s,new=False):
 if new:
  if s:return np.array([.39*s-.005,.74,-1.464]),normal(B+U*.034+s*R*.081),.13,pi/4+s*.055
  return np.array([-.005,.691,-1.47]),B,.181,pi/4
 if s:return np.array([.39*s-.005,.748,-1.464]),normal(B+U*.034+s*R*.081),.128,.115*s
 return np.array([-.005,.702,-1.47]),B,.182,-.016
def pivot(item):
 p,n,r,angle=item
 return p+.132*r*n
def cover_relief(h):
 u=np.clip((h-.79)/.252,0,1)
 return .023+.027*u*u*(3-2*u),.027*6*u*(1-u)/.252
def shelf(new=False):return np.array([-.004,1.09,-1.366+(.043 if new else 0)])
def platter_height(new=False):return .119 if new else .192
def rear_points(new=False):
 pts=[np.array([s*.707-.005,.822,-1.533-.004*s])+.01*normal(B+s*.22*R+.24*U)for s in (1,-1)]
 for s in (1,-1):pts.extend(map(pivot,upper(s,new)))
 pts.extend([pivot(lower(s,new))for s in [1,0,-1]])
 n=normal(B+.399*U);y=normal(U-n*U.dot(n))
 pts.append(shelf(new)+platter_height(new)*y+.12*n)
 for j in (1,0):
  for s in (1,-1):pts.append(np.array([s*.729-.005,.929+.075*j,-1.483+.018*j-.005*s])+.014*normal(B+s*.22*R+.24*U))
 return np.array(pts)
