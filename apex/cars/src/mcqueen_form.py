"""Tail displacement after the 05 cage in design metres."""
import numpy as np
from scipy.interpolate import PchipInterpolator
# Continuous derivatives for the foils and the returning rear corners.
drop=PchipInterpolator([-.1,.123,.286,.43,.562,.67,.822,.925,1.036,1.17,1.252,1.46,1.6,1.86],
  [0.,0.,.021,.062,.081,.094,.112,.119,.121,.144,.145,.163,.164,.164])
def fade(x,a,b):
 u=np.clip((x-a)/(b-a),0.,1.)
 return u*u*(3.-2.*u)
def sweep(v):
 x,y,z=v.T
 weight=fade(-z,1.458,2.178)
 lip=fade(y,.89,1.31)
 taper=fade(abs(x),.54,1.016)
 gain=.118*lip*(1.-.245*taper)
 gain+=.108*fade(y,.871,1.02)*(1.-lip)*(1.-taper)
 gain-=.024*fade(y,.537,.665)*(1.-fade(y,.815,.973))
 return np.c_[x*(1+weight*gain),y-weight*drop(y),z]
