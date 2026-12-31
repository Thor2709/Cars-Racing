"""Rear wheel wells and painted quarter-panel script for the drag car."""
from form import *
from labels import svg
import shapely

def housing(b):
 # Wrap the rear face of the wheel tub underneath the swept-up tail. The relief
 # clears the bearing and the slick at nominal jounce.
 b.spec('E-coat','242124',.522,.33)
 b.spec('Lip paint','8e390f',.281,.44)
 for s in (-1,1):
  centre=b.hubs[3 if s>0 else 1]
  cx,y,z=centre
  def bend(u):
   return centre+U*(.664*sin(u))+B*(.666*cos(u))
  def parts(u):
   O=bend(u)
   p=O.copy();p[0]=s*(.957+.166*sin(u))
   q=p+s*R*.012
   q+=B*(.025*cos(u))+.019*sin(u)*U
   return [O-s*R*.41,O-s*R*.163,p-s*R*.074,p-s*R*.007+F*.007,p,q,q+s*R*.011+U*.008]
  a=np.linspace(-.062,.903,41 if b.hi else 23)
  P=np.array([parts(u) for u in a])
  b.sheet('E-coat',P,flip=s<0)
  for k in [2,4]:
   b.tube('Lip paint' if k==4 else 'Gunmetal', P[:,k],.0055,sides=6)
  # Close the back of the well up to the return on the tail.
  end=P[0,0].copy()
  row=np.stack([end,end-B*.339+U*.159,end-B*.36+U*.43,end+U*.471])
  Q=np.vstack([P[:,0],row[-1:0:-1]])
  Q=np.vstack([Q,Q[0]])
  b.sheet('E-coat',np.array([Q,Q*0+Q.mean(0)]),flip=s>0)
  end=P[0]
  W=np.array([end,end+B*.069+U*.038,end+B*.129+U*.084,end+B*.153+U*.207])
  W[-1,:,0]-=s*.068; W[2,:,0]-=s*.056
  b.sheet("E-coat",W,flip=s>0)
  for q in [.04,.133,.19]:
   a=P[6,0]+R*s*q
   b.tube('Lip paint',[a+U*.007,a+B*.21+U*.024],.0081,sides=6)
  for q in [.139,.296,.471,.61]:
   u=parts(q)[2];ax=unit(F*cos(q)-U*sin(q))
   b.bolt(u+.001*ax,ax,.0083)
  # Forward axle liner follows the arch. Keep a thin, rolled flange visible
  # between the bumper panel and the front rim.
  O=b.hubs[4 if s>0 else 2]
  Q=[]
  for u in np.linspace(-.128,pi+.152,49):
   zaxis=F*cos(u)+U*sin(u)
   a=O+U*.438*sin(u)+F*cos(u)*(.491-.02*cos(u))
   a[0]=s*(.838+.133*max(0.,sin(u)))
   Q.append([a-s*R*.416,a-s*R*.086,a-s*R*.032,a-s*R*.024+zaxis*.003,a-s*R*.023+zaxis*.011])
  b.sheet('E-coat',np.array(Q),flip=s>0)
  rib=np.array(Q)[:,0]
  b.sheet('E-coat',np.stack([rib,rib*0+rib.mean(0)]),flip=s<0)
  for j in [.15,.846,1.329,1.84,2.345,2.843]:
   u=(Q[round((j+.128)*48/(pi+.28))])[1]
   b.bolt(u-(U*sin(j)+F*cos(j))*.002,-(U*sin(j)+F*cos(j)),.0065)

def stencil():
 # Hand-built condensed, slanted racing letters, split counters and chamfered ends.
 chars={
 'S':'M4 0 H33 L37 4 V29 H24 V14 H13 V39 H33 L37 43 V96 L33 100 H4 L0 96 V72 H13 V86 H24 V53 H4 L0 49 V4Z',
 'N':'M0 100 V0 H13 L26 50 V0 H38 V100 H25 L12 48 V100Z',
 'O':'M5 0 H33 L38 5 V95 L33 100 H5 L0 95 V5Z M13 14 V86 H25 V14Z',
 'T':'M0 0 H38 V14 H26 V100 H12 V14 H0Z',
 'R':'M0 0 H32 L38 6 V50 L33 54 L40 100 H26 L20 59 H13 V100 H0Z M13 14 V45 H25 V14Z',
 'D':'M0 0 H27 L38 11 V89 L27 100 H0Z M13 14 V86 H21 L25 82 V18 L21 14Z'}
 out=''
 x=17
 for l in "SNOT ROD":
  if l==" ":x+=21;continue
  out+=f'<path d="{chars[l]}" fill-rule="evenodd" transform="translate({x} 11) skewX(-4.7)"/>'
  x+=48
 s='<rect width="100%" height="100%" fill="#17181c"/>'+f'<g fill="#ff811f">{out}</g>'
 return svg(368,122,s,scale=4)

def stripe(b):
 # Work on the same triangles as the printed black band, so there is no projection
 # gap in the wheel-arch crown when viewed down the side.
 pic=stencil()
 if not b.hi:pic=pic.resize((736,244))
 b.decals["Quarter lettering"]=(pic,dict(metal=.284,coat=.576,rough=.281))
 m,w,v,n,t,f=b.prime
 A=t[f]*1024
 for corners in ([[820.8,316.2],[942.6,320.3],[934.,283.9],[810.1,276.4]],[[239.2,879.1],[248.4,749.6],[281.5,744.1],[273.2,869.6]]):
  hull=shapely.Polygon(corners)
  src=np.float32(corners)
  map0=cv2.getPerspectiveTransform(src,np.float32([[0,0],[1,0],[1,1],[0,1]]))
  ix=np.flatnonzero(((A.max(1)>src.min(0))&(A.min(1)<src.max(0))).all(1))
  for j in ix:
   a=A[j]
   tri=shapely.Polygon(a)
   if tri.area<.00001:continue
   cut=shapely.intersection(tri,hull)
   if cut.is_empty or cut.area<.00001:continue
   q=np.array(cut.exterior.coords)[:-1]
   f0=f[j]
   M=np.vstack([a.T,[1,1,1]])
   z=np.c_[q,np.ones(len(q))]
   G=z@np.linalg.inv(M).T
   norm=unit(G@n[f0])
   pt=G@v[f0]+norm*.00084
   tex=z@map0.T
   face=np.array([[0,l-1,l] for l in range(2,len(q))])
   if np.dot(np.cross(pt[1]-pt[0],pt[2]-pt[0]),norm[0])<0:face=face[:,::-1]
   b.add('Quarter lettering',pt,norm,face,tex[:,:2]/tex[:,2:3])

def setup(b):
 housing(b);stripe(b)
