import json,numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from pathlib import Path
names=['Boost','DJ','Wingo','Snot Rod','Lightning McQueen','Sally','Doc Hudson','The King']
lengths=[4.7,4.05,4.5,4.68,4.76,4.35,4.92,5.]
def items(i):
 a=json.load(open('fit/geo%d.json'%i))
 allp=np.vstack([m['p'] for m in a])
 lo=allp.min(0);hi=allp.max(0);mid=(hi+lo)*.5;mid[1]=lo[1]
 scale=lengths[i]/(hi[2]-lo[2])
 for j,item in enumerate(a):
  mat=item['m'];v=np.array(item['p']);norm=np.array(item['n']);uv=np.array(item['uv'])
  f=np.array(item['ix']).reshape(-1,3)
  if item['flip']:f=f[:,::-1]
  groups=np.zeros(len(f),int)
  if j==[0,0,5,3,4,8,4,3][i]:
   c=v[f].mean(1);groups=1+(c[:,0]>mid[0]).astype(int)*2+(c[:,2]>mid[2])
   if i<2:
    _,ind=np.unique(v.round(4),axis=0,return_inverse=True);t=ind[f]
    num,labels=connected_components(coo_matrix((np.ones(f.size),(t.flatten(),t[:,[1,2,0]].flatten())),shape=(ind.max()+1,)*2),directed=False)
    good=np.zeros(num,bool)
    for k in range(num):
     a=v[labels[ind]==k];x,y,z=a.mean(0);r=.396 if i==0 else .392 if z>0 else .429
     base=1.323 if not i else .832 if z>0 else .825
     good[k]=abs(x)>(.68 if i==0 else .49) and np.hypot(abs(z)-base,y-r)<r+.01
    groups[~good[labels[t[:,0]]]]=0
  for part in np.unique(groups):
   u,inv=np.unique(f[groups==part],return_inverse=True)
   yield (mat,int(part),(v[u]-mid)*scale,norm[u],uv[u],inv.reshape(-1,3))
if __name__=='__main__':
 for i in range(8):
  print(i)
  for m,w,v,n,uv,f in items(i):
   if w<3:print(m,w,' '.join('%4.2f'%x for x in np.r_[v.min(0),v.max(0)]),len(f))
# width, stance height, roof adjustment, rear wing, wheel diameter
priors=np.array([
[1.015,.97,0.,.012,1.0],[.93,.911,-.04,-.115,.89],[.925,.935,-.035,.045,.937],[.943,.937,-.04,-.03,.937],[.996,1.,.032,.01,.987],[.953,.96,-.026,.00,.971],[1.015,.944,.01,0.,1.03],[1.,.95,-.01,.026,1.]])
def morph(i,v,w,p):
 X,H,cab,wing,r=p
 x,y,z=v.T
 vx=x*X
 # adjust stance around belt line, retaining circular tyres
 roof=np.clip((y-.79)/.55,0,1)
 vy=y*H+roof*cab
 vz=z.copy()
 if w:
  c=(v.max(0)+v.min(0))*.5
  vz=c[2]+(z-c[2])*r
  vy=(y-v[:,1].min())*r
  return np.c_[vx,vy,vz]
 if i==6:vy-=.066
 if i==3:
  # temper exaggerated forward rake
  vy-=.063*(1.-np.clip(z/2,-1,1))
  vy+=wing*np.clip(z,0,1)*roof
 if i in [0,1,2,4,7]:
  tail=np.clip((-z-.72)/.67,0,1)
  vy+=wing*tail*np.clip((y-.91)/.6,0,1)
 if i==0: vx=vx*(1-.052*np.clip((-z-1.38)/.48,0,1)*roof)
 if i==4: vx=vx*(1+.027*np.clip((z-1)/1.3,0,1))
 if i==5: vx=vx*(1+.02*np.clip(-z,0,1))
 return np.c_[vx,vy,vz]
