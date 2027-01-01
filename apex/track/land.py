"""Adaptive triangulated irregular network. Registered to both edges of the driving surface."""
from field import *
from scipy.spatial import Delaunay
from scipy.interpolate import LinearNDInterpolator
import struct
from time import perf_counter
def grid(step):
 c=np.arange(step/2,1600,step)
 return np.stack(np.meshgrid(c,c),-1).reshape(-1,2)
def seeds():
 # Avoid T-junctions between the new ground and the scanned carriageway.
 pts=[]
 for dist,skip in [(.117,1),(1.52,2),(3.61,3)]:
  for k in [-1,1]:
   a=p+r*(k*(road[:,5:6]+dist))
   pts.append(a[::skip])
 c=np.linspace(0,1600,165)[1:-1]
 for edge in (0,1600):
  pts.append(np.column_stack([c,np.full(len(c),edge)]))
  pts.append(np.column_stack([np.full(len(c),edge),c]))
 pts.append(np.array([[0,0],[1600,0],[0,1600],[1600,1600]]))
 rng=np.random.default_rng(360)
 for a,b,step in [(5.04,25,2.7),(25,56,4.7),(56,110,7.9),(110,261,13.),(261,2400,19.)]:
  q=grid(step)
  q+=rng.uniform(-.231*step,.231*step,q.shape)
  t,x,d=projected(q)
  pts.append(q[(d>=a)&(d<b)])
 return np.vstack(pts)
def refine(a,max_refines=2):
 # Test an independent finer grid. Insert the largest misses per coarse cell first.
 grid0=grid(2.)
 sq=grid0[tree.query(grid0,workers=3)[0]<336]
 sq=sq[projected(sq)[2]>4.8]
 y0=ground(sq)
 thresh=np.interp(projected(sq)[2],[0,20,50,100,155,340],[.054,.084,.174,.32,.45,1.02])
 print('Seed vertices',len(a),'target samples',len(sq),flush=True)
 for j in range(max_refines+1):
  tri=Delaunay(a)
  y=ground(a)
  fun=LinearNDInterpolator(tri,y)
  res=np.abs(fun(sq)-y0)
  miss=res>thresh
  print('Step',j,'vertices',len(a),'miss',miss.sum(),'residual (m)',np.round(np.percentile(res,[50,84,95,99,100]),3),flush=True)
  if j==max_refines:return tri,y
  keys=(sq[:,1]//(4.68-1.23*j))*1000+sq[:,0]//(4.68-1.23*j)
  order=np.argsort(-res/thresh)
  sel=order[miss[order]]
  chosen=sel[np.unique(keys[sel],return_index=True)[1]]
  gap=cKDTree(a).query(sq[chosen])[0]
  a=np.vstack([a,sq[chosen[gap>.79]]])
def mesh():
 tri,y=refine(seeds())
 a=tri.points
 f=tri.simplices[:,::-1]
 t,x,d=projected(a[f].mean(1))
 f=f[d>.104]
 pos=xyz(a,y)
 # Assert that the two closed frontiers of the TIN join every one of the 8192 boundary vertices.
 seg=f[:,[[0,1],[1,2],[2,0]]].reshape(-1,2)
 seg=np.unique(np.sort(seg,axis=1),axis=0)
 boundary=np.concatenate([np.stack([np.arange(N),np.roll(np.arange(N),-1)],1)+off for off in (0,N)])
 code=lambda z:z[:,0].astype(np.int64)*len(pos)+z[:,1]
 missing=~np.isin(code(np.sort(boundary,axis=1)),code(seg))
 print('Edge joints missing',missing.sum(),len(boundary),'faces',len(f),flush=True)
 assert not missing.any()
 os=pos[f]
 norm=np.cross(os[:,1]-os[:,0],os[:,2]-os[:,0])
 assert norm[:,1].min()>0
 vn=np.zeros_like(pos)
 for j in range(3):np.add.at(vn,f[:,j],normalize(norm))
 vn=normalize(vn)
 t,x,d=projected(a)
 print('Height bounds',y.min(),y.max(),'Normal minimum',vn[:,1].min(),flush=True)
 np.savez('cache/land.npz',v=pos,f=f,n=vn,d=d,t=t,x=x)
 return pos,f,vn,d
def pack(pos,f,vn,d):
 # Each tile has its own signed xz origin. Packed positions have 4 mm horizontal, .5 mm vertical spacing.
 q=np.floor(pos[f].mean(1)[:,::2]/128).astype(int)
 ids=q[:,0]+16*q[:,1]
 dest=Path('cache/land.bin')
 t,lane=station(pos[:,::2]);t=(t+660)%L-660
 # Keep 1/64 m resolution around the full lap. The seven spare bits in
 # the pit flag now carry high bits of the longitudinal coordinate.
 ticks=np.rint((t+660)*64).astype(np.uint32)
 assert np.max(ticks)<(1<<23)
 intercept=np.c_[ticks&65535,np.clip(32768+lane*256,0,65535)].round().astype('<u2').view('u1')
 chunks=[]
 for k in np.unique(ids):
  f0=f[ids==k]
  idx,local=np.unique(f0.flatten(),return_inverse=True)
  z,x=divmod(int(k),16)
  shift=np.array([128*x-60,0,128*z-60])
  assert len(idx)<65536
  qp=np.rint((pos[idx]-shift)*[250,2000,250])
  assert qp.max()<65536 and qp.min()>=0,(x,z,qp.min(),qp.max())
  a=np.zeros((len(idx),16),np.uint8)
  a[:,:6]=qp.astype('<u2').view('u1')
  a[:,6:9]=np.rint(vn[idx]*127).astype('i1').view('u1')
  a[:,9]=np.clip(d[idx]*4,0,255).round()
  a[:,10:14]=intercept[idx]
  a[:,14]=(ticks[idx]>>16)|(((t[idx]>-380)&(t[idx]<549)&(lane[idx]>-16)&(lane[idx]<62)).astype(np.uint32)<<7)
  a[:,15]=(interp(t[idx],road[:,5])*24).round().clip(0,255)
  chunks.extend([struct.pack('<iiII',int(shift[0]),int(shift[2]),len(idx),len(local)),a.tobytes(),local.astype('<u2').tobytes()])
 dest.write_bytes(b''.join(chunks))
 print(dest,dest.stat().st_size,'bytes',len(chunks)//3,'tiles')
if __name__=='__main__':
 import sys
 if 'pack' in sys.argv:
  mesh0=np.load('cache/land.npz')
  pack(*[mesh0[k] for k in ('v','f','n','d')])
 else:pack(*mesh())
