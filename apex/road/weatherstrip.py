"""Weld the two actual cut edges of recessed glass to a rubber strip.
Each pressing and pane can use a different triangulation. Parameterise both
edge cycles by arc length on the same drawing. Connect successive events on
those two lists, without replacing the original positions on either edge.
"""
import shapely,json,sys
from pathlib import Path
from forms import *
from collections import Counter
def cycle(patch,line):
 param,v,tri=patch
 dots=shapely.points(param)
 ids=np.where(shapely.dwithin(dots,line,.00002))[0]
 assert len(ids)>=5
 length=line.length
 along=shapely.line_locate_point(line,dots[ids])
 along[along>length-2.e-5]=0.
 order=np.argsort(along)
 ids=ids[order];along=along[order]
 # Check these are the boundary edges, including their direction. Each
 # edge belongs to just one triangle before adding this gasket.
 mask=np.zeros(len(v),bool);mask[ids]=True
 a=tri[(mask[tri].sum(1)>=2)]
 counts=Counter(map(tuple,a[:,[0,1,1,2,2,0]].reshape(-1,2)))
 winding=[]
 for k,j in zip(ids,np.roll(ids,-1)):
  f,r=counts[k,j],counts[j,k];assert f+r==1,(k,j,f,r)
  winding.append(f-r)
 assert min(winding)==max(winding),('Inconsistent opening winding',len(ids),sum(winding))
 assert along[0]<.001
 return v[ids],np.r_[along,length],winding[0]
def close(b,skin,pane,boundary,label,name):
 outer,t,direction=cycle(skin,boundary.exterior)
 glass,u,sign=cycle(pane,boundary.exterior)
 assert direction+sign==0,(b.slot,name)
 a=len(outer);c=len(glass)
 i=j=0;tri=[]
 while i<a or j<c:
  along=j==c or (i<a and t[i+1]<=u[j+1])
  old1=i%a;old2=a+j%c
  if along:
   i+=1;tri.append([i%a,old1,old2])
  else:
   j+=1;tri.append([old1,old2,a+j%c])
 ix=np.array(tri,int)
 if direction<0:ix=ix[:,::-1]
 v=np.vstack([outer,glass]);points=v[ix]
 n=np.cross(points[:,1]-points[:,0],points[:,2]-points[:,0])
 assert mag(n).min()>1.e-5,(b.slot,name,mag(n).min())
 norm=np.zeros_like(v)
 for q in range(3):np.add.at(norm,ix[:,q],n)
 assert mag(norm).min()>1.e-6
 tag='Rubber'
 coord=len(b.geo['Shell',tag])
 b.add(tag,v,unit(norm),ix)
 if not hasattr(b,'windowJoints'):b.windowJoints=[]
 b.windowJoints.append(dict(name=name,material=label,frame=a,pane=c,batch=coord))
def inspect(slot,stage):
 from audit import batches,decode
 doc,get=decode(stage if isinstance(stage,Path) and stage.suffix=='.glb' else root/stage/f'{slot}.glb')
 pieces={mat:(v,f.astype(int)) for nm,mat,v,n,f in batches(doc,get) if nm=='Shell'}
 edges=doc['asset']['extras']['windowJoints']
 ids={}
 def getid(p):return ids.setdefault(tuple(p),len(ids))
 paths=[]
 for part in edges:
  start=part['start']
  for kind in ['frame','pane']:
   m=part[kind]
   points=pieces['Rubber'][0][start:start+m]
   seq=[getid(p)for p in points]
   paths.append((part['name'],kind,seq))
   start+=m
 actual=Counter()
 for mat in ['Pearl base and lacquer','Rubber','Glass','Privacy']:
  if mat not in pieces:continue
  v,ix=pieces[mat]
  lookup=np.fromiter((ids.get(tuple(p),-1)for p in v),int)
  idx=lookup[ix];tri=idx[(idx>=0).sum(1)>=2]
  for a,b in tri[:,[0,1,1,2,2,0]].reshape(-1,2):
   if a>=0 and b>=0:actual[a,b]+=1
 records=[]
 for name,kind,seq in paths:
  bad=[]
  for j,(p,q) in enumerate(zip(seq,seq[1:]+seq[:1])):
   if p==q or (actual[p,q],actual[q,p])!=(1,1):
    bad.append([j,actual[p,q],actual[q,p]])
  records.append(dict(name=name,boundary=kind,count=len(seq),unpaired=bad))
 return records
if __name__=='__main__':
 stage,dst=sys.argv[1:3]
 for i in list(map(int,sys.argv[3:]))or range(8,15):
  rows=inspect(i,stage)
  folder=root.parent/'dev/road05'/dst/str(i)
  folder.mkdir(parents=True,exist_ok=True)
  (folder/'windowJoints.json').write_text(json.dumps(rows,indent=1)+'\n')
  print(i,len(rows)//2,sum(q['count']for q in rows),[(q['name'],q['boundary'],len(q['unpaired']))for q in rows if q['unpaired']],flush=True)
