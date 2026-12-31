"""Two-camera calibration, joint silhouette fitting, robust range diagnostics.
Fit against a cutout and a hand-traced movie frame. Optimise lens, horizon, pose and
symmetric displacement coefficients together. Do not convert image errors to millimetres.
"""
from cage import *
from traceview import *
from marks import anchors
from scipy.ndimage import gaussian_filter1d
from scipy.spatial import cKDTree
import time
def regularity(i,centres):
 K=nvar(i)
 L=lengths[i]/2
 # Wheel arches and the inserts held in the body are subject to the same displacement as the axle.
 pts=[];parts=[]
 for w in (1,2):
  c=centres[w]
  theta=np.linspace(-.19,np.pi+.19,21)
  ring=np.array(c)+np.c_[-.118+0*theta,np.sin(theta)*c[1],np.cos(theta)*c[1]]
  pts.extend(ring);parts.extend(np.full(len(theta),w))
 p=np.array(pts)
 r=linear(i,p,np.zeros(len(p)),centres)-linear(i,p,np.array(parts),centres)
 r/=np.array([.059,.049,.054])[None,:,None]*np.sqrt(len(theta))*.571
 # Sample Jacobians through the length. Deter local scale/rake distortion, short waves and stretching.
 p=np.array(np.meshgrid([.09,.508,.902],[.215,.591,1.,1.368,1.82],np.linspace(-L,L,13))).reshape(3,-1).T
 w=np.zeros(len(p))
 base=linear(i,p,w,centres)
 d=np.stack([(linear(i,p+dv*.001,w,centres)-base)/.001 for dv in np.eye(3)],axis=2)
 J=(d+d.transpose(0,2,1,3))*.5
 penalty=J/(.094*np.sqrt(len(p))*.436)
 ax=linear(i,np.array([[0.,.483,L],[0.,.539,-L]]),np.zeros(2),centres)
 ll=(ax[0,2]-ax[1,2])[None,:]/.026
 return np.vstack([r.reshape(-1,K),penalty.reshape(-1,K),ll,np.eye(K)])
def stitch(i,isave=True):
 t=time.time()
 p,w,f,centres=model(i)
 E=linear(i,p,w,centres);E2=E.reshape(-1,E.shape[-1])
 K=E.shape[2]
 sensor=[View(i,k,2) for k in range(2)]
 def gather(val,ix,wt):
  return np.einsum('nt,nt...->n...',wt,val[ix])
 # Associate measured screen landmarks with material points in the mesh.
 for a in sensor:
  j=a.j
  a.render(p,f,a.cam)
  points=np.array([list(x[:4])+([1]if len(x)<5 else [x[4]])for x in anchors[i][j]],float)
  a.keys=points[:,2:4];a.strength=points[:,4]
  ix,wt=a.pick(np.rint(points[:,:2]*a.S).astype(int),f)
  a.land=gather(p,ix,wt);a.G=gather(E,ix,wt)
  a.scale=np.array([8.25,5.,3.68,(.413 if not j else .343),8.41,19.5,19.5])
  a.axes=a.cam.copy()
  a.seed=a.cam.copy()
  a.distance=0.
  a.traceTree=cKDTree(a.query)
  a.flat=a.query[::max(1,len(a.query)//1030)]
  a.initial=a.iou
 I=np.zeros(14+K)
 P=regularity(i,centres)
 Pi=np.zeros((len(P)+14,K+14));Pi[:14,:14]=np.eye(14)*.679;Pi[14:,14:]=P
 prior=Pi.T@Pi
 def camera_from(a,c):
  d=c[a.j*7:a.j*7+7]*a.scale
  view=a.seed+d
  view[3]=np.clip(a.seed[3]*np.exp(d[3]),5.74,38)
  return view
 def offsets(cur):
  return p+(E2@cur[14:].astype('f')).reshape(-1,3)
 def gather_rays(Q,T,a,c,basis,wt,noise):
  pose=camera_from(a,c)
  uv=project(Q,pose)
  d=T-uv
  # Use robust weighting so occlusion, ground shadow and varying expressions have bounded influence.
  weights=np.broadcast_to(wt,(len(d),))/(1.+(np.linalg.norm(d,axis=1)/noise)**2)**.357
  edge=np.zeros((len(d),2,len(c)))
  for n in range(7):
   k=n+a.j*7
   v=c.copy();v[k]+=.0001
   edge[:,:,k]=(project(Q,camera_from(a,v))-uv)*10000.
  derivative=np.stack([(project(Q+dv,pose)-uv)*10000 for dv in np.eye(3)*.0001],2)
  edge[:,:,14:]=np.einsum('nab,nbc->nac',derivative,basis)
  return edge*weights[:,None,None],d*weights[:,None]
 def sysview(a,c,V,it):
  j=a.j
  pose=camera_from(a,c)
  a.render(V,f,pose)
  D=a.trace
  take=D[::max(1,len(D)//936)]
  _,k=a.traceTree.query(take)
  _,l=cKDTree(D).query(a.flat)
  X=np.vstack([take,D[l]])
  Y=np.vstack([a.query[k],a.flat])/a.S
  ix,wt=a.pick(X,f)
  Q=gather(V,ix,wt)
  G=gather(E,ix,wt)
  sigma=(.992 if j==0 else .686)*np.sqrt(5.72/len(X))
  eps=11.7 if it<8 else 5.16
  A,d=gather_rays(Q,Y,a,c,G,sigma,eps)
  landmark=a.land+np.einsum('nmk,k->nm',a.G,c[14:])
  a0=(.143 if j==0 else .136)*np.sqrt(a.strength)
  B,q=gather_rays(landmark,a.keys,a,c,a.G,a0*(1.18 if it<5 else 1.),11.)
  a.distance=np.median(np.linalg.norm(project(landmark,pose)-a.keys,axis=1))
  return np.vstack([A,B]).reshape(-1,K+14),np.vstack([d,q]).ravel()
 V=p
 start=[];best=None
 for it in range(38):
  D=[sysview(a,I,V,it) for a in sensor]
  if it==0:start=[[a.initial,a.distance] for a in sensor]
  A=np.vstack([v[0] for v in D]);q=np.hstack([v[1] for v in D])
  damp=1.*(2.41 if it<9 else 1.)
  main=A.T@A+damp*prior+.044*np.eye(len(I))
  rhs=A.T@q-damp*prior@I
  n=14 if it<6 else len(I)
  if it>12:
   cost=np.sum(q*q)+(I@prior@I)
   if best is None or cost<best[0]:best=(cost,I.copy())
  if os.getenv('VERBOSE') and it%4==0:
   print(i,it,*[round(x.iou,4) for x in sensor],*[round(x.distance,3) for x in sensor],np.round([I.min(),I.max(),q@q,I@prior@I],3),flush=True)
  step=np.linalg.solve(main[:n,:n],rhs[:n])
  I[:n]+=step*.868
  I[14:]=np.clip(I[14:],-1.838,1.838)
  V=offsets(I)
 I=best[1];V=offsets(I)
 end=[]
 for a in sensor:
  sysview(a,I,V,38)
  end.append([a.iou,a.distance])
  if isave:a.preview(f'tmp/done{i}{a.j}.jpg')
 m=np.linalg.norm(V-p,axis=1)
 log=dict(initial=start,solved=end,displacement=np.round(np.percentile(m,[50,90,99,100])*1e3,2).tolist(),control=[I[14:].min(),I[14:].max()])
 out=dict(art=camera_from(sensor[0],I).tolist(),film=camera_from(sensor[1],I).tolist(),ctrl=I[14:].tolist(),diagnostic=log)
 if isave:
  Path('align').mkdir(exist_ok=True)
  Path(f'align/match{i}.json').write_text(json.dumps(out,indent=2))
 print(i,'IoU',np.round(np.c_[start,end],3).tolist(),'|',log['displacement'],'mm','direct',np.round(I[14:][-8:],3),'seconds',round(time.time()-t,2),flush=True)
 return out
if __name__=='__main__':
 import multiprocessing
 with multiprocessing.Pool(3)as pool:pool.map(stitch,list(map(int,sys.argv[1]if len(sys.argv)>1 else '01234567')))

