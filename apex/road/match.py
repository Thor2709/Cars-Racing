"""Inverse perspective camera fit to one annotated non-profile photo per car.
All distances internal to this script are m or image pixels. Camera residuals are
in-sample diagnostics, not measurements of a real body shell. Fit once, then
freeze all seven parameters when comparing to the original surface model.
"""
from audit import *
from scipy.spatial import cKDTree, ConvexHull
from scipy.optimize import least_squares
import ctypes,cv2
from PIL import Image
cv2.setNumThreads(1)
observations=json.loads((root/'observations.json').read_text())
lib=ctypes.CDLL(str(root.parent/'cars/tmp/scan.so'))
class Shape:
 def __init__(self,i,stage,hidden=()):
  self.b=Trace(i)
  d,att=decode(root/stage/f'{i}.glb')
  vv=[];tt=[];offset=0
  for nd,m,v,n,f in batches(d,att):
   if nd in hidden:continue
   vv.append(v)
   tt.append(f.astype('int32')+offset)
   offset+=len(v)
  self.p=np.vstack(vv)*np.array([-.001,.001,-.001])
  self.f=np.vstack(tt)
  self.fit=self.p[::5]
 def centres(self,Y):
  b=self.b
  fac=np.sign(Y)
  if abs(Y)>90:fac=np.sign(np.sin(np.deg2rad(Y)))
  # Visible centre cap, not the centre of the contact patch.
  w=np.asarray(b.spec['dimensions'][5:])*.5
  setback=[13,44,-21,14,26,17,16][b.slot-8]
  x=-fac*(w+.455*b.tyres[:,0]-setback+6)
  y=b.rad
  z=b.axis-np.array([b.fa,b.ra])
  return np.column_stack([x,y,z])*.001
def project(v,c):
 A,B,R=np.deg2rad(c[:3]);D,s,u,v0=c[3:7]
 x,y,z=v.T;X=x*np.cos(A)+z*np.sin(A);Z=z*np.cos(A)-x*np.sin(A);Y=y-.85
 d=1-(Z*np.cos(B)+Y*np.sin(B))/D
 a=X/d;b=(Z*np.sin(B)-Y*np.cos(B))/d
 if len(c)==9:
  # Aim relative to the actual photo centre, not a shift after projection.
  u,v0=c[7]+(u-c[7])/d,c[8]+(v0-c[8])/d
 return np.c_[u+s*(a*np.cos(R)-b*np.sin(R)),v0+s*(a*np.sin(R)+b*np.cos(R))]
def texture(shape,c,HW,ss=1):
 clip=np.zeros((HW[0]*ss,HW[1]*ss),np.float32)
 v2=project(shape.p,c)*ss
 v3=np.c_[v2,np.ones(len(v2))]
 f=np.ascontiguousarray(v3[shape.f],np.float64)
 lib.scan(ctypes.c_void_p(f.ctypes.data),len(f),ctypes.c_void_p(clip.ctypes.data),int(clip.shape[1]),int(clip.shape[0]))
 return cv2.morphologyEx(clip.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((ss*2+1,ss*2+1),np.uint8))
def outline(a):
 return np.vstack(cv2.findContours(a,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]).reshape(-1,2)
def sampled(x,n=260):
 poly=np.vstack([x,x[0]])
 u=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(poly,axis=0),axis=1))]
 s=np.linspace(0,u[-1],n,endpoint=False)
 return np.column_stack([np.interp(s,u,v)for v in poly.T])
def fit(shape,obs,HW,trace):
 hubs=np.array(obs['hubs'])
 hull=np.array(obs['perimeter'])
 Y,P,R,D=[obs[a] for a in ('yaw','pitch','roll','dist')]
 centres=shape.centres(Y)
 co=[Y,P,R,D]
 q=project(shape.fit,[*co,1,0,0])
 s=np.mean(np.ptp(hull,axis=0)/np.ptp(q,axis=0))
 u,v=(hull.min(0)+hull.max(0)-(q.min(0)+q.max(0))*s)*.5
 c=np.array([*co,s,u,v])
 lo=[Y-16.,-7,-5,5.25,.54*s,u-120,v-120]
 hi=[Y+16.,24,5,55,s*1.62,u+120,v+120]
 tt=np.linspace(0,np.pi*2,44,endpoint=False)
 ray=np.stack([np.cos(tt),np.sin(tt)])
 def support(q):return (q[ConvexHull(q).vertices]@ray).max(0)
 hh=support(hull)
 def anchors(c):
  return np.r_[(project(centres,c)-hubs).ravel()*obs.get('hubFactor',3.65),4*c[2],.53*(c[0]-Y),.39*(c[1]-P),4.*np.log(c[3]/D)]
 def fn(c):
  return np.r_[support(project(shape.fit,c))-hh,anchors(c)]
 c=least_squares(fn,c,bounds=(lo,hi),loss='soft_l1',f_scale=11,max_nfev=40).x
 # For each near-boundary 3D sample use the surface normal of the
 # nearest visible boundary. Recompute visibility between iterations.
 q0=sampled(hull,340)
 t0=q0-np.roll(q0,1,axis=0)
 n0=t0[:,::-1]*np.array([-1.,1.])/np.maximum(.0001,np.linalg.norm(t0,axis=1,keepdims=True))
 for k in range(7):
  silhouette=outline(texture(shape,c,HW,2))/2
  dist,j=cKDTree(silhouette).query(q0)
  pts=silhouette[j]
  # Do not pull the mesh to the outer tips of the mirrors or to distant
  # mismatched geometry. Keep the wheel cap controls in every pass.
  idx=cKDTree(project(shape.p,c)).query(pts)[1]
  keep=dist<max(14,31.-k*3.)
  pp=shape.p[idx[keep]]
  xy=project(pp,c)
  delta=pts[keep]-xy
  def refit(c):
   errors=project(pp,c)+delta-q0[keep]
   return np.r_[np.sum(errors*n0[keep],axis=1)*.46,anchors(c)]
  c=least_squares(refit,c,bounds=(lo,hi),loss='soft_l1',f_scale=10,max_nfev=11).x
 return c
def evaluation(stage,shape,c,HW,trace):
 pix=texture(shape,c,HW,3)
 ref=np.zeros_like(pix)
 cv2.fillPoly(ref,[np.int32(trace*3)],1)
 a,b=outline(pix)/3,outline(ref)/3
 errs=np.r_[cKDTree(a).query(b)[0],cKDTree(b).query(a)[0]]
 iou=(pix&ref).sum()/(pix|ref).sum()
 return dict(stage=stage,overlap=round(iou.item(),5),meanPx=round(errs.mean(),2),p95Px=round(np.percentile(errs,95),2))
def one(i,stage):
 obs=observations[i-8]
 p=root.parent/'refs/real'/obs['ref']
 W,H=Image.open(p).size;hw=round(H*800/W),800
 mask=np.array(obs['perimeter'],float)
 shape=Shape(i,stage)
 saved=root/'matches'/f'{i}.json'
 c=np.array(json.loads(saved.read_text())['sampleCamera']) if '--lock' in sys.argv else fit(shape,obs,hw,mask)
 bbox=np.array([mask.min(0),mask.max(0)])
 # Place the view in a 5:3 panel, preserving the same pitch, roll,
 # yaw, scale and field across all versions including the photo.
 rescale=min(np.array([455.,262.])/np.ptp(bbox,axis=0))
 camera=[*c[:4],c[4]*rescale,*([250,150]+(c[5:]-bbox.mean(0))*rescale)]
 repro=project(shape.centres(c[0]),c)
 delta=np.round(np.linalg.norm(repro-np.array(obs['hubs']),axis=1),2)
 after=evaluation(stage,shape,c,hw,mask)
 before=evaluation('first',Shape(i,'first'),c,hw,mask)
 print(i,np.round(c,2),delta,before['overlap'],after['overlap'],after['meanPx'],after['p95Px'],flush=True)
 result=dict(slot=i,ref=obs['ref'],credit=obs['credit'],image=[W,H],observedAtPx=800,sampleCamera=c.tolist(),camera=camera,photo=[float(rescale),*([250,150]-bbox.mean(0)*rescale)],hubErrorPx=delta.tolist(),original=before,current=after)
 out=root/'matches';out.mkdir(exist_ok=True)
 (out/f'{i}.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':
 for i in [a for a in sys.argv[2:] if a!='--lock'] or range(8,15):one(int(i),sys.argv[1])

