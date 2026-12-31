"""Analytic bumper inserts with matched UVs and shared boundary vertices."""
from form import *
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from scipy.interpolate import RBFInterpolator
import shapely
import sys
# projected outer join and UV criteria for each vehicle
config=[
 (.61,.166,.493,1.94, .001,.10,.61,.78),
 (.66,.306,.636,1.66,  0,.188,.819,.982),
 (.651,.209,.589,1.73,.795,.999,-.68,-.49),
 (.685,.263,.549,2.02,.001,.213,.424,.553),
 None,
 (.537,.244,.541,1.727,.498,.80,.85,.98)]
# internal near plane to retire past the new lip
def select(b,test=False):
 m,w,v,n,t,f=b.prime
 i=b.i
 dx,lo,hi,z0,u0,u1,q0,q1=config[i]
 x,y,z=v[f].mean(1).T;u,q=t[f].mean(1).T
 region=(abs(x)<dx)&(y<hi)&(y>lo)&(z>z0)
 keep=(u>=u0)&(u<=u1)&(q>=q0)&(q<=q1)
 # Collapse split normals onto a common skin for tracing.
 _,ref,k0=np.unique(np.round(v*200000).astype('i'),axis=0,return_index=True,return_inverse=True)
 nodes=np.unique(f[region&keep])
 ref[k0[nodes]]=nodes
 wf=ref[k0[f[region&keep]]]
 wf=np.unique(np.sort(wf),axis=0);wf=wf[(np.diff(wf,axis=1)>0).all(1)]
 bd=wf[:,[0,1,1,2,2,0]].reshape(-1,2)
 bd.sort(1);bd,c=np.unique(bd,axis=0,return_counts=True);bd=bd[c==1]
 G=csr_matrix((np.ones(len(bd)),bd.T),shape=(len(v),len(v)))
 _,l=connected_components(G,directed=False)
 keys,size=np.unique(l[bd[:,0]],return_counts=True)
 paths=[]
 for k in keys[np.argsort(-size)]:
  e=bd[k==l[bd[:,0]]]
  ix,c=np.unique(e,return_counts=True)
  if test and len(paths)<2:print(i,'loop',len(ix),np.round(v[ix].min(0),3),np.round(v[ix].max(0),3),'branch',ix[c!=2].tolist()[:18])
  if len(ix)<16:continue
  link=defaultdict(list)
  for a,d in e:link[a].append(d);link[d].append(a)
  walk=[ix[0]]
  for j in range(len(ix)-1):
   r=[k for k in link[walk[-1]] if k not in walk]
   if not r:break
   walk.append(r[0])
  P=shapely.Polygon(v[walk,:2])
  if test and len(paths)<2:print('polygon',len(walk),round(P.area,3),shapely.is_valid_reason(P))
  paths.append((P.area,walk))
 ext=max(paths,key=lambda p:p[0])[1]
 if test:
  a=np.zeros((420,1140,3),'uint8')+31
  pts=lambda k:np.int32((v[k,:2]-[0,(hi+lo)*.5])*[810,-770]+[570,210])
  for j,k in bd:cv2.line(a,pts(j),pts(k),(75,121,96),1)
  for j,k in zip(ext,ext[1:]+ext[:1]):cv2.line(a,pts(j),pts(k),(151,223,253),1)
  cv2.imwrite(f'tmp/seam{i}.jpg',a)
  # derivative and depth at extremes
  for x0 in [0.,.25,.44]:
   near=np.array(ext)[abs(v[ext,0]-x0)<.032]
   if len(near):
    print('at',x0,'z',np.round(v[near,2].min(),3),np.round(v[near,2].max(),3),'norm',np.round(n[near[np.argmin(v[near,1])]],3),np.round(n[near[np.argmax(v[near,1])]],3))
 cut=region&keep
 # Other pieces of the original flat or closed mouth
 if i==0:cut|=region&(abs(x)<.47)&(u>.369)&(q>.796)&(y<.435)
 if i==1:cut|=region&(abs(x)<.541)&(u>.906)&(q<.15)
 if i==2:cut|=region&(abs(x)<.532)&(u>.695)&(u<.796)&(q>-.106)
 if i==3:cut|=region&(abs(x)<.532)&(u>.386)&(u<.483)&(q>.209)&(q<.352)
 return np.array(ext),cut

if __name__=='__main__':
 from sculpt import sculpt
 for i in map(int,sys.argv[1:]):
  b=Build(i,False,sculpt(i,1024))
  select(b,True)

def rebuild(b):
 from fairing import cap,blend
 from face import specs
 i=b.i
 m,w,v,n,uv,f=old=b.prime
 border,cut=select(b)
 # Protect the patch edges while rounding fender shoulders and other highlight lines
 x,y,z=v.T
 broad=blend(abs(x),.55,.91)*blend(y,.052,.213)*blend(y,1.186,.804)
 cap(v,n,f,.51*broad,.78*broad,passes=4,reach=.054,maxoff=.0077)
 ext=v[border,:2]
 poly=shapely.Polygon(ext)
 assert poly.is_valid,shapely.is_valid_reason(poly)
 # Reference surface for the unpressed bumper with a transverse crown.
 def master(x,y):
  if i==0:return 2.35-.365*x*x+.082*x**4-.844*(y-.411)**2-.004*x
  if i==1:return 2.008-.444*x*x+.449*x**4-1.178*(y-.487)**2
  if i==2:return 2.254-.331*x*x-1.59*(y-.441)**2+.191*x*x*(y-.43)
  if i==3:return 2.270+.733*(y-.420)-1.31*(y-.414)**2-.107*x*x
  return 2.174-.426*x*x-2.038*(y-.481)**2-.35*(y-.473)**3
 ref=v[border,2]-master(*ext.T)
 # Interpolate the seam displacement and existing UV field through the opening
 fit=RBFInterpolator(ext,np.c_[ref,uv[border]],kernel='thin_plate_spline',smoothing=.00018)
 def panel(x,y):
  x,y=np.broadcast_arrays(x,y)
  P=np.stack((x,y),axis=-1).reshape(-1,2)
  a=fit(P).reshape(x.shape+(3,))
  d=master(x,y)+a[...,0]
  return np.stack([x,y,d],axis=-1),a[...,1:]
 # width and bias, measured from the film view, where visible
 a,H,T,h,curl,bias,teeth,ew=specs[i]
 R0,low,high=[
  (.529,.203,.461),(.564,.356,.606),(.536,.277,.566),(.621,.301,.522),None,(.426,.276,.497)][i]
 sides=21 if b.hi else 10
 mid=157 if b.hi else 101
 cols=np.r_[np.linspace(-R0,-a,sides+1)[:-1],np.sin(np.linspace(-pi*.5,pi*.5,mid))*a,np.linspace(a,R0,sides+1)[1:]]
 def slit(x):
  t=x/a
  tc=np.sign(t)*np.where(abs(t)<1,abs(t),1.+.124*np.tanh((abs(t)-1.)/.124))
  q=np.clip(1.-t*t,0.,1.)
  u=T+curl*tc*tc+bias*tc
  if i==5:u+=.004*np.exp(-(t/.31)**2)-.002*np.sin(3.5*t)-.007*np.exp(-((abs(t)-.79)/.188)**2)
  if i==2:u-=.004*np.cos(t*4)
  if i==1:u+=.003*np.sin(t*3)
  if i==3:u+=.005*q*np.sin(2.7*t)
  return u,h*q**.77
 # Both lips share a continuous row of vertices beyond the two dimples.
 def lip(upper):
  s0=np.linspace(0,1,28 if b.hi else 18)
  x,k=np.meshgrid(cols,s0)
  u,aperture=slit(x)
  r=u if upper else u-aperture
  z=(high if upper else low)-r
  t=.535*k+.465*k*k
  y=r+z*t
  p,tc=panel(x,y)
  # Quarter-round at the edge. Outer cheeks remain smooth past each corner.
  dist=abs(y-r)
  active=blend(abs(x),R0,a-.046)*(1.-blend(k,.65,1))
  rim=blend(abs(x),a+.018,a-.025)
  glint=np.array([.0065,.0095,.012,.006,0,.0146])[i]
  radius=.036 if i!=5 else .04
  raised=np.exp(-((dist-.041)/(radius*1.21))**2)
  bite=.0146*np.exp(-dist/.019)*(.324+.676*rim)
  z0=glint*raised-bite
  if not upper:z0+=glint*.49*raised*blend(a-abs(x),0,.121)*blend(dist,0,.021)
  cheek=np.hypot(.8*(abs(x)-a),y-(T+curl+bias*np.sign(x)))
  p[...,2]+=active*(z0-(.0205 if i==5 else .012)*np.exp(-(cheek/(.058 if i==5 else .047))**2))
  p[...,2]-=active*.027*blend(k,.12,0.)*rim
  return p,tc
 # Join at the tips without pinching the sparse annulus
 V0,tex0=lip(False);V1,tex1=lip(True)
 V=np.vstack([V0[::-1],V1])
 tex=np.vstack([tex0[::-1],tex1])
 h0,w0=V.shape[:2]
 idx=np.arange(len(v),len(v)+V.size//3).reshape(h0,w0)
 j0=h0//2
 strip=gridfaces(j0,w0)
 fill=np.vstack([strip,strip+j0*w0])
 tang=np.gradient(V,axis=1)
 bitan=np.vstack([np.gradient(V0[::-1],axis=0),np.gradient(V1,axis=0)])
 N=unit(np.cross(tang,bitan))
 def interpolate(N):
  # The outward rim of each cheek has a rounded half-tone, not a triangular ridge
  for r in [-1,1]:
   i0=sides if r==-1 else w0-sides-1
   k=np.arange(w0)
   strength=blend((k-i0)*r,-7,3)
   base=unit(N[j0]+N[j0-1])
   for Y in [j0,j0-1]:N[Y]=unit(N[Y]+(base-N[Y])*strength[:,None])
 interpolate(N)
 # Close the two common rows outside of the aperture
 same=(np.abs(cols)>a-1.e-9)
 idx[j0,same]=idx[j0-1,same]
 F=idx.ravel()[fill]
 rect=np.r_[idx[0],idx[1:,-1],idx[-1,-2::-1],idx[-2:0:-1,0]]
 rect=rect[np.r_[True,rect[1:]!=rect[:-1]]]
 v=np.vstack((v,V.reshape(-1,3)));n=np.vstack((n,N.reshape(-1,3)))
 uv=np.vstack((uv,tex.reshape(-1,2)))
 ring=shapely.Polygon(ext,[v[rect,:2]])
 assert ring.is_valid,(i,shapely.is_valid_reason(ring))
 join=shapely.constrained_delaunay_triangles(ring)
 verts={tuple(v[k,:2]):k for k in list(border)+list(rect)}
 sew=np.array([[verts[tuple(pt)] for pt in list(tri.exterior.coords)[:3]] for tri in join.geoms])
 P=v[sew]
 rev=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0])[:,2]<0
 sew[rev]=sew[rev,::-1]
 outside=f[~cut]
 ids,F=np.unique(np.vstack([outside,sew,F]),return_inverse=True)
 new=(m,w,v[ids],n[ids],uv[ids],F.reshape(-1,3))
 b.geo[next(j for j,item in enumerate(b.geo) if item is old)]=b.prime=new
 b.panels.clear()

 # Interior is a curved recess with a real top and bottom return. Keep every
 # laminate in the same local coordinates as the skin for the expression targets.
 b.spec('Throat','0f0711',.694,.016)
 b.spec('Gum','371224',.61,.017)
 b.spec('Ivory','fff1e0',.32,.028)
 b.spec('Dentin','c5bbc0',.366,.058)
 b.spec('Bounce','6d2638',.64,.013)
 def band(label,t0,t1,span,depth,relief=0,taper=0):
  X,t=np.meshgrid(np.linspace(-span,span,131 if b.hi else 73),np.linspace(0,1,11))
  P,Q=slit(a*X)
  Y=P-Q*(t0+(t1-t0)*t*(1-taper*(X/span)**6))
  v,_=panel(a*X,Y)
  v[...,2]+=depth+relief*np.sin(t*pi)-.019*X**4
  b.sheet(label,v,flip=True)
 band('Throat',-.12,1.14,1.,-.082,-.011)
 band('Gum',-.03,.164,.975,-.049,.001)
 if teeth>.046:
  band('Dentin',.01,teeth+.026,ew,-.048,.006,.53)
  band('Ivory',.01,teeth,ew-.009,-.045,.006,.548)
 if i not in (3,5):band('Bounce',.862,.972,.813,-.066,.003,1.)
 if i==5:
  b.spec('Ivory','dec2b3',.396,.028)
  band('Dentin',.692,.995,.806,-.058,.003,.73)
  band('Ivory',.733,.998,.772,-.054,.003,.81)
 # Dark roller joins immediately behind both rims
 Q=slice(sides,sides+mid)
 for j in (j0-1,j0):
  row=V[j,Q]
  b.sheet('Throat',np.stack((row,row+B*.012,row+B*.092)),flip=j==j0-1)


def expressions(b):
 """Two continuous fields move the corners, their surrounding cheeks and every inner layer together."""
 from face import specs
 from fairing import blend
 i=b.i
 a,_,T,h,curl,bias,teeth,ew=specs[i]
 R0,lo,hi,z0,*_=config[i]
 b.mouth={}
 count=3 if i==1 else 2
 def fields(v):
  x,y,z=v.T;t=x/a
  u=np.clip(t,-1,1)
  center=T+curl*u*u+bias*u-h*.5*(1-u*u)**.77
  dy=y-center
  horizontal=blend(abs(x),R0+.012,a-.009)
  vertical=blend(y,lo-.018,T-h-.008)*blend(y,hi+.009,T+curl+.001)
  guide=blend(z,[2.045,1.733,1.84,1.926,0,1.669][i],[2.145,1.82,2.04,2.096,0,1.811][i])
  strength=horizontal*vertical*guide
  d=np.zeros((count,len(x),3),'f')
  for j in range(2):
   closure=[-.32,-.278,-.34,-.52,0,-.897][i]
   corner=[.033,.029,.026,.029,0,.018][i]
   if j:
    shift=corner*(t*t-.163)+(.314 if i in [2,5] else .237)*dy-.006*t
    stretch=.06
   else:
    shift=-corner*1.37*(t*t-.241)+closure*dy+.006*t
    stretch=-.042
   if i==3:
    # Race expression uses the open arched mouth in the road shot.
    # Narrow it for concentration and lift the corners for a grin.
    if j:
     shift=.111*(u*u-.422)-.174*dy-.003*u
     stretch=.077
    else:
     shift=-.012*(u*u-.129)-.228*dy+.003*u
     stretch=-.036
   if i==5:
    # The small resting smile pinches closed, while the speaking pose
    # deepens the opening without pushing the surrounding chin down.
    if j:
     shift=.012*(u*u-.32)+.022*np.tanh(dy/.015)-.004*u
     stretch=.037
    else:
     shift=-.017*(u*u-.31)-.73*dy+.007*u
     stretch=-.054
   d[j,:,0]=strength*stretch*x
   d[j,:,1]=strength*shift
   tangent=[.16,.053,.152,.664,0,.42][i]
   d[j,:,2]=strength*(shift*tangent-(x*x*stretch)*(.233 if i==3 else .625))
  return d
 for m,w,v,n,uv,f in b.geo:
  if w or m not in (b.prime[0],'Throat','Dentin','Ivory','Gum','Bounce','Carbon twill'):continue
  active=(np.abs(v[:,0])<R0+.015)&(v[:,1]>lo-.021)&(v[:,1]<hi+.018)&(v[:,2]>z0-.087)
  if not np.any(active):continue
  delta=np.zeros((count,len(v),3),'f')
  p=v[active]
  val=fields(p)
  delta[:,active]=val
  delta[np.abs(delta)<.000009]=0
  # Inverse transpose keeps the reflections continuous even at an extreme expression
  step=.0004
  A=np.stack([(fields(p+e*step)-fields(p-e*step))/(2*step) for e in np.eye(3)],axis=3)
  norm=np.tile(n,(count,1,1))
  jac=np.eye(3)+A
  assert np.all(np.linalg.det(jac)>.031)
  norm[:,active]=unit(np.einsum('knba,nb->kna',np.linalg.inv(jac),n[active]))
  b.mouth[id(v)]=(delta,norm)
