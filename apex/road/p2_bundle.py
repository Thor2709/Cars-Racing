"""A small symmetric, multicamera photogrammetry study for the P2 wagon.
Run from apex with OPENBLAS_NUM_THREADS=1 python road/p2_bundle.py.
Rows prefixed '+' in check views only locate cameras. No other check
feature can influence the shared landmark solution or the camera.
"""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import least_squares
here=Path(__file__).resolve().parent
root=here.parent
cx,cy=388.5,258.5
def load(filename="p2-cameras.txt"):
 names=[];base=[];std=[];views={}
 for row in (here/filename).read_text().splitlines():
  tokens=row.split('#')[0].split()
  if not tokens or tokens[0]=='point':continue
  if tokens[0]=='@':
   key=int(tokens[1])
   a,scale,u,v,d=map(float,tokens[2:7])
   view=views[key]=dict(near=-1 if abs(a)>90 else 1,measurements=[],hold='hold' in tokens,initial=[a,0.,0.,u,v,scale,d])
  elif not views:
   names.append(tokens[0]);base.append(list(map(float,tokens[1:4])));std.append(list(map(float,tokens[4:])))
  else:
   code=tokens[0];ident=code.lstrip('+*')
   view['measurements'].append((names.index(ident),-1 if '*' in code else 1,float(tokens[1]),float(tokens[2]),float(tokens[3])if len(tokens)>3 else 1.8,code.startswith('+')))
 for k,v in views.items():
  index,side,u,w,sigma,anchor=np.array(v.pop('measurements')).T
  assert v['hold']==bool(anchor.sum()),k
  signs=np.full((len(index),3),1.);signs[:,1]=side*v['near']
  v.update(index=index.astype(int),signs=signs,actual=np.column_stack([u,w]),sigma=sigma,aim=anchor.astype(bool),initial=np.array(v['initial']))
 return names,np.array(base),np.array(std),views
names,base,std,views=load()
origin=np.array([1378.,0.,720.])
free=std>0
camera_scale=np.array([8.,4.,1.2,75.,54.,32.,2650.])
def camera(init,q):
 # Log parameters for scale and depth ensure both stay positive.
 p=init+q*camera_scale
 p[5:]=init[5:]*np.exp(.36*q[5:])
 return p
def project(points,cam):
 angle,pitch,roll=np.radians(cam[:3]);u,v,scale,d=cam[3:]
 f=d*scale*.001
 x,y,z=(points-origin).T
 ca,cp,cr=np.cos((angle,pitch,roll))
 sa,sp,sr=np.sin((angle,pitch,roll))
 horizontal=x*ca-y*sa
 dist=x*sa+y*ca
 down=sp*dist-cp*z
 depth=d-cp*dist-sp*z
 X=(f*(cr*horizontal-sr*down)+(u-cx)*d)/depth+cx
 Y=(f*(sr*horizontal+cr*down)+(v-cy)*d)/depth+cy
 return np.column_stack([X,Y])
def landmarks(z):
 xyz=base.copy()
 xyz[free]+=z*std[free]
 return xyz
def residual(xyz,v,cam):
 return project(xyz[v['index']]*v['signs'],cam)-v['actual']
def solve(xyz0=base,freeze=False,missing=None):
 train=[v for k,v in views.items()if not v['hold'] and missing!=k]
 size=0 if freeze else int(free.sum())
 def fun(q):
  xyz=xyz0 if freeze else landmarks(q[:size])
  values=[q]
  for v,coeff in zip(train,q[size:].reshape(-1,7)):
   cam=camera(v['initial'],coeff)
   values.append((residual(xyz,v,cam)/v['sigma'][:,None]).reshape(-1))
  return np.concatenate(values)
 opt=least_squares(fun,np.zeros(size+len(train)*7),loss='soft_l1',f_scale=1.8,ftol=1e-9,max_nfev=100)
 if not opt.success:raise RuntimeError(opt.message)
 return (xyz0 if freeze else landmarks(opt.x[:size])),[camera(v['initial'],q)for v,q in zip(train,opt.x[size:].reshape(-1,7))]
def register(xyz,v):
 def fun(q):
  err=residual(xyz,v,camera(v['initial'],q))
  return np.r_[q,err[v['aim']].reshape(-1)/1.8]
 opt=least_squares(fun,np.zeros(7),loss='soft_l1',f_scale=1.8,max_nfev=80)
 assert opt.success
 return camera(v['initial'],opt.x)
def stats(e):
 return dict(n=len(e),medianPx=round(float(np.median(e)),3),meanPx=round(float(np.mean(e)),3),p90Px=round(float(np.percentile(e,90)),3),worstPx=round(float(np.max(e)),3))
def assess(xyz,cams):
 out={};summary={'train':[],'hold':[]}
 it=iter(cams)
 for k,v in views.items():
  hold=v['hold']
  cam=register(xyz,v) if hold else next(it)
  delta=residual(xyz,v,cam)
  err=np.linalg.norm(delta,axis=1)
  indices=v['index']
  rows=[dict(name=('*' if sign[1]!=v['near']else '')+names[ix],actual=actual.tolist(),projected=np.round(actual+d,2).tolist(),aimOnly=bool(a),px=round(float(e),3))for ix,sign,actual,d,e,a in zip(indices,v['signs'],v['actual'],delta,err,v['aim'])]
  scored=err[~v['aim']]
  summary['hold' if hold else 'train'].extend(scored)
  out[k]=dict(check=hold,parameters=np.round(cam,4).tolist(),focalPx=round(float(cam[-1]*cam[-2]*.001),3),stats=stats(scored),features=rows)
 return dict(views=out,scores={key:stats(e)for key,e in summary.items()})
def main():
 before=assess(*solve(freeze=True))
 xyz,cams=solve()
 after=assess(xyz,cams)
 print('Nominal',before['scores'],'Fitted',after['scores'])
 for k,v in after['views'].items():
  worst=sorted((r for r in v['features'] if not r['aimOnly']),key=lambda r:r['px'])[-3:]
  print(k,tuple(round(a,1) for a in v['parameters'][:3]),'f',v['focalPx'],v['stats']['medianPx'],[(r['name'],r['px'])for r in worst])
 variants=np.array([solve(missing=k)[0]for k,v in views.items()if not v['hold']])
 sensitivity=np.linalg.norm(variants-xyz[None,:,:],axis=-1).max(axis=0)
 report=dict(subject='Volvo V70 R P2, 2004 automatic',source='https://collectingcars.com/for-sale/2004-volvo-v70-r',
  scope='Shared points estimated in the new reference photos only. Not a body mesh or scanner survey. Absolute scale assumes a 2756 mm wheelbase and a standard 520 mm UK number plate.',
  coordinates='Provisional mm. x starts at front axle and increases rearward, y positive to vehicle left, z up. The origin for camera rotation is [1378,0,720]. Features use the near side or the left on axis. * denotes reflection.',
  cameras='At 777 by 517, centre principal point, free angular position, pitch, roll, target u and v, scale in pixels per metre and range in mm. No distortion correction. Numbers with identical source are separate photographs of one vehicle.',
  validation='Seven fit photographs. Two extra photos use six separate camera anchors each. Neither check photo is used to solve shared landmarks. Scored points in check photos are excluded from the camera fit. Maximum drift removes one training image at a time and repeats the solution. It does not bound physical error.',
  warnings=['Year and market vary across technical data.','Priors include approximate dimensions from non-metric photos and measurements. Some features are obscured.','The wheel centre height and track incorporate estimates for tyre deflection and hub offset.','No hold-out check measures absolute dimensions.'],
  points={n:dict(initialMm=b.tolist(),fittedMm=np.round(x,1).tolist(),maxLeaveOneOutDriftMm=round(float(d),1)) for n,b,x,d in zip(names,base,xyz,sensitivity)},before=before,after=after)
 (root/'docs'/'P2Bundle.json').write_text(json.dumps(report,indent=1)+'\n')
if __name__=='__main__':main()
