"""Signed fore/aft gap of the assembled DB5 lamp glasses.
Each triangle of one lens is clipped against projected triangles
of the other along the forward axis. A linear depth difference has
its minimum at one of the polygon vertices, including edge crossings.
Use after the GLB conversion, separately for master and race.
"""
import numpy as np,sys,json,hashlib
import shapely
from pathlib import Path
from db5_check import pieces,batches,decode
def film(points):
 xy=points[:,:,:2]
 A=np.concatenate([xy,np.ones_like(xy[:,:,:1])],axis=2)
 keep=np.abs(np.linalg.det(A))>1.e-5
 return shapely.polygons(xy[keep]),np.linalg.solve(A[keep],points[keep,:,-1,None])[...,0]
def compare(front,back):
 polygons,P=film(front);triangles,Q=film(back)
 a,b=shapely.STRtree(polygons).query(triangles,predicate='intersects')
 cut=shapely.intersection(triangles[a],polygons[b])
 positions,j=shapely.get_coordinates(cut,return_index=True)
 v=np.c_[positions,np.ones(len(j))]
 gap=np.sum(v*(Q[a[j]]-P[b[j]]),axis=1)
 area=shapely.area(cut).sum()
 coverage=area/shapely.area(triangles).sum()
 return dict(clearanceMM=round(float(gap.min()),3),farMM=round(float(gap.max()),3),
  fractionUnderCover=round(float(coverage),6),trianglePairs=len(a),depthSamples=int(len(j)))
def measure(path):
 layers={k:{}for k in [-1,1]}
 d,att=decode(path)
 for part,m,v,n,f in batches(d,att):
  if part!='Shell' or m!='Clear':continue
  for faces,z,y,x in pieces(v,f):
   if x.min()>500. or abs(z.mean())<484. or y.mean()<580.:continue
   side=int(np.sign(z.mean()))
   k='cover' if np.ptp(y)>190. else 'bulb'
   assert k not in layers[side]
   layers[side][k]=v[faces].astype('d')
 data=dict(sha256=hashlib.sha256(path.read_bytes()).hexdigest(),lamps=[
   dict(side=k,**compare(v['cover'],v['bulb']))for k,v in layers.items()])
 return data
if __name__=='__main__':
 data=measure(Path(sys.argv[1]))
 print(data['lamps'])
 if len(sys.argv)>2:Path(sys.argv[2]).write_text(json.dumps(data,indent=1)+'\n')
 assert all(x['clearanceMM']>=4. and x['fractionUnderCover']>.995 for x in data['lamps'])
