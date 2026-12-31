"""Held camera comparison on fresh photographs. Use from road/.
Set --calibrate once with the two master folders, then retain assessment-lenses.json.
Coordinates are hand-picked on uncropped, 800-wide originals. Fit uses only
the documented wheel centres, approximate lens priors and union of both bodies'
convex supports. Window annotations are excluded from calibration. All pixel
values are image-space checks. Body differences, lens, pose, missing details
and segmentation uncertainty are inseparable at this resolution.
"""
from match import Shape,project,root,texture,evaluation,outline,batches,decode
from scipy.spatial import ConvexHull,cKDTree
from scipy.optimize import least_squares
from types import SimpleNamespace
import numpy as np,cv2,json,sys,argparse
from pathlib import Path
cv2.setNumThreads(1)
def calibrate(obs,shapes):
 # Equal weight for two revisions. Reduce the 3-D point sets to hulls once.
 hv=[sh.p[ConvexHull(sh.p[::4]).vertices*4]for sh in shapes]
 hubs=np.array(obs['hubs'])
 co=[obs[a]for a in ('yaw','pitch','roll','dist')]
 centres=shapes[0].centres(co[0])
 hull=np.array(obs['perimeter'])
 tt=np.linspace(0,np.pi*2,48,endpoint=False)
 ray=np.stack([np.cos(tt),np.sin(tt)])
 def support(q):return (q@ray).max(0)
 target=support(hull)
 proj=project(centres,[*co,1,0,0])
 s=np.linalg.norm(hubs[1]-hubs[0])/np.linalg.norm(proj[1]-proj[0])
 u,v=hubs.mean(0)-s*proj.mean(0)
 profile=abs(abs(co[0])-90)<14
 a=co[0];shift=6 if profile else 14
 lo=[a-shift,-6,-4,4.,.62*s,u-150,v-150]
 hi=[a+shift,18,4,150,1.65*s,u+150,v+150]
 def err(c):
  h=np.mean([support(project(v,c))for v in hv],axis=0)
  dh=(project(centres,c)-hubs).ravel()
  return np.r_[h-target,dh*obs['hubFactor'],5*c[2],(c[0]-a)*(1.8 if profile else .9),1.5*(c[1]-co[1]),5*np.log(c[3]/co[3])]
 c=least_squares(err,[*co,s,u,v],bounds=(lo,hi),loss='soft_l1',f_scale=6.,max_nfev=75).x
 return dict(ref=obs['ref'],pose=obs.get('headlamps','fixed'),camera=c.tolist(),hubErrorPx=np.round(np.linalg.norm(project(centres,c)-hubs,axis=1),2).tolist())
def measured_camera(obs,shapes):
 """Joint pose at a prescribed horizontal focal length. Lens and crop
 uncertainty are tested by the caller, never selected on pixel score.
 Both shapes contribute equally. No glass marks are used to aim the lens.
 cam=[yaw,pitch,roll,distance,px_per_m,originU,originV,principalU,principalV].
 """
 meta=obs['optics']
 f=meta['focalMm']*obs['width']/meta['sensorWidthMm']*meta.get('crop',1.)
 principal=np.array(meta.get('principal',[obs['width']*.5,obs['height']*.5]))
 assert 200<f<12000 and len(principal)==2
 hull=np.asarray(obs['perimeter'])
 cloud=[sh.p[ConvexHull(sh.p[::4]).vertices*4] for sh in shapes]
 hubs=np.asarray(obs['hubs']);yaw,pitch=obs['yaw'],obs['pitch']
 centres=shapes[0].centres(yaw)
 angle=np.arange(52)*(2*np.pi/52)
 uv=np.array([np.cos(angle),np.sin(angle)])
 def support(points):return (points@uv).max(0)
 target=support(hull)
 init=calibrate(obs,shapes)['camera']
 def as_cam(x):
  a,b,r,s,u,v=x
  return np.array([a,b,r,f/s,s,u,v,*principal])
 profile=abs(abs(yaw)-90)<14
 spread=10 if profile else 17
 def error(x):
  c=as_cam(x)
  pred=sum(support(project(points,c)) for points in cloud)/len(cloud)
  anchors=project(centres,c)-hubs
  return np.r_[pred-target,anchors.ravel()*obs['hubFactor'],4*x[2],(1.5 if profile else .8)*(x[0]-yaw),.9*(x[1]-pitch)]
 lo=[yaw-spread,-12,-5,init[4]*.53,init[5]-165,init[6]-165]
 hi=[yaw+spread,28,5,min(f/3.45,init[4]*1.7),init[5]+165,init[6]+165]
 x0=np.clip([*init[:3],*init[4:]],np.add(lo,.001),np.subtract(hi,.001))
 opt=least_squares(error,x0,bounds=(lo,hi),loss='soft_l1',f_scale=5.,max_nfev=80)
 if not opt.success:raise ValueError(opt.message)
 c=as_cam(opt.x)
 assert c[3]>max(np.linalg.norm(pt,axis=1).max() for pt in cloud)
 return dict(ref=obs['ref'],pose=obs.get('headlamps','fixed'),camera=c.tolist(),hubErrorPx=np.round(np.linalg.norm(project(centres,c)-hubs,axis=1),2).tolist(),optics=meta,focalPixels=f,freeFit=init)


def check(sh,stage,data,ob,target):
 hw=ob['height'],ob['width'];cam=np.array(data['camera'])
 trace=np.asarray(ob['perimeter'],float)
 result=evaluation(stage,sh,cam,hw,trace)
 mask=texture(sh,cam,hw,2)
 img=np.full((*mask.shape,3),(35,26,18),np.uint8)
 img[mask>0]=[50,41,34]
 def line(m,col,w=3):
  for c in cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0]:
   cv2.polylines(img,[c],True,col,w,cv2.LINE_AA)
 def draw(trace):
  cv2.polylines(img,[np.int32(np.array(trace)*2)],True,(226,222,73),3,cv2.LINE_AA)
 line(mask,(93,173,249));draw(trace)
 d,att=decode(root/stage/f"{ob['slot']}.glb")
 side=np.sign(np.sin(np.deg2rad(cam[0])))
 for label in ['glass','screen']:
  if label not in ob:continue
  ref=np.zeros_like(mask);mesh=ref.copy()
  for name,m,v,n,f in batches(d,att):
   if m not in ('Glass','Privacy')or name!='Shell':continue
   normal=n[f].mean(1)
   if label=='glass':
    keep=normal[:,0]*side>.725
   else:
    keep=(np.abs(normal[:,0])<.69)&(normal[:,2]*(-1 if abs(cam[0])<90 else 1)>.085)
   if not np.any(keep):continue
   mesh|=texture(SimpleNamespace(p=v*[-.001,.001,-.001],f=f[keep]),cam,hw,2)
  # Small reflective items can share the glass material, including
  # indicators and hardware. Isolate connected pieces of pane size.
  count,ids,stats,_=cv2.connectedComponentsWithStats(mesh,8)
  keep=stats[:,cv2.CC_STAT_AREA]>=80
  keep[0]=False
  result[label+'SmallPixels']=round(float(mesh[~keep[ids]].sum())/4,2)
  mesh=keep[ids].astype(np.uint8)
  line(mesh,(93,173,249))
  for loop in ob[label] if label=='glass' else [ob[label]]:
   draw(loop)
   cv2.fillPoly(ref,[np.int32(np.asarray(loop)*2)],1)
  result[label+'IoU']=round(float((ref&mesh).sum()/(ref|mesh).sum()),5)
  result[label+'Area']=round(float(mesh.sum()/ref.sum()),3)
  def limits(a):
   y,x=np.where(a>0);return np.array([x.min(),y.min(),x.max(),y.max()])*.5
  result[label+'LTRB']=(limits(mesh)-limits(ref)).tolist() if mesh.max()>0 else None
 for x,y in ob['hubs']:cv2.circle(img,(2*x,2*y),11,(226,222,73),2,cv2.LINE_AA)
 for h in project(sh.centres(cam[0]),cam):cv2.circle(img,tuple(np.int32(h*2)),5,(93,173,249),-1,cv2.LINE_AA)
 lo=np.int32(trace.min(0)*2);hi=np.int32(trace.max(0)*2)
 y=(lo[1]+hi[1])//2
 pad=386
 crop=cv2.copyMakeBorder(img,pad,pad,0,0,cv2.BORDER_CONSTANT,value=(35,26,18))[y:y+2*pad]
 target.parent.mkdir(parents=True,exist_ok=True)
 cv2.imwrite(str(target.with_suffix('.png')),crop)
 result['stage']=target.stem
 target.with_suffix('.json').write_text(json.dumps(result,indent=1)+'\n')
 return result
if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('--calibrate',action='store_true')
 parser.add_argument('--left',default='../dev/coach04/output')
 parser.add_argument('--right',default='output')
 parser.add_argument('--target',default='../dev/road05/assessment')
 parser.add_argument('--study',default='assessment',help='stem of a separate observations and lens pair')
 parser.add_argument('ids',nargs='*',type=int)
 args=parser.parse_args()
 if Path(args.study).name!=args.study:parser.error('Expected a study name')
 obs=json.loads((root/(args.study+'.json')).read_text())
 path=root/(args.study+'-lenses.json')
 lenses=json.loads(path.read_text())if path.exists()else {}
 for ob in obs:
  i=ob['slot'];key=str(i)
  if args.ids and i not in args.ids:continue
  stages=[args.left,args.right]
  hidden=('PodL','PodR') if ob.get('headlamps')=='closed' else ()
  shapes=[Shape(i,s,hidden=hidden)if s!='-'else None for s in stages]
  if args.calibrate:
   if key in lenses:raise ValueError('Calibration already exists for '+key)
   lenses[key]=(measured_camera if 'optics'in ob else calibrate)(ob,shapes)
   path.write_text(json.dumps(lenses,indent=1)+'\n')
  data=lenses[key]
  assert data.get('optics')==ob.get('optics')
  assert data['ref']==ob['ref'] and data.get('pose','fixed')==ob.get('headlamps','fixed')
  print(key,np.round(data['camera'],2),data['hubErrorPx'],flush=True)
  for sh,s,t in zip(shapes,stages,['before','after']):
   if sh is None:continue
   result=check(sh,s,data,ob,root/args.target/key/t)
   print(t,result,flush=True)
  del shapes,sh

