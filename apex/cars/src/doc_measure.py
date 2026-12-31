"""Project body-space features into the fixed film views of Doc Hudson.
Run from cars with the surveyed geometry in fit and the marked film coordinates.
"""
import numpy as np,sys,json
from pathlib import Path
from scipy.optimize import least_squares
from cage import move
R,U,F=np.eye(3);B=-F
def unit(v):return v/np.linalg.norm(v)
root=Path(__file__).resolve().parents[1]
read=lambda name:json.loads((root/name).read_text())
ctrl=np.asarray(read('align/match6.json')['ctrl'])
def aligned(v):
 v=np.asarray(v)
 return move(6,v,np.zeros(len(v),'i'),{},ctrl)
def project(v,lens):
 a,b,r=np.deg2rad(lens[:3]);d,k,u,v0=lens[3:7]
 x,y,z=np.asarray(v).T
 X=x*np.cos(a)+z*np.sin(a)
 Z=z*np.cos(a)-x*np.sin(a)
 Y=y-.85
 depth=1-(Z*np.cos(b)+Y*np.sin(b))/d
 X/=depth
 Y2=(Z*np.sin(b)-Y*np.cos(b))/depth
 return np.c_[u+k*(X*np.cos(r)-Y2*np.sin(r)),v0+k*(Y2*np.cos(r)+X*np.sin(r))]
def proj(v,lens):return project(aligned(v),lens)

def lens(ob,items,anchors,weights=None,loss='linear',deformed=False):
 items=np.array(items) if deformed else aligned(np.array(items));anchors=np.array(anchors)
 assert len(items)==len(anchors)
 start=np.r_[ob['pose'],1.,0.,0.]
 prior=np.asarray(weights or [.56,.8,.76,1.42])
 a,b,r,d=start[:4]
 uv=project(items,start)
 scale=np.linalg.norm(anchors-anchors.mean(0))/np.linalg.norm(uv-uv.mean(0))
 start[4:]=[scale,*(anchors.mean(0)-scale*uv.mean(0))]
 def residual(c):
  return np.r_[(project(items,c)-anchors).ravel(),(c[:4]-start[:4])*prior]
 result=least_squares(residual,start,bounds=([a-19,b-15,r-12,2.71,.33*scale,-5000,-3500],[a+19,b+15,r+12,24.,scale*1.95,5000,3500]),loss=loss,f_scale=3.)
 assert result.success
 return result.x


def bilateral(name,a):
 x,y,z=a
 return {name+side:[s*x,y,z] for side,s in zip('LR',[-1,1])}
def body():
 p={'apex':[0,1.477,.67],'join':[0,1.182,.871],'mirror':[.915,1.143,.548],'roof':[0,1.587,.05]}
 for name,a in [('lamp',[.742,.886,2.309]),('spear',[.759,1.077,2.081]),('glass',[.744,1.12,.654]),('handle',[1.012,.936,-.108])]:
  p.update(bilateral(name,a))
 p={k:v for k,v in zip(p,aligned(list(p.values())))}
 for name,a in [('hub',[.972,.34,1.658]),('ground',[.837,0.,1.658])]:p.update(bilateral(name,a))
 return p

def register(obs):
 model=body();result={}
 for k,o in obs.items():
  anchors=o['fit']
  x=np.array([model[j] for j in anchors])
  y=np.array(list(anchors.values()))+o['offset']
  cam=lens(o,x,y,weights=[1.48,1.55,1.4,1.27],loss='soft_l1',deformed=True)
  uv=project(x,cam)
  err=uv-y
  result[k]=dict(camera=cam.tolist(),median=float(np.median(np.linalg.norm(err,axis=1))),errors={n:list(np.round(e,2)) for n,e in zip(anchors,err)})
  if __name__=='__main__':print(k,np.round(cam,2).tolist(),round(result[k]['median'],2),np.round(err).astype(int).tolist())
 return result

# Fit samples on the original mouldings in survey.py, before Catmull-Clark
# smoothing, and corresponding construction points on the swept replacements.
# Project these into the same cameras in both states. This measures the part
# placement. Reflections, occlusion and the outline of the body remain separate.
points={
 'crest':([0,.858,2.469],[0,.868,2.478]),
 'foot':([.1225,.598,2.407],[.157,.646,2.441]),
 # Station at which the V meets the outer brow, before its buried return.
 'tip':([.066,.833,2.438],[.067,.828,2.439]),
 'bar':([0,.579,2.425],[0,.620,2.441]),
 'inset':([.792,.585,2.301],[.745,.63,2.332]),
 'arc':([0,.718,2.415],[0,.754,2.424]),
 'arch':([.597,.597,2.306],[.503,.644,2.359]),
 'mast':([0,1.226,2.136],[0,1.215,2.177]),
 'hornet':([1.023,.584,1.145],[1.039,.584,1.145]),
}
def metrics():
 obs=read('doc06.json');cams=read('doc06-camera.json')
 result={}
 for shot,o in obs.items():
  cam=cams[shot]['camera'];out={}
  for mark,xy in o['test'].items():
   key=mark.rstrip('LR')
   if key in points:pair=np.array(points[key])
   elif key=='chin':
    # Compare the same expression. Midpoint of the rounded front face.
    i=int(shot in ('head','dirt'))
    pair=np.array([[0,.541-(.078,.029)[i]-.075,2.456],[0,.579-(.057,.001)[i]-.071,2.455]])
   else:continue
   uv=proj(pair*[-1 if mark.endswith('L') else 1,1,1],cam)-o['offset']
   error=np.linalg.norm(uv-xy,axis=1)
   out[mark]=dict(target=xy,projected=uv.round(2).tolist(),errorPx=error.round(2).tolist())
  result[shot]=out
 return result
def score(views):
 rows=[]
 for mark in [*points,'chin']:
  a=np.array([pt['errorPx'] for s in views.values()for k,pt in s.items()if k.rstrip('LR')==mark])
  rows.append(dict(feature=mark,count=len(a),medianPx=np.median(a,axis=0).round(3).tolist(),nearer=int(np.sum(a[:,1]<a[:,0]))))
 return rows

if __name__=='__main__':
 obs=read('doc06.json')
 cams=register(obs)
 (root/'doc06-camera.json').write_text(json.dumps(cams,indent=1)+'\n')
 views=metrics()
 print(score(views))
