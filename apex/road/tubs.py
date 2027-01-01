"""Deep wheel tubs with a high crown behind the rolled lip.
The contact surface of the liner opens inward at the front for steer lock.
"""
from forms import *
def tub(b,j,side):
 x=b.opening(j);y=b.underside(x)
 a=b.axles[j];r=b.arch[j];h=b.rad[j]
 s=np.clip((x-a)/r,-1.,1.);t=np.clip((y-h)/r,0.,1.)
 edge=b.wall(x,y,side,-3.)
 # Continue under the lip and turn upwards. A flat 42 mm strip here
 # would occupy the swept region of the tread on compression.
 q=[]
 for u,v in [(0,0),(2.3,12),(4.1,26),(6.6,43),(13.,57),(23.,65),(42.,70)]:
  fork=soften((y-b.rock(x)+35.)/130.)
  f=v*(.44+.58*t)*fork
  point=edge+P(s*f*.987,t*f,-side*u)
  q.append(point)
 # Full-lock tyres extend well inboard of their static section width.
 inner=(b.track[j]-b.tyres[j,0])*.5-(253. if j==0 else 79.)
 shelf=q[-1].copy()
 shelf[:,2]=side*(inner+47.)
 shelf[:,0]+=s*5.6
 shelf[:,1]+=t*6.5
 if j==0 and getattr(b,'nose06',False):
  # Follow the underside of the trough along the entire inner return.
  # A single chord here breaks through a low bonnet between stations.
  crown0=q[-1]
  for u in np.linspace(.04,.96,14):
   t0=lerp(crown0,shelf,u)
   q.append(t0)
  for item in q[7:]+[shelf]:
   x=item[:,0];z=item[:,2]
   upper=b.hood(x,z/b.half(x))-14.6
   item[:,1]=np.minimum(item[:,1],upper)
 q.append(shelf)
 shoulder=shelf.copy()
 shoulder[:,2]=side*(inner+9.)
 shoulder[:,0]-=s*3.5
 shoulder[:,1]-=t*4.5
 q.append(shoulder)
 liner=shoulder.copy()
 liner[:,2]=side*inner
 liner[:,0]-=s*16.
 liner[:,1]-=t*15.
 q.append(liner)
 opening=np.stack(q)
 if j==0 and getattr(b,'am6',False):
  # Sample the actual shell over the whole width. With this bonnet the
  # old wheel-tub bridge intersected the low regions near the bonnet vents.
  q=np.concatenate([opening[:7],np.stack([lerp(opening[6],opening[7],i) for i in np.linspace(.042,.962,23)]),opening[7:]])
  x=q[...,0];z=q[...,2]/b.half(x)
  roof=b.hood(x,z)
  q[...,1]=np.minimum(q[...,1],roof-11.)
  opening=q
  liner=q[-1]
 b.sheet('Rubber',opening,P(-s,-t,side*.076))
 low=liner.copy()
 low[:,1]=np.minimum(b.rock(liner[:,0])-5.,liner[:,1]-5.)
 b.sheet('Well',np.stack([liner,low]),[0,0,side])
def threshold(b,xi,side):
 pts=b.wall(xi,b.underside(xi),side)
 away=np.minimum.reduce([np.abs(xi-a)-r for a,r in zip(b.axles,b.arch)])
 w=lerp(3.,42.,soften((away-7.)/36.))
 b.sheet('Rubber',np.stack([pts,pts-P(0,0,side*w)]),[0,-1,0])
def tray(b,pts,j,extra=0.):
 # Cut returns and undertray around the tyre opening. A separate folded
 # edge joins the public surface. Only modify points under the vehicle.
 path=pts.copy()
 width=abs(path[...,2])
 sign=1 if j else -1
 x=b.axles[j]+sign*(b.arch[j]+37.+extra)
 bound=np.maximum(sign*(x-path[...,0]),0.)
 blend=soften((width-(b.track[j]*.5-b.tyres[j,0]*.55-(212 if j==0 else 125)))/111.)
 path[...,0]+=sign*bound*blend
 return path
