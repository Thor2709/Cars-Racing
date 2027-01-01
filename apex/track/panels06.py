"""Recompute the artwork and its continuous UVs, retaining the original rail survey.
Run in track. Read just the fitted wall centrelines and the existing mesh.
"""
from safety import *
import struct
def update():
 path=Path('../build/env/rails.bin')
 old=bytearray(path.read_bytes())
 at=0
 for sign in (-1,1):
  q,d=wall(sign)
  xy=np.vstack([q,q[0]])
  D=np.r_[0,np.cumsum(np.linalg.norm(np.diff(xy,axis=0),axis=1))]
  u=np.linspace(0,D[-1],int(np.rint(D[-1]/4.03))*2+1)
  xz=np.stack([np.interp(u,D,h)for h in xy.T],1)
  v=np.interp(u,D,np.r_[s,L])
  cuts=np.array(design[sign])
  i=np.searchsorted(cuts[:,0],v,'right')-1
  kind,net,ad=cuts[i,1:].copy().T
  closed=inside_zone((v+np.r_[v[1:],v[-1]])/2,gaps[sign])
  kind[closed]=-1;ad[closed]=0
  base,span=artwork(ad,kind,u)
  fit=np.c_[xz,u,kind,ad,base,span]
  changed=0
  for b in split(fit):
   n,=struct.unpack_from('<I',old,at)
   assert n==len(b)
   actual=np.frombuffer(old,dtype='<f4',offset=at+4,count=n*12).reshape(n,12)
   assert np.max(np.abs(actual[:,[0,2,5]]-b[:,:3]))<.004
   assert np.max(np.abs(actual[:,6]-b[:,3]))<.0001
   changed+=np.sum(actual[:,8]!=b[:,4])
   actual[:,8:11]=b[:,4:7]
   at+=n*48+4
  print(sign,'changed rows including chunk joins',changed)
 path.with_suffix('.next').write_bytes(old)
 path.with_suffix('.next').replace(path)
if __name__=='__main__':update()
