"""Project the actual wheel and underfloor mesh into a diffuse studio floor."""
import numpy as np,cv2,ctypes
from pathlib import Path
def shadow(V,F):
 lib=ctypes.CDLL(str(Path('tmp/scan.so').resolve()))
 N=896
 a=np.full((N,N),-8.,'f')
 cloud=np.vstack(V)
 p=np.empty_like(cloud)
 p[:,:2]=cloud[:,[0,2]]*(N/7.5)+N*.5
 p[:,2]=-cloud[:,1]
 faces=np.ascontiguousarray(p[np.vstack(F)],dtype=np.float64)
 lib.scan(ctypes.c_void_p(faces.ctypes.data),len(faces),ctypes.c_void_p(a.ctypes.data),int(N),int(N))
 # Four distance ranges, with wider penumbrae higher off the studio floor.
 result=np.ones_like(a)
 def blur(b,r):
  s=.25 if r>16 else 1
  if s==1:return cv2.GaussianBlur(b,(0,0),r)
  return cv2.resize(cv2.GaussianBlur(cv2.resize(b,(N//4,N//4),interpolation=cv2.INTER_AREA),(0,0),r*.25),(N,N),interpolation=cv2.INTER_CUBIC)
 for w,r,level in [(.305,43.3,.73),(.492,15,.34),(.436,6.25,.217),(.941,2.7,.058)]:
  term=np.clip(2.+a/level*1.43,0,1)
  result*=np.maximum(0.,1-w*blur(term,r))
 return np.uint8(np.rint(np.clip(result,0,1)*255))

