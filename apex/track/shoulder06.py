"""Local rebuild of the two Turn 9 shoulders and the exit to Turn 10.
From apex/track use python shoulder06.py [--rebuild]. Uses the unchanged
game.npz and land.npz survey caches from 06 E. Stage the survey and old
results in cache/shoulder06 or supply a directory with --source. All input
assets supplied with older checkpoints remain unmodified.
"""
from field import *
from pathlib import Path
from scipy.interpolate import BSpline,LinearNDInterpolator
from scipy.sparse import csr_matrix,diags,eye,kron,vstack
from scipy.sparse.linalg import spsolve
from apron import M
from kerb06 import scan,analyse
import argparse,laspy,json,shutil
from land import pack
from scipy.spatial import Delaunay
zones=[(-1,2025.,2193.),(1,2191.24,2219.66),(-1,2279.,2315.)]
default=Path("cache/shoulder06")
env=Path('../build/env')

def match():
 rows=[]
 root=Path('../../Zandvoort/Circuit')
 for file in sorted(root.glob('AHN6_2026_C_9*.LAZ')):
  print(file.name,flush=True)
  f=laspy.read(file)
  x=np.asarray(f.x)-97000;z=490200-np.asarray(f.y)
  ok=(x>=758.) & (x<1300.) & (z>=755.) & (z<1300.)
  pts=np.c_[x[ok],z[ok],np.asarray(f.z)[ok],f.intensity[ok],np.asarray(f.classification)[ok]]
  rows.append(pts)
  del f,x,z,ok,pts
 a=np.vstack(rows);del rows
 t,d=station(a[:,:2]);m=abs(d)-interp(t,road[:,5])
 return np.c_[a,t,d,m]
def surface(t,m,sign=1,raw=None,model=None):
 if raw is None:
  raw=np.fromfile(src/'runoff.bin','u1').reshape(N,2,-1)
 v=raw[:,int(sign>0),2:].reshape(N,len(M),3)
 z=v[:,:,:2].copy().view('<u2').reshape(N,len(M))*.001
 k=np.clip(np.searchsorted(M,m),1,len(M)-1)
 r0=np.clip((m-M[k-1])/(M[k]-M[k-1]),0.,1.)
 h=interp(t,z)
 j=np.arange(len(t))
 y=h[j,k-1]*(1-r0)+h[j,k]*r0
 q=interp(t,original if model is None else model)
 x=sign*(q[:,5]+m)
 v=height(t,x)
 y=v+np.clip((m-.221)*2.1,0.,1.)*(y-v)
 w=q[:,9+int(sign>0)]
 u=np.clip((m-.085)/w.clip(.012),0,1)
 b=np.where(w>.02,np.minimum(w/.34,1)*.044*np.sin(u*np.pi),0)
 if model is not None:
  mask=blend(t,sign)
  blend2=np.maximum(np.clip((m-.221)*2.1,0.,1.),mask*ramp(m,.117,.354))
  y=v+blend2*(h[j,k-1]*(1-r0)+h[j,k]*r0-v)
  b*=1.-mask*(1.-.004/.044)
 return y-v,b
def section(sign,lo,hi):
 p=np.load(pts,mmap_mode="r")
 x,z,y,c,g,t,d,m=p.T
 mask=(g==2)&(d*sign>0)&(t>lo)&(t<hi)&(m>-.62)&(m<4.14)
 t,d,m,y=t[mask],d[mask],m[mask],y[mask]
 y=y-height(t,d)
 return t,d,m,y

def basis(q,knots):
 b=np.r_[[knots[0]]*3,knots,[knots[-1]]*3]
 return BSpline.design_matrix(np.clip(q,b[0],b[-1]),b,3).toarray()

def tensor(t,d,knots):
 a=basis(t,knots[0]);b=basis(d,knots[1])[:,1:]
 return csr_matrix(np.einsum('ij,ik->ijk',a,b).reshape((len(a),-1)))

def fit(t,d,y,lo,hi):
 # Use a smooth surface relative to the existing polynomial extrapolation.
 # At 117 mm the correction vanishes at the first terrain row.
 knots=[np.linspace(lo-8,hi+8,int((hi-lo+16)/5.5)+1),
  [.117,.42,.78,1.18,1.69,2.31,2.97,3.6,4.14]]
 ok=(d>.117)&(abs(y)<.43)
 a=tensor(t[ok],d[ok],knots)
 yt=y[ok]
 m=len(knots[0])+2;n=len(knots[1])+1
 smooth1=kron(csr_matrix(np.diff(np.eye(m),n=2,axis=0)),eye(n))
 smooth2=kron(eye(m),csr_matrix(np.diff(np.eye(n),n=2,axis=0)))
 penalty=.838*(smooth1.T@smooth1)+1.49*(smooth2.T@smooth2)+.0001*eye(m*n)
 wt=np.ones(a.shape[0])
 for _ in range(5):
  tr=a.T@diags(wt)
  c=spsolve((tr@a+penalty).tocsr(),tr@yt)
  wt=np.minimum(1.,.027/np.maximum(1e-8,np.abs(a@c-yt)))
 return lambda t,m:tensor(t,m,knots)@c

def blend(t,side):
 z=np.zeros_like(t,dtype=float)
 for sign,a,b in zones:
  if sign==side:z=np.maximum(z,ramp(t,a-6.,a)*ramp(t,b+6.,b))
 return z

def widths(st):
 q=original.copy()
 a,b=zones[1][1:]
 sel=(st>2182.)&(st<2225.)
 q[sel,10]=np.round(.836*ramp(st[sel],a,a+.92)*ramp(st[sel],b,b-.86),6)
 return q
def phase():
 # The PDOK survey has clear panels over the main body, then a short white tip.
 t,d,rgb=scan(2186.,2223.,1)
 med=np.median(rgb[:,(d>.18)&(d<.711),:].mean(2),1)
 trace=np.flatnonzero((med>187.)&(t>2190.)&(t<2220.))
 q,u,rows=analyse(t,d,rgb,1,.836,2191.24,2216.27)
 q['diagnostic_first_and_last_bright_centres']=[round(float(t[i]),3)for i in trace[[0,-1]]]
 q['matched']=bool(q['r']>=.7 and q['samples']>=5 and q['phase_rms']<.1)
 return q,u,rows
def stat(y):
 return dict(points=len(y),rms_mm=round(float(np.sqrt(np.mean(y*y))*1e3),3),
    med_mm=round(float(np.median(y)*1e3),3),p90_abs_mm=round(float(np.percentile(abs(y),90)*1e3),3))
def setgrid(raw,index,side,sample):
 # Rows are signed ground heights in NAP metres rounded to millimetres.
 # Retain the old first rail distances and the material codes.
 g=raw[:,int(side>0),2:].reshape(N,len(M),3)
 j=index
 origin=g[j,:,:2].copy().view('<u2').reshape(len(j),len(M))*.001
 t=s[j,None]+np.zeros_like(M)
 d=np.broadcast_to(M,t.shape)
 base=height(t,side*(original[j,5:6]+d))
 delta=sample(t.ravel(),d.ravel()).reshape(t.shape)
 mix=blend(t,side)*ramp(d,3.60,2.12)*ramp(d,.117,.35)
 width=revised[j,9+int(side>0),None]
 lift=np.minimum(width/.34,1.)*.004*np.sin(np.pi*np.clip((d-.085)/np.maximum(width,.012),0.,1.))
 new=origin+mix*(base+delta-lift-origin)
 g[j,:,:2]=np.round(new*1000).astype('<u2').reshape(len(j),len(M),1).view('u1')
def solve():
 old=np.fromfile(src/'runoff.bin',dtype='u1').reshape(N,2,-1)
 model=old.copy()
 totals=[]
 for sign,a,b in zones:
  t,x,m,y=section(sign,a-8,b+8)
  subset=(t>=a)&(t<b)&(m>.085)&(m<2.18)
  # Compare predictions with five independent strips withheld in turn.
  folds=np.floor((t-a+.532)/3.5).astype(int)%5
  rows=np.flatnonzero((s>a-6)&(s<b+6))
  y0,h0=surface(t,m,sign,old)
  pred=np.empty_like(t);vals={}
  for i in range(6):
   keep=folds!=i
   fn=fit(t[keep],m[keep],y[keep],a,b)
   h=model if i==5 else old.copy()
   setgrid(h,rows,sign,fn)
   need=~keep if i<5 else np.ones(len(t),dtype=bool)
   x1,h1=surface(t[need],m[need],sign,h,revised)
   if i<5:pred[need]=x1+h1
   else:final=x1+h1
  vals=dict(old=stat((y-y0-h0)[subset]),holdout=stat((y-pred)[subset]),fit=stat((y-final)[subset]))
  print('Zone',sign,a,b,vals,flush=True)
  totals.append(dict(start=a,end=b,side=sign,samples=len(t),**vals))
 return totals,model

def terrain(raw):
 # Insert station-aligned samples under and just past the touched edges.
 # Shared boundaries never move. Keep the existing survey for all other heights.
 tin=np.load(src/'land.npz')
 base=tin['v'];old=base[:,::2]
 ground=LinearNDInterpolator(old,base[:,1])
 more=[]
 for sign,lo,hi in zones:
  mask=(s>lo-7)&(s<hi+7)
  t=s[mask]
  for off in [.35,.70,1.1,1.55,2.1,2.8]:
   if off==1.55:
    # Existing points at 1.52 m occupy every other station.
    select=t[np.flatnonzero(mask)%2==1]
   else:select=t
   more.append(point(select,sign*(interp(select,road[:,5])+off)))
 add=np.vstack(more)
 add=add[cKDTree(old).query(add)[0]>.142]
 h=ground(add)
 a=np.vstack((old,add));z=np.r_[base[:,1],h]
 t,x,m=projected(a)
 for sign,lo,hi in zones:
  k=(t>lo-6)&(t<hi+6)&(sign*x>0)&(m>.184)&(m<3.59)
  d,b=surface(t[k],m[k],sign,raw,revised)
  y=height(t[k],x[k])+d
  # The separate kerb skin uses identical physics heights. Keep the substrate
  # slightly recessed within the kerb and blend onto the surveyed approach.
  j=revised[:,9+int(sign>0)]
  w=interp(t[k],j)
  pad=.008+.005*ramp(m[k]-w,.35,-.33)
  z[k]=y-pad*ramp(m[k],3.6,2.5)*blend(t[k],sign)
 prefix=np.r_[0:2*N]
 assert np.array_equal(z[prefix],base[prefix,1]) and np.all(np.isfinite(z))
 f=Delaunay(a).simplices[:,::-1]
 f=f[projected(a[f].mean(1))[2]>.104]
 pos=xyz(a,z)
 edge=np.sort(f[:,[[0,1],[1,2],[2,0]]].reshape(-1,2),axis=1)
 edges,count=np.unique(edge[:,0].astype('i8')*len(a)+edge[:,1],return_counts=True)
 assert count.max()==2
 idx=np.arange(N)
 required=np.sort(np.concatenate([np.stack([idx,np.roll(idx,-1)],1)+off for off in [0,N]]),1)
 assert np.isin(required[:,0]*len(a)+required[:,1],edges[count==1]).all()
 def faces(p):
  tri=p[f]
  return np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
 normal=faces(pos)
 quant=faces(np.round(pos*[250,2000,250])/[250,2000,250])
 assert normal[:,1].min()>0 and quant[:,1].min()>0
 vn=np.zeros_like(pos)
 for j in range(3):np.add.at(vn,f[:,j],normalize(normal))
 vn=normalize(vn)
 info=dict(added=len(add),heights_revised=int(np.count_nonzero(z[:len(base)]!=base[:,1])),
   vertices=len(a),triangles=len(f),seams=int(2*N),min_normal_y=round(float(vn[:,1].min()),4),
   largest_change_mm=round(float(abs(z[:len(base)]-base[:,1]).max()*1000.),3))
 np.savez('cache/land.npz',v=pos,f=f,n=vn,d=m,t=t,x=x)
 pack(pos,f,vn,m)
 return info

def replace(dest,data):
 tmp=dest.with_suffix(dest.suffix+'.next')
 tmp.write_bytes(data)
 tmp.replace(dest)
def rebuild(raw,q,u,rows):
 # Store the survey in the same 25 distance bins as the previous race build.
 # Update the local gravel edge, white apron and asphalt service junction.
 bins=raw[:,:,2:].reshape(N,2,len(M),3)
 t=s[:,None];d=M[None,:]
 mat=bins[:,0,:,2]
 def flag(condition,value):
  k=condition&(d>revised[:,9:10]+.22)
  mat[k]=value
 # The asphalt runoff ends where the gravel starts. Follow the true arc,
 # including the narrow paved lead-in in the PDOK orthophoto.
 cut=2208.2-.93*d+.013*d*d
 inner=3.02+1.79*ramp(t,2210.,2241.)-.33*ramp(t,2253.,2276.)
 flag((t>2193.2-.59*d)&(t<cut)&(d<18.3),0)
 flag((t>cut)&(t<2279.-.164*d)&(d<14.),2)
 flag((t>cut)&(t<2279.)&(d<inner),0)
 flag((t>2089.)&(t<2193.2-.59*d)&(d>2.54)&(d<11.6),1)
 m=bins[:,1,:,2]
 m[(t>=2190.)&(t<2220.)&(d<1.1)]=0
 m[(t>2190.)&(t<2220.)&(d>=1.1)&(d<4.49)]=1
 base=np.load(src/'game.npz')
 assert np.array_equal(revised[:,:9],original[:,:9]) and np.array_equal(revised[:,11:],original[:,11:])
 np.savez('cache/game.npz',road=revised,r=base['r'],s=base['s'],L=base['L'])
 desc=json.loads((src/'circuit.json').read_text())
 desc['road']=revised.tolist()
 replace(Path('../build/circuit.json'),json.dumps(desc,separators=(',',':')).encode())
 before=np.fromfile(src/'runoff.bin','u1').reshape(N,2,-1)
 assert np.all(raw[:,:,:2]==before[:,:,:2])
 replace(env/'runoff.bin',raw.tobytes())
 # Include the entire measured zone plus the transition rows for interpolation.
 old=np.fromfile(src/'kerb06.bin','<i2').reshape(N,2)
 value=(np.interp(s,rows,u)-q['first'])*q['cycles']+.5
 local=(s>2186.)&(s<2222.25)
 assert q['matched'] and abs(value[local]).max()<127.
 old[local,1]=np.rint(value[local]*256.).astype('<i2')
 replace(env/'kerb06.bin',old.tobytes())
 summary=terrain(raw)
 summary['rail_clearances_unchanged']=int(N*2)
 summary['changed_material_bins']=int(np.count_nonzero(before[:,:,4::3]!=raw[:,:,4::3]))
 summary['changed_kerb_width_rows']=int(np.count_nonzero(original[:,10]!=revised[:,10]))
 return summary
def prepare():
 if not src.exists():src.mkdir(parents=True)
 targets=[Path('cache/land.npz'),Path('cache/game.npz'),Path('../build/circuit.json'),
          env/'runoff.bin',env/'kerb06.bin']
 if not (src/'game.npz').is_file():
  if not (interp(2216.,road[:,10])<.01):raise RuntimeError('Use the original game and land caches before the F revision')
  for p0 in targets:shutil.copy2(p0,src/p0.name)
 if not pts.exists():np.save(pts,match())
if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('--source',type=Path,default=default)
 parser.add_argument('--rebuild',action='store_true')
 args=parser.parse_args()
 src=args.source
 pts=src.parent/'Fpoints.npy'
 prepare()
 original=np.load(src/'game.npz')['road']
 revised=widths(s)
 q,u,rows=phase()
 vals,raw=solve()
 info=dict(source='AHN6 2026 four clipped RD New tiles and PDOK 2025 colour 8 cm. Edge returns are class 2, NAP heights.',
          test='Five folds of 3.5 m station strips. Internal comparisons of 0.085 to 2.18 m outside each centreline half width. Folds do not remove the baseline road fit.',
          zones=vals,paint=q)
 if args.rebuild:
  info['mesh']=rebuild(raw,q,u,rows)
  Path('../docs/TurnNine06Fit.json').write_text(json.dumps(info,indent=1)+'\n')
  print(info['mesh'])
