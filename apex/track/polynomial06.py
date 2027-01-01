"""Constrained recalibration of the interior of Hugenholtz.
Use two smooth basis functions which vanish at the median and either road edge.
Read-only exploratory fit. The accepted correction lives in refine06.py.
"""
from bank06 import *
from scipy.interpolate import BSpline
def data():
 pts=points()
 t,x,y,i=pts.T
 h=interp(t,road[:,5]);u=x/h
 use=(t>=727)&(t<=862)&(abs(x)<h-.22)
 residual=y-height(t,x)
 print('samples',use.sum())
 return t[use],x[use],u[use],h[use],residual[use]
def matrix(t,u):
 # Regular cubic controls and soft ends to preserve the transition into the approaches.
 a0=736.;a1=856.;spacing=10.
 knots=np.arange(a0-3*spacing,a1+3*spacing+.5,spacing)
 b=BSpline.design_matrix(np.clip(t,a0,a1),knots,3,extrapolate=False).toarray()
 weight=ramp(t,736.,757.)*ramp(t,856.,836.)
 b*=weight[:,None]
 A=b*(u*(1.-u*u))[:,None]
 B=b*(u*u*(1.-u*u))[:,None]
 return b,np.c_[A,B]
def solve(t,u,res,keep):
 b,M=matrix(t[keep],u[keep])
 left=M.copy();y=res[keep].copy()
 count=b.shape[1];V=np.eye(count*2)
 D=np.diff(V[:count],axis=0,n=2)
 prior=np.r_[V*1.5,D*8.4,np.roll(D,count,axis=1)*8.4]
 w=np.ones(len(y))
 for j in range(6):
  d=left.T*w
  v=np.linalg.solve(d@left+prior.T@prior,d@y)
  w=1./np.sqrt(1.+((y-left@v)/.017)**2)
 return v
def score(a):
 return [float(round(x*1e3,3))for x in [np.mean(abs(a)),np.sqrt(np.mean(a**2)),np.median(a),np.percentile(abs(a),90)]]
def predict(t,u,k):
 b,M=matrix(t,u)
 return M@k
def trial():
 t,x,u,h,res=data()
 eligible=(t>=740)&(t<852)
 folds=[]
 for j in range(4):
  hold=(np.floor(t/2.5).astype(int)%4==j)
  k=solve(t,u,res,~hold)
  delta=predict(t,u,k)
  m=hold&eligible
  before=score(res[m]);after=score((res-delta)[m])
  folds.append([int(m.sum()),before,after])
  print(j,before,after)
 k=solve(t,u,res,t>0)
 correction=predict(t,u,k)
 inside=(t>=740)&(t<852)
 for a in [-.83,0.,.83]:
  near=(abs(u-a)<.125)&inside
  print('slice',a,score(res[near]),score((res-correction)[near]))
 b=matrix(s,0*s)[0];a,z=np.split(k,2)
 vals=np.c_[b@a,b@z]
 print('extents',vals.min(0),vals.max(0))
 print('max offset',abs(correction).max()*1000)
 print('t, correction to inner/central/outer angle, in degrees')
 for a in np.arange(755.,846.,10.):
  f=interp(a,vals)
  print(a,(np.degrees((f[0]*(1.-3*np.array([.828,0.,.828])**2)+f[1]*(2*np.array([-.828,0.,.828])-4*np.array([-.828,0.,.828])**3))/interp(a,road[:,5]))).round(3))
 return vals,folds

# Second exploratory fit. Leave both slope and height fixed at the edge.
from scipy import sparse
from scipy.sparse.linalg import spsolve
def fitgrid(t,u,res):
 ds=8.;du=.125
 xc=np.arange(728.,864.1,ds);uc=np.arange(-1.,1.01,du)
 def model(a,b):
  def base(z,c):
   d=(c[1]-c[0])
   k=np.r_[c[0]-d*np.arange(3,0,-1),c,c[-1]+d*np.arange(1,4)]
   vals=BSpline.design_matrix(np.clip(z,min(c),max(c)),k,3,False)
   return vals[:,3:-3].toarray()
  X=base(a,xc);U=base(b,uc)
  xv,uv=X.shape[1],U.shape[1]
  return sparse.csr_matrix(np.einsum('ij,ik->ijk',X,U).reshape(len(X),-1)),xv,uv
 M,n,m=model(t,u)
 I=sparse.eye(n*m)
 Dx=sparse.kron(sparse.csr_matrix(np.diff(np.eye(n),n=2,axis=0)),sparse.eye(m))
 Dy=sparse.kron(sparse.eye(n),sparse.csr_matrix(np.diff(np.eye(m),n=2,axis=0)))
 prior=I*1.33+Dx.T@Dx*12+Dy.T@Dy*5
 def solve(keep):
  A=M[keep];y=res[keep];weight=np.ones(len(y))
  for j in range(4):
   D=A.T@sparse.diags(weight)
   k=spsolve(D@A+prior,D@y)
   weight=1/np.sqrt(1+((y-A@k)/.018)**2)
  return k
 test=(t>=740)&(t<852)
 def score2(v):return [float(z)for z in score(v)]
 holdout=np.zeros(len(t));folds=[]
 for j in range(4):
  hold=(np.floor(t/2.5).astype(int)%4==j)
  k=solve(~hold)
  change=M@k
  holdout[hold]=change[hold]
  sub=hold&test
  folds.append([int(sub.sum()),score2(res[sub]),score2((res-change)[sub])])
  print(j,folds[-1])
 for r0 in [-.83,0.,.83]:
  near=(abs(u-r0)<.124)&test
  print('region',r0,score2(res[near]),score2((res-holdout)[near]))
 k=solve(np.ones(len(t),dtype=bool))
 print('max',np.max(abs(M@k))*1e3)
 for a in [765,775,785,795,805,815,825]:
  w=interp(a,road[:,5])
  up=np.arange(-.95,.951,.005)
  sub=(np.abs(t-a)<2.5)
  vals=[]
  total=M@k
  for c in [-.828,0.,.828]:
   f=(abs(u-c)<.124)&sub
   slope=np.polyfit(u[f],total[f],1)[0]/w
   vals.append(round(float(np.degrees(np.arctan(slope))),3))
  print(a,'correction',vals)
 return k
if __name__=='__main__':
 trial()
 t,x,u,h,res=data();fitgrid(t,u,res)
