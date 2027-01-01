"""Join the door sides to the roof with one set of edges.
A pair of adjacent patches may have different interior spacing. Keep both
sets of stations, split the adjoining triangles and weld the seam in the
paint primitive. The final readback below checks the actual index buffer.
"""
from forms import *
from collections import Counter
def register(b,st,idx,side):
 b.pieces[side]=st,idx

def stitch(b):
 pts=b.geo['Shell','Paint']
 cap,rings=b.pieces[0]
 ids=[cap]+[b.pieces[sg][0] for sg in (-1,1)]
 old=[pts[k] for k in ids]
 V,N,T,I=zip(*old)
 offset=np.cumsum([0]+[len(a)for a in V])
 v=np.vstack(V);n=np.vstack(N);uv=np.vstack(T)
 f=np.vstack([part+s for part,s in zip(I,offset)])
 dest=np.arange(len(v),dtype=np.int64)
 edges={};extra=[];norms=[];groups=[]
 cursor=len(v)
 for j,sg in enumerate([-1,1]):
  p=rings[sg]
  q=b.pieces[sg][1]+offset[j+1]
  p=p[np.argsort(v[p,0])];q=q[np.argsort(v[q,0])]
  a=v[p];b1=v[q]
  assert np.max(np.abs(a[[0,-1]]-b1[[0,-1]]))<.005,(b.slot,sg,a[[0,-1]],b1[[0,-1]])
  oldcurve=P(b1[:,0],*(np.interp(b1[:,0],a[:,0],a[:,k]) for k in (1,2)))
  delta=mag(oldcurve-b1)
  # Sub-micron discrepancies in the side projection are within the precision
  # of the exporter. Coalesce them so the topology contains no slivers there.
  X=np.sort(np.r_[a[:,0],b1[:,0]])
  X=X[np.r_[True,np.diff(X)>.002]]
  for order in (p,q):
   u=np.argmin(abs(v[order,0,None]-X[None,:]),axis=1)
   assert np.max(abs(X[u]-v[order,0]))<.01
   dest[order]=cursor+u
   for u0,u1 in zip(u[:-1],u[1:]):
    if u1>u0+1:
     mid=np.arange(cursor+u0+1,cursor+u1,dtype=np.int64)
     edges[cursor+u0,cursor+u1]=mid
     edges[cursor+u1,cursor+u0]=mid[::-1]
  # Evaluate the common boundary once, including its true surface normal.
  edge=b.roof_skin(b.unroll(X),sg)
  x,y=edge[:,:2].T
  sx=b.pane_side(x+.05,y,sg)-b.pane_side(x-.05,y,sg)
  sy=b.pane_side(x,y+.05,sg)-b.pane_side(x,y-.05,sg)
  normal=sg*unit(np.cross(sx,sy))
  extra.append(edge);norms.append(normal)
  groups.append((cursor,len(edge),float(delta.max())))
  cursor+=len(edge)
 v=np.vstack([v]+extra);n=np.vstack([n]+norms)
 f=dest[f]
 f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,2]!=f[:,0])]
 faces=[];centres=[];cn=[]
 repeated=(f>=len(dest)).sum(axis=1)>=2
 for triangle in f[repeated]:
  left,right,top=triangle
  seq=[];count=0
  for start,end in [(left,right),(right,top),(top,left)]:
   seq.append(start)
   m=edges.get((start,end))
   if m is not None:seq.extend(m);count+=1
  if count==0:faces.append(triangle)
  elif count==1:
   for j in range(3):
    start,end,corner=np.roll(triangle,-j)
    if (start,end)in edges:
     line=[start,*edges[start,end],end]
     faces.extend((corner,a,z)for a,z in zip(line,line[1:]))
     break
  else:
   centres.append(v[triangle].mean(0))
   cn.append(unit(n[triangle].sum(0)))
   faces.extend((cursor,a,z)for a,z in zip(seq,seq[1:]+seq[:1]))
   cursor+=1
 if centres:
  v=np.vstack([v,centres]);n=np.vstack([n,cn])
 f=np.vstack([f[~repeated],faces])
 # Preserve order. The two rails stay contiguous for a topology readback.
 used=np.zeros(len(v),bool);used[f]=True
 index=np.cumsum(used)-1
 for k in sorted(ids,reverse=True):pts.pop(k)
 # End panels may still be trimmed after the rail is stitched. Retain
 # the batch number until the final vertex count of earlier panels is known.
 b.railBatch=len(pts)
 b.rails=[[int(index[k]),j,round(g,4)]for k,j,g in groups]
 b.add('Paint',v[used],n[used],index[f])
def report(slot,stage):
 from audit import decode,batches
 from pathlib import Path
 doc,att=decode(stage if isinstance(stage,Path) and stage.suffix=='.glb' else root/stage/f'{slot}.glb')
 rails=doc['asset']['extras']['roofRailJoin']
 paint=[(v,n,f)for k,m,v,n,f in batches(doc,att)if k=='Shell' and m=='Pearl base and lacquer']
 assert len(paint)==1
 v,n,f=paint[0]
 out=[]
 for start,k,old in rails:
  faces=f[((f>=start)&(f<start+k)).sum(axis=1)>=2].astype(int)
  ends=np.vstack([faces[:,[0,1]],faces[:,[1,2]],faces[:,[2,0]]])
  pairs=Counter(tuple(q) for q in ends)
  open_edges=[];winding=[]
  for j in range(start,start+k-1):
   l,r=pairs[(j,j+1)],pairs[(j+1,j)]
   if l+r!=2:open_edges.append((j,l,r))
   if l!=1 or r!=1:winding.append((j,l,r))
  out.append(dict(segments=k-1,open=len(open_edges),orientation=len(winding),preJoinGapMM=old))
 return out
if __name__=='__main__':
 import sys,json
 stage,dst=sys.argv[1:3]
 for i in list(map(int,sys.argv[3:]))or range(8,15):
  inf=report(i,stage)
  print(i,inf,flush=True)
  where=root.parent/'dev/road05'/dst/str(i)
  where.mkdir(exist_ok=True,parents=True)
  (where/'welded.json').write_text(json.dumps(inf,indent=2)+'\n')
