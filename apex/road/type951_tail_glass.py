"""Separate check of how much rear glass is visible over the rubber wing.
Retain the full, unoccluded silhouette in the primary measurements."""
import json,sys,ctypes,cv2,numpy as np
from pathlib import Path
from match import lib,project
from type951_tail_check import decode,batches,root,readmesh,mask,nearest,shape,read,observed
def render(obj,lens,size,ss):
 # Use reciprocal depth on the *projected* triangle. Linear camera
 # distance would interpolate incorrectly across foreshortened glass.
 az,el=np.deg2rad(lens[:2])
 x,y,z=obj.p.T
 along=(z*np.cos(az)-x*np.sin(az))*np.cos(el)+(y-.85)*np.sin(el)
 v=np.c_[project(obj.p,lens)*ss,1./(lens[3]-along)]
 f=np.ascontiguousarray(v[obj.f],'d')
 w,h=[n*ss for n in size]
 depth=np.zeros((h,w),'f')
 lib.scan(ctypes.c_void_p(f.ctypes.data),len(f),ctypes.c_void_p(depth.ctypes.data),w,h)
 return depth
def inspect(src,dst,ss=2):
 d,unpack=decode(src)
 vals=[]
 for name,m,v,n,f in batches(d,unpack):
  if name!='Shell' or m not in ('Rubber','Pearl base and lacquer','Gloss'):continue
  z,y,x=v[f].mean(1).T
  vals.append((v,f[(x>795.)&(y>815.)]))
 panel=shape(vals)
 glass=readmesh(src)[1]['glass']
 samples=[]
 cameras=read(root.parent/'docs/Type951TailCameras.json')['views']
 for k,curves in observed.items():
  if 'glass' not in curves:continue
  pose=cameras[k];wh=pose['size'];lens=pose['lens']
  target=mask(curves['glass'],wh,ss)
  screen=render(glass,lens,wh,ss)
  body=render(panel,lens,wh,ss)
  seen=np.uint8(screen>body)
  # The glass behind the wiper is part of the clear opening. Close
  # internal holes and bridge gaps smaller than the arm.
  kernel=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(ss*12+1,ss*12+1))
  seen=cv2.morphologyEx(seen,cv2.MORPH_CLOSE,kernel)
  loop=max(cv2.findContours(seen,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0],key=cv2.contourArea)
  seen[:]=0;cv2.fillPoly(seen,[loop],1)
  out=nearest(target,seen,ss)
  samples.append(dict(view=k,**out,hidden=round(float(1.-seen.sum()/max(1,(screen>0).sum())),5)))
  print(k,out['mean'],out['edgeOffset'],flush=True)
 data=dict(mean=round(float(np.mean([row['mean']for row in samples])),4),traces=samples)
 dst.write_text(json.dumps(data,indent=1)+'\n')
 print('visible aperture',data['mean'])
if __name__=='__main__':inspect(Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve())
