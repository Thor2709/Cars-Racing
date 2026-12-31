"""Project body-space features into the fixed film views of Snot Rod.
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
ctrl=np.asarray(read('align/match3.json')['ctrl'])
def aligned(v):
 v=np.asarray(v)
 return move(3,v,np.zeros(len(v),'i'),{},ctrl)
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

# Body coordinates are pre-cage unless marked otherwise. Tyre markers and hubs
# are already in the transformed frame. Maintain these for every comparison.
head=np.array([[-.793,.661,2.178],[-.638,.659,2.222],[.638,.659,2.222],[.793,.661,2.178]])
front=np.array([.977,.331,1.344]);rear=np.array([1.12,.611,-1.188])
throttle=np.array([0.,1.491348,1.9823])
oldJets=np.array([[1.188144,.388071,.001877],[1.175506,.378570,.136799],[1.162651,.369628,.271597],[1.149616,.361006,.406155]])
def cameras(obs):
 result={}
 for key,ob in obs.items():
  if key=='run':
   c=np.array(read('angles06-camera.json')['3']['view'])
   c[4:]*=2
   result[key]={'camera':c.tolist()}
   continue
  target=list(ob.get('anchors',[]))
  if key=='scoop':
   control=aligned([[-.251,1.493,1.983],[0,1.493,1.983],[.251,1.493,1.983],[.317,1.48,1.284],[.072,.994,2.142]])
   control=np.vstack([control,np.tile(control[:3],(4,1))]);target+=target[:3]*4
   w=[5.,5.5,5.7,6.4]
  elif key in ['fire','sweep']:
   target=ob['wheel']
   control=np.array([front,front+.3*U,front-.3*U,front-.331*F,rear,rear+.52*U,rear-.52*U,rear-.524*F])
   w=[3.5,5.,5.,17.]
  elif key=='blast':
   control=[front,rear,[.988,1.268,-2.18],head[0],head[3],throttle]
   w=[2.2,2.5,3.,3.]
  elif key=='above':
   control=np.array([[-.988,1.268,-2.18],[.988,1.268,-2.18],rear,front,[0,1.65,1.75],oldJets[1]])*[-1,1,1]
   w=[.67,.8,.97,.46]
  else:
   control=[*head,throttle,[-.831,.021,1.344],[.831,.021,1.344]]
   w=[.84,.57,.68,.38]
  c=lens(ob,control,target,w,deformed=True)
  delta=project(control,c)-target
  result[key]={'camera':c.tolist(),'anchorMeanPx':round(np.linalg.norm(delta,axis=1).mean(),3)}
 return result
def measurement(cams=None):
 from injector import port,slash,stadium,opening
 obs=read('snot06.json')
 if cams is None:cams=read('snot06-camera.json')
 photo=lambda key:cams[key]['camera']
 def score(a,b,src):
  src=np.array(src);a=np.array(a);b=np.array(b)
  assert a.shape==b.shape==src.shape
  err=lambda x:np.linalg.norm(x-src,axis=-1)
  return dict(n=len(a),meanPx=[round(float(err(x).mean()),2) for x in [a,b]],
              maxPx=[round(float(err(x).max()),2) for x in [a,b]])
 def intake(new):
  c=photo('scoop')
  if new:x,r,z,h=.254,.164,2.003,.001
  else:x,r,z,h=.26,.162,2.078,0.
  u=(opening if new else stadium)(x,r,128)
  dx=np.linspace(-x,x,311)
  u=np.vstack([u,np.c_[dx,r+dx*0],np.c_[dx,-r+dx*0]])
  v=proj(np.c_[u[:,0],u[:,1]+1.493+h,u[:,0]*0+z],c)
  return v[np.argmin(np.linalg.norm(v[None]-np.array(obs['scoop']['lip'])[:,None],axis=2),axis=1)]
 # The registration uses the three spindle centres and the rear end.
 # Measure the outside of the rolled section separately.
 out={'mouth of scoop':score(intake(False),intake(True),obs['scoop']['lip'])}
 def rings(new):
  pts=[]
  for j in range(4):
   if new:c,a,cut,r=port(j)
   else:
    a=unit(R+U*.536+B*.103)
    c=np.array([1.164-.013*j,.432-.009*j,.001+.1366*j])+a*.012
    cut=a;r=.0578
   v,s=slash(c,a,cut,r,145)
   pts.append(np.vstack([c,c+v+s]))
  p=np.array(pts[::-1])
  return aligned(p.reshape(-1,3)).reshape(p.shape)
 old=rings(False);new=rings(True)
 for key in ['fire','sweep','run','blast']:
  c=photo(key)
  row=out[key]=score(project(old[:,0],c),project(new[:,0],c),obs[key]['lips'])
  if 'lead'in obs[key]:
   # Compare section shape independently from camera translation.
   def extent(r):
    lead=project(r[0,1:],c)
    top,bottom=lead[np.argmin(lead[:,1])],lead[np.argmax(lead[:,1])]
    return [top,bottom]-(top+bottom)/2
   t=np.array(obs[key]['lead'])
   out[key+' first cut']=score(extent(old),extent(new),t-t.mean(0))
   row['leadHeightPx']=[round(float(np.ptp(project(r[0,1:],c)[:,1])),1) for r in [old,new]]+[float(np.ptp(t[:,1]))]
 return out

def throttle_sweep():
 # Follow the *rigid* exported disc through the deformed seat, then
 # invert the cage on those points to measure radial clearance. The shaft
 # and its bearings deliberately intersect. They are outside this test.
 t=np.linspace(0,np.pi*2,80,endpoint=False)
 w=np.linspace(0.,1.411,27)
 gaps=[];depth=[];worst=0.
 for x in [-.251,0.,.251]:
  center=np.array([x,1.493,1.983])
  corners=np.vstack([center+(.11435*np.cos(t)[:,None])*R+(.11435*np.sin(t)[:,None])*U+h*F for h in [-.00392,.00392]])
  pivot=aligned([np.array([0.,1.493,1.983])])[0]
  p=aligned(corners)-pivot
  a=np.cos(w[:,None]);b=np.sin(w[:,None])
  target=np.stack([p[None,:,0]+a*0,p[None,:,1]*a+p[None,:,2]*b,p[None,:,2]*a-p[None,:,1]*b],axis=2).reshape(-1,3)+pivot
  raw=target.copy()
  for _ in range(6):raw+=target-aligned(raw)
  worst=max(worst,np.linalg.norm(aligned(raw)-target,axis=1).max())
  r=raw-center
  gaps.extend(.1187-np.linalg.norm(r[:,:2],axis=1))
  depth.extend(.129+r[:,2])
 return dict(samples=len(gaps),radialMinMm=round(min(gaps)*1000.,3),rearMinMm=round(min(depth)*1000.,3),inverseErrorMm=round(worst*1000.,5))

def collector_gaps():
 from injector import port
 # Perpendicular distance between the parallel centres just behind
 # the cut. A radial measure at this station only.
 result=[]
 for j in range(3):
  c,a,_,r=port(j)
  p=port(j+1)[0]
  result.append(round((np.linalg.norm(np.cross(a,p-c))-2*r)*1000.,3))
 return result

def uncertainty():
 # Deliberately stress the choices of marked points and framing.
 # Use a paired random camera for each row and never optimize it per model.
 from injector import port
 data=read('snot06.json')
 cameras=read('snot06-camera.json')
 models=[aligned([[1.164-.013*j,.432-.009*j,.001+.1366*j]+.012*unit(R+U*.536+B*.103)for j in range(4)]),
         aligned([port(j)[0]for j in range(4)])]
 out={};rng=np.random.default_rng(2063)
 for key in ['fire','sweep','run','blast']:
  c=np.array(cameras[key]['camera'])
  points=np.array(data[key]['lips'])
  bound=8 if key in ['fire','sweep']else 3
  delta=[]
  for i in range(160):
   p=points+rng.uniform(-bound,bound,size=points.shape)
   cc=c.copy()
   cc[:3]+=rng.uniform([-1.,-.8,-.5],[1.,.8,.5])
   cc[3:5]*=rng.uniform(.993,1.007,2)
   cc[5:7]+=rng.uniform(-bound,bound,size=2)
   e=[np.linalg.norm(project(q[::-1],cc)-p,axis=1).mean() for q in models]
   delta.append(e[1]-e[0])
  out[key]=dict(probes=len(delta),improved=int(np.sum(np.asarray(delta)<0)),
    changePx05_50_95=np.percentile(delta,[5,50,95]).round(2).tolist(),markAndOriginPx=bound)
 return out

if __name__=='__main__':
 obs=read('snot06.json')
 views=cameras(obs)
 (root/'snot06-camera.json').write_text(json.dumps(views,indent=1)+'\n')
 for key,x in views.items():
  c=x['camera']
  print(key,np.round(c,2), x.get('anchorMeanPx',''))
  if 'lips' in obs[key]:print('   tips',project(oldJets[::-1],c).round().astype(int).tolist())
  if key=='scoop':print('  lip',proj([[-.422,1.493,2.094],[.422,1.493,2.094],[0,1.655,2.094],[0,1.331,2.094]],c).round().astype(int).tolist())
 print(json.dumps(measurement(views),indent=1))
 print(throttle_sweep(),collector_gaps())
