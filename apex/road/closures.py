"""Join the pressed ends to the long panels before the final size correction.
A midpoint only stays collinear under an affine map. Match all stations
before fitting each overhang and shoulder against its dimension target.
"""
from forms import *
from collections import Counter
def zipper(b,parts):
 if not getattr(b,'press',None):return
 where=next(i for i,(a,m,*_)in enumerate(parts)if a=='Shell'and m=='Paint')
 a,m,v,n,tex,faces=parts[where]
 # The index of every fine vertex is known after trimming the intakes.
 # Reuse those vertices, including their exact coordinates and normals.
 keys=np.round(v,5)
 byPoint={tuple(q):j for j,q in enumerate(keys)}
 targets={};old={};groups=[]
 key=lambda x:tuple(np.round(x,5))
 for p in b.press:
  S,H,g,fine=p.surface
  div1=2 if b.detail==1 else 3
  for line,knots in [(g[-1],np.arange(0,g.shape[1],div1)),(g[:,0],p.sideKnots),(g[:,-1],p.sideKnots)]:
   index=np.array([byPoint[key(q)]for q in line],int)
   groups.append(index.tolist())
   for j,stop in zip(knots,knots[1:]):
    d=stop-j
    left=key(line[j]);right=key(line[j+d]);assert left!=right
    old[left]=line[j];old[right]=line[j+d]
    targets[left,right]=index[j+1:j+d]
    targets[right,left]=index[j+1:j+d][::-1]
 # Retain the existing endpoint normals. No vertex on the screen frame
 # or elsewhere in the body is adjusted by the subdivision.
 ids={j:tuple(q)for j,q in enumerate(keys) if tuple(q)in old}
 used=np.zeros(len(v),bool);used[list(ids)]=True
 flag=(used[faces].sum(axis=1)>=2)
 keep=[];seen=Counter()
 for face in faces[flag]:
  for j in range(3):
   i,k,o=np.roll(face,-j)
   pair=ids.get(i),ids.get(k)
   mid=targets.get(pair)
   if mid is None:continue
   left,right=pair
   v[i]=old[left];v[k]=old[right]
   q=[i,*mid,k]
   keep.extend((o,c,d)for c,d in zip(q,q[1:]))
   seen[tuple(sorted(pair))]+=1
   break
  else:keep.append(face)
 if len(seen)*2!=len(targets) or set(seen.values())!={1}:
  missing=[k for k in targets if tuple(sorted(k))not in seen]
  raise AssertionError((b.slot,len(seen),len(targets)//2,missing[:2],seen.most_common(2)))
 parts[where]=a,m,v,n,tex,np.vstack([faces[~flag],keep])
 b.zipJoints=groups

def audit(slot,stage):
 from audit import decode,batches
 doc,get=decode(root/stage/f'{slot}.glb')
 groups=doc['asset']['extras'].get('panelJoints')
 if not groups:return []
 v,f=next((v,f)for a,m,v,n,f in batches(doc,get)if a=='Shell'and m=='Pearl base and lacquer')
 ids={tuple(v[j]):j for chain in groups for j in chain}
 vertices=np.array([ids.get(tuple(p),-1)for p in v])
 fs=vertices[f];ok=fs[(fs>=0).sum(axis=1)>=2]
 pairs=Counter(tuple(e)for e in ok[:,[0,1,1,2,2,0]].reshape(-1,2)if min(e)>=0)
 out=[]
 for chain in groups:
  count=len(chain);keys=vertices[chain];issues=[]
  for j,(i,k)in enumerate(zip(keys[:-1],keys[1:])):
   l,r=pairs[i,k],pairs[k,i]
   if l!=1 or r!=1:issues.append((j,l,r))
  out.append(dict(edges=count-1,issues=issues))
 return out
if __name__=='__main__':
 import sys,json
 stage,label=sys.argv[1:3]
 for i in list(map(int,sys.argv[3:]))or range(12,15):
  out=audit(i,stage)
  if not out:continue
  print(i,sum(k['edges']for k in out),[len(k['issues'])for k in out],flush=True)
  path=root.parent/'dev/road05'/label/str(i)
  path.mkdir(parents=True,exist_ok=True)
  (path/'pressings.json').write_text(json.dumps(out,indent=1)+'\n')
