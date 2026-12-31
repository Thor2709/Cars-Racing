"""Measure opaque bodywork between the viewer and each switched component.
Use the same Rust depth test as the body seal audit. A protected projector
can have an opaque centre shield. Check these masks against the photographs
before treating a nonzero result as an error. Both sides appear in each view.
"""
from leaks import *
from closeup import aimed
FRONT=['Headlamps','Full beam','Daylight','Position','Fog lamp']
REAR=['Tail and brake','Rear guides','Brake','Dual','Reverse']
def measure(i,stage,px=1780):
 d,att=decode(root/stage/f'{i}.glb')
 names=[m['name'] for m in d['materials']]
 glass=set(m['name'] for m in d['materials'] if m.get('alphaMode')=='BLEND')
 lamps={m['name'] for m in d['materials'] if 'emissiveFactor' in m}
 labels=['Background','Shadow']+list(dict.fromkeys(names))
 assert len(labels)<256
 V=[];T=[];offset=0
 for node,m,v,n,f in batches(d,att):
  if m in glass:continue
  V.append(v*[-.001,.001,-.001])
  T.append(np.c_[f.astype(int)+offset,np.full(len(f),labels.index(m))])
  offset+=len(v)
 pts=np.ascontiguousarray(np.vstack(V),'f')
 tri=np.ascontiguousarray(np.vstack(T),'u4')
 scene=project_mesh(pts,tri)
 results=[]
 for which,groups in [('front',FRONT),('rear',REAR)]:
  front=which=='front'
  cam=aimed(Forms(i),0 if front else d['asset']['extras']['dimensions_mm'][0],617 if front else 697,0,2380,0 if front else 180,3)
  image=scene(cam,px)
  for name in groups:
   if name not in lamps:continue
   k=labels.index(name)
   src=tri[tri[:,3]==k]
   isolated=project_mesh(pts,src)(cam,px)==k
   count=int(isolated.sum())
   assert count>0,(i,which,name)
   inview=(image==k)&isolated
   seen=int(inview.sum())
   occ=np.bincount(image[isolated&~inview],minlength=len(labels))
   cover={labels[t]:int(occ[t])for t in np.argsort(occ)[::-1]if occ[t]>0}
   results.append(dict(view=which,material=name,freePixels=count,visiblePixels=seen,
     visiblePercent=round(seen*100./count,2),coveredBy=cover))
 return results
if __name__=='__main__':
 stage,tag=sys.argv[1:3]
 for i in list(map(int,sys.argv[3:]))or range(8,15):
  rows=measure(i,stage)
  out=root.parent/'dev/road05'/tag/str(i)
  out.mkdir(parents=True,exist_ok=True)
  (out/'lampSight.json').write_text(json.dumps(rows,indent=1)+'\n')
  print(i,' '.join(r['material']+'='+str(r['visiblePercent'])for r in rows),flush=True)
