"""Solve a plausible suspension and steering pose, leaving every panel unchanged.
The pose is used for illustrative studio comparisons. Model dimensions and the
physical setup are always defined by the neutral master.
"""
from metrology import *
import math,time
from math import sin,cos
from marks import anchors
from cage import move

def sprung(dz):
 h,p,r,a=dz
 engine=np.array([[1,0,0],[0,cos(p),-sin(p)],[0,sin(p),cos(p)]])
 roll=np.array([[cos(r),-sin(r),0],[sin(r),cos(r),0],[0,0,1]])
 steering=np.array([[cos(a),0,sin(a)],[0,1,0],[-sin(a),0,cos(a)]])
 rot=engine@roll
 org=np.array([0,.43,0])
 return rot,org+[0,h,0]-rot@org,steering
def pose(P,w,hubs,d):
 rot,p,steer=sprung(d)
 q=P.copy();on=(w==0);q[on]=P[on]@rot.T+p
 for j in (2,4):
  on=(w==j)
  q[on]=(P[on]-hubs[j])@steer.T+hubs[j]
 return q

def solve(i,k,source):
 P,F,W,hubs=source
 mode=['art','film'][k]
 cfg=json.load(open(f'align/match{i}.json'))
 cam=np.array(cfg[mode])
 app=View(i,k,2)
 # Material correspondences registered on the reference mesh using the original traces.
 raw,w0,f0,h=model(i)
 app.render(raw,f0,app.cam)
 guide=np.array([list(x[:4])+([1.] if len(x)<5 else [x[4]])for x in anchors[i][k]],float)
 idx,weight=app.pick(np.rint(guide[:,:2]*app.S).astype(int),f0)
 L0=np.einsum('nm,nmk->nk',weight,raw[idx])
 lw=w0[idx[:,0]]
 L=move(i,L0,lw,h,np.array(cfg['ctrl']))
 gt=guide[:,2:4]
 # A short travel adjustment front and rear, and a steer angle. Only the raised film
 # shots have a moderately wider range for front-to-rear weight transfer.
 elevated=k and i in (0,3)
 scale=np.array([3.17,2.41,2.11,.179,5.27,8.25,9.1,.093 if elevated else .042,.051 if elevated else .021,.041,.201])
 x=np.zeros(11)
 def decode(u):
  y=u*scale
  aa=cam+y[:7];aa[3]=np.clip(cam[3]*math.exp(y[3]),5.05,34.)
  # Keep the virtual lens above the floor
  aa[1]=max(aa[1],np.rad2deg(np.arcsin(-.758/aa[3])))
  return aa,y[7:]
 def evalPoints(Q,t,x):
  cam,d=decode(x);return project(pose(Q,t,hubs,d),cam)
 def linearize(Q,t,x,Y,a,s):
  uv=evalPoints(Q,t,x)
  residual=Y-uv
  B=np.empty((len(Q),2,len(x)))
  for z in range(len(x)):
   y=x.copy();y[z]+=.0003
   B[:,:,z]=(evalPoints(Q,t,y)-uv)/.0003
  k=a/(1.+(np.linalg.norm(residual,axis=1)/s)**2)**.282
  return B*k[:,None,None],residual*k[:,None]
 def system(x,j):
  c,d=decode(x)
  Q=pose(P,W,hubs,d)
  app.render(Q,F,c)
  take=app.trace[::max(1,len(app.trace)//900)]
  ref=app.query[::max(1,len(app.query)//900)]
  to=tree.query(take)[1]
  back=cKDTree(app.trace).query(ref)[1]
  XX=np.vstack([take,app.trace[back]])
  YY=np.vstack([app.query[to],ref])/app.S
  face,bary=app.pick(XX,F)
  f=np.einsum('nt,ntk->nk',bary,P[face])
  u=W[face[:,0]]
  A,d0=linearize(f,u,x,YY,math.sqrt(13.51/len(f)),10.3 if j<6 else 5.3)
  B,d1=linearize(L,lw,x,gt,.155*np.sqrt(guide[:,4]),9)
  return np.concatenate([A,B]).reshape(-1,len(x)),np.vstack([d0,d1]).ravel()
 tree=cKDTree(app.query)
 best=None
 for j in range(24):
  A,b=system(x,j)
  if j==0:first=app.iou
  P0=np.diag([1,1,1,1,1,1,1,.9,1,1,.55])*.887
  if j>=7:
   obj=1.-app.iou+.0006*(x@P0@x)
   if best is None or obj<best[0]:best=obj,x.copy()
  dx=np.linalg.solve(A.T@A+P0,b@A-P0@x)
  x=np.clip(x+dx*.933,-2.25,2.25)
  # Avoid contact with body stops. Signed displacement in metres at each axle.
  _,d=decode(x)
  h,p,r,a=d
  FZ=h-p*hubs[2,2];RZ=h-p*hubs[1,2]
  bottom=[.033,.036,.036,.042,.064,.045,.043,.057][i]
  ceiling=.204 if elevated else .107
  FZ,RZ=np.clip([FZ,RZ],-bottom,ceiling)
  p=(RZ-FZ)/(hubs[2,2]-hubs[1,2]);h=FZ+hubs[2,2]*p
  r=np.clip(r,-bottom*.88,bottom*.88)
  x[7:10]=np.array([h,p,r])/scale[7:10]
 z=best[1]
 system(z,27)
 c,d=decode(z)
 print(i,mode,np.round([first,app.iou],5),np.round(d,4),np.round(c,3),flush=True)
 app.preview(f'tmp/pose{i}-{mode}.jpg')
 return dict(base=float(first),posed=float(app.iou),camera=c.tolist(),stance=d.tolist())
def main(i):
 source=geometry(i,'Browser',rig=True)
 opts={mode:solve(i,k,source)for k,mode in enumerate(['art','film'])}
 Path(f'align/attitude{i}.json').write_text(json.dumps(opts,indent=1))
if __name__=='__main__':
 for ch in sys.argv[1]:main(int(ch))

