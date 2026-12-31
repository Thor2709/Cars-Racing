"""Use only camera anchors to project the blue P2 measurements onto the second car."""
from pathlib import Path
import json
import numpy as np
import p2_bundle as pb
from scipy.optimize import least_squares
here=Path(__file__).resolve().parent
docs=here.parent/'docs'
def inputs():
 text=(here/'p2-cross.txt').read_text()
 names,base,std,views=pb.load('p2-cross.txt')
 assert names==pb.names
 prev=json.loads((docs/'P2Bundle.json').read_text())
 xyz=np.array([prev['points'][k]['fittedMm'] for k in names])
 return names,xyz,views
def fit(xyz,v):
 def fun(q):
  err=pb.residual(xyz,v,pb.camera(v['initial'],q))
  return np.r_[q,err[v['aim']].reshape(-1)/2.7]
 best=least_squares(fun,np.zeros(7),loss='soft_l1',f_scale=1.8,max_nfev=150)
 assert best.success
 return pb.camera(v['initial'],best.x)
def check():
 names,xyz,views=inputs()
 pb.cx,pb.cy=750.,500.
 out={}
 misses=[];anchors=[]
 for k,v in views.items():
  cam=fit(xyz,v)
  residual=pb.residual(xyz,v,cam)
  error=np.linalg.norm(residual,axis=1)
  rows=[]
  for ix,side,aim,actual,res,e in zip(v['index'],v['signs'],v['aim'],v['actual'],residual,error):
   rows.append(dict(feature=('*' if side[1]!=v['near']else '')+names[ix],anchor=bool(aim),observed=actual.tolist(),projected=(actual+res).round(2).tolist(),errorPx=round(float(e),3)))
  m=error[~v['aim']]
  a=error[v['aim']]
  misses.extend(m);anchors.extend(a)
  out[k]=dict(camera=cam.round(5).tolist(),score=pb.stats(m),registration=pb.stats(a),marks=rows)
  print(k,np.round(cam,1),np.round([np.median(a),np.median(m)],2),[(r['feature'],round(r['errorPx'],1))for r in sorted(rows,key=lambda r:r['errorPx'])[-4:]])
 print('Anchors',pb.stats(anchors),'Held',pb.stats(misses))
 return dict(body='P2Bundle.json, fittedMm unchanged',reference='RoadReference06.json, p2cross',grid=[1500,1000],unit='px, radial image distance',caution='Different year, equipment and wheel setup. A six-point camera registration cannot resolve lens distortion, unseen features or geometric ambiguity. Pixel residuals include annotation error and camera bias.',registration=pb.stats(anchors),held=pb.stats(misses),views=out)
if __name__=='__main__':
 (docs/'P2Cross.json').write_text(json.dumps(check(),indent=1)+'\n')
