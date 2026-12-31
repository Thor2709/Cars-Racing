"""Full-camera comparisons of the supplied GLBs against fresh 2006 stills.
From cars/, set HI=1 PX=1600 and run python src/inspect06.py --fit once.
The camera fits a 50/50 mean of both silhouettes, frozen for subsequent runs.
Body poses and expressions remain neutral. All errors include pose/lens effects.
"""
import time,json,os,sys,ctypes,cv2
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import ConvexHull,cKDTree
from proof import load,draw,project3,W,H
from shape import names
cv2.setNumThreads(1)
native=ctypes.CDLL('tmp/scan.so')
P=ctypes.c_void_p
lens=Path('angles06-camera.json')
src=Path('angles06.json')
out=Path(os.environ.get('CHECKVIEWS','../dev/film06/comparison'))
def fit(ob,meshes):
 # Convex support is independent of the interior landmarks.
 # Compress dense models to their bounding vertices once.
 hulls=[]
 for m in meshes:
  v=m['vertices']
  hulls.append(v[ConvexHull(v).vertices])
 p=np.asarray(ob['perimeter'])
 y0,b0,r0,d0=ob['pose']
 a=np.linspace(0,2*np.pi,64,endpoint=False)
 xy=np.stack([np.cos(a),np.sin(a)])
 def support(v):return (v@xy).max(0)
 avg=lambda c:np.mean([support(project3(v,c))for v in hulls],axis=0)
 target=support(p)
 guess=np.asarray([y0,b0,r0,d0,1,0,0.],float)
 q=np.vstack([project3(v,guess)for v in hulls])
 s=np.median(np.ptp(p,axis=0)/np.ptp(q,axis=0))
 u,v=(p.min(0)+p.max(0)-(q.min(0)+q.max(0))*s)*.5
 guess[4:]=[s,u,v]
 extent=np.ptp(p,axis=0).max()
 def fn(c):
  # Angular priors prevent a false match by stretching the film lens.
  # Enforce a camera location at least 30 mm above the road surface.
  return np.r_[(avg(c)-target)*520/extent,1.45*(c[0]-y0),1.6*(c[1]-b0),3.*(c[2]-r0),9.*np.log(c[3]/d0),200*min(0,.82+c[3]*np.sin(np.radians(c[1])))]
 r=least_squares(fn,guess,bounds=([y0-14,max(-9,b0-9),r0-7,5.05,s*.55,u-170,v-155],[y0+14,b0+10,r0+7,36,s*1.6,u+170,v+155]),loss='soft_l1',f_scale=6,max_nfev=160)
 return dict(ref=ob['ref'],view=r.x.tolist(),meanSupportError=round(np.abs(avg(r.x)-target).mean(),3),constrained=bool(np.any(r.active_mask)))
def frame(ob,c):
 def make(p,pad):
  a=np.array(p);centre=.5*(a.max(0)+a.min(0))
  z=min(np.array([500.,300.])/np.ptp(a,axis=0))*pad
  return [*c[:4],c[4]*z,*([250.,150.]+(c[5:]-centre)*z)]
 return [make(ob['perimeter'],.879),make(ob['windscreen'],.665)]
def mask(m,c,h,w):
 q=project3(m['vertices'],c)
 v=np.c_[q,np.ones(len(q))]
 tris=np.ascontiguousarray(v[m['faces']],dtype='d')
 z=np.zeros((h,w),np.float32)
 native.scan(P(tris.ctypes.data),len(tris),P(z.ctypes.data),w,h)
 return cv2.morphologyEx(z.astype('uint8'),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
def evalview(m,c,ob,dst):
 # Work in a fixed box, expressed in thousandths of the larger image span.
 a=np.array(ob['perimeter']);centre=(a.max(0)+a.min(0))*.5
 scale=1240/np.ptp(a,axis=0).max()
 h=1100;w=1670
 loc=np.array([w,h])*.5-centre*scale
 cam=[*c[:4],c[4]*scale,*(c[5:]*scale+loc)]
 approx=mask(m,cam,h,w)
 reference=np.zeros_like(approx)
 for p in [ob['perimeter']]:
  cv2.fillPoly(reference,[np.rint(np.array(p)*scale+loc).astype(np.int32)],1)
 for hole in ob['holes']:
  cv2.fillPoly(reference,[np.rint(np.array(hole)*scale+loc).astype(np.int32)],0)
 def outline(im,mode=cv2.RETR_EXTERNAL):
  cc=cv2.findContours(im,mode,cv2.CHAIN_APPROX_NONE)[0]
  return [t for t in cc if len(t)>20]
 def points(img):return np.vstack(outline(img)).reshape(-1,2)
 t=points(reference);u=points(approx)
 d1=cKDTree(t).query(u)[0];d2=cKDTree(u).query(t)[0]
 p=np.vstack([u,t])
 delta=np.r_[d1,d2]*100./1240
 hull=(reference|approx).sum()
 iou=float((reference&approx).sum()/hull)
 g=np.full((*reference.shape,3),(35,26,18),np.uint8)
 g[approx>0]=(50,41,34)
 for pic,color in [(approx,(93,173,249)),(reference,(226,222,73))]:
  for loop in outline(pic,cv2.RETR_LIST):cv2.polylines(g,[loop],True,color,4,cv2.LINE_AA)
 y,x=np.where(reference|approx)
 assert min(x)>2 and min(y)>2 and max(y)<h-3 and max(x)<w-3,(ob['slot'],min(x),min(y),max(x),max(y))
 cv2.imwrite(str(dst.with_suffix('.png')),g[50:-50])
 rx,ry=(t.min(0)+t.max(0))*.5
 quad=np.array([(p[:,0]<rx)&(p[:,1]<ry),(p[:,0]>=rx)&(p[:,1]<ry),(p[:,0]<rx)&(p[:,1]>=ry),(p[:,0]>=rx)&(p[:,1]>=ry)])
 zones={k:round(float(np.mean(delta[r])),3)for k,r in zip(('upper left','upper right','lower left','lower right'),quad)}
 return dict(triangles=len(m['faces']),overlap=round(iou,5),meanPct=round(float(delta.mean()),3),p95Pct=round(float(np.percentile(delta,95)),3),quadrants=zones)
def one(ob):
 i=ob['slot'];k=str(i);folder=out/k
 folder.mkdir(parents=True,exist_ok=True)
 data=json.loads(lens.read_text()) if lens.exists()else {}
 t=time.monotonic()
 meshes=[{},{}]
 pairs=[load(i,stage,geometry=m)for m,stage in zip(meshes,[-1,1])]
 if '--fit'in sys.argv:
  assert k not in data
  data[k]=fit(ob,meshes)
  lens.write_text(json.dumps(data,indent=1)+'\n')
 lensdata=data[k]
 assert ob['ref']==lensdata['ref']
 cam=np.array(lensdata['view'])
 print(i,ob['ref'],cam.round(2),round(time.monotonic()-t,2),flush=True)
 frames=frame(ob,cam)
 result=dict(id=i,model=names[i],reference=ob['ref'],registration=lensdata,limits=ob['limits'],framing=frames)
 for name,mesh,(model,res,_) in zip(('original','current'),meshes,pairs):
  result[name]=evalview(mesh,cam,ob,folder/name)
  for title,c in zip(('car','screen'),frames):
   pic=draw(model,c,True)
   path=folder/(name+'-'+title+'.jpg')
   tmp=path.with_suffix('.building.jpg')
   pic.save(tmp,quality=95,subsampling=0)
   tmp.replace(path)
  for v in res:v.release()
 (folder/'results.json').write_text(json.dumps(result,indent=1)+'\n')
 print(i,result['original']['overlap'],result['current']['overlap'],round(time.monotonic()-t,2),flush=True)
if __name__=='__main__':
 assert os.getenv('HI') and not any(os.getenv(k) for k in ('GAS','WING','POSE','HERITAGE','CARD'))
 chosen=[int(x)for x in sys.argv[1:] if x.isdecimal()]
 for ob in json.loads(src.read_text()):
  if not chosen or ob['slot']in chosen:one(ob)

