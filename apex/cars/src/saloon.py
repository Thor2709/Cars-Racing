"""Hudson's plated bumper is a single curved blade and also his lower lip."""
from form import *
from fairing import cap,blend
from scipy.interpolate import PchipInterpolator
def setup(b):
 m,_,v,n,t,f=b.prime
 x,y,z=v.T
 extent=blend(z,1.58,2.16)
 zones=extent*blend(y,.526,.724)*blend(y,1.12,.882)
 cap(v,n,f,zones*.37,zones*.72,passes=4,reach=.029,maxoff=.0037)
 b.panels.clear()
 # Return the uncovered lower cowl to shadow.
 q=v[f].mean(1);t0=t[f].mean(1)
 mask=(q[:,1]<.395)&(q[:,2]>1.95)&(t0[:,0]<.17)
 j,k=np.unique(f[mask],return_inverse=True)
 if len(j):
  b.add('Seal',v[j],n[j],k.reshape(-1,3))
  old=b.prime
  b.prime=(m,0,v,n,t,f[~mask])
  b.geo[next(it for it,q in enumerate(b.geo) if q is old)]=b.prime
 b.spec('Nickel','dce3eb',.161,.941)
 b.spec('Bar edge','d2d4d9',.198,.827)
 b.spec('Cavity','140913',.68,.0)
 b.spec('Warm lip','702232',.53,.0)
 b.spec('Enamel','e1daca',.38,.088)
 b.spec('Pearl teeth','a7a69d',.384,.147)
 # Sampled positions follow the donor car where the ends wrap beneath the fenders.
 station=np.linspace(-1.,1.,211 if b.hi else 133)
 guide=np.array([[.0,0.,2.454],[.2,.22,2.441],[.4,.452,2.406],[.6,.66,2.355],[.82,.888,2.273],[.89,.968,2.208],[.945,.998,2.099],[1.,1.007,2.002]])
 x=PchipInterpolator(guide[:,0],guide[:,1])(abs(station))*np.sign(station)
 z=PchipInterpolator(guide[:,0],guide[:,2])(abs(station))
 nor=unit(np.c_[-np.gradient(z),0*z,np.gradient(x)])
 # Horizontal bite line. Gently sloping ends allow the bumper to curl upward.
 def bite(k,x):
  a=np.clip(x/.786,-1,1)
  u=1.-a*a
  return .541-(.078,.029,.139)[k]*u**1.14+(.012,-.006,-.019)[k]*x*u
 def bumper(k):
  top=bite(k,x)
  # The pressed metal folds over a straight fixing rail at its rear edge.
  section=[(.136,-.126),(.146,-.076),(.148,-.037),(.143,-.018),(.132,-.006),(.121,-.002),(.101,.001),(.061,.002),(.039,.0),(.023,-.006),(.015,-.012),(.009,-.02),(.004,-.034),(.001,-.061),(0.,-.095),(.003,-.142)]
  h=np.asarray(section)[:,0:1];d=np.asarray(section)[:,1:]
  thick=.986-.11*blend(abs(x),.46,.97)
  taper=1-.18*blend(abs(station),.917,1.)
  profile=np.c_[x,top,z][None,:,:]+nor*(d*taper)[:,:,None]-U*(h*thick)[:,:,None]
  res=[('Nickel',profile,1)]
  for x0 in [-1,0,1]:
   if x0==0:continue
   center=profile[:,x0].mean(0)
   res.append(('Bar edge',np.stack([profile[:,x0],center+(profile[:,x0]-center)*.46-F*.009,center+(profile[:,x0]-center)*.001-F*.012]),x0))
  # A warm interior behind the upper bar, with a dark return below the grille.
  def teeth(name,left,right,high,low,depth,curve=0.,size=11):
   a,l=np.meshgrid(np.linspace(-left,right,113 if b.hi else 71),np.linspace(0,1.,size))
   u=a/.796
   fade=np.maximum(0,1-u*u)
   upper=.567-.006*fade
   line=bite(k,a)
   lower=line-.003
   top=upper+.012
   D=top-lower
   h0=high if not callable(high) else high(u)
   h1=low if not callable(low) else low(u)
   h=top-D*(h0+(h1-h0)*l)
   z=2.405-.244*a*a-depth+curve*np.sin(l*pi)
   res.append((name,np.stack([a,h,z],2),-1))
  teeth('Cavity',.819,.819,-.05,1.29,.081)
  teeth('Warm lip',.591,.591,.715 if k==2 else .791,1.084,.058,.004)
  teeth('Pearl teeth',.574,.574,-.017,(.261,.142,.37)[k],.057,.003)
  teeth('Enamel',.556,.556,-.008,lambda u:(.239,.136,.357)[k]*(1-u**6*.686),.048,.007)
  if k in [0,1,2]:
   teeth('Pearl teeth',.512,.512,(.968,.987,.837)[k],1.022,.047,.005)
  return res
 b.mouth={}
 sets=[bumper(k) for k in range(3)]
 for j,(name,shape,sgn) in enumerate(sets[0]):
  def layer(S):
   t=np.gradient(S,axis=1);u=np.gradient(S,axis=0)
   return S.reshape(-1,3),unit(np.cross(t,u)*sgn).reshape(-1,3)
  q,n0=layer(shape)
  f0=gridfaces(*shape.shape[:2])
  b.add(name,q,n0,f0[:,::sgn])
  dyn=[layer(sets[k][j][1])for k in [1,2]]
  b.mouth[id(b.geo[-1][2])]=(np.stack([l[0]-q for l in dyn]),np.stack([l[1] for l in dyn]))
 # A dark aperture and the narrow ribs are visible behind the plated cross bars.
 for j in range(-24,25):
  x=j*.026
  low=.609
  high=.818-.24*x**2-.71*x**6
  if low+.008>=high:continue
  z=2.376-.252*x*x
  p=np.array([x,low,z])
  b.tube('Seal',[p,p+U*(high-low)-F*.006],.00325,sides=5)

