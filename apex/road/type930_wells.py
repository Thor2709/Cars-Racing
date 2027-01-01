"""Check exported liner clearance below the front luggage compartment.
Use the actual painted triangles. A positive result means below the skin
in the sampled part of the fender, not clearance for all steering angles.
"""
import json,sys,numpy as np
from audit import batches,decode
from pathlib import Path

def clearance(path):
 raw=list(batches(*decode(path)))
 field={}
 for node,name,v,n,f in raw:
  if node=='Shell'and name in ('Rubber','Pearl base and lacquer'):
   xyz=v[:,[2,1,0]]+[2068.,0.,0.]
   faces=xyz[f]
   mask=(faces[:,:,0].max(1)>610.)&(faces[:,:,0].min(1)<1280.)&(faces[:,:,1].max(1)>608.)
   field[name]=faces[mask]
 well=field['Rubber'];paint=field['Pearl base and lacquer']
 # Three vertices, three edge midpoints, the face centroid and a point
 # ten percent towards each corner. Include both sides independently.
 points=np.r_[np.eye(3),.5*(1.-np.eye(3)),np.ones((1,3))/3.,.3*np.ones((3,3))+.1*np.eye(3)]
 sample=np.unique((points@well).reshape(-1,3),axis=0)
 x,y,z=sample.T
 pts=sample[(x>=635.)&(x<=1255.)&(abs(z)>338.)&(abs(z)<716.)&(y>653.)]
 # Intersect vertical rays with a local bin of paint triangles. Keep
 # the highest layer if two different painted surfaces overlap.
 tags=lambda v:np.floor(v[:,[0,2]]/40.).astype(int)
 lo=tags(paint.min(1));hi=tags(paint.max(1))
 t=tags(pts);gaps=[];missing=0
 for cell in np.unique(t,axis=0):
  q=pts[np.all(t==cell,axis=1)]
  tri=paint[((lo<=cell)&(hi>=cell)).all(axis=1)]
  a,b,c=tri.transpose(1,0,2)
  dx,dz=(q[:,None,:]-a).transpose(2,0,1)[[0,2]]
  bx,by,bz=(b-a).T;cx,cy,cz=(c-a).T
  det=bx*cz-bz*cx
  inv=np.divide(1.,det,out=np.zeros_like(det),where=abs(det)>1.e-7)
  u=(dx*cz-dz*cx)*inv;v=(dz*bx-dx*bz)*inv
  ok=(inv!=0)&(u>=-1.e-6)&(v>=-1.e-6)&(u+v<1.000001)
  y=np.max(np.where(ok,a[:,1]+u*by+v*cy,-np.inf),axis=1,initial=-np.inf)
  missing+=int(sum(~np.isfinite(y)))
  gaps.extend((y-q[:,1])[np.isfinite(y)])
 assert len(gaps)>150
 return dict(sampled=len(gaps),noHit=missing,minimumGapMm=round(float(min(gaps)),3),throughSkin=int(np.sum(np.array(gaps)<0.)))
if __name__=='__main__':
 for p in sys.argv[1:]:
  print(p,clearance(Path(p)))
