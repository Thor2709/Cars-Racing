"""Rotating friction rings, mounting bells, ventilation vanes and a separate
fixed caliper with two pads and bridge pieces. All coordinates stay local to
the vehicle wheel centre until export.
"""
from forms import *
from functools import lru_cache
import shapely
@lru_cache(maxsize=16)
def drilled(R,inner,n,full):
 # Constrained triangulation leaves an actual bore. Both surfaces of the
 # outer friction plate and the sides of each bore use the same boundary.
 cuts=9 if full else 6
 def xy(r,a):return P(np.sin(a)*r,np.cos(a)*r)
 angle=np.linspace(0.,2*pi,n+1)[:-1]
 outer=xy(R,angle);core=xy(inner,angle)
 pitch=20 if R<155 else 24
 u=np.linspace(0.,2*pi,pitch+1)[:-1]
 centres=np.vstack([xy(r,u-.053*j)for j,r in enumerate(np.linspace(R-8.,inner+11.,4))])
 centres=centres[:,None,:]+xy(2.575,np.linspace(0.,2*pi,cuts+1)[:-1])[None,:,:]
 shape=shapely.Polygon(outer,[core,*centres])
 assert shape.is_valid
 tris=shapely.constrained_delaunay_triangles(shape)
 tri=shapely.get_coordinates(tris).reshape(-1,4,2)[:,:3]
 pts,index=np.unique(tri.reshape(-1,2),axis=0,return_inverse=True)
 return pts,index.reshape(-1,3),centres
def rotor(q):
 b=q.b;d=q.disc;Z=q.offset;s=q.width;a=q.bell
 ventilated=q.slot!=10 and not(q.j and q.slot==11)
 separate=q.slot in (9,13)
 thin=7.5 if ventilated else s
 # Iron face and turned edge of the drum. The shoulder is a folded step.
 if separate:
  pts,ix,holes=drilled(d-1.,a+3.,q.N,q.full)
  t=pts[ix];v=t[:,1]-t[:,0];w=t[:,2]-t[:,0]
  flip=(v[:,0]*w[:,1]-v[:,1]*w[:,0])*q.sign<0
  ix=ix.copy();ix[flip]=ix[flip,::-1]
  for z,k in ((Z,1),(Z-thin,-1)):
   b.add('Disc',q.cart(pts,z),np.broadcast_to(q.axle*k,(len(pts),3)),ix if k>0 else ix[:,::-1])
  # Lay the cylindrical holes out as strips in one draw.
  m,n,_=holes.shape
  centre=holes.mean(1)[:,None,:]
  g=q.cart(holes[None,:,:,:],np.array([Z,Z-thin])[:,None,None])
  faces=np.arange(m*n).reshape(m,n)
  a0=faces.ravel();a1=np.roll(faces,-1,1).ravel()
  ids=np.stack([a0,a0+m*n,a1,a1,a0+m*n,a1+m*n],1).reshape(-1,3)
  if q.sign<0:ids=ids[:,::-1]
  norm=unit(P(*(centre-holes).transpose(2,0,1),0.))
  b.add('Shadow',g,np.stack([norm,norm]),ids)
  q.ring('Disc',[(Z-thin,d-1.),(Z-thin+.9,d),(Z-.8,d),(Z,d-1.)])
 else:
  q.ring('Disc',[(Z-thin,a),(Z-thin,d-1),(Z-thin+.7,d),(Z-1,d),(Z,d-1),(Z,a)])
 if ventilated:
  # A pair of friction plates separated by a vented channel.
  q.ring('Steel',[(Z-s,a),(Z-s,d-1),(Z-s+1,d),(Z-s+thin-.86,d),(Z-s+thin,d-1),(Z-s+thin,a)])
  q.ring('Well',[(Z-s+thin,d*.90),(Z-thin,d*.90)])
  if q.full or q.slot>=12:
   count=59 if q.full else 37
   t=np.linspace(0.,2*pi,count,endpoint=False)
   edges=np.stack([t-.013,t+.013],1).ravel()
   twist=np.array([-.062,0.,0.,-.062])
   v=q.face(Z+np.array([-s+thin,-s+thin,-thin,-thin])[:,None],
      np.array([d*.88,d-2.,d-2.,d*.88])[:,None],edges+twist[:,None])
   z=np.arange(0,count*2,2)[None,:]+2*count*np.arange(3)[:,None]
   f=z.ravel()[:,None]+[0,1,2*count,2*count,1,2*count+1]
   norm=unit((v-q.O)*[1.,1.,0.])
   b.add('Steel',v,norm,f)
 q.ring('Steel',[(Z-s,a-3.),(Z-s+1,a+3.4),(Z+.7,a+3.4),(Z+2.9,a+1),(Z+4.,a-7),
      (Z+9.9,a-8),(Z+12.4,a-11),(Z+12.4,.08)],q.N)
 q.ring('Gunmetal',[(Z-s-24,.1),(Z-s-24,38.),(Z-s-19,42.),(Z-s,44.),(Z-s+2.,a-3.)],36)
 if q.full:
  for r in [d-4,d-6.,d-12.,a+4.,a+7.]:
   q.ring('Steel',[(Z+.1,r+.286),(Z+.1,r-.32)])
 if q.slot==13:
  for angle in np.linspace(0,2*pi,14,endpoint=False):
   q.pin('Steel',angle,a-5.2,Z+2.,1.62,13.8,10)
   q.pin('Alloy',angle,a-5.2,Z+3.6,1.87,8.1,6)
def calliper(q):
 b=q.b;Z=q.offset;s=q.width;d=q.disc;j=q.j;slot=q.slot;A=q.brakeangle
 b.part='Upright'+q.key;b.origins[b.part]=q.O
 coat={8:'Gloss',9:'Gloss',10:'Steel',11:'Steel',12:'Gunmetal',13:'Paint',14:'Alloy',15:'Satin',16:'Red calliper'}[slot]
 R=d-18.;span=[.553,.536,.47,.51,.543,.625,.503,.531,.55][slot-8]*(.862 if j else 1.)
 H=min(d-50.,d*.705)
 H=max(H,q.bell+10)
 if slot==16:H-=9.
 outside=Z+(31.3 if slot==16 else 25.6)
 def mould(mat,theta,strip,curve=0.):
  # Each point in the profile is a radial displacement and an axial
  # position. Pinch the shoulders for the two scalloped ends.
  u=np.asarray(theta)[:,None];p=np.asarray(strip)
  t=(u-theta[0])/(theta[-1]-theta[0])
  bend=curve*np.abs(t*2-1.)**3
  x=(p[None,:,0]-R)*(1.-bend*.034)+R;y=p[None,:,1]-bend
  g=q.face(y,x,A+u)
  b.sheet(mat,g,g-g.mean(1)[:,None,:],loop=[1])
  for k,m in [(0,-1),(-1,1)]:
   end=g[k];mid=end[:-1].mean(0);n=(mid-np.mean(g,axis=(0,1)))*[1.,1.,0.]
   b.sheet(mat,np.stack([end,np.tile(mid,(len(end),1))]),n)
 def oblong(material,core,extent,lo,hi,a,b,rounding=2.,curve=0.):
  x=rounding
  p=[(lo,a+x),(lo+x,a),(hi-x,a),(hi,a+x),(hi,b-x),(hi-x,b),(lo+x,b),(lo,b-x),(lo,a+x)]
  mould(material,np.linspace(core-extent,core+extent,11 if extent>.23 else 5),p,curve)
 # Ferrous pad backing and air space. Webbing is outside the disc OD.
 for end in (0,1):
  lo,hi=(Z+.92,Z+6.12) if not end else (Z-s-6.1,Z-s-.91)
  oblong('Well',0.,span*.935,H+4.,d-1.9,lo,hi,1.26)
  lo,hi=(Z+5.2,outside) if not end else (Z-s-22.,Z-s-5.5)
  oblong(coat,0.,span,H,d+7.,lo,hi,3.9,2.3 if not end else -2.3)
 for sign in (-1.,1.):
  oblong(coat,sign*span*.615,span*.245,d+3.8,d+13.9,Z-s-18.,Z+20.,3.51)
  # Fasteners on the leading and trailing pad lugs.
  q.pin('Steel',A+sign*span*.77,d-15.,outside-2.6,4.,10.4,8)
  q.pin('Bead',A+sign*span*.77,d-15.,outside+1.,2.45,6.5,6)
  q.pin('Gunmetal',A+sign*span*.795,d-22.,Z-s-24.,6.,11.4,8)
 if slot!=10:
  steps=3 if slot==13 and not j else 2
  for angle in np.linspace(-.52,.52,steps)*span:
   q.pin(coat,A+angle,R,outside-.7,3.55,33.5 if steps<3 else 28.2,12)
  oblong(coat,0.,span*.626,d-31.,d-7.,outside-.48,outside+4.59,1.9)
 if slot in (8,9,12,13,15,16):
  u,v=uvgrid(17,3)
  w=min(.676,span*1.16)
  b.art('calliper',q.face(outside+5.37,d-18.+(v-.5)*18.6,A+(u-.5)*w),q.axle)
 if q.full:
  t=np.linspace(A-span*.441,A+span*.441,13)
  for ar in (-1.,1.):b.tube('Steel',q.face(Z-s*.5+ar*8.,d+10.+1.37*np.sin(t*5.),t),1.34,5)
  # Route the 6.7 mm retainer over the edge of the friction ring.
  # Its shank runs across the entire axial thickness of the disc.
  q.pin('Gunmetal',A+span*.79,d+7.35,Z-s-11.,s+20.,6.7,6)
 b.part=q.key
