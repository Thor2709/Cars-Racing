"""Position metal faces on the assembled panels, with the return embedded.
Build the small Rust library with
rustc --edition 2024 -C opt-level=3 -C strip=symbols --crate-type cdylib contact.rs -o ../dev/road05/contact.so
"""
from forms import *
import ctypes
from pathlib import Path
def measure(tris,v,n):
 lib=ctypes.CDLL(str(root.parent/'dev/road05/contact.so')).offset
 P=ctypes.c_void_p;S=ctypes.c_size_t
 lib.argtypes=[P,P,S,P,S,P];lib.restype=None
 v=np.ascontiguousarray(v,'d');n=np.ascontiguousarray(n,'d')
 assert len(v)==len(n) and v.shape[1:]==(3,)
 t=np.ascontiguousarray(tris,'d')
 assert t.shape[1:]==(3,3)
 delta=np.empty(len(v),'d')
 lib(v.ctypes.data,n.ctypes.data,len(v),t.ctypes.data,len(t),delta.ctypes.data)
 return delta
def kernel(data):
 tri=np.concatenate([v[f]for v,f in data])
 lo=tri.min(1);hi=tri.max(1)
 def test(p,n):
  keep=np.all((lo<p.max(0)+61.)&(hi>p.min(0)-61.),axis=1)
  return measure(tri[keep],p,n)
 return test
def fit(b,parts):
 # Seat the metal after fitting the overhangs, so it follows exactly
 # the panel surface a driver sees in the game.
 surfaces={}
 data={material:(p,n,f) for a,material,p,n,t,f in parts if a=='Shell'}
 def section(m,j):
  entries=b.geo['Shell',m]
  k=sum(len(a[0])for a in entries[:j])
  return slice(k,k+len(entries[j][0]))
 for label,raw in b.mounts:
  mat=label['material']
  sl=section(mat,label['batch'])
  V,N=[a[sl]for a in data[mat][:2]]
  carrier=label['carrier']
  if carrier not in surfaces:
   p,n,f=data[carrier]
   surfaces[carrier]=kernel([(p,f)])
  test=surfaces[carrier]
  depth=label['depthMM']
  gap=test(V,N)
  assert np.isfinite(gap).all(),(b.slot,label,'missing',sum(~np.isfinite(gap)),V[~np.isfinite(gap)][:2])
  assert np.ptp(gap)<10.,(b.slot,label, gap.min(),gap.max())
  label['initialGapMM']=np.round([gap.min(),np.median(gap),gap.max()],3).tolist()
  # The face height equals the nominal thickness. The perimeter extends
  # a little beyond the panel to allow for the roll at the metal rim.
  shift=N*(depth-gap)[:,None]
  for m,j in raw:
   p=data[m][0][section(m,j)]
   assert len(p)in (len(V),2*len(V))
   p.reshape(-1,len(V),3)[:]+=shift[None,:,:]
  check=test(V,N)
  assert np.max(abs(check-depth))<.01,(b.slot,label,np.max(abs(check-depth)))
def audit(slot,stage):
 from audit import batches,decode
 doc,get=decode(stage if isinstance(stage,Path) and stage.suffix=='.glb' else root/stage/f'{slot}.glb')
 data={(a,m):(p,n,f)for a,m,p,n,f in batches(doc,get)}
 tests={};summary=[]
 for obj in doc['asset']['extras']['inlays']:
  token=obj['carrier']
  material={'Paint':'Pearl base and lacquer','Lens':'Tail and brake'}.get(token,token)
  if token not in tests:
   p,_,f=data['Shell',material]
   tests[token]=kernel([(p,f)])
  V,N,_=data[obj['part'],obj['material']]
  sl=slice(obj['first'],obj['first']+obj['count'])
  gaps=tests[token](V[sl],N[sl])
  assert np.isfinite(gaps).all()
  target=obj['depthMM']
  summary.append(dict(tag=obj['tag'],vertices=len(gaps),targetMM=target,carrier=token,
    oldMM=obj['initialGapMM'],newMM=np.round([gaps.min(),np.median(gaps),gaps.max()],3).tolist(),maximumError=round(float(max(abs(gaps-target))),4)))
 return summary
if __name__=='__main__':
 import sys,json
 stage,label=sys.argv[1:3]
 for slot in list(map(int,sys.argv[3:]))or range(8,15):
  summary=audit(slot,stage)
  dst=root.parent/'dev/road05'/label/str(slot)
  dst.mkdir(exist_ok=True,parents=True)
  (dst/'mounts.json').write_text(json.dumps(summary,indent=1)+'\n')
  print(slot,sum(k['vertices']for k in summary),max(k['maximumError']for k in summary),flush=True)
