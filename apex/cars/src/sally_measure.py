"""Project body-space features into the fixed film views of Sally.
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
ctrl=np.asarray(read('align/match5.json')['ctrl'])
def aligned(v):
 v=np.asarray(v)
 return move(5,v,np.zeros(len(v),'i'),{},ctrl)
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


# Calibration anchors on the 05 shape. Keep the edited wheels and details
# out of the fit throughout the comparison. All coordinates are pre-export.
def stations(key):
 if key in ['hero','pass','sweep']:
  s=1 if key=='hero' else -1
  q=[.88*s,.336,1.171];r=[.96*s,.357,-1.156]
  m=[.88*s,.986,.433];h=[.89*s,.796,-.466]
  return [q,q+U*.336,q-U*.336,r,r+U*.357,r-U*.357,[.691*s,.954,.416],[-.691*s,.954,.416],[0,1.484,-.077],m,h,[0,.818,1.801]]
 if key in ['trail','tail']:
  r=[-.96,.357,-1.156];q=[-.88,.336,1.171]
  return [r,r+U*.357,r-U*.357,q,q+U*.336,q-U*.336,[0,.4,-2.159],[.623,.672,-1.999],[-.623,.672,-1.999],[0,.98,-1.7],[0,1.484,-.074],[-.89,.98,.432]]
 return [[-.65,.779,1.711],[-.477,.696,1.866],[.65,.779,1.711],[.477,.696,1.866],[-.691,.954,.416],[.691,.954,.416],[0,.818,1.801],[0,1.484,-.077],[-.88,.986,.433],[.88,.986,.433],[-.75,.003,1.171],[.75,.003,1.171]]
def cameras(obs):
 result={}
 for k,item in obs.items():
  if k=='studio':
   c=np.array(read('angles06-camera.json')['5']['view'])
   c[4:]*=1500/960
   result[k]={'camera':c.tolist(),'use':'Published outline fit'}
   continue
  xyz=stations(k)
  uv=np.asarray(item['anchors'])+np.asarray(item['offset'])
  w=[3.,4.,5.,4.] if k in ['hero','talk','calm'] else [2.,3.,3.,2.]
  c=lens(item,xyz,uv,w,deformed=True)
  result[k]={'camera':c.tolist(),'anchorMeanPx':round(np.linalg.norm(project(xyz,c)-uv,axis=1).mean(),3)}
 return result
if __name__=='__main__':
 obs=read('sally06.json')
 views=cameras(obs)
 (root/'sally06-camera.json').write_text(json.dumps(views,indent=1)+'\n')
 for key,x in views.items():
  c=x['camera'];q=obs[key];s=1 if key=='hero' else -1
  print(key,np.round(c,2), x.get('anchorMeanPx',''))
  if 'wheel' in q:
   print('   face, top, bottom',np.rint(project([[.88*s,.336,1.171],[.88*s,.58,1.171],[.88*s,.091,1.171]],c)-q['offset']).astype(int).tolist(), q['wheel'])
  if 'marker' in q:print('   marker',np.rint(proj([[s*.876,.59,z]for z in [1.518,1.617]],c)-q['offset']).astype(int).tolist(),q['marker'])
