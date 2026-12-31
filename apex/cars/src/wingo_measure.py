"""Project body-space features into the fixed film views of Wingo.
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
ctrl=np.asarray(read('align/match2.json')['ctrl'])
def aligned(v):
 v=np.asarray(v)
 return move(2,v,np.zeros(len(v),'i'),{},ctrl)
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

def lens(ob,items,anchors,weights=None,loss='linear'):
 items=aligned(np.array(items));anchors=np.array(anchors)
 assert len(items)==len(anchors)
 start=np.r_[ob['pose'],1.,0.,0.]
 prior=np.asarray(weights or [.56,.8,.76,1.42])
 a,b,r,d=start[:4]
 uv=project(items,start)
 scale=np.linalg.norm(anchors-anchors.mean(0))/np.linalg.norm(uv-uv.mean(0))
 start[4:]=[scale,*(anchors.mean(0)-scale*uv.mean(0))]
 def residual(c):
  return np.r_[(project(items,c)-anchors).ravel(),(c[:4]-start[:4])*prior]
 result=least_squares(residual,start,bounds=([a-19,b-15,r-12,3.99,.33*scale,-5000,-3500],[a+19,b+15,r+12,24.,scale*1.95,5000,3500]),loss=loss,f_scale=3.)
 assert result.success
 return result.x
def original():
 from form import raw,chunks
 _,_,v,n,uv,f=next(p for p in raw(2)if p[0]==2 and p[1]==0)
 rows=[]
 for _,faces,j in chunks(v,f):
  cloud=v[j];p=(cloud.max(0)+cloud.min(0))*.5
  p[2]=cloud[:,2].max()+.003
  rows.append((p,np.mean(np.ptp(cloud,0)[:2])*.461))
 return [sorted([(p,r)for p,r in rows if s*p[0]>0],key=lambda e:abs(e[0][0]))for s in [-1,1]]
def mirrors():
 return np.array([[-.866,1.037,.622],[.838,1.037,.622]])
def rear_bank(s):
 x0=-.045
 def p(u,y):return [x0+s*u,y,-1.802+(u-.53)*.055+(y-.8)*.223+max(0,u-.653)*.114-(s<0)*.00055]
 return np.array([p(.774,.8015)]+[p(.54+j*.0702+(1-k)*.015,.831-.057*k)for k in range(2)for j in [2,1,0]])
def rear_plate():
 return np.array([[-.046+s*.171,.53+j*.081,-1.837]for s,j in [(1,1),(-1,1),(-1,-1),(1,-1)]])
def front_points():return [np.array([p for p,r in a])for a in original()]
def rail(k,front,revision=False):
 y=[1.529,1.768,2.018,2.264,2.51][k]
 z=[(-1.414,-1.919),(-1.44,-1.885),(-1.449,-1.849),(-1.456,-1.808),(-1.466,-1.767)][k][int(not front)]
 w=[(.646,.564),(.613,.546),(.58,.533),(.55,.506),(.509,.467)][k][int(not front)]
 return np.array([[-.042+s*w,y-.012+.028*float(not front),z]for s in [+1,-1]])
def refs():
 return read('wingo06.json')
def control(key,ob):
 # Keep calibration points separate from those that set the revised details.
 if key=='front':
  p,q=front_points()
  return np.vstack([p[[0,-1]],q[[0,-1]],mirrors()]),np.vstack([np.array(ob['left'])[[0,-1]],np.array(ob['right'])[[0,-1]],ob['mirror']])
 if key=='quarter':
  q=front_points()[1]
  return np.vstack([q[[1,-1]],mirrors()[1],[.964,.36,1.274],[.965,.36,-1.147]]),np.vstack([np.array([ob['right'][1],ob['right'][-1]]),ob['mirror'],ob['hubs']])
 if key=='rear':
  return np.vstack([rear_bank(1)[0],rear_bank(-1)[0],rear_plate()]),np.vstack([ob['outer'],ob['plate']])
 if key=='gallery':
  return np.vstack([rear_bank(1)[0],rear_bank(-1)[0],rear_plate(),[-.04185,2.7434,-1.417]]),np.vstack([ob['outer'],ob['plate'],ob['crown']])
 if key=='stair':
  return np.vstack([rail(0,False),rail(2,False),rail(0,True),rail(2,True)]),np.vstack([ob['trailing'][0],ob['trailing'][2],ob['leading'][0],ob['leading'][2]])
 raise ValueError(key)
def fit(key,ob):
 if key=='road':
  c=np.asarray(read('angles06-camera.json')['2']['view'])
  c[4:]*=ob['size'][0]/read('angles06.json')[2]['width']
  return c
 items,targets=control(key,ob)
 return lens(ob,items,targets,weights=[1.,1.23,1.,2.13]if key=='quarter'else None,loss='soft_l1'if key in ('rear','quarter')else 'linear')
def compare(points,obs,c):
 delta=proj(points,c)-obs;rad=np.linalg.norm(delta,axis=1)
 return np.round(delta,1),round(rad.mean(),3)
def solve(save=False):
 records={}
 for k,v in refs().items():
  c=fit(k,v)
  print(k,c.round(2),flush=True)
  rec={'camera':c.tolist()}
  if k!='road':
   items,target=control(k,v)
   diff,err=compare(items,target,c)
   print('fitted',diff.tolist(),err)
   rec.update(anchors=target.tolist(),fitted=proj(items,c).round(3).tolist(),meanAnchorPx=err)
  records[k]=rec
  if k in ['front','quarter']:
   for key,L in zip(['left','right'],front_points()):
    if key not in v:continue
    j=1 if k=='quarter' else 0
    diff,err=compare(L[j:],v[key][j:],c)
    print(key,diff.tolist(),err)
   print('roof',proj([[-.432,1.382,.1],[.396,1.382,.1]],c).round())
  elif k=='rear':
   for s in [1,-1]:
    target=np.vstack([v['upper'][0:3]if s==1 else v['upper'][3:6][::-1],v['lower'][0:3]if s==1 else v['lower'][3:6][::-1]])
    diff,err=compare(rear_bank(s)[1:],target,c)
    print(s,diff.tolist(),err)
   print('jet and mirror',proj([[.607,.345,-2.248],[.838,1.037,.568]],c).round())
  elif k=='stair':
   for name in ['trailing','leading']:
    x=np.vstack([rail(j,name=='leading')for j in range(4)])
    diff,err=compare(x,np.asarray(v[name]).reshape(-1,2),c)
    print(name,diff.tolist(),err)
  else:
   x=np.vstack([rail(j,k=='road')for j in range(5)])
   if k=='road':x=x.reshape(-1,2,3)[:,::-1,:].reshape(-1,3)
   diff,err=compare(x,v['edge'],c)
   print('edges',diff.tolist(),err)
 if save:(root/'wingo06-camera.json').write_text(json.dumps(records,indent=1)+'\n')
 return records
def front_fit():
 # Use only the near-head-on frame, with millimetre units. Later evaluate
 # the right bank at 22 degrees independently.
 obs=refs()['front'];cam=read('wingo06-camera.json')['front']['camera']
 left,right=front_points()
 def deriv(q,j):
  p=np.zeros_like(q);p[:,j]=.0005
  return proj(q+p,cam)-proj(q-p,cam)
 def approx(q,obs,s):
  return proj(q,cam)-obs,np.stack([s*deriv(q,0)-.36*deriv(q,2),deriv(q,1)-.57*deriv(q,2)],2)
 L,M=approx(left,obs['left'],-1);A,J=approx(right,obs['right'],1)
 rr=np.array([r for p,r in original()[1]])*1000
 u,v=np.tril_indices(len(rr),-1)
 def loss(d):
  D=d.reshape(-1,2)
  q=right[:,:2]*1000+D
  dis=np.linalg.norm(q[u]-q[v],axis=1)
  slack=np.minimum(dis-1.068*(rr[u]+rr[v])-.9,0)
  return np.r_[(L+np.einsum('abk,ak->ab',M,D)).ravel(),(A+np.einsum('abk,ak->ab',J,D)).ravel(),d*.48,slack*9,np.minimum(q[:,1]-rr*.944-663,0)*8]
 out=least_squares(loss,np.zeros(30)).x.reshape(-1,2)
 return np.round(out,1)
def rear_fit():
 obs=refs()['rear'];cam=read('wingo06-camera.json')['rear']['camera']
 def vec(z):
  u,y=z.reshape(2,6)*.001
  dis=np.r_[u[:2]-u[1:3],u[3:5]-u[4:],y[:3]-y[3:]]
  result=[]
  for s in [1,-1]:
   target=np.vstack([obs['upper'][0:3]if s==1 else obs['upper'][3:6][::-1],obs['lower'][0:3]if s==1 else obs['lower'][3:6][::-1]])
   p=np.c_[-.045+s*u,y,-1.802+(u-.53)*.055+(y-.8)*.223+np.maximum(0,u-.653)*.114-(s<0)*.00055]
   result.extend(((proj(p,cam)-target)*(1 if s==1 else .91)).ravel())
  return np.r_[result,np.minimum(dis-.057,0)*1800,(y-np.repeat(y.reshape(-1,3).mean(1),3))*980,np.diff(u.reshape(-1,3),2,axis=1).ravel()*770]
 return least_squares(vec,[685,615,535,665,585,515,834,834,834,768,768,768]).x.round(1)
def joint_fit(weight=1.29):
 # A second pass with the quarter shot as an additional fit. Both cameras
 # remain locked. A millimetre of axial adjustment has a tighter prior.
 fixed=read('wingo06-camera.json')
 obs=refs()
 left,right=front_points()
 refs3=[('front','left',left,-1),('front','right',right,1),('quarter','right',right,1)]
 samples=[]
 for view,side,points,s in refs3:
  cam=fixed[view]['camera']
  # Linearise about each old source centre. Use the rake of the lens
  # for the nominal offset and solve for the backing depth separately.
  def deriv(j):
   p=np.zeros_like(points);p[:,j]=.0005
   return proj(points+p,cam)-proj(points-p,cam)
  M=np.stack([s*deriv(0)-.36*deriv(2),deriv(1)-.57*deriv(2),deriv(2)],2)
  i=2 if view=='quarter'else 0
  A=proj(points,cam)[i:]-obs[view][side][i:]
  samples.append((A,M[i:],i,weight if i else 1))
 rr=np.array([r for p,r in original()[1]])*1000
 u,v=np.tril_indices(len(rr),-1)
 def loss(d):
  D=d.reshape(-1,3)
  q=right[:,:2]*1000+D[:,:2]
  dis=np.linalg.norm(q[u]-q[v],axis=1)
  slack=np.minimum(dis-1.068*(rr[u]+rr[v])-.9,0)
  delta=[(A+np.einsum('abk,ak->ab',M,D[i:])).ravel()*w for A,M,i,w in samples]
  return np.r_[np.concatenate(delta),(D*[.38,.4,.55]).ravel(),slack*9,np.minimum(q[:,1]-rr*.944-663,0)*8]
 # More room for the first six sockets than at the outer end of the lens.
 upper=np.tile([42.,8.,18.],(15,1))
 upper[6:,2]=[13,11,10,7,3,5,10,-5,-10]
 out=least_squares(loss,np.c_[np.zeros((15,2)),np.minimum(0,upper[:,2])].ravel(),bounds=(np.tile([-25.,-24.,-16.],15),upper.ravel())).x.reshape(-1,3)
 return np.round(out,1)
def evaluate(groups=None):
 from wingo_layout import projector,shoulder,back,tails,blade_end,nozzle
 cams={k:v['camera']for k,v in read('wingo06-camera.json').items()}
 obs=refs();out={}
 def pair(name,k,p,q,goal,exclude=None):
  c=cams[k]
  goal=np.array([q if q is not None else [np.nan,np.nan]for q in goal],float)
  if exclude is None:exclude=[]
  p,q=map(np.array,[p,q])
  keep=[j for j in range(len(p)) if j not in exclude]
  assert np.isfinite(goal[keep]).all()
  x,y=proj(p,c)[keep],proj(q,c)[keep]
  if groups is not None:groups.setdefault(k,[]).append((name,aligned(p[keep]),aligned(q[keep]),goal[keep]))
  target=goal[keep]
  err=np.linalg.norm(np.array([x,y])-target,axis=-1)
  out[name]=dict(source=obs[k]['ref'],view=k,samples=len(keep),
    indices=keep,targetPx=target.astype(int).tolist(),oldPx=x.round(3).tolist(),newPx=y.round(3).tolist(),
    meanPx=err.mean(1).round(3).tolist(),peakPx=err.max(1).round(3).tolist(),
    improved=int((err[1]<err[0]).sum()))
 for s,key,p in zip([-1,1],['left','right'],front_points()):
  q=[projector(s,j,t)for j,t in enumerate(p)]
  pair('front '+key,'front',p,q,obs['front'][key],[0,14])
  if s==1:pair('quarter right','quarter',p,q,obs['quarter'][key],[0,1,14])
  v=obs['rear']
  target=np.vstack([v['upper'][0:3]if s==1 else v['upper'][3:6][::-1],v['lower'][0:3]if s==1 else v['lower'][3:6][::-1]])
  pair('near rear' if s==1 else 'far rear','rear',rear_bank(s)[1:],[back(s,u,y) for u,y,r in tails()],target)
 pair('pipe','rear',[[.607,.345,-2.248]],[nozzle],[obs['rear']['tip']])
 for k,name,leading in [('gallery','edge',False),('road','edge',True),('stair','leading',True),('stair','trailing',False)]:
  t=np.asarray(obs[k][name]).reshape(-1,2)
  order=-1 if k=='road'else 1
  p=np.vstack([rail(j,leading)[::order]for j in range(len(t)//2)])
  q=np.vstack([blade_end(j,leading)[::order]for j in range(len(t)//2)])
  pair(k+' '+name,k,p,q,t,([0,1,4,5]+([6]if not leading else []))if k=='stair' else [])
 for k in ['front','quarter','road']:
  p=[shoulder(s,0)for s in ([-1,1] if k!='quarter' else [1])]
  goal=np.array(obs[k]['roof']).reshape(-1,2)
  v=proj(p,cams[k])
  e=np.linalg.norm(v-goal,axis=-1)
  out[k+' roof']=dict(source=obs[k]['ref'],view=k,samples=len(p),targetPx=goal.tolist(),newPx=v.round(3).tolist(),meanPx=[None,round(e.mean(),3)])
 return out
def variation(groups,N=64):
 # Lock the original object-space control points, vary the marks in the photo
 # by up to two native pixels and fit again. The candidate never sets a camera.
 rng=np.random.default_rng(106229)
 out={}
 for key in ['front','quarter','rear','stair','gallery']:
  ob=refs()[key];p,xy=control(key,ob)
  samples={name:[]for name,*rest in groups[key]}
  for _ in range(N):
   noisy=xy+rng.uniform(-2,2,xy.shape)
   c=lens(ob,p,noisy,weights=[1.,1.23,1.,2.13]if key=='quarter'else None,loss='soft_l1'if key in ('rear','quarter')else 'linear')
   for name,a,b,g in groups[key]:
    before,after=[np.linalg.norm(project(q,c)-g,axis=1).mean()for q in [a,b]]
    samples[name].append(before-after)
  for k,v in samples.items():
   out[k]={'improve':int(np.sum(np.array(v)>0)),'n':N,'gainP05P50P95':np.quantile(v,[.05,.5,.95]).round(3).tolist()}
 return out
def report():
 groups={};results=evaluate(groups)
 d=dict(views=results,jitter=variation(groups),jitterUnit='2px on each fitted camera control. Independent uniform offsets in both axes. Seed 106229. Road camera unchanged.',proposalsMM={'frontOnly':front_fit().tolist(),'frontBoth':joint_fit().tolist(),'rear':rear_fit().tolist()})
 (root.parent/'docs/WingoMeasurement.json').write_text(json.dumps(d,indent=1)+'\n')
 for k,v in results.items():print(k,v['meanPx'],d['jitter'].get(k,{}).get('improve',''))
if __name__=='__main__':
 if '--report'in sys.argv:report()
 else:solve('--save'in sys.argv)
