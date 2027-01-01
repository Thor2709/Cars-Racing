"""Robust correction to the Zandvoort T3 cross-section on the AHN6 ground returns.
Run from track using the original game.npz. The mesh centreline plan and the left
and right edges have an exact null horizontal and edge elevation displacement.
"""
import json
from pathlib import Path
from bank06 import points
from field import road,interp,s,L,station,height
from scipy.interpolate import BSpline
from scipy import sparse
from scipy.sparse.linalg import spsolve
import numpy as np
def data():
 pts=points()
 t,x,y,intensity=pts.T
 h=interp(t,road[:,5]);u=x/h
 use=(t>=727)&(t<=866)&(abs(x)<h-.21)
 residual=y-height(t,x)
 return tuple(v[use]for v in [t,x,u,h,residual])
def model(t,u,lim='odd',du=.125):
 def base(z,c,side=False):
  d=(c[1]-c[0])
  k=np.r_[c[0]-d*np.arange(3,0,-1),c,c[-1]+d*np.arange(1,4)]
  vals=BSpline.design_matrix(np.clip(z,min(c),max(c)),k,3,False).toarray()
  if not side or lim=='flat':return vals[:,3:-3]
  vals[:,2]-=vals[:,0];vals[:,-3]-=vals[:,-1]
  return vals[:,2:-2]
 b=base(t,np.arange(728.,864.1,8.))
 v=base(u,np.arange(-1.,1.001,du),True)
 n,m=b.shape[1],v.shape[1]
 return sparse.csr_matrix(np.einsum('ij,ik->ijk',b,v).reshape(len(t),-1)),n,m
def targets(t,x,u,h,y,sel):
 # Direct plane regression, without distortion of sample weights by lateral sampling density.
 window=(np.abs(y)<.077)&sel
 ii=[];jj=[];values=[];labels=[]
 for a in np.arange(750,845.01,5.):
  mask=window&(np.abs(t-a)<2.5)
  for b in [-.828,-.414,0.,.414,.828]:
   j=np.where(mask&(np.abs(u-b)<.124))[0]
   if len(j)<33:continue
   A=np.stack([np.ones(len(j)),t[j]-a,x[j]],1)
   coef=np.linalg.pinv(A)[2]
   ii.extend([len(labels)]*len(j));jj.extend(j);values.extend(coef)
   labels.append((a,b))
 return sparse.coo_matrix((values,(ii,jj)),shape=(len(labels),len(t))).tocsr(),np.array(labels)
def training(T,X,U,H,res,border='odd',du=.125,scale=10.):
 M,n,m=model(T,U,border,du)
 I=sparse.eye(n*m)
 D=sparse.kron(sparse.csr_matrix(np.diff(np.eye(n),n=2,axis=0)),sparse.eye(m))
 E=sparse.kron(sparse.eye(n),sparse.csr_matrix(np.diff(np.eye(m),n=2,axis=0)))
 prior=I*1.15+D.T@D*12+E.T@E*5
 def solve(keep):
  A=M[keep];y=res[keep];weight=np.ones(len(y))
  Q,_=targets(T,X,U,H,res,keep)
  R=(Q@M)*scale
  P=prior+R.T@R
  bias=R.T@(Q@res*scale)
  for j in range(5):
   W=A.T@sparse.diags(weight)
   k=spsolve(W@A+P,W@y+bias)
   weight=1/np.sqrt(1+((y-A@k)/.018)**2)
  return k
 return M,solve
def score(a,scale=1e3):
 return [round(float(x)*scale,4)for x in [np.mean(abs(a)),np.sqrt(np.mean(a**2)),np.median(a),np.percentile(abs(a),90)]]
def trial(T,X,U,H,res,border='odd',du=.125,scale=10.):
 M,solve=training(T,X,U,H,res,border,du,scale)
 test=(T>=740)&(T<852)
 holdout=np.zeros(len(T));folds=[]
 # Contiguous strips, each 2.5 m wide. AHN6 informed the baseline.
 for j in range(4):
  hold=(np.floor(T/2.5).astype(int)%4==j)
  k=solve(~hold)
  change=M@k
  holdout[hold]=change[hold]
  sub=hold&test
  folds.append([int(sub.sum()),score(res[sub]),score((res-change)[sub])])
 Q,labels=targets(T,X,U,H,res,T>0)
 full=solve(np.ones(len(T),dtype=bool))
 exact=M@full
 out={'edge_mode':border,'interval':du,'plane_weight':scale,
      'folds':folds,'regions':{},'largest_change_mm':round(float(np.max(np.abs(exact)))*1000,4)}
 for r0 in [-.828,-.414,0.,.414,.828]:
  near=(abs(U-r0)<.124)&test
  match=(labels[:,1]==r0)
  out['regions'][str(r0)]=dict(before=score(res[near]),held=score((res-holdout)[near]),
    slope_before=score((Q@res)[match],180/np.pi),slope_held=score((Q@(res-holdout))[match],180/np.pi),
    slope_fit=score((Q@(res-exact))[match],180/np.pi))
 out.update(total=[score(res[test]),score((res-holdout)[test])],slope=[
   score(Q@res,180/np.pi),score(Q@(res-holdout),180/np.pi)])
 return full,out
def independent(t,x,u,h,res,settings):
 M,solve=training(t,x,u,h,res,*settings)
 test=(t>=740)&(t<852)
 change=np.zeros_like(t)
 for j in range(5):
  hold=(np.floor((t-1.75)/5.).astype(int)%5==j)
  k=solve(~hold)
  change[hold]=(M@k)[hold]
 right=(abs(u-.828)<.124)&test
 Q,label=targets(t,x,u,h,res,test)
 return dict(overall=[score(res[test]),score((res-change)[test])],
   outside=[score(res[right]),score((res-change)[right])],
   slope=[score(Q@res,180/np.pi),score(Q@(res-change),180/np.pi)])
def angles(t,x,u,h,res,delta):
 ha=height(t,x)-interp(t,road[:,2])
 hb=ha+res
 def at(s,lateral):
  i=(abs(t-s)<2.5)&(abs(x/h-lateral)<.124)
  reg=np.stack([np.ones(i.sum()),t[i]-s,x[i]],1)
  fit=lambda y,a:np.linalg.lstsq(reg[a],y[i][a],rcond=None)[0]
  sample=abs(hb[i]-reg@fit(hb,slice(None)))<.086
  return [int(sample.sum()),*[round(float(np.degrees(np.arctan(fit(y,sample)[2]))),4)for y in (hb,ha,ha+delta)]]
 return {str(s):[at(s,a)for a in (-.828,0.,.828)]for s in [765.,775.,785.,795.,805.,815.,825.]}
def export(z,settings,k,results):
 t,x,u,h,res=z
 assert settings==('odd',1/12,18)
 # Ghost coefficients ensure exact edge height and retain a fitted crossfall.
 grid=np.zeros((20,27))
 grid[3:-3,2:-2]=k.reshape(14,23)
 grid[:,0]=-grid[:,2];grid[:,-1]=-grid[:,-3]
 q=np.rint(grid*1e5)
 assert np.max(abs(q))<32767
 grid=q/1e5
 dest=Path('../build/env/bowl06.bin')
 dest.with_suffix('.next').write_bytes(q.astype('<i2').tobytes())
 dest.with_suffix('.next').replace(dest)
 def line(a,b):return model(np.array(a),np.array(b),*settings[:2])[0]@grid[3:-3,2:-2].ravel()
 ss,uu=np.meshgrid(np.arange(727,866,3.31),np.linspace(-1,1,17))
 ap,bp=ss.ravel(),uu.ravel()
 sample=line(ap,bp)
 slope=(line(ap,np.minimum(1.,bp+.00001))-line(ap,np.maximum(-1.,bp-.00001)))/np.where(abs(bp)<1,.00002,.00001)
 probe=[list(map(float,e)) for e in zip(ap,bp,sample,slope)]
 c=line(t,u)
 diff=np.abs(c-model(t,u,*settings[:2])[0]@k)
 assert diff.max()<.000006
 d=dict(title='Hugenholtz height and crossfall from AHN6 class 2 ground returns',source='AHN6_2026_C_97000_489000.LAZ',points=len(t),
   edge='Cubic B-spline displacement in station and normalized transverse coordinate. Odd ghost coefficients enforce zero height change at both edges. The horizontal alignment is unchanged. 8 m between station knots, 1/12 of a half-width between transverse controls.',
   explanation='Score vectors give mean absolute, RMS, signed median and 90th absolute percentile. Heights in mm. Slope error expressed as degrees of residual gradient using a small-angle approximation. Independent angles below use atan for each surface. Four folds of 2.5 m strips. A separate five-fold check shifts the origin and holds back 5 m lengths. Both are within one survey. The base polynomial already used AHN6.',
   sweeps=results,choice=[*settings],agreement=independent(*z,settings),
   byte_count=dest.stat().st_size,max_difference_after_quantization_mm=round(float(diff.max())*1000,6),
   crossfall_legend='For each station in metres, inside / centre / outside. Count, AHN6, original and corrected crossfall in degrees.',
   crossfall=angles(*z,c),test_legend='Station, fraction of half width, vertical offset in m, derivative with respect to that fraction.',
   probes=np.round(np.array(probe),8).tolist())
 path=Path('../docs/Bowl06Study.json');path.write_text(json.dumps(d,indent=1)+'\n')
 print('Probe count',len(probe),'Independent',d['agreement'])
 print('795m',d['crossfall']['795.0'])
if __name__=='__main__':
 z=data()
 print('samples',len(z[0]),flush=True)
 results=[];selection=None
 for border,n,scale in [('flat',8,0),('odd',8,0),('odd',8,8),('odd',8,18),('odd',10,13),('odd',12,18),('flat',12,18)]:
  config=(border,1/n,scale)
  k,out=trial(*z,*config)
  print(border,n,scale,'max',out['largest_change_mm'],'held RMS mm',out['total'][1][1],'plane',out['slope'][1][1],flush=True)
  results.append(out)
  if config==('odd',1/12,18):selection=(config,k)
 export(z,*selection,results)
