"""Visibility of each physical inlay, measured from its surface normal.
Compare a projection of the free-standing metal/enamel face with that same
face and camera in the complete GLB, counting occlusion by the body or trim.
"""
from leaks import *
from forms import unit
from closeup import aimed
def inspect(i,stage,size=710):
 b=Forms(i)
 doc,att=decode(root/stage/f'{i}.glb')
 targets=doc['asset']['extras']['inlays']
 points=[];tri=[];lens={};metadata={};offset=0
 for node,mat,v,n,f in batches(doc,att):
  points.append(v*[-.001,.001,-.001])
  t=np.c_[f.astype(int)+offset,np.ones(len(f),int)]
  for j,badge in enumerate(targets):
   if badge['part']!=node or badge['material']!=mat:continue
   lo=badge['first'];hi=lo+badge['count']
   pick=((f>=lo)&(f<hi)).sum(1)
   assert not np.any((pick==1)|(pick==2))
   t[pick==3,3]=j+2
   normal=unit(n[lo:hi].mean(0)*[-1.,1.,-1.])
   yaw=np.rad2deg(np.arctan2(-normal[0],normal[2]))
   pitch=np.rad2deg(np.arcsin(normal[1]))
   V=v[lo:hi]
   c=(V.min(0)+V.max(0))*.5
   width=max(np.ptp(V,axis=0).max()*1.35,badge['widthMM']*1.39,badge['heightMM']*2.)
   lens[j]=aimed(b,c[2]+b.axis,c[1],c[0],width,yaw,pitch)
   metadata[j]=dict(badge=badge['tag'],center=np.round(c,2).tolist(),normal=np.round(normal,4).tolist(),azimuth=round(yaw,2),pitch=round(pitch,2))
  offset+=len(v)
  tri.append(t)
 v=np.ascontiguousarray(np.vstack(points),'f');t=np.ascontiguousarray(np.vstack(tri),'u4')
 scene=project_mesh(v,t)
 results=[]
 for j in range(len(targets)):
  only=project_mesh(v,t[t[:,3]==j+2])
  base=int((only(lens[j],size)==j+2).sum())
  count=int((scene(lens[j],size)==j+2).sum())
  assert base>100,(i,j,base)
  note=dict(**metadata[j],visible=count,free=base,coveredPercent=round(100*(1-count/base),3))
  if i==9 and targets[j]['tag']=='script':
   # The intercooler spoiler physically covers a steep overhead ray.
   # Also inspect a rear observer below the wing.
   z,y,x=metadata[j]['center']
   rear=aimed(b,x+b.axis,y,z,340.,180.,22.)
   face=int((only(rear,size)==j+2).sum())
   seen=int((scene(rear,size)==j+2).sum())
   note['rear22Degrees']=dict(visible=seen,free=face,coveredPercent=round(100*(1-seen/face),3))
  results.append(note)
 return results
if __name__=='__main__':
 stage,label=sys.argv[1:3]
 for i in list(map(int,sys.argv[3:]))or range(8,15):
  rows=inspect(i,stage)
  folder=root.parent/'dev/road05'/label/str(i)
  folder.mkdir(exist_ok=True,parents=True)
  (folder/'inlay-visibility.json').write_text(json.dumps(rows,indent=1)+'\n')
  print(i,len(rows),[(k['badge'],k['center'],k['coveredPercent'])for k in rows if k['coveredPercent']>.05],flush=True)
