"""Steering uprights separate from spinning discs. Body-mounted inboard packaging."""
from form import *

def calliper(b,w,c,a,r,width,l,rad):
 # These parts follow steering and suspension travel. They do not spin.
 h=r*rad
 key='Upright'+('RR','FR','RL','FL')[w-1]
 b.pivots[key]=c.copy()
 b.w=len(b.pivots)+4
 b.uprights[b.w]=w
 out=c+a*(l-h*(.508 if b.i==4 else .757 if b.i==7 else .412 if b.i==5 else .288))
 if b.i==5:h*=.86
 x,y,a=frame(a)
 # Place the caliper trailing on the front axle, leading on the rear axle.
 mid=(pi if (np.dot(x,F)>0)==(w%2==0) else 0.)
 mid+=.13 if mid==0. else -.13
 def path(q,d=.69):
  return out+h*d*(cos(q)*x+sin(q)*y)
 def wrap(q,d,z):
  return path(q,d)+h*z*a
 n=18 if b.hi else 8
 g=np.linspace(-1,1,n+1)
 section=np.array([[.487,-.128],[.475,.008],[.486,.041],[.562,.055],[.726,.058],[.805,.042],[.822,.017],[.818,-.141],[.804,-.167],[.532,-.167],[.487,-.128]])
 rings=[]
 span=.439 if w%2==0 else .378
 for v in g:
  angle=mid+span*v
  # tapered cast endcaps with a rounded corner and a relieved inner radius
  Q=section.copy()
  f=1.-.284*v**8
  Q[:,0]=.645+(Q[:,0]-.645)*f
  Q[:,1]+=np.maximum(0.,Q[:,1])*.137*(1.-v*v)
  rings.append([wrap(angle,rr,z) for rr,z in Q])
 p=np.array(rings)
 cap=np.stack([p[0]*0+p[0].mean(0),p[-1]*0+p[-1].mean(0)])
 b.sheet("Calliper",np.concatenate([cap[:1],p,cap[1:]]),closed=True)
 for j in [-1,1]:
  q=mid+span*.673*j
  k=wrap(q,.663,.065)
  b.disc('Gunmetal',k,a,.072*h,.013,16)
  b.bolt(k+a*.001,a,.044*h)
 for d in [.69,.738]:
  pt=[wrap(q,d,.069) for q in np.linspace(mid-.174,mid+.174,7)]
  b.tube('Alloy',pt,.0015,sides=4)
 if b.hi:
  # Bleed nipple, the brake line and its rubber grommet
  p0=path(mid,.8)-a*h*.121
  p1=p0-a*.041+U*.035
  b.tube('Seal',[p0,p1,c-a*width*.964+U*.146,c-a*(width+.054)+U*.093],.0043,14,sides=7)
  b.disc('Alloy',p0+U*.009,U,.008,.015,6)
  b.bolt(p0+U*.013,U,.006)
 b.w=0

def undertray(b):
 # Centre floor and recessed service fasteners, staying above the static sill plane.
 i=b.i
 z1=b.hubs[1][2];z2=b.hubs[2][2]
 width=min(abs(b.hubs[j][0])-b.bearings[j][3] for j in b.hubs)
 bottom=[.062,.089,.073,.179,.121,.1,.151,.113][i]
 x0=width*.977
 z0=z1-.161;zmax=z2+.159
 Z=np.linspace(z0,zmax,14)
 V=[]
 for z in Z:
  u=(z-z0)/(zmax-z0)
  v=bottom+.017*(1.-sin(pi*u))
  r=x0+.148*sin(pi*u)**2
  if i==7:
   from fairing import blend
   g=blend(z,z2-.756,z2-.43)
   r=r*(1.-g)+.376*g
   g=blend(z,z1+.49,z1+.256)
   r=r*(1.-g)+.527*g
  if i==6:
   from fairing import blend
   g=blend(z,z2-.711,z2-.409)
   r=r*(1.-g)+.421*g
  if i==5:
   # Front skid plate wraps inboard of both steered tyres and their wells.
   from fairing import blend
   g=blend(z,z2-.679,z2-.382)
   r=r*(1.-g)+.368*g
   g=blend(z,z1+.432,z1+.222)
   r=r*(1.-g)+.533*g
  profile=[(-r*.94,v+.051),(-r,v+.014),(-r*.989,v),(-r*.76,v),(-r*.63,v+.009),(-.17,v+.009),(-.115,v+.018),(.115,v+.018),(.17,v+.009),(r*.63,v+.009),(r*.76,v),(r*.989,v),(r,v+.014),(r*.94,v+.051)]
  V.append([[x,y,z] for x,y in profile])
 b.sheet('Skid floor',np.array(V))
 for row in [V[0],V[-1]]:b.tri('Skid floor',row,B if row==V[0] else F)
 for s in [-1,1]:
  path=[j[3 if s<0 else -4] for j in V]
  b.tube('Chassis',path,.005,sides=5)
  for j,p in enumerate(path[1:-1:1 if b.hi else 2]):
   q=np.array(p)-U*.006
   b.bolt(q,-U,.0066)
  for j in range(3):
   z=z1+.33+j*.037
   b.bar('Chassis',np.array([s*.148,bottom+.007,z]),np.array([s*x0*.61,bottom+.007,z]),.009,-U)
 # Compact differential cover and the central spine of the driven axle.
 if i in [3,4,6,7]:
  p=np.array([0.,b.hubs[1][1]-.035,z1])
  b.lathe('Chassis',p,B,[(.111,-.279),(.159,-.091),(.151,.097),(.129,.141),(.093,.154),(0,.16)],48)
  b.ring('Gunmetal',p+B*.141,B,.128,.006,43,sides=5)
  for t in np.linspace(0,tau,11,endpoint=False):
   b.bolt(p+B*.149+(cos(t)*R+sin(t)*U)*.124,B,.0055)
  b.tube('Chassis',[p+F*.144,p+F*.387,p+F*(z2-z1)*.76-U*.031],.059,sides=16)

def setup(b):
 b.spec('Skid floor','25252c',.539,.28)
 b.spec('Chassis','393941',.434,.61)
 b.spec('Calliper',['613dac','bb1e22','6a822c','6e3230','96372e','34353a','3d4646','394962'][b.i],.284,.476)
 if not hasattr(b,'pivots'):b.pivots={}
 b.uprights={}
 for w,(c,a,r,width,l,rad) in b.bearings.items():
  b.w=w
  # Inner bead, back of the barrel and hub shoulder.
  b.lathe('Seal',c,-a,[(r*.886,width*.833),(r*.852,width*.942),(r*.829,width*.96),(r*rad*.99,width*.947),(r*rad*.955,width*.902)],94)
  b.lathe('Chassis',c,-a,[(r*rad*.991,width*.902),(r*rad*.938,width*.939),(r*rad*.902,width*.912),(r*rad*.884,0.),(.097,.0),(.061,width*.985),(0,width*.993)],82)
  b.w=0
  if b.i!=6 and (w%2==0 or b.i!=3):calliper(b,w,c,a,r,width,l,rad)
  # Inboard wishbone sockets, the two arms and the short axle housing
  p=c-a*(width*.881)
  q=p-a*(abs(p[0])-.012)
  b.tube("Chassis",[q,p+a*.027],.047 if w%2 else .032,sides=13)
  b.disc('Gunmetal',p+a*.035,a,.075,.108,24)
  for t in (-1,1):
   d=min(.128,r*.364)
   start=p-a*.035-U*(d*.56)+F*.038*t
   end=q+a*.203-U*d+F*t*.178
   if b.i==5 and w%2==0:
    # Keep the lower arm behind the tyre at maximum inner lock.
    start-=a*.032
    end-=a*.018
   if b.i in (6,7) and w%2==0:
    start-=a*.061
   b.tube('Chassis',[start,end],.021,sides=8)
   b.disc('Seal',end+F*.017,F,.033,.038,13)
   b.bolt(end+F*.021,F,.0096)
 undertray(b)
