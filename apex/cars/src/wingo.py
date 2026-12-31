from optics import *
from wingo_layout import projector,shoulder,crescent

def beams(b):
 from wingo_measure import original
 b.geo=[p for p in b.geo if p[0]!=2 or p[1]!=0]
 b.spec('Projector','c3ebfa',.13,.48,'efffff',4.92)
 b.spec('Dipped','8aafc1',.12,.52,'e4fff9',2.31)
 b.spec('Halo','d0fff7',.12,.53,'ecfff9',2.15)
 b.spec('Optical black','0a1018',.14,.46)
 b.spec('Silvered edge','9fb3bb',.182,.95)
 b.spec('Mint','24d685',.17,.3,'00ff74',1.44)
 b.spec('Roof pearl','4ae4a6',.133,.17,'00ff81',3.18)
 b.spec('Laser','1cbe39',.22,.25,'04ff48',1.67)
 for s,ar in zip([-1,1],original()):
  for j,(q,r) in enumerate(ar):
   p=projector(s,j,q)
   nx,ny={7:(.29,.23),13:(.56,.38),14:(.83,.53)}.get(j,(.135,.097))
   a=unit(F+nx*s*R+ny*U)
   x,y,a=frame(a);n=int(21+580*r)
   # Keep the return path closed behind the reflector on both LODs.
   def turn(mat,profile):b.lathe(mat,p,a,np.asarray(profile)*r,n)
   turn('Carbon',[(1.073,-2.06),(1.072,-.365),(1.025,-.165),(.978,-.103),(.803,-.12),(0,-.18)])
   turn('Silvered edge',[(1.027,-.201),(1.018,-.038),(.99,.01),(.922,.014),(.836,-.05),(.773,-.088),(.57,-.07)])
   if b.hi:b.ring('Gunmetal',p-.035*r*a,a,1.012*r,.019*r,n,sides=5)
   if j in crescent:
    # Crescent from the offset cap in front of an illuminated silver bowl.
    turn('Halo',[(.881,-.044),(.873,.02),(.79,.081),(.71,.109),(0,.122)])
    cap=p+r*(.177*a-.31*y-.092*s*x)
    b.lathe('Optical black',cap,a,np.array([(.671,-.096),(.738,-.038),(.73,.006),(.57,.035),(0,.048)])*r,n)
   else:
    turn('Projector' if j==10 else 'Dipped',[(.875,-.061),(.851,.019),(.734,.103),(.55,.154),(.323,.18),(0,.197)])
    if j==10:
     b.ring('Halo',p+a*.014*r,a,.909*r,.043*r,n,sides=6)
     b.head(p+a*.024,a,r)

def roof_guides(b):
 for s in [-1,1]:
  p=shoulder(s,np.linspace(-1,1,b.seq(29)))
  # A contoured dark gasket, the metal return and two moulded ends.
  b.tube('Gunmetal',p-U*.016-F*.004,.014,sides=10)
  b.tube('Roof pearl',p+F*.003,.0142,sides=12)
  b.tube('Laser',p-U*.005+F*.011,.0074,sides=8)
  for j,t in [(-1,-1),(0,1)]:
   a=unit((p[j]-p[j+t]))
   b.lathe('Roof pearl',p[j]+F*.003,a,[(.0141,-.001),(.0135,.003),(.011,.007),(0,.012)],17)
  b.glow(shoulder(s,0)+U*.021,'00ff67',.216,1.98)

def inlets(b):
 # Triangular bumper inserts. A recessed honeycomb shades a green diffuser.
 b.spec('Intake lamp','11532b',.27,.18,'1aff25',1.57)
 for s in [-1,1]:
  P=b.surface(2,1)
  grid=9 if b.hi else 7
  d=.135/grid;rr=d*.556
  for row in range(15):
   y=.153+row*d*.866
   if y>.334:break
   for col in range(grid+1):
    x=.788+d*(col+.5*(row%2))+s*.0025
    if abs(P(s*x,y)[2]-1.817)>.002:continue
    if x>.93-.42*max(y-.2,0) or x<.789+.394*(y-.15):continue
    p=np.array([s*x,y,1.8184])
    angle=np.linspace(pi/6,2*pi+pi/6,7)
    e=np.outer(np.cos(angle),R)+np.outer(np.sin(angle),U)
    b.sheet('Intake lamp',p+rr*np.array([.925*e,0*e]))
    b.sheet('Seal',p+rr*np.array([1.057*e+.41*F,.907*e+.42*F,.895*e-.105*F]),closed=True)
  b.glow([s*.862,.232,1.844],'12ff18',.155,.993)

def arch_detail(b):
 # UV survey of the two fender flashes. Crop each painted triangle
 # against both paths and lift with its own interpolated normal.
 import shapely as sh
 _,_,v,n,uv,f=b.prime
 ring=sh.Polygon([[.388,.862],[.376,.8587],[.353,.8596],[.35,.861],
  [.346,.871],[.3425,.89],[.34,.914],[.3396,.926],[.3448,.916],
  [.35,.906],[.36,.889],[.367,.881],[.387,.865]])
 t=uv[f]%1
 ix=(t.min(1)<[.39,.93]).all(1)&(t.max(1)>[.339,.858]).all(1)
 b.spec('Lagoon edging','79dddc',.316,.2)
 b.spec('Inset jade','0c342b',.36,.32)
 for material,path,offset in [('Lagoon edging',ring,.00094),('Inset jade',ring.buffer(-.00135),.00167)]:
  points=[];norms=[]
  for j in np.flatnonzero(ix):
   u=t[j]
   if abs(np.linalg.det(np.c_[u,np.ones(3)]))<1e-10:continue
   clipped=path.intersection(sh.Polygon(u))
   if clipped.area<1e-12:continue
   tri=sh.constrained_delaunay_triangles(clipped)
   xy=np.array([q.exterior.coords[:3] for q in tri.geoms]).reshape(-1,2)
   weight=np.c_[xy,np.ones(len(xy))]@np.linalg.inv(np.c_[u,np.ones(3)])
   N=unit(weight@n[f[j]])
   points.append(weight@v[f[j]]+offset*N)
   norms.append(N)
  p=np.vstack(points);a=np.vstack(norms)
  assert np.any(p[:,0]>.9) and np.any(p[:,0]<-.9)
  ix3=np.arange(len(p)).reshape(-1,3)
  u,v1,w=p[ix3].transpose(1,0,2)
  flip=(np.cross(v1-u,w-u)*a[ix3[:,0]]).sum(1)<0
  ix3[flip]=ix3[flip,::-1]
  b.add(material,p,a,ix3)

def setup(b):
 # tinted headlight covers remain clear. Quarter windows keep their smoked finish.
 _,_,v,n,uv,f=b.part(0)
 film=f[(v[f,2].max(1)<1.49)&(v[f,1].min(1)>.885)]
 b.spec('Smoke','213040',.185,.29)
 b.add('Smoke',v-F*.002,n,film)
 # two banks of fifteen projector lamps
 beams(b);roof_guides(b);inlets(b);arch_detail(b)
 for s in (-1,1):
  b.tube('Mint',[[s*.28-.025,.093,.84],[s*.655-.025,.093,.82],[s*.86-.029,.097,.736],[s*.882-.027,.098,.33]],.006)
  # three pairs of skewed screws along the side skirts
  for z in [-.482,-.412,-.342]:
   b.bolt(b.surface(0,s)(.176,z,.001),s*R,.004)
 from kite import cascade,cluster,can,intake
 cascade(b);cluster(b);can(b);intake(b)
