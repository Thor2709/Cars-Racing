"""Calibrate to the outer violet circles and pin the front and back cyan
centres. Independent of the smaller pair whose positions are under test.
Run from cars using the private observations prepared for the 06 study.
The public file contains measurements and lens parameters only.
"""
import json,numpy as np,cv2
from scipy.optimize import least_squares
from pathlib import Path
from dj_layout import *
root=Path(__file__).resolve().parents[1]
out=root.parent/'dev/film06/dj'
read=lambda p:json.loads(p.read_text())
from cage import move
ctrl=np.array(read(root/'align/match1.json')['ctrl'])
def aligned(p):
 return move(1,np.asarray(p),np.zeros(len(p),'i'),{},ctrl)
def proj(p,c):
 p=aligned(p)
 a,b,r=np.deg2rad(c[:3]);d,k,u,v=c[3:7]
 x,y,z=np.asarray(p).T
 X=x*np.cos(a)+z*np.sin(a);Z=z*np.cos(a)-x*np.sin(a);Y=y-.85
 w=1-(Z*np.cos(b)+Y*np.sin(b))/d
 V=Z*np.sin(b)-Y*np.cos(b)
 return np.c_[u+k*(X*np.cos(r)-V*np.sin(r))/w,v+k*(X*np.sin(r)+V*np.cos(r))/w]
def circle(samples,cent,r):
 y,x=np.where(samples)
 points=np.stack([x,y],1)
 delta=points-cent
 # Separate the outer stripes, rejecting violet spill on the two neighbours.
 ds=np.linalg.norm(delta,axis=1)
 keep=(ds>.50*r)&(ds<1.37*r)
 p=points[keep]
 # Fit the radial mid-line instead of the extent of the bloom.
 ring=[]
 for phi in np.linspace(-np.pi,np.pi,64,endpoint=False):
  ray=np.array([np.cos(phi),np.sin(phi)])
  vx=delta[keep]@ray
  vy=np.abs(delta[keep]@[-ray[1],ray[0]])
  ok=(vy<max(1.45,.056*r))&(vx>0)
  if ok.sum()<max(2,.006*r*r):continue
  radius=np.median(vx[ok]);ring.append(cent+radius*ray)
 return np.array(ring)
def side_camera(ob):
 im=cv2.imread(str(out.parent/'library'/ob['ref']))
 assert list(im.shape[1::-1])==ob['size']
 h,s,v=cv2.split(cv2.cvtColor(im,cv2.COLOR_BGR2HSV))
 violet=(h>=126)&(h<=161)&(s>128)&(v>159)
 points=np.float64(ob['points']);dst=points[[0,3]]
 width=np.linalg.norm(dst[1]-dst[0])
 rho=width*.232
 rings=[circle(violet,cent,rho)for cent in dst]
 basis=[side(1)[i]for i in (0,3)]
 pos=np.array(list(map(pivot,basis)))
 def camera(t):
  a,b,d=t
  c=np.array([a,b,0.,d,1.,0.,0.])
  uv=proj(pos,c);v0=uv[1]-uv[0];v1=dst[1]-dst[0]
  factor=complex(*v1)/complex(*v0)
  c[2]=np.angle(factor,deg=True);c[4]=abs(factor)
  c[5:]=dst.mean(0)-proj(pos,c).mean(0)
  return c
 def error(t):
  cam=camera(t)
  err=[]
  for (p,n,r,_),curve in zip(basis,rings):
   x=normal(np.cross(U,n));y=np.cross(n,x)
   q=p+.083*r*n
   centre,dx,dy=proj(np.array([q,q+x*r*.841,q+y*r*.841]),cam)
   delta=curve-centre;axes=np.array([dx-centre,dy-centre])
   normalized=delta@np.linalg.inv(axes)
   err.extend((np.linalg.norm(normalized,axis=1)-1.)*16)
  return np.r_[err,(t[0]-ob['az'])*.32,(t[1]-ob['el'])*.34,(t[2]-ob['dist'])*.56]
 seed=[ob['az'],ob['el'],ob['dist']]
 fit=least_squares(error,seed,bounds=([seed[0]-14,-15.,3.9],[seed[0]+14,12.,19.]),loss='soft_l1',f_scale=1.1)
 cam=camera(fit.x)
 assert fit.success and np.max(abs(proj(pos,cam)-dst))<.0001
 return dict(camera=cam.tolist(),ringSamples=[len(q)for q in rings],radialFit=np.round(np.percentile(np.abs(error(fit.x)[:-3])/16,[50,90]),5).tolist())
def tail_camera(ob):
 p=rear_points(False)[:12];v=np.float64(ob['marks'])[:12]
 w=np.linalg.norm(v[1]-v[0])
 seed=np.float64([ob['az'],ob['el'],ob['roll'],ob['dist'],w/1.6,*v[:2].mean(0)])
 def error(c):
  z=(proj(p,c)-v)*180/w
  z[:2]*=1.55
  return np.r_[z.ravel(),(c[:4]-seed[:4])*[.125,.155,.12,.32]]
 fit=least_squares(error,seed,bounds=([seed[0]-23,seed[1]-18,-22,4.,.33*seed[4],0,0],[seed[0]+23,seed[1]+18,22,22.,2.5*seed[4],*ob['size']]),loss='soft_l1',f_scale=2.2)
 assert fit.success
 return dict(camera=fit.x.tolist(),meanFitPx=round(float(np.mean(np.linalg.norm(proj(p,fit.x)-v,axis=1))),4))
def check(ob,cam,new,tail=False):
 if tail:
  pts=rear_points(new);target=ob['marks'];idx=list(range(12,20))
 else:
  pts=list(map(pivot,side(1,new)));target=ob['points'];idx=[1,2]
 pred=proj(pts,cam);delta=pred-target
 return dict(predicted=np.round(pred,4).tolist(),delta=np.round(delta,4).tolist(),errorPx=np.round(np.linalg.norm(delta,axis=1),5).tolist(),checkPoints=idx,meanPx=round(float(np.mean(np.linalg.norm(delta[idx],axis=1))),5))
def evaluate(refit):
 d=read(root/'dj06.json')
 path=root/'dj06-camera.json'
 cams={}if refit else read(path)
 result=[]
 for field in ('side','rear'):
  for ob in d[field]:
   ref=ob['ref']
   if refit:cams[ref]=(side_camera if field=='side'else tail_camera)(ob)
   c=cams[ref]['camera']
   data=dict(ref=ref,bank=field)
   for stage,val in [('live',False),('proposed',True)]:data[stage]=check(ob,c,val,field=='rear')
   result.append(data)
   print(ref,np.round(c,2),[data[k]['meanPx']for k in ('live','proposed')],flush=True)
   print(np.array(data['live']['delta'])[[1,2]if field=='side'else list(range(12,20))].round(2).tolist())
 if refit:path.write_text(json.dumps(cams,indent=1)+'\n')
 report=dict(note='Local camera measurements in source pixels. Outer cyan centres and radial violet samples fix the side poses. The two smaller speaker centres are excluded from the camera fit. Each rear calibration uses the orange indicators and ten upper units. Reference frames and artwork include bloom, steering, artistic distortion and asymmetric shadows. These are comparative design checks.',observations=result)
 return report
if __name__=='__main__':
 import sys
 report=evaluate('--fit'in sys.argv)
 path=root.parent/('docs/DJMeasurement.json'if '--save'in sys.argv else 'dev/film06/dj/trial.json')
 path.write_text(json.dumps(report,indent=1)+'\n')
