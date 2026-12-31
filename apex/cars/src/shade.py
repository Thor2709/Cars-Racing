"""Contact shading encoded as glTF normalized colour. No painted-in sun direction."""
from pathlib import Path
import json,ctypes,os
import numpy as np
from scipy.sparse import csr_matrix
def compute(b,variant=-1):
 if b.i==6 and variant<0:
  # Neither hub style may shadow the other one.
  alt=b.geo
  b.geo=[q for q in alt if q[1]<=4]
  res=compute(b,0)
  b.geo=[q for q in alt if q[1] not in (1,2,3,4)]
  cache=compute(b,1)
  res.update({id(v):cache[id(v)]for m,w,v,n,uv,f in b.geo if w and cache})
  b.geo=alt
  return res
 samples=int(os.getenv('RAYS','76' if b.hi else '36'))
 if not samples:return {}
 engine=ctypes.CDLL('tmp/visibility.so').visibility
 A=ctypes.c_void_p;Z=ctypes.c_size_t
 engine.argtypes=[A,A,Z,A,Z,Z,Z,A];engine.restype=None
 # Ignore floating ink and transparent sheets when testing obstruction.
 glass=[(4,),(5,),(0,),(),(),(),(),()][b.i]
 decals=[l for l,(image,settings)in b.decals.items()if settings.get('alphaMode')=='MASK' or (b.i==1 and settings.get('alphaMode')=='BLEND')]
 vs=[];ns=[];fs=[];count=0;sections={}
 for m,w,v,n,uv,f in b.geo:
  vs.append(v);ns.append(n)
  if not(m in glass or m in decals):fs.append(f+count)
  sections[id(v)]=slice(count,count+len(v));count+=len(v)
 p=np.ascontiguousarray(np.vstack(vs),dtype='f')
 n=np.ascontiguousarray(np.vstack(ns),dtype='f')
 f=np.ascontiguousarray(np.vstack(fs),dtype=np.uint32)
 out=np.empty(len(p),'f')
 threads=2 if os.getenv('THREADS') is None else int(os.getenv('THREADS'))
 engine(p.ctypes.data,n.ctypes.data,len(p),f.ctypes.data,len(f),samples,threads,out.ctypes.data)
 # Small spatial pass isolated by connectivity and normal direction. It preserves
 # hard mechanical seams and prevents visible sampling noise on specular paint.
 a,d=f[:,[0,1,1,2,2,0]].reshape(-1,2).T
 ds=p[a]-p[d]
 span=(ds*ds).sum(1)
 W=np.minimum(1,np.maximum(0,((n[a]*n[d]).sum(1)-.21)*1.39))
 W*=1./(1.+span/.0021)
 M=csr_matrix((np.r_[W,W],(np.r_[a,d],np.r_[d,a])),shape=(len(p),)*2)
 S=M.sum(1).A1
 for _ in range(3):out=(M@out+(2.7+S*.22)*out)/(2.7+1.22*S)
 # Quantisation is to steps in linear light. Runtime needs no screen-space lookups.
 bake={};table=[]
 for m,w,v,n,uv,tri in b.geo:
  x=out[sections[id(v)]].copy()
  strength=.784
  if m in ('Gaze','Eyelid'):strength=.37
  if isinstance(m,str)and m in b.new and b.new[m][3]:strength=.45
  if w in (1,2,3,4)or (b.i==6 and w in range(5,9)):strength=.634
  dim=np.clip(1.-strength*(1.-x),.194,1.)
  # White lettering should sit at panel brightness, never below the paint.
  if m in decals:dim=np.maximum(dim,.63)
  if len(v)>2000:table.append((str(m),w,len(v),np.round(np.percentile(dim,[0,5,50,95,100]),3).tolist()))
  bake[id(v)]=np.uint8(np.rint(dim*255))
 Path(f'tmp/ambient{b.i}.json').write_text(json.dumps(table,indent=1))
 return bake
