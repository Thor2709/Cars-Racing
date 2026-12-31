from optics import *
def setup(b):
 from stuttgart import lenses,fenders
 fenders(b);tubs(b);clearance(b);lenses(b);coachwork(b)
 _,_,v,n,z,ff=b.part(7)
 D=Surface(v,ff,2,-1,selection=v[ff,2].mean(1)<-.5)
 for s in (-1,1):
  # The original light cover determines the exact three-dimensional wraparound.
  for row in range(8):
   d=.607+.009*row
   for x1,x2 in [(.427,.525),(.572,.791)]:
    t=np.linspace(x1,x2,26)
    x=t*s-.002;y=d+.038*(t-.45)
    f0=D.sample(x,y,True)
    points=D(x[f0],y[f0],.002)
    if len(points)>2:b.tube('Stop' if row%3 else 'Brake',points,.0026,sides=5)
  for row in range(3):
   t=np.linspace(.672,.79,14);x=t*s-.002;y=.705+.009*row+.045*(t-.45)
   f0=D.sample(x,y,True)
   if f0.sum()>2:b.tube('Beacon',D(x[f0],y[f0],.003),.002,sides=5)
  p=D(s*.643,.648,.02)
  b.stop(p,unit(B+.61*R*s+.43*U),.149)
  # Polished oval outlets and an internal liner
  exhaust(b,[s*.505-.002,.241,-2.104],B,.038,0,1.82,.76,back=1.4)
 from tail import cover
 cover(b)



def coachwork(b):
 # The lock and pear-shaped handle were part of the paint map.
 # Lay a recessed finger well and a rolled pull over those same outlines.
 _,_,v,n,t,f=b.prime
 centre=v[f].mean(1)
 b.spec('Handle edge','92aed1',.282,.51)
 b.spec('Handle pull','bdd4ef',.226,.48)
 b.spec('Handle recess','4a617e',.341,.417)
 for s in (-1,1):
  S=Surface(v,f,0,s,selection=(s*centre[:,0]>.715)&(centre[:,1]>.54)&(centre[:,1]<1.01)&(centre[:,2]<-.171)&(centre[:,2]>-.83),step=.00094)
  rim=spline([[.7615,-.321],[.784,-.338],[.8015,-.378],[.816,-.447],[.8189,-.485],[.807,-.515],[.779,-.528],[.753,-.5095],[.7366,-.458],[.734,-.354],[.744,-.325]],b.seq(67),closed=True)
  g=spline([[.761,-.3442],[.7825,-.36],[.7946,-.397],[.804,-.455],[.7985,-.476],[.776,-.485],[.756,-.466],[.748,-.379],[.754,-.35]],b.seq(57),closed=True)
  b.tube('Handle edge',S(*rim.T,.0015),.00133,sides=5,closed=True)
  b.tube('Handle recess',S(*g.T,.0019),.00185,sides=5,closed=True)
  k=np.linspace(.01,1,8)[:,None,None]
  r=g.mean(0)+(g-g.mean(0))*k
  b.sheet('Handle recess',S(r[...,0],r[...,1],.0014+.0011*k[...,0]**2),closed=True,flip=s==1)
  q=np.linspace(0,1,b.seq(52))
  z=-.345-.139*q
  bot=.760+.012*q
  top=bot+.032*(1.-np.abs(1.-2.*q**1.32)**2.34)**.607
  k=np.array([0.,.015,.093,.14,.32,.62,.829,.95,1.])[:,None]
  y=bot+(top-bot)*k
  off=(np.array([.003,.009,.013,.014,.0145,.013,.01,.007,.004])[:,None])*(.307+.693*np.sqrt(np.maximum(0,1.-(2.*q-1.)**6)))
  b.sheet('Handle pull',S(y,z,off),flip=s==-1)
  a=S.normal(.788,-.5067)
  p=S(.788,-.5067,.0021)
  b.lathe('Handle edge',p,a,[(.013,-.002),(.0126,.0005),(.0111,.002),(.009,.0027),(0,.0028)],27)
  if b.hi:
   b.ring('Handle pull',p+a*.0021,a,.0105,.00063,23,sides=4)
   b.tube('Handle recess',[p+a*.003+U*.004,p+a*.003-U*.004],.00089,sides=5)

def tubs(b):
 # The original inner tub intersects the tyre at high steering lock.
 # Recess just the inner wall without changing the visible wheel lip.
 from fairing import blend
 _,_,v,n,t,f=b.prime
 def offset(x,y,z):
  a=abs(x)
  weight=blend(a,.254,.438)*blend(a,.739,.511)
  weight*=blend(y,.794,.647)*blend(abs(z-1.165),.548,.334)
  return -.116*np.sign(x)*weight
 dist=offset(*v.T)
 ids=np.where(np.abs(dist)>0)[0]
 p=v[ids]
 J=np.stack([(offset(*(p+e).T)-offset(*(p-e).T))/.0008 for e in np.eye(3)*.0004],1)
 assert (1.+J[:,0]).min()>.035
 n[ids]=unit(n[ids]-J*(n[ids,0]/(1.+J[:,0]))[:,None])
 v[:,0]+=dist
 b.panels.clear()

def clearance(b):
 # Crown the interior of the wheel well, following the front tyre under
 # full compression. Leave the fixed mirror, bonnet and side lens clear.
 from fairing import blend
 _,_,v,n,t,f=b.prime
 def amount(x,y,z):
  a=abs(x)
  width=blend(a,.272,.493)*(1.-.72*blend(a,.807,.938))
  span=blend(z,.607,.874)*blend(z,1.522,1.327)
  return .061*width*span*blend(y,.361,.59)*blend(y,.858,.712)
 h=amount(*v.T)
 ids=np.flatnonzero(h>0)
 p=v[ids]
 J=np.stack([(amount(*(p+e).T)-amount(*(p-e).T))/.0008 for e in np.eye(3)*.0004],1)
 assert (1.+J[:,1]).min()>.16
 n[ids]=unit(n[ids]-J*(n[ids,1]/(1.+J[:,1]))[:,None])
 v[:,1]+=h
 b.panels.clear()
