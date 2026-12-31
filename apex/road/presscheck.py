"""Read every perimeter edge back from the three multi-aperture shells.
Count the return and skin as different surfaces even if both use body paint.
This verifies contact on the exported source glTF without relying on a common
vertex number. It does not certify sealed geometry beyond the top of each cut.
"""
from audit import decode,batches,root
from collections import Counter
import numpy as np
import sys,json
def read(slot,stage,side=False,floor=False):
 doc,get=decode(root/stage/f'{slot}.glb')
 all_parts={m:(v,f.astype(int))for k,m,v,n,f in batches(doc,get)if k=='Shell'}
 paint='Pearl base and lacquer'
 openings=[doc['asset']['extras']['wingVents']] if side else doc['asset']['extras']['openings']
 labels=[t for end in openings for t in end]
 assert all(len(q)>0 for q in openings)
 # Assign a number once to each *exact* rim position, in exported float32.
 rim={};records=[]
 def order(p):return rim.setdefault(tuple(p),len(rim))
 for k in labels:
  if floor and 'floorMaterial' in k and not k['floorMaterial']:continue
  m=k['material'];v,f=all_parts[m]
  s,r=k['firstVertex'],k['edges']+1
  grille=v[s:s+4*r].reshape(4,r,3)
  assert np.array_equal(grille[:,0],grille[:,-1])
  t=[order(p)for p in grille[-1 if floor else 0]]
  delta=np.linalg.norm(grille[0,:-1]-grille[-1,:-1],axis=1)
  assert len(t)>8 and np.isfinite(delta).all() and delta.min()>3.,(slot,k,delta.min())
  records.append((k,t,delta))
 # Read both primitives. Discard faces with at most one perimeter point.
 direct=Counter()
 names={'Lens':'Tail and brake','Lamp':'Headlamps','Paint':paint}
 if floor:
  materials={names.get(k.get('floorMaterial'),k.get('floorMaterial'))for k in labels if k.get('floorMaterial')}
  if any('floorMaterial'not in k for k in labels):materials=set(all_parts)
 else:materials={paint}
 for mat in {k['material'] for k in labels}|materials:
  v,f=all_parts[mat]
  a=np.fromiter((rim.get(tuple(p),-1) for p in v),int)
  shell=a[f];shell=shell[(shell>=0).sum(axis=1)>=2]
  for e in shell[:,[0,1,1,2,2,0]].reshape(-1,2):
   if min(e)>=0:direct[tuple(e)]+=1
 out=[]
 for k,t,delta in records:
  issues=[];same=0
  for index,(a,b) in enumerate(zip(t[:-1],t[1:])):
   l,r=direct[(a,b)],direct[(b,a)]
   if l+r!=2 or a==b:issues.append([index,l,r])
   elif l!=r:same+=1
  out.append(dict(label=k['assembly'],edges=k['edges'],unmatched=issues,sameWinding=same,
    designDepthMM=k['depthMM'],measuredSpanMM=[round(float(fn(delta)),3) for fn in (np.min,np.median,np.max)]))
 return out
def inner(slot,stage,dst):
 doc,_=decode(root/stage/f'{slot}.glb')
 where=root.parent/'dev/road05'/dst/str(slot)
 where.mkdir(parents=True,exist_ok=True)
 rows=[]
 for side,m in [(True,'wingVents'),(False,'openings')]:
  if m not in doc['asset']['extras']:continue
  rows.extend(read(slot,stage,side,True))
 (where/'backing.json').write_text(json.dumps(rows,indent=1)+'\n')
 if rows:
  print(slot,'embedded edges',sum(q['edges']for q in rows),'open',sum(len(q['unmatched'])for q in rows),'same',sum(q['sameWinding']for q in rows),flush=True)
if __name__=='__main__':
 stage,dst=sys.argv[1:3]
 for i in list(map(int,sys.argv[3:]))or list(range(9,15)):
  inner(i,stage,dst)
  if i>=9:
   peek,_=decode(root/stage/f'{i}.glb')
   if 'wingVents'in peek['asset']['extras']:
    inf=read(i,stage,True)
    where=root.parent/'dev/road05'/dst/str(i)
    where.mkdir(exist_ok=True,parents=True)
    (where/'gills.json').write_text(json.dumps(inf,indent=2)+'\n')
    print(i,'side',len(inf),sum(q['edges']for q in inf),[(q['label'],q['unmatched'][:2],q['sameWinding'])for q in inf if q['unmatched'] or q['sameWinding']],flush=True)
  if i<12:continue
  inf=read(i,stage)
  where=root.parent/'dev/road05'/dst/str(i)
  where.mkdir(exist_ok=True,parents=True)
  (where/'apertures.json').write_text(json.dumps(inf,indent=2)+'\n')
  print(i,len(inf),sum(q['edges']for q in inf),[(q['label'],q['unmatched'][:2],q['sameWinding'])for q in inf if q['unmatched'] or q['sameWinding']],flush=True)

