"""Position the two same-scale meshes under one common camera.
Crops refer to documented source pixels. No model edits are made here.
"""
from pathlib import Path
import sys,os,json,time
import numpy as np
from proof import load,draw,project3,W,H
root=Path(os.environ.get('SPOTS','../dev/film06/spots'))
data=json.loads(Path('focus06.json').read_text())
def make(ob):
 a,b,r,d=ob['pose']
 focus=np.array(ob['centre'])
 ca,sa=np.cos(np.radians(a)),np.sin(np.radians(a))
 cb,sb=np.cos(np.radians(b)),np.sin(np.radians(b))
 depth=1-((ca*focus[2]-sa*focus[0])*cb+(focus[1]-.85)*sb)/d
 c=np.array([a,b,r,d,500.*depth/ob['span'],0.,0.])
 c[-2:]=[250.,150.]-project3(focus[None,:],c)[0]
 if 'map' in ob:
  # Calibrate a similarity in the image plane. The two rows of each
  # correspondence refer to pixel positions on 640 x 384 previews.
  src,dst=np.array(ob['map'],float).reshape((-1,2,2)).transpose((1,0,2))
  def m(v):return np.mean(v,axis=0)
  def z(p):return p[...,0]+1j*p[...,1]
  u=z(src-m(src))
  k=np.vdot(u,z(dst-m(dst)))/np.vdot(u,u)
  offset=z(m(dst))-k*z(m(src))
  c[2]+=np.angle(k,deg=True)
  c[4]*=abs(k)
  delta=k*z(c[-2:])+offset*500/640
  c[-2:]=delta.real,delta.imag
  error=abs(z(src)*k+offset-z(dst)).tolist()
  assert np.isfinite(c).all() and .3<abs(k)<3
  return c,error
 return c,[]
def render(ob):
 i=ob['slot'];t=time.monotonic()
 c,err=make(ob)
 folder=root/str(i)
 folder.mkdir(parents=True,exist_ok=True)
 name='prior'if '--draft'in sys.argv else 'current'
 results=dict(pose=c.tolist(),residuals=err,observation=ob)
 for j in ([1] if name=='prior' else [1,-1]):
  model,res,v=load(i,j)
  draw(model,c,False).save(folder/((name if j>0 else 'original')+'.jpg'),quality=96,subsampling=0)
  for tex in res:tex.release()
  model=None
 if name!='prior':(folder/'detail.json').write_text(json.dumps(results,indent=1)+'\n')
 print(i,ob['detail'],np.round(c,1),np.round(err,2),round(time.monotonic()-t,2),flush=True)
def compare(ob):
 # Correspondences were picked on a prior model render and on a reference
 # at 640 x 384. Fit just the two named anchors. Remaining points are
 # independent of that fit. Equal units on x and y prevent anamorphic fit.
 anchors=np.array(ob['map'],float).reshape(-1,4)
 checks=np.array(ob['validation'],float).reshape(-1,4)
 assert anchors.shape==(2,4)and len(checks)>=2
 q=np.concatenate((anchors,checks))
 assert np.all((q>=0)&(q<=np.array([640,384,640,384])))
 def project(q):
  ref=q[...,2]+1j*q[...,3]
  mesh=q[...,0]+1j*q[...,1]
  scale=(ref[...,1]-ref[...,0])/(mesh[...,1]-mesh[...,0])
  offset=ref[...,0]-scale*mesh[...,0]
  return scale[...,None]*mesh+offset[...,None],ref
 mapped,ref=project(q)
 assert np.max(abs(mapped[:2]-ref[:2]))<1e-4
 delta=abs(mapped[2:]-ref[2:])
 def pt(z):return [round(float(z.real),2),round(float(z.imag),2)]
 # Sensitivity experiment only. It estimates the effect of selecting pixels
 # less precisely. There is no assumed statistical model of the camera.
 rng=np.random.default_rng(764+ob['slot'])
 trial=q[None,...]+rng.uniform(-2.,2.,(3000,*q.shape))
 test,target=project(trial)
 errs=abs(test[...,2:]-target[...,2:]).mean(-1)
 return dict(matched=[pt(p)for p in ref[:2]],landmarks=[dict(model=pt(a),target=pt(b),error=round(float(abs(a-b)),2))for a,b in zip(mapped[2:],ref[2:])],
  sampleSize=len(checks),meanPx=round(float(np.mean(delta)),2),maxPx=round(float(np.max(delta)),2),jitterMeanRange=np.percentile(errs,[5,95]).round(2).tolist(),
  cropWidthPx=round(ob['crop'][3]*ob['originalWidth']/ob['crop'][0]))
def export():
 photos={q['photo']:q for q in json.loads(Path('../docs/ReferenceLibrary.json').read_text())['photos']}
 byid={}
 for row in data:
  i=row['slot'];f=root/str(i)
  ref=photos[row['ref']]
  assert row['group']==ref['group']
  assert any(g['slot']==i for g in ref['observations']),row['ref']
  cam,errors=make(row)
  prev=json.loads((f/'detail.json').read_text())
  assert np.allclose(prev['pose'],cam)
  info=compare(dict(**row,originalWidth=ref['width']))
  byid[str(i)]=dict(slot=i,source=ref,observation=row,pose=cam.tolist(),**info)
  print(i,row['title'],info['cropWidthPx'],info['meanPx'],info['maxPx'],info['jitterMeanRange'])
 summary=dict(viewport=[640,384],method='Manual two-point similarity calibration of a detail camera on a render of the current model. Every other marked point is held back for checking. Errors are image distances in preview pixels. The supplied mesh is rendered from the same camera for comparison only. The sensitivity range contains the middle 90% of 3000 alternate mean errors from perturbing each picked coordinate by up to two pixels. This is not an estimate of the true uncertainty of the model. Emission, pose, perspective and human judgement affect every measurement.',studies=byid)
 Path('../docs/FilmDetails.json').write_text(json.dumps(summary,ensure_ascii=False,indent=1)+'\n')
if __name__=='__main__':
 if '--report'in sys.argv:export();sys.exit(0)
 assert os.getenv('HI') and not any(os.getenv(k)for k in ('GAS','WING','POSE','HERITAGE','CARD'))
 chosen=[int(x)for x in sys.argv[1:]if x.isdecimal()]
 for ob in data:
  if not chosen or ob['slot']in chosen:render(ob)
