"""Measure the exported, still rigid, wheel components over a full revolution.
From road/ run rustc --edition 2024 -C opt-level=3 --crate-type cdylib clearance.rs -o ../dev/road05/clearance.so
Then python wheelcheck.py draft verify. Do not read the results as a claim of
manufacturing accuracy. Deformation under load and the wheel arch are separate.
"""
import ctypes,os
from audit import decode,batches,root,np,sys,json,Trace
from pathlib import Path
api=ctypes.CDLL(str(root.parent/'dev/road05/clearance.so')).clearance
S=ctypes.c_size_t;A=ctypes.c_void_p
api.argtypes=[A,S,A,S,A]
api.restype=ctypes.c_double
def clearance(x,y):
 a=np.ascontiguousarray(x,dtype='d');b=np.ascontiguousarray(y,dtype='d')
 assert a.shape[1:]==b.shape[1:]==(3,3)
 ix=np.empty(2,dtype=np.uintp)
 gap=api(a.ctypes.data,len(a),b.ctypes.data,len(b),ix.ctypes.data)
 assert np.isfinite(gap)
 if os.getenv('TRACE') and gap<.55:
  for q,j in zip([a,b],ix):
   t=q[j]
   print('  bound',round(gap,4),j,'r',np.linalg.norm(t[:,1:],axis=1).round(3),'z',t[:,0].round(3),flush=True)
 return np.floor(gap*1000.)*.001
def inspect(slot,stage):
 if slot in (15,16):
  from estate_p2 import P2
  from estate_vf import VF
  b=(P2 if slot==15 else VF)()
 else:b=Trace(slot)
 d,att=decode(stage if isinstance(stage,Path) and stage.suffix=='.glb' else root/stage/f'{slot}.glb')
 origin={q['name']:np.asarray(q['translation'])*1000. for q in d['nodes']}
 groups=d['asset']['extras']['rollingAssembly']
 subset=list(batches(d,att))
 result={}
 for key in ['FL','FR','RL','RR']:
  if key not in groups:continue
  index=key[0]=='R';J=int(index)
  ext=groups[key]
  fixed='Upright'+key
  mid=origin[key]
  assert np.max(abs(mid-origin[fixed]))<.0005
  parts={};mats={}
  # The index partition is written during assembly. Geometry is read
  # separately from the exported binary, in the local frame of the axle.
  for name,m,v,n,f in subset:
   if name not in (key,fixed):continue
   g=v-mid
   if name==fixed:
    parts.setdefault('caliper',[]).append(g[f])
   elif m=='Tyre':
    mats['rubber']=g,f
   else:
    for part in ['casting','rotor']:
     bounds=ext[part].get(m)
     if not bounds:continue
     a,c=bounds
     assert 0<=a<c<=len(v)
     mask=(f>=a)&(f<c)
     assert not ((mask.sum(axis=1)>0)&~mask.all(axis=1)).any()
     take=f[mask[:,0]]
     if len(take):parts.setdefault(part,[]).append(g[take])
  casting,rotor,caliper=[np.vstack(parts[k])for k in ('casting','rotor','caliper')]
  shell,table=mats['rubber']
  radii=np.linalg.norm(shell[:,1:],axis=1)
  rad=radii.max();width=np.ptp(shell[:,0])
  assert abs(rad-b.rad[J])<.001 and abs(width-b.tyres[J,0])<.001,(key,rad,width)
  D=np.linalg.norm(rotor[:,:,1:],axis=2).max()*2.
  assert abs(D-b.spec['discs'][J])<.005,(slot,key,D)
  # Count open edges on the tyre outside the bead seam. Merge the
  # exactly coincident vertices of adjacent patches, including UV seams.
  points,k=np.unique(shell.round(5),axis=0,return_inverse=True)
  edge=k[table[:,[0,1,1,2,2,0]]].reshape(-1,2)
  unique,cnt=np.unique(np.sort(edge,axis=1),axis=0,return_counts=True)
  check=unique[cnt!=2]
  gap=np.linalg.norm(points[check,1:],axis=2)>b.rim[J]+1.
  missed=int(gap.any(axis=1).sum())
  if os.getenv('TRACE') and missed:
   print(slot,key,'seams',missed,'r',np.linalg.norm(points[check[gap.any(axis=1)],1:],axis=2)[:4].round(3),flush=True)
  A=clearance(casting,caliper);B=clearance(rotor,caliper)
  result[key]=dict(tyreRadiusMM=round(float(rad),3),sectionWidthMM=round(float(width),3),
     discDiameterMM=round(float(D),3),spinningWheelToCaliperMM=round(float(A),3),
     rotatingDiscToCaliperMM=round(float(B),3),unpairedTyreEdgesAboveBead=missed,
     faces=dict(casting=len(casting),disc=len(rotor),fixedBrake=len(caliper)))
 return result
if __name__=='__main__':
 stage,dst=sys.argv[1:3]
 for i in list(map(int,sys.argv[3:]))or range(8,15):
  items=inspect(i,stage)
  print(i,[(k,q['spinningWheelToCaliperMM'],q['rotatingDiscToCaliperMM'],q['unpairedTyreEdgesAboveBead']) for k,q in items.items()],flush=True)
  out=root.parent/'dev/road05'/dst/str(i)
  out.mkdir(parents=True,exist_ok=True)
  (out/'wheelcheck.json').write_text(json.dumps(items,indent=2)+'\n')
