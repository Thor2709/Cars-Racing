"""Check the exported wheel wells against the tyre envelopes.
From road/ compile rustc --edition 2024 -C opt-level=3 --crate-type cdylib sweep.rs -o ../dev/road05/arch.so
Generate motion records using node ../tests/travel.cjs 8 9 10 11 12 13 14 then run python arches.py draft sweep.
The test examines steering at rest and the extrema of each suspension corner
in each sixteenth of one lap. Use --all to examine every recorded physics step.
"""
from audit import *
from pathlib import Path
import ctypes,os
from forms import rot
base=root.parent/'dev/road05'
lib=ctypes.CDLL(str(base/'arch.so'))
C=ctypes.c_void_p;S=ctypes.c_size_t;D=ctypes.c_double
lib.sweep.argtypes=[C,S,C,S,C,S,C,S,D,D,C]
lib.sweep.restype=None
def states(slot,j,origin,spec,folder=None):
 wb,track=spec.wb,spec.track
 path=base/(folder or os.environ.get('TRAVEL','travel'))
 raw=json.loads((path/f'{slot}.json').read_text())
 poses=raw['poses']
 if '--all' in sys.argv:
  poses=np.fromfile(path/f'{slot}.bin',dtype='<f4').reshape(-1,raw.get('stride',11))
  assert len(poses)==raw['frames']
 hist=[]
 for r in poses:
  # Three.js combines x and z Euler rotations in this order. The wheel
  # can move relative to the body but shares the same world transform.
  roll,pitch,heave=r[:3];dz=r[3+j];theta=r[7+j] if j<2 else 0.
  tilt,shift=(r[11+j],1000.*r[15+j]) if len(r)==19 else (0.,0.)
  hist.append((roll,pitch,(float(heave)+dz)*1000.,theta,r[9],tilt,shift))
 lock=float(np.clip(np.arctan(wb/4380.),.43,.61))
 test=[(0.,)*7]
 for u in np.linspace(-lock,lock,25) if j<2 else []:
  y=origin[0]
  t=np.tan(u)
  a=np.arctan(t/max(.48,1.-t*y/wb))
  test.append((0.,0.,0.,a,0.,0.,0.))
 if 'staticTest'in raw:test=raw['staticTest'][j]
 l=len(test)
 rows=np.array(test+hist,dtype='d')
 r,p,h,turn,s,tilt,shift=rows.T
 m=np.zeros((len(rows),3,4))
 r0,r1=np.cos(r),np.sin(r);p0,p1=np.cos(p),np.sin(p)
 # RotX(pitch) RotZ(roll) for column vectors.
 m[:,0,0]=r0;m[:,0,1]=-r1
 m[:,1,0]=p0*r1;m[:,1,1]=p0*r0;m[:,1,2]=-p1
 m[:,2,0]=p1*r1;m[:,2,1]=p1*r0;m[:,2,2]=p0
 m[:,:,3]=-origin;m[:,1,3]-=h;m[:,0,3]-=shift
 # Chassis pitch uses the hub-height reference, not the road surface.
 if 'pivot'in raw:
  height=raw['pivot']*1000.
  m[:,1,3]+=height*(1-p0)
  m[:,2,3]-=height*p1
 # The world inverse of the wheel's steering transform is RY(delta).
 g0,g1=np.cos(turn)[:,None],np.sin(turn)[:,None]
 m[:,0],m[:,2]=m[:,0]*g0+m[:,2]*g1,m[:,2]*g0-m[:,0]*g1
 # Three.js order XYZ at local X=0 is RY(-turn) RZ(tilt).
 f0,f1=np.cos(tilt)[:,None],np.sin(tilt)[:,None]
 m[:,0],m[:,1]=m[:,0]*f0+m[:,1]*f1,m[:,1]*f0-m[:,0]*f1
 return m,l,rows
def hull(points):
 a=np.abs(points[:,0]);r=np.linalg.norm(points[:,1:],axis=1)
 angle=np.r_[0.,np.pi*.5,np.pi*.25,np.pi*.125,np.pi*.375,
    np.linspace(.015,.5*np.pi-.015,32)]
 u,v=np.cos(angle),np.sin(angle)
 d=np.array([np.max(a*x+r*y)for x,y in zip(u,v)])
 return np.ascontiguousarray(np.c_[u,v,d],'d')
def check(p,tri,h,poses,minimum=-3.,slop=.16):
 p=np.ascontiguousarray(p,dtype='d')
 tri=np.ascontiguousarray(tri,dtype='u4');poses=np.ascontiguousarray(poses,'d')
 assert p.shape[1]==tri.shape[1]==3 and tri.max()<len(p)
 assert np.isfinite(p).all() and np.isfinite(h).all() and np.isfinite(poses).all()
 out=np.zeros((len(poses),5),'d')
 lib.sweep(p.ctypes.data,len(p),tri.ctypes.data,len(tri),h.ctypes.data,len(h),poses.ctypes.data,len(poses),minimum,slop,out.ctypes.data)
 return out
def analysis(slot,stage):
 spec=road_spec(slot)
 doc,att=decode(root/stage/f'{slot}.glb')
 batch=list(batches(doc,att))
 names={q['name']:np.asarray(q['translation'])*1000. for q in doc['nodes']}
 parts={}
 for j,k in enumerate(('FL','FR','RL','RR')):
  o=names[k]
  mat,n,rows=states(slot,j,o,spec)
  r=spec.rad[j//2];w=spec.tyres[j//2,0]/2.
  tyre=np.vstack([v for node,m,v,_,_ in batch if node==k and m in ('Tyre','Rubber','Art')])-o
  poly=hull(tyre)
  groups={}
  for name,m,v,_,f in batch:
   if name not in ('Shell','PodL','PodR','Fittings'):continue
   # Keep only triangles near the wheel, with room for all travel, yaw
   # and roll. The moving plate and caliper are tested separately.
   p=v[f]-o
   lim=np.array([w+(335 if j<2 else 205),r+239.,r+181.])
   use=(p.max(axis=1)>-lim).all(1)&(p.min(axis=1)<lim).all(1)
   if not np.any(use):continue
   idx,ix=np.unique(f[use],return_inverse=True)
   pts=v[idx];tris=ix.reshape(-1,3)
   # Cache the part identity to locate penetration of internal liners
   # independently of a visible crossing of the paint.
   got=check(pts,tris,poly,mat)
   if got[:,0].max()<=-3:continue
   def state(a,z):
    u=got[a:z]
    ix=np.argmax(u[:,0])+a
    depth,face,*hit=got[ix]
    point=[0.,0.,0.]
    if face<len(tris):point=np.linalg.solve(mat[ix,:,:3],hit-mat[ix,:,3]).round(1).tolist()
    return dict(samples=len(u),positive=int((u[:,0]>.01).sum()),depthMM=float(round(depth,3)),
      offsetMM=np.round(np.array(point)-o,1).tolist(),pose=rows[ix].round(5).tolist(),index=int(ix-a))
   groups[name+'/'+m]=dict(straight=state(0,1),steered=state(1,n)if j<2 else None,lap=state(n,len(rows)))
  parts[k]=dict(states=len(mat),shapeMM=np.round(poly[:2,2],3).tolist(),interference=groups)
  def top(which):
   return sorted([(q,s[which]['depthMM'])for q,s in groups.items()if s[which] and s[which]['positive']],key=lambda a:-a[1])[:5]
  print(slot,k,'rest',top('straight'),'lock',top('steered'),'moving',top('lap'),flush=True)
 return parts
if __name__=='__main__':
 stage,dst=sys.argv[1:3]
 for i in [int(s)for s in sys.argv[3:]if s.isdecimal()]or range(8,15):
  result=analysis(i,stage)
  directory=base/dst/str(i);directory.mkdir(exist_ok=True,parents=True)
  (directory/'arches.json').write_text(json.dumps(result,indent=1)+'\n')

