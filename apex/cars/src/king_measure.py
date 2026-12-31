"""Project body-space features into the fixed film views of The King.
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
ctrl=np.asarray(read('align/match7.json')['ctrl'])
def aligned(v):
 v=np.asarray(v)
 return move(7,v,np.zeros(len(v),'i'),{},ctrl)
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
 result=least_squares(residual,start,bounds=([a-19,b-15,r-12,2.27,.33*scale,-5000,-3500],[a+19,b+15,r+12,24.,scale*1.95,5000,3500]),loss=loss,f_scale=3.)
 assert result.success
 return result.x


def bilateral(name,a):
 x,y,z=a
 return {name+side:[s*x,y,z] for side,s in zip('LR',[-1,1])}
def body():
 p={'roof':[0,1.401,-.05],'join':[.018,.936,.655],'spine':[.018,.589,2.459],'lip':[.018,.282,2.401],'sill':[0,.727,-2.429],'peak':[0,2.02,-2.317],'belt':[0,1.071,-2.319],'top':[0,1.32,.253],'rear':[0,1.361,-.901]}
 for name,a in [('glass',[.718,.952,.475]),('visor',[.613,1.289,.253]),('wing',[.734,2.013,-2.349]),('foot',[.916,1.105,-1.862]),('hood',[.644,.846,2.021]),('cowl',[.639,.941,.839]),('back',[.766,.964,-.946]),('nose',[1.043,.677,1.902]),('tail',[.943,.777,-2.377]),('shoulder',[1.035,1.046,-2.26]),('cap',[.954,.867,-.355]),('post',[.734,.978,-.341]),('deck',[.789,1.089,-1.625]),('side',[1.004,.594,-.359]),('rock',[.923,.281,-.298]),('corner',[1.015,.712,.735]),('lower',[.935,.271,.686]),('front',[.931,.893,.735]),('well',[1.087,.796,-1.244]),('tip',[1.031,.38,-1.821]),('flare',[1.043,.799,1.361])]:
  p.update(bilateral(name,a))
 p={k:v for k,v in zip(p,aligned(list(p.values())))}
 hubs={1:[-.846,.376,-1.225],2:[-.779,.368,1.346],3:[.843,.375,-1.238],4:[.824,.377,1.33]}
 for j,v in hubs.items():
  s,t,z=v;sign=np.sign(s)
  face=s+sign*.18
  key=('aft' if z<0 else 'hub')
  for name,xyz in [('',[face,t,z]),('base',[s,0,z]),('top',[s,2*t,z]),('toe',[face,t,z+t]),('heel',[face,t,z-t])]:
   p[key+name+('L' if sign<0 else 'R')]=move(7,np.array([xyz]),np.array([j]),hubs,ctrl)[0]
 return p

def register(obs):
 model=body();result={}
 for k,o in obs.items():
  anchors=o['fit']
  x=np.array([model[j] for j in anchors])
  y=np.array(list(anchors.values()))+o['offset']
  cam=lens(o,x,y,weights=([1.3,2.6,2.5,4.3] if k not in ['door','over'] else [5.2,8,7,6]),loss='soft_l1',deformed=True)
  uv=project(x,cam)
  err=uv-y
  result[k]=dict(camera=cam.tolist(),median=float(np.median(np.linalg.norm(err,axis=1))),errors={n:list(np.round(e,2)) for n,e in zip(anchors,err)})
  if __name__=='__main__':print(k,np.round(cam,2).tolist(),round(result[k]['median'],2))
 return result


if __name__=='__main__':
 obs=read('king06.json')
 cams=register(obs)
 (root/'king06-camera.json').write_text(json.dumps(cams,indent=1)+'\n')
