"""Axle-specific wheel designs. Apertures in the transaxle and GKN faces
and wheel nut pockets are cut through the casting. Wire and die-forged
centres are built as individual parts. Local wheel coordinates are measured
outboard from the tyre's centre plane, in mm.
"""
from forms import *
from scipy.interpolate import PchipInterpolator
import shapely
def circle(r,n=48):
 t=np.linspace(0.,2*pi,n+1)[:-1]
 return P(r*np.sin(t),r*np.cos(t))
def rotate(xy,angle):
 return np.asarray(xy)@np.array([[np.cos(angle),-np.sin(angle)],[np.sin(angle),np.cos(angle)]])
def casting(q,metal,radii,z,phase,windows=(),thickness=20.,bore=33.,lip=14.3):
 b=q.b;C=q.c
 # The five holes cut through the front of the wheel to the seats.
 bolts=[rotate(circle(lip,20 if q.full else 12)+[0.,q.pcd],a+phase) for a in np.arange(5)*2*pi/5.]
 cuts=[*bolts,*windows]
 arc=circle(radii[-1],q.N)
 shape=shapely.Polygon(arc,[circle(bore,48),*cuts])
 assert shape.is_valid,(q.slot,shapely.is_valid_reason(shape))
 curve=PchipInterpolator(radii,z)
 rings=[shapely.Polygon(circle(r,q.N))for r in radii[1:-1]]
 clip=[]
 for stop in rings:
  clip.append(shape.intersection(stop))
  shape=shape.difference(stop)
 clip.append(shape)
 faces=[shapely.constrained_delaunay_triangles(p)for item in clip for p in shapely.get_parts(item) if p.area>1.e-5]
 tri=np.concatenate([shapely.get_coordinates(g).reshape(-1,4,2)[:,:3]for g in faces])
 pts,ix=np.unique(tri.reshape(-1,2).round(6),axis=0,return_inverse=True)
 ix=ix.reshape(-1,3)
 rad=mag(pts);top=curve(rad)
 v=q.cart(pts,top)
 grad=-unit(pts)*curve(rad,1)[:,None]
 normal=unit(P(*grad.T,q.sign))
 flip=dot(np.cross(v[ix[:,1]]-v[ix[:,0]],v[ix[:,2]]-v[ix[:,0]]),q.axle)<0.
 ix[flip]=ix[flip,::-1]
 b.add(metal,v,normal,ix)
 b.add('Steel',v-q.axle*thickness,-normal,ix[:,::-1])
 # Follow all the vertices added by the intersections with the turning
 # rings. The bevel runs inwards and then passes through the wheel.
 markers=shapely.points(pts)
 for j,line in enumerate(cuts):
  poly=shapely.Polygon(line);edge=poly.exterior
  ids=np.where(shapely.dwithin(markers,edge,.00002))[0]
  loc=shapely.line_locate_point(edge,markers[ids])
  ids=ids[np.argsort(loc)];ids=np.r_[ids,ids[0]]
  xy=pts[ids];depth=top[ids];p=v[ids]
  mid=poly.centroid.coords[0]
  lean=np.array([mid])-xy
  dist=unit(lean)
  d=2.75 if j<5 else 3.48
  g=np.stack([p,q.cart(xy+dist*.83,depth-.43),q.cart(xy+dist*d,depth-3.2),
       q.cart(xy+dist*(d+.4),depth-thickness+2.8),p-q.axle*thickness])
  finish='Shadow' if getattr(b,'nose540',False) and j>=5 else metal if j>=5 else 'Gunmetal'
  b.sheet(finish,g,q.cart(np.asarray(mid),depth)[None,:,:]-g,loop=[1])
  if j<5:
   x=phase+j*2.*pi/5.;z=C-thickness
   q.pin('Gunmetal',x,q.pcd,z,thickness-10.,(lip-2.2)*2,14)
   q.pin('Gloss' if q.slot in (8,9,14) else 'Bead',x,q.pcd,C-12.,5.8 if q.slot==8 else 7.1,18.6,6)
   if q.full and q.slot not in (8,9):q.pin('Steel',x,q.pcd,C-5.,.65,10.8,8)
 # Mounting cylinder behind the five bolts, connected to the bell.
 q.ring('Steel',[(q.offset+11.6,29.),(q.offset+11.6,q.pcd+4.3),(q.offset+18,q.pcd+8.),
   (C-thickness+3.,q.pcd+8.),(C-thickness+4.,29)],40)
def spoke(q,a,r,width,z,curve=None,thick=21.,metal='Alloy',edge=None,channel=0.,taper=1.):
 # The upper face may be fluted or hollow-ground between two machined
 # edges. Each end is swept round the hub by the specified angle.
 b=q.b
 r=np.asarray(r)[:,None];z=np.asarray(z)[:,None]
 w=np.asarray(width)[:,None]
 sweep=0. if curve is None else np.asarray(curve)[:,None]
 cap=np.asarray([[-.765,-.3],[-.563,.03],[-.32,-.671*channel],[0,-channel],[.32,-.671*channel],[.563,.03],[.765,-.3]])
 base=np.asarray([[.95,-1.86],[1.,-thick*.47],[.921*taper,-thick*.814],[.69*taper,-thick],[-.69*taper,-thick],[-.921*taper,-thick*.814],[-1.,-thick*.47],[-.95,-1.86]])
 cross=np.vstack([cap,base,cap[:1]])
 theta=a+sweep+cross[:,0]*w/np.maximum(23.,r)
 v=q.face(z+cross[:,1],r,theta)
 b.sheet(metal,v,v-v[:,:-1].mean(1)[:,None,:],loop=[1])
 for row,j in [(0,-1),(-1,1)]:
  p=v[row];center=p[:-1].mean(0)
  b.sheet(metal,np.stack([p,np.broadcast_to(center,p.shape)]),(center-q.O)*[j,j,0.])
 if edge:
  for sg in (-1,1):
   s=np.array([.39,.51,.683,.721])*sg
   h=np.array([.34-.52*channel,.49-.12*channel,.24,.065])
   u=q.face(z+h,r,a+sweep+s*w/r)
   b.sheet(edge,u,q.axle)
def cup(q,base,metal,diam=64.):
 b=q.b;h=diam*.5
 q.ring('Well',[(q.c-19.,.12),(q.c-20.,h+5.),(base+1.2,h+4.),(base+1.95,h-1.)],36)
 q.ring(metal,[(base-4.,h+1.),(base+.7,h+1.7),(base+2.8,h+1.2),(base+3.4,h-1.),(base+3.6,h-4.1),(base+4.52,.02)],48)
 b.badge('hub',q.face(base+4.86,0.,0.),[diam*q.sign,0.,0.],[0.,diam,0.])
def clubsport(q):
 R=q.R;C=q.c
 # Seven curved teardrop windows with narrow webs at the outside and a
 # broad, almost flat central dish around the five recessed fasteners.
 curve=[(0.,108.),(19.,110.),(33.,118.),(49.,136.),(62.,154.),(61.,166.),(48.,176.),(21.,181.),(0.,182.)]
 if getattr(q.b,'lift06',False):
  curve=[(0.,117.),(23.,119.),(38.,127.),(52.,142.),(60.,160.),(59.,170.),(48.,178.),(23.,183.),(0.,184.)]
 loop=smooth_loop(curve+[(-x,r)for x,r in curve[-2:0:-1]],4 if q.full else 3)
 holes=[rotate(loop,k*2*pi/7)for k in range(7)]
 casting(q,'Bead' if getattr(q.b,'lift06',False) else 'Alloy',[0.,84.,124.,166.,R-7.],[C-1.,C-1.,C+1.41,C+1.75,C+1.21],pi/5.,holes,23.,lip=16.9)
 cup(q,C-2.9,'Alloy',65.)
 for hole in holes:
  pts=hole.copy();x=mag(pts)
  mid=pts[:-1].mean(0)
  pad=soften((x-134.)/27.)
  pts=pts+unit(pts-mid)*7.1*pad[:,None]
  t=np.where(pad>.03)[0]
  if len(t):q.b.tube('Steel',q.cart(pts[t],C+1.641),.764,5)
def fuchs(q):
 if getattr(q.b,'nose06',False):
  from type930_nose import forging
  return forging(q)
 R=q.R;z=q.lip;C=q.c
 # The near cylindrical dish is deeper at the driven wheels.
 casting(q,'Gloss',[0,39.,53.,73.,83.],[C+1.,C,C-2.8,C-1.,C-3.],pi/5.,lip=14.)
 for a in np.arange(5)*2*pi/5:
  spoke(q,a,[47.,63.,76.,92.,128.,151.,166.,181.],[24.,22.,23.,26.,31.,36.,41.,48.],
      [C+.5,C+1.1,C+2.7,C+5.1,C+8.9,C+8.8,C+6.3,C+3.],thick=29.,metal='Gloss',channel=-2.9)
 q.ring('Gloss',[(C-20.,164.),(C-18.,174.),(C,178.),(C+4.1,174.),(C+5.3,170.),(C+4.2,166.),(C-1.,162.),(C-14.,162.),(C-22.,164.)])
 q.ring('Alloy',[(C+3.,172.),(C+6.6,172.),(C+11.,175.),(C+17.,179.),(z-12.,R-13.),(z-7.,R-10.),(z-5.,R-6.)],inside=True)
 cup(q,C+5.,'Gunmetal',67.)
def lattice77(q):
 # Silver car in the oblique reference. Two families of swept webs
 # cross in the same dish. Let light pass through to the brake rotor.
 # Keep the measured 15 inch bead seats, offset and five studs.
 C=q.c;R=q.R;z=q.lip
 q.ring('Bright',[(C-25.,R-10.),(C-22.,R-23.),(C-11.,R-29.),(C+5.,R-29.),
    (C+8.,R-28.),(C+10.,R-23.),(z-9.,R-16.),(z-4.,R-12.),(z-4.,R-5.)],inside=True)
 q.ring('Alloy',[(C-33.,39.),(C-32.,71.),(C-21.,76.),(C+3.,72.),(C+5.,67.),
           (C+4.,59.),(C+6.,49.),(C+8.,38.),(C+4.,31.),(C-25.,31.)])
 spokes=21
 for a in np.arange(spokes)*2*pi/spokes:
  for sign in (-1.,1.):
   # A shared root, then one and a half pitches to the next rim point.
   # Straight tangents and taper make the triangular windows at the lip.
   t=np.linspace(0.,1.,8 if q.full else 5)
   d=3.*pi/spokes
   x=lerp(65.,(R-24.)*np.cos(d),t);y=t*(R-24.)*np.sin(d)
   spoke(q,a,np.hypot(x,y),np.interp(t,[0.,.24,.68,1.],[5.9,3.4,2.97,4.6]),
         C+np.interp(t,[0.,.27,.67,.89,1.],[4.,2.,-1.,.5,5.]),
         curve=sign*np.arctan2(y,x),thick=13.,metal='Alloy',taper=1.08)
 for a in np.arange(5)*2*pi/5.:
  q.pin('Gloss',a,q.pcd,C+1.,5.5,25.,16)
  q.pin('Steel',a,q.pcd,C+4.,4.,20.,14)
  q.pin('Bright',a,q.pcd,C+6.,11.,18.4,6)
  q.pin('Gunmetal',a,q.pcd,C+17.,.8,12.,10)
 q.ring('Bright',[(C+5.,43.),(C+9.,42.),(C+12.,39.),(C+13.,35.)])
 q.ring('Gloss',[(C+4.,36.),(C+13.,35.),(C+15.,33.),(C+16.,29.),(C+16.,.01)],48)
 q.b.badge('hub',q.face(C+16.4,0.,0.),[38.*q.sign,0.,0.],[0.,38.,0.])

def gkn(q):
 if getattr(q.b,"nose540",False):return lattice77(q)
 C=q.c;z=q.lip;R=q.R
 holes=[]
 for k in range(5):
  a=k*2*pi/5.
  for sg in (-1.,1.):
   l=smooth_loop([(5.,117.),(37.,115.),(53.,143.),(6.,153.)],4,True,3.)
   holes.append(rotate(l*[sg,1],a+pi/5.))
 casting(q,'Steel',[0.,43.,74.,110.,128.,158.,R-20.],[C-5.,C-5.,C-2.,C-13.,C-16.,C-12.,C+1.],pi/5.,holes,15.,lip=15.)
 for a in np.arange(5)*2*pi/5.:
  spoke(q,a,[30.,51.,83.,101.,118.,135.,163.],[19.,23.,20.,19.,25.,27.,29.],
    [C+2.,C+9.6,C+7.,C+5.,C-3.,C-11.,C-9.],thick=21.,metal='Gunmetal',channel=-.25)
  q.pin('Gloss',a+pi/5.,q.pcd,C-6.,4.7,28.,12)
  q.pin('Alloy',a+pi/5.,q.pcd,C-3.1,11.5,17.5,6)
  q.b.ball('Bright',q.face(C+7.,q.pcd,a+pi/5.),[17.,17.,13.],9,4)
  q.b.tube('Alloy',q.face(C-12.,114.5,np.linspace(a+.204,a+2*pi/5.-.204,16)),2.54,6)
 q.ring('Alloy',[(C-3.,R-22.),(C+3.,R-21.),(C+6.,R-22.),(C+6.,R-26.),(C+4.,R-29.),(C-7.,R-31.)])
 q.ring('Bright',[(C+4.,R-26.),(C+6.,R-24.),(C+7.,R-21.),(z-5.,R-8.),(z-4.,R-4.)],inside=True)
 cup(q,C+7.,'Bright',64.)
def redline(q):
 # Five single black spokes. Each has a deeper centre valley from the
 # middle of the shaft outward, with a bright reflection on each ridge.
 z=q.lip;R=q.R;C=q.c
 casting(q,'Gloss',[0.,34.,49.,65.,78.,86.],[C,C,C-2.,C+.81,C+3.5,C+5.1],pi/5.,lip=14.7)
 for a in np.arange(5)*2*pi/5.+0.:
  spoke(q,a,[50.,61.,78.,98.,129.,161.,185.,208.,R-7.],
    [28.,31.,33.,32.,30.,29.,31.,33.,35.],
    [C+1.7,C+4.,C+7.2,C+12.3,z-5.,z-3.8,z-3.2,z-3.9,z-6.],
    thick=27.,metal='Gloss',channel=4.27,taper=1.04)
  for sign in (-1.,1.):
   path=q.point(a,sign*np.array([18.,18.,16.,16.,16.,17.]),np.array([78.,98.,129.,161.,185.,208.]),
     np.array([C+7.1,C+12.4,z-5.,z-3.8,z-3.2,z-3.9]))
   q.b.tube('Gloss',path,1.83,6)
  q.pin('Satin',a+pi/5.,q.pcd,C-6.17,9.2,19.,6)
  q.pin('Bright',a+pi/5.,q.pcd,C+3.,1.73,15.8,6)
 q.ring('Gloss',[(z-44.,R-19.),(z-36.,R-21.),(z-16.,R-18.),(z-9.,R-13.),(z-4.7,R-6.)],inside=True)
 cup(q,C+1.7,'Gloss',63.)
def rim(q):
 b=q.b
 R=q.R;C=q.c;z=q.lip
 lip='Bright' if q.slot in (10,11)else 'Gloss' if q.slot in (13,16) else 'Alloy'
 # Turn the rim back into the tyre at each bead seat. A rolled edge
 # stands away from the dish at the visible lip of the wheel.
 q.ring('Gunmetal' if q.slot in (9,13) else 'Steel',
   [(-z-1.,R-14.),(-z-1.,R+5.),(-z+5.,R+9.),(-z+11.,R+8.),(-z+16.,R+.5),(z-4.,R+.5),
     (z-6.,R-9.),(z-18.,R-14.),(-z+8.,R-14.),(-z-1.,R-14.)])
 q.ring(lip,[(z-13.,R+1.),(z-9.,R+6.),(z-7.,R+9.),(z-1.,R+9.),(z+.7,R+6.),
   (z+1.3,R+4.),(z+.6,R+1.),(z-1.43,R-.6),(z-4.,R-1.),(z-6.,R-4.),(z-6.,R-9.),(z-13.,R-9.)])
 if q.slot>=12 or q.slot==8:
  q.ring(lip,[(z-19.,R-14.7),(z-12.,R-9.),(z-5.,R-8.),(z-4.,R-4.),(z-1.,R-5.),
     (z-.7,R-9.),(z-1.31,R-13.),(z-5.,R-16.3),(z-11.,R-17.3),(z-22.,R-14.)])
 if q.slot==8:clubsport(q)
 if q.slot==9:fuchs(q)
 if q.slot==10:wire(q)
 if q.slot==11:gkn(q)
 if q.slot==12:vh(q)
 if q.slot==13:am6(q)
 if q.slot==14:m647(q)
 if q.slot==15:pegasus(q)
 if q.slot==16:redline(q)
 # Flanged rubber valve with a separate cap, seated in the barrel.
 a={8:.006,9:.48,10:.711,11:.425,12:.543,13:.324,14:.574,15:.656,16:.532}[q.slot]
 l=R-14.5
 if q.slot in (9,11):z=C+11.
 p=q.face(z-13,l+2.,a);cap=p+q.axle*13.+(q.face(0,1.,a)-q.O)*-8.
 b.rod('Gloss',p,cap,4.32,9)
 b.rod('Bead',cap-q.axle,cap+q.axle*3.4,3.3,8)
 b.rod('Gloss',cap+q.axle*3.3,cap+q.axle*8.1,4.01,8)
def wire(q):
 b=q.b;R=q.R;z=q.lip;C=q.c
 q.ring('Bright',[(z-68.,R-6.),(z-66.,R-12.),(z-61.,R-18.),(z-45.,R-19.),(z-36.,R-16.),
    (z-17.,R-16.),(z-7.4,R-12.2),(z-4.1,R-9.2),(z-5.,R-5.)],inside=True)
 q.ring('Bright',[(q.offset+11.,33.),(q.offset+11.,49.),(z-67.,51.),(z-62.,55.),(z-54.,55.),(z-50.,47.),
    (z-45.,35.),(z-26.,34.),(z-15.,37.),(z-14.,42.),(z-8.,43.),(z-6.,36.),(z-3.,35.),(z-3.,.05)],54)
 for n in range(24):
  a=2.*pi*n/24.
  for k in range(3):
   end=a+(k-.37)*2.*pi/72.
   begin=end+[.78,-.91,.617][k]
   foot=q.face(z-[59.,51.,9.][k],[51.,47.,39.][k],begin)
   eye=q.face(z-[18.,30.,55.][k],R-13.,end)
   b.tube('Bright',[foot,eye],1.87,6 if q.full else 5)
   shoulder=eye+(foot-eye)*.112
   b.rod('Bright',eye,shoulder,3.6,6)
   if q.full:
    b.ball('Bright',foot,[7.,7.,6.],7,4)
    b.rod('Steel',shoulder,shoulder+(eye-shoulder)*.23,4.01,6)
 # Three-lobed central spinner, as on the photographed Silver Birch car.
 for a in np.arange(3)*2.*pi/3.+.411:
  spoke(q,a,[23.,32.,40.,50.,61.,70.,73.],[27.,26.,20.,15.,11.,6.,1.8],
        [z+13.,z+15.,z+13.,z+10.,z+8.,z+6.,z+5.],np.array([.0,.006,.021,.048,.079,.124,.15])*q.sign,
        12.,'Bright',channel=-2.1)
 q.ring('Bright',[(z-5.,33.),(z-1.,41.),(z+5.,43.),(z+14.,40.),(z+16.,35.),(z+15.,32.1),
    (z+19.,30.),(z+21.,29.),(z+22.,26.),(z+21.,24.),(z+21.,21.),(z+23.,17.),(z+24.7,.1)],54)
 q.ring('Gunmetal',[(z+18.,32.1),(z+18.,30.8)],40)
def vh_spun(q):
 # The silver seven-spoke wheel of the early UK 4.3 manual.
 # Rounded webs at both ends of each spoke and a fine relieved lip.
 C=q.c;z=q.lip;R=q.R
 casting(q,'Alloy',[0.,33.,47.,63.,72.,80.,86.],
    [C+.7,C+1.28,C+1.06,C+2.,C+5.,C+8.,C+9.],pi/5.-.182,lip=14.65)
 for a in np.arange(7)*2.*pi/7.:
  r=[67.,73.,80.,89.,98.,109.,124.,148.,189.,R-31.,R-22.,R-16.,R-11.,R-5.]
  w=[30.3,30.,28.1,23.7,21.,19.6,18.87,17.7,16.7,16.23,16.46,18.13,20.43,24.26]
  d=[C+3.6,C+6.,C+9.53,C+12.3,C+14.5,C+16.,C+17.,z-2.88,z-1.14,z-.34,z+.17,z+.28,z+.82,z+1.]
  spoke(q,a,r,w,d,thick=29.,metal='Alloy',edge='Bright',channel=-.91,taper=1.16)
  for sign in [-1.,1.]:
   q.b.tube('Alloy',q.face(np.array(d)-1.22,np.array(r),a+sign*.91*np.array(w)/np.array(r)),1.44,5)
 q.ring('Alloy',[(z-44.,R-15.),(z-41.,R-23.),(z-29.,R-24.),(z-16.,R-19.),(z-6.,R-14.),(z-4.,R-10.)],inside=True)
 q.ring('Bright',[(z-1.67,R-6.2),(z+.66,R-4.87),(z+1.14,R-2.3),(z+1.,R-.9)],q.N)
 cup(q,C+.17,'Alloy',61.8)
def vh(q):
 if getattr(q.b,'vh43',False):return vh_spun(q)
 z=q.lip;R=q.R;C=q.c
 casting(q,'Alloy',[0.,34.,47.,68.,77.,83.],[C+.7,C+.6,C-1.,C+1.,C+4.9,C+8.9],pi/5.-.182,lip=13.35)
 # On the yellow Geneva car one spoke sits exactly between two lugs,
 # while the other six have different angular offsets.
 for a in np.arange(7)*2.*pi/7.:
  spoke(q,a,[63,73,84,102,143,184,212,R-14,R-6],[20.6,19.,16.5,15.8,15.3,15.,15.9,16.7,18.1],
     [C+.91,C+6.,C+12.,C+15.,z-4.9,z-1.9,z-.37,z+1.,z+.82],
     thick=28.,metal='Alloy',edge='Bright',channel=-.37,taper=1.14)
 q.ring('Alloy',[(z-41.,R-16.),(z-39.,R-20.),(z-33.,R-21.),(z-14.,R-18.),(z-11.,R-17.)],inside=True)
 cup(q,C-.24,'Alloy',63.)
def am6(q):
 if getattr(q.b,'am6',False):
  from am6 import forged
  return forged(q)
 z=q.lip;R=q.R;C=q.c
 casting(q,'Gloss',[0.,39.,56.,72.,87.],[C-1.,C+.47,C-2.6,C-1.41,C-6.23],pi/5.,lip=14.6)
 # Five double-spoke wheels, green factory presentation. Separate pads
 # at the hub and the rim leave a thin triangular opening in each pair.
 for a in np.arange(5)*2.*pi/5.:
  for side in (-1.,1.):
   p=np.array([.297,.26,.212,.155,.122,.091,.081,.077,.075])*side
   spoke(q,a,[34.,52.,73.,96.,134.,181.,219.,239.,R-11.],[10.6,11.,10.9,10.5,10.2,9.6,9.,9.7,11.8],
      [C+5.,C+10.,C+10.,C+8.9,C+10.,z-4.,z-3.,z-4.,z-5.],p,
      27.,'Gloss',edge='Gunmetal',channel=-.19)
   # A short web from each lug seat to the outer leg of the next pair.
   spoke(q,a,[49.,66.,84.,118.],[7.,8.,8.,7.],
      [C-1.4,C-.6,C+1.2,C+5.6],np.array([.493,.387,.241,.115])*side,
      16.,'Gloss')
  q.pin('Gunmetal',a+pi/5.,q.pcd,C-6.,5.7,19.,6)
 q.ring('Gloss',[(z-65.,R-13.),(z-56.,R-18.),(z-37.,R-19.),(z-16.,R-16.),(z-15.,R-7.)],inside=True)
 cup(q,C+7.,'Gloss',69.)
def pegasus(q):
 R=q.R;C=q.c;z=q.lip
 casting(q,'Alloy',[0,38,52,65,79],[C-4,C-4.5,C-3,C+1.,C+.25],pi/5,lip=15.4)
 for a in np.arange(5)*2*pi/5:
  spoke(q,a,[51.,65.,78.,96.,138.,186.,205.,R-8.],
   [29.,34.,35.,33.,31.,30.,31.,35.],
   [C-.8,C+1.8,C+4.,C+7.,C+11.,z-.32,z-1.53,z-3.43],thick=27.,channel=-.25)
  q.pin('Gloss',a+pi/5.,q.pcd,C-5.35,4.9,18.5,6)
 q.ring('Alloy',[(z-38.,R-13.),(z-31.,R-18.),(z-14.,R-17.),(z-6.,R-12.),(z-4.7,R-7.)],inside=True)
 cup(q,C-3.,'Gunmetal',63.)
def m647(q):
 z=q.lip;R=q.R;C=q.c
 casting(q,'Satin',[0.,35.,52.,65.,73.],[C-.01,C+.16,C-1.3,C+.31,C-.32],pi/5.,lip=15.)
 for a in np.arange(5)*2.*pi/5.:
  for sg in (-1.,1.):
   t=np.array([.301,.308,.298,.249,.19,.166,.161,.159])*sg
   spoke(q,a,[39.,57.,72.,105.,153.,192.,217.,R-7.],
       [11.,13.,15.,15.9,16.1,16.8,16.4,17.6],[C+4.,C+8.,C+10.,C+15.,z-7.,z-1.,z+.26,z+.41],t,
       29.,'Satin',edge='Alloy',channel=3.416,taper=1.11)
   # Thin bright insert at the leading edge. The back of each arm
   # remains in shadow, so the wheel is legible at a shallow angle.
   s0=sg*np.array([.206,.235,.18,.132,.106])
   spoke(q,a,[41.,68.,97.,146.,R-8.],[3.,4.7,4.1,4.6,4.6],
     [C+4.6,C+9.7,C+14.9,z-7.,z+.71],s0,9.5,'Alloy')
  q.pin('Gloss',a+pi/5.,q.pcd,C-6.,6.74,18.,6)
 q.ring('Satin',[(z-53.,R-13.),(z-45.,R-17.),(z-21.,R-15.),(z-7.,R-11.)],inside=True)
 cup(q,C+5.,'Gloss',69.)
 a=0.
 q.b.badge('mBadge',q.face(C+4.31,53.,a),[23.*q.sign,0.,0.],[0,10.1,0.])
