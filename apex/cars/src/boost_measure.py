"""Project body-space features into three frozen rear images of Boost.
Re-evaluation needs only the marked points and saved poses.
"""
import numpy as np,sys,json
from pathlib import Path
from scipy.optimize import least_squares
from cage import move
R,U,F=np.eye(3);B=-F
def unit(v):return v/np.linalg.norm(v)
root=Path(__file__).resolve().parents[1]
read=lambda name:json.loads((root/name).read_text())
ctrl=np.asarray(read('align/match0.json')['ctrl'])
def aligned(v):
 v=np.asarray(v)
 return move(0,v,np.zeros(len(v),'i'),{},ctrl)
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
def plate():
 return np.array([[s*.152,.62+j*.0715,-1.522]for s,j in [(1,1),(-1,1),(-1,-1),(1,-1)]])
def fit_plate(ob):
 # Four corners, with weak physical priors. Observe the three lamps
 # and light guide only after the pose is fixed.
 object_pts=aligned(plate());pts=np.array(ob['plate'])
 guess=np.r_[ob['pose'],1.,0,0]
 uv=project(object_pts,guess)
 scale=np.linalg.norm(pts-pts.mean(0))/np.linalg.norm(uv-uv.mean(0))
 guess[4:]=[scale,*(pts.mean(0)-scale*uv.mean(0))]
 def residual(c):
  return np.r_[(project(object_pts,c)-pts).ravel(),(c[:4]-guess[:4])*[.37,.38,.4,1.7]]
 a,b,r,d=guess[:4]
 fit=least_squares(residual,guess,bounds=([a-12,b-12,r-15,4.,.45*scale,-4000,-4000],[a+12,b+12,r+15,14.,1.8*scale,4000,4000]))
 assert fit.success
 return fit.x
def bottle(s):
 p=np.array([s*.2,1.103,-.65])
 q=np.array([s*.504,.924,-1.19]) if s else np.array([.018,.986,-1.395])
 a=unit(q-p);x=unit(np.cross(U,a));y=np.cross(a,x)
 r=.135 if s else .171
 return p,q,x,y,r
def tank_marks(s,along=.498,twist=0):
 p,q,x,y,r=bottle(s)
 return np.array([p,q,(1-along)*p+along*q+r*(y*np.cos(twist)-x*np.sin(twist)),q+x*r*.976,q+y*r*.976])
def fit_tanks(ob):
 arrays=np.asarray([aligned(tank_marks(s))for s in [1,0,-1]])
 ends=np.array(ob['caps']);top=np.array(ob['start'])
 arcs=[np.array(ob[k+'Arc'])for k in ('near','centre','far')]
 guess=np.r_[ob['pose'],1.,0.,0.]
 pts=arrays[:,:2].reshape(-1,3)
 uv=project(pts,guess);dst=np.stack([top,ends],1).reshape(-1,2)
 scale=np.linalg.norm(dst-dst.mean(0))/np.linalg.norm(uv-uv.mean(0))
 guess[4:]=[scale,*(dst.mean(0)-scale*uv.mean(0))]
 def res(c):
  raw=project(arrays.reshape(-1,3),c).reshape(3,-1,2)
  out=[((raw[:,0]-top)/43).ravel(),((raw[:,1]-ends)/19).ravel()]
  for cloud,arc in zip(raw,arcs):
   Q=cloud[3:]-cloud[1]
   u=(arc-cloud[1])@np.linalg.pinv(Q)
   out.append((np.linalg.norm(u,axis=1)-1.)*4.86)
  return np.r_[np.concatenate(out),(c[:4]-guess[:4])*[.163,.166,.138,.29]]
 fit=least_squares(res,guess,bounds=([205,1,-28,4.,scale*.39,-3000,-2500],[256,52,27,20.,scale*1.8,2200,3000]),loss='soft_l1',f_scale=1.4)
 assert fit.success
 return fit.x
def lamps(high=False):
 def point(x,y):return [-x,y,-1.561+(x-.37)*.14+(y-.692)*.112]
 p=[point(x,y)for x,y in [(.413,.686),(.509,.733),(.638,.716)]]
 if not high:p.append([.413,.686,p[0][2]])
 p.append(point(.511,.671))
 if not high:p.append([.511,.671,p[-1][2]])
 return np.asarray(p)
def solve(write=False):
 obs=read('boost06.json')
 result={}
 for i,ob in enumerate(obs['sides']):
  c=fit_plate(ob)
  print('pose',c.round(3),flush=True)
  print('plate',np.round(proj(plate(),c),1).tolist())
  print('lamps',proj(lamps(i),c).round(2).tolist())
  print('lip',proj([[-.257,.527,-1.517],[-.15,.515,-1.517],[.253,.516,-1.517],[.65,.165,-1.947]],c).round(2).tolist())
  result[ob['ref']]=c.tolist()
 ob=obs['bottles'];c=fit_tanks(ob)
 print('bottle',c.round(4))
 for s in [1,0,-1]:print(s,proj(tank_marks(s),c).round(1).tolist())
 result[ob['ref']]=c.tolist()
 if write:(root/'boost06-camera.json').write_text(json.dumps(result,indent=1)+'\n')
 return result
if __name__=='__main__':solve('--save' in sys.argv)
