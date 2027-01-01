"""Optional byte comparisons for adjacent C and B builds.
Usage: python tests/bank_bytes06.py /path/to/previous_files
The directory contains the previous rails.bin and, optionally, the raw unpacked.bin.
"""
from pathlib import Path
import numpy as np,sys,struct
def test_rail(prev):
 before=(prev/'rails.bin').read_bytes()
 now=Path('build/env/rails.bin').read_bytes()
 assert len(before)==len(now)
 at=changed=uv=0
 while at<len(before):
  n,=struct.unpack_from('<I',before,at)
  assert before[at:at+4]==now[at:at+4]
  a,b=[np.frombuffer(v,dtype='<u4',offset=at+4,count=n*12).reshape(n,12) for v in (before,now)]
  assert (a[:,:8]==b[:,:8]).all() and (a[:,11]==b[:,11]).all()
  changed+=(a[:,8]!=b[:,8]).sum()
  uv+=(a[:,9:11]!=b[:,9:11]).any(axis=1).sum()
  at+=4+48*n
 print('Barrier positions, elevations, tangents, arc lengths, types, posts and fence heights byte-identical')
 print('Rows with artwork ID changes',changed,'UV changes',uv)
def test_ground(prev):
 a=(prev/'unpacked.bin').read_bytes()
 b=Path('track/cache/land.bin').read_bytes()
 assert len(a)==len(b)
 p=count=nv=clipped=0
 while p<len(a):
  assert a[p:p+16]==b[p:p+16]
  u,v,n,ni=struct.unpack_from('<iiII',a,p)
  p+=16
  x,y=[np.frombuffer(q,dtype='u1',offset=p,count=n*16).reshape(n,16) for q in (a,b)]
  assert (x[:,:10]==y[:,:10]).all() and (x[:,[12,13,15]]==y[:,[12,13,15]]).all()
  assert ((x[:,14]//255)==(y[:,14]>>7)).all()
  tick=lambda t:t[:,10:12].copy().view('<u2').ravel().astype('i')
  new=tick(y)+65536*(y[:,14].astype(np.int32)&127)-260*64
  assert (np.clip(new,0,65535)==tick(x)).all()
  clipped+=np.count_nonzero((new<0)|(new>65535))
  p+=n*16
  assert a[p:p+2*ni]==b[p:p+2*ni]
  p+=2*ni
  nv+=n;count+=1
 print('Terrain unchanged except for station encoding',nv,'local vertices,',count,'tiles,',clipped,'clipped coordinates recovered')
if __name__=='__main__':
 previous=Path(sys.argv[1])
 test_rail(previous)
 if (previous/'unpacked.bin').is_file():test_ground(previous)
