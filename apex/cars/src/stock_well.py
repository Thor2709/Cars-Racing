"""Front arch of No. 43 in the post-registration coordinate frame.
The body, door outline, decals, retaining clips and hood blisters all
follow one equation. The spinning tyres and the uprights are separate.
"""
import numpy as np

def ramp(x,a,b):
 k=np.clip((x-a)/(b-a),0.,1.)
 return k*k*(3.-2.*k)

def pocket(v):
 x,y,z=v.T
 u=abs(x)
 dz=z-1.317
 around=ramp(u,.47,.622)*ramp(abs(dz),.574,.339)
 crown=ramp(y,.341,.672)*ramp(y,1.125,.759)
 outer=ramp(u,.927,1.019)
 # Most of the travel is over the inner shoulder. At the outer edge the
 # lip retains the low race stance. Round the inboard corners radially.
 lift=(.078-.041*outer)*around*crown
 corner=ramp(y,.24,.468)*ramp(y,.833,.665)
 return np.c_[x,y+lift,z+.063*dz*corner*around]

def settle(b):
 from form import Surface
 _,_,shell,_,_,faces=next(p for p in b.geo if p[0]==1 and p[1]==0)
 for s,letter in [(-1,' R'),(1,' L')]:
  surface=Surface(shell,faces,0,s,box=[.475,.625,.545,1.055],step=.0012,sigma=0.,hole=0.)
  for label,w,v,n,uv,f in b.geo:
   if label not in ('Fender sponsors'+letter,'Contingencies'+letter):continue
   y,z=v[:,1:].T
   v[:,0]=surface.sample(y,z)+s*(.0017 if b.hi else .0025)
   n[:]=surface.normal(y,z,.005)
   assert np.min(v[:,0]*s)>.70
