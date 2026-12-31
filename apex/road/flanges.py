"""Recess backing with the same rim nodes as the folded sides.

The liner grid must not introduce a new point on a curved return. Start with a
triangular lattice inside the actual panel. Verify the complete perimeter,
area and maximum interior edge length. For narrow or re-entrant shapes that
would breach these checks, bisect both triangles of each long internal edge
of a constrained triangulation. The rim always reuses exact wall positions.
"""
from forms import np,unit,dot
from collections import defaultdict
import heapq,shapely

def lattice(loop,poly,step):
 from scipy.spatial import Delaunay,QhullError
 from scipy.spatial.distance import cdist
 n=len(loop)-1
 x,y,r,t=poly.bounds
 distance=step*.64
 h=distance*3**.5/2
 ys=np.arange(y+.42*h,t,h)
 xs=np.arange(x,r,distance)
 X,Y=np.meshgrid(xs,ys)
 X[::2,:]+=.5*distance
 shapely.prepare(poly)
 mask=shapely.contains_xy(poly,X,Y)
 fill=np.c_[X[mask],Y[mask]]
 # Protect each edge by its diameter disc. A new point cannot replace
 # the intended connection across a long straight piece of the rim.
 if len(fill):
  centres=.5*(loop[1:]+loop[:-1])
  rad2=.25*np.sum(np.diff(loop,axis=0)**2,axis=1)
  fill=fill[np.all(cdist(fill,centres,'sqeuclidean')>rad2+(.23*distance)**2,axis=1)]
 pts=np.vstack([loop[:-1],fill])
 for iteration in range(6):
  try:tri=Delaunay(pts).simplices
  except QhullError:return
  tri=tri[shapely.contains_xy(poly,*pts[tri].mean(1).T)]
  if len(tri)!=2*len(pts)-2-n:return
  edges=np.sort(tri[:,[0,1,1,2,2,0]].reshape(-1,2),axis=1)
  e,c=np.unique(edges,axis=0,return_counts=True)
  border=e[c==1]
  if c.max()>2 or len(border)!=n or not np.array_equal(border[1],[0,n-1]):return
  if not np.array_equal(border[0],[0,1]) or np.any(np.diff(border[2:],axis=1)!=1) or border[-1,1]!=n-1:return
  area=pts[tri[:,1:]]-pts[tri[:,:1]]
  det=area[:,0,0]*area[:,1,1]-area[:,0,1]*area[:,1,0]
  if (det<=0).any() or abs(.5*det.sum()-poly.area)>1e-5:return
  lengths=np.sum((pts[e[:,0]]-pts[e[:,1]])**2,axis=1)
  long=e[(lengths>step**2)&(c==2)]
  if not len(long):return pts,tri
  extra=pts[long].mean(1)
  if not np.all(shapely.contains_xy(poly,*extra.T)):return
  pts=np.vstack([pts,extra])

def triangulate(loop,step):
 assert np.array_equal(loop[0],loop[-1])
 poly=shapely.Polygon(loop)
 assert poly.is_valid and not poly.is_empty
 grid=lattice(loop,poly,step)
 if grid is not None:return grid
 tris=shapely.get_parts(shapely.constrained_delaunay_triangles(poly))
 coords=loop[:-1].tolist()
 lookup={tuple(p):j for j,p in enumerate(coords)}
 assert len(lookup)==len(coords)
 idx=np.array([lookup[tuple(k)] for k in shapely.get_coordinates(tris)],int).reshape(-1,4)[:,:3]
 assert len(idx)==len(coords)-2
 # Choosing at least the longest perimeter edge guarantees termination
 # even for slender pockets with a coarse contour on an almost flat face.
 step=max(step,np.linalg.norm(np.diff(loop,axis=0),axis=1).max()+1e-6)
 track=defaultdict(set);queue=[]
 def edit(a,b,c,insert):
  for u,v,w in ((a,b,c),(b,c,a),(c,a,b)):
   if u>v:u,v=v,u
   incident=track[(u,v)]
   if not insert:
    incident.remove(w)
    if not incident:del track[u,v]
   else:
    incident.add(w)
    if len(incident)==2:
     x,y=coords[u];a1,b1=coords[v]
     d=(x-a1)**2+(y-b1)**2
     if d>step*step:heapq.heappush(queue,(-d,u,v))
 for a,b,c in idx.tolist():edit(a,b,c,True)
 while queue:
  dist,i,j=heapq.heappop(queue)
  adj=track.get((i,j))
  if not adj or len(adj)<2:continue
  assert len(adj)==2 and len(coords)<900000
  x,y=coords[i];a,b=coords[j]
  k=len(coords)
  coords.append([.5*(x+a),.5*(y+b)])
  for w in sorted(adj):
   edit(i,j,w,False)
   edit(i,k,w,True);edit(k,j,w,True)
 faces=[];boundary=0
 for (i,j),opposite in track.items():
  assert 1<=len(opposite)<=2
  if len(opposite)==1:
   assert j-i==1 or (i==0 and j==len(loop)-2)
   boundary+=1
  for k in sorted(opposite):
   if j<k:faces.append([i,j,k])
 assert boundary==len(loop)-1
 assert len(faces)==2*len(coords)-2-boundary
 return np.asarray(coords),np.asarray(faces,int)

def backing(b,material,contour,floor,point,axis,step):
 uv,ix=triangulate(contour,step)
 x,y=uv.T
 v=point(x,y)
 v[:len(floor)-1]=floor[:-1]
 # Smooth normals from the same continuous patch as the stamp.
 h=.116
 a=point(x+h,y)-point(x-h,y)
 c=point(x,y+h)-point(x,y-h)
 n=unit(np.cross(a,c))
 if dot(n,axis).sum()<0:n=-n
 g=uv[ix]
 tangent=g[:,1]-g[:,0];q=g[:,2]-g[:,0]
 orientation=tangent[:,0]*q[:,1]-tangent[:,1]*q[:,0]
 winding=1. if dot(np.cross(a,c),n).sum()>0 else -1.
 ix[orientation*winding<0]=ix[orientation*winding<0,::-1]
 b.add(material,v,n,ix)

