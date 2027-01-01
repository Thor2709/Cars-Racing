"""Check hinged lamp clearance against actual surfaces from the GLB.
Compile road/intersection.rs as a Rust 2024 cdylib into dev/road06/hinges.so."""
from pathlib import Path
import numpy as np,json,sys,ctypes
from audit import decode,batches,root
from forms import rot
C=ctypes.c_void_p;U=ctypes.c_size_t
lib=ctypes.CDLL(str(root.parent/'dev/road06/hinges.so'))
lib.check.argtypes=[C,U,C,U,C];lib.check.restype=None
def check(a,b):
 a=np.ascontiguousarray(a,'d');b=np.ascontiguousarray(b,'d')
 out=np.empty(len(b),np.int32)
 lib.check(a.ctypes.data,len(a),b.ctypes.data,len(b),out.ctypes.data)
 return out
def run(path,sg=1,samples=15,materials=None,detail=False):
 d,a=decode(path)
 travel=d['nodes'][0]['extras']['rig']['podTravel']
 node='PodR' if sg>0 else 'PodL'
 origin=np.array(next(k for k in d['nodes']if k['name']==node)['translation'])[::-1]*1000.+[2040.,0.,0.]
 surface=[];moving=[];fixed=[];parts=[]
 for part,mat,v,n,f in batches(d,a):
  g=v[f][...,::-1]+[2040.,0.,0.]
  if part==node:
   moving.append(g-origin)
   parts.extend([mat]*len(g))
  elif part=='Shell'and (materials is None or mat in materials):
   x,y,z=g.transpose(2,0,1)
   q=g[(x.min(1)<550.)&(x.max(1)>36.)&(y.min(1)<875.)&(y.max(1)>290.)&
    ((z*sg).min(1)<707.)&((z*sg).max(1)>347.)]
   if len(q):surface.append(q);fixed.extend([mat]*len(q))
 shell=np.vstack(surface)
 pieces=np.vstack(moving)
 parts=np.array(parts);fixed=np.array(fixed)
 stats=[]
 for t in np.linspace(0.,1.,samples):
  obj=origin+pieces@rot(2,travel*(1.-t))
  q=check(shell,obj)
  n=int((q>=0).sum())
  stats.append(n)
  if n and detail:
   print(round(t,3),n,end=' ')
   for name in np.unique(parts[q>=0]):
    use=(q>=0)&(parts==name)
    p=obj[use].mean(1)
    print(name[:6],len(p),p.min(0).round().astype(int),p.max(0).round().astype(int),list(np.unique(fixed[q[use]])),end=' ')
   print()
 return dict(part=node,travel=travel,steps=samples,movingTriangles=len(pieces),testedTriangles=len(shell),
   framesWithContact=int(np.count_nonzero(stats)),peak=max(stats),triangles=stats)
if __name__=='__main__':
 mat=['Pearl base and lacquer']if '--paint'in sys.argv else None
 groups=[run(Path(sys.argv[1]),s,int(sys.argv[2]),mat,'--detail'in sys.argv)for s in ([1]if '--one'in sys.argv else [-1,1])]
 if '--out'in sys.argv:Path(sys.argv[sys.argv.index('--out')+1]).write_text(json.dumps(groups,indent=1)+'\n')
 for g in groups:print({k:v for k,v in g.items()if k!='triangles'})
