"""Hudson front arch in the final alignment frame."""
import numpy as np

def ease(x,low,high):
 t=np.clip((x-low)/(high-low),0.,1.)
 return t*t*(3.-2.*t)

def flare(v):
 x,y,z=v.T
 # Preserve the nose and belt, sweeping the lip in the local tyre plane.
 side=ease(abs(x),.907,1.007)
 arch=ease(z,1.134,1.362)*(1.-side)+ease(z,1.281,1.466)*side
 active=ease(abs(x),.53,.709)*arch*ease(z,2.182,1.985)
 crown=ease(y,.292,.607)*ease(y,1.067,.744)
 corner=ease(y,.254,.51)*ease(y,.858,.64)
 return np.c_[x,y+(.096-.006*side)*crown*active,z+.051*corner*active*(z-1.654)]
