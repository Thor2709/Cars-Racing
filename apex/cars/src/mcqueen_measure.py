"""Project body-space features into the fixed film views of Lightning McQueen.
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
ctrl=np.asarray(read('align/match4.json')['ctrl'])
def aligned(v):
 v=np.asarray(v)
 return move(4,v,np.zeros(len(v),'i'),{},ctrl)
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


tail=np.array([[.636,1.599,-2.35],[0,1.572,-2.333],[-.636,1.599,-2.35],[1.061,.822,-1.796],[-1.061,.822,-1.796],[.853,.003,-1.253],[-.853,.003,-1.253],[.914,.907,-2.259],[-.914,.907,-2.259]])
front=np.array([-1.046,.44,1.384]);back=np.array([-1.054,.451,-1.253])
def cameras(obs):
 result={}
 for key,ob in obs.items():
  target=np.array(ob['anchors'])+ob['offset']
  if key=='smile':
   control=np.vstack([aligned([[s*x,h,z]for s,x,h,z in [(-1,.757,.954,1.875),(-1,.344,.86,2.086),(1,.344,.86,2.086),(1,.757,.954,1.875)]]),[[-.73,1.011,.675],[.73,1.011,.675],[-.845,.002,1.384],[.845,.002,1.384],[0,1.528,-.067]]])
   w=[4.,5.,6.,5.]
  elif key in ['hauler','garage']:
   control=[*aligned([[s*x,h,z]for s,x,h,z in [(-1,.757,.954,1.875),(-1,.344,.86,2.086),(1,.344,.86,2.086),(1,.757,.954,1.875)]]),[-.73,1.011,.675],[.73,1.011,.675],[0,1.528,-.067]]
   if key=='hauler':
    q=front*[-1,1,1]
    control.extend([q,q+.44*U,q-.44*U])
   w=[6.,8.,8.,18.]
  elif key=='graphic':
   q=front*[-1,1,1];p=back*[-1,1,1]
   control=[q,q+.44*U,q-.44*U,p,p+.45*U,p-.45*U,[.819,1.036,.394],tail[7],tail[8],[0,1.55,-.067]]
   w=[4.,10.,9.,5.]
  elif key=='stage':
   control=[front,front+U*.44,front-U*.44,back,back+U*.45,back-U*.45,[-.786,1.584,-2.339],[0,1.528,-.067],[-.22,.445,2.354],[-.732,1.01,.675]]
   w=[2.,3.,5.,3.]
  elif key=='pits':
   q=front*[-1,1,1]
   control=[q,q+.44*U,q-.44*U,[.73,1.011,.675],[-.66,1.011,.675],[.54,1.487,-.032],[0,.485,2.34],[1.017,.284,.472]]
   w=[4.,4.,5.,6.]
  else:
   control=tail[3:]
   target=target[3:]
   w=[10.,74.,20.,13.]
  c=lens(ob,control,target,w,deformed=True)
  delta=project(control,c)-target
  result[key]={'camera':c.tolist(),'anchorMeanPx':round(np.linalg.norm(delta,axis=1).mean(),3)}
 return result
if __name__=='__main__':
 obs=read('mcqueen06.json')
 views=cameras(obs)
 (root/'mcqueen06-camera.json').write_text(json.dumps(views,indent=1)+'\n')
 for key,x in views.items():
  c=x['camera']
  print(key,np.round(c,2), x.get('anchorMeanPx',''))
  if 'studs' in obs[key]:
   print('   stay',np.rint(proj([[k*.327,1.436,-2.35]for k in [2,1,0,-1,-2]],c)-obs[key]['offset']).astype(int).tolist())
   print('   lens',np.rint(project([[.501,1.024,-2.254],[-.501,1.024,-2.254]],c)-obs[key]['offset']).astype(int).tolist())
