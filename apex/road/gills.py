"""Cut the wing on both sides, keeping the existing arch and shoulder edges.
Position and normal continuity with uncut triangles is preserved at the rim.
"""
from panels import *
import shapely
def cut(b,side,loop,depth,tag,wall='Paint',slope=.936,base='Well'):
 loop=refine(np.asarray(loop),12.)
 ring=shapely.Polygon(loop)
 assert ring.is_valid
 # Replace just the triangles crossed by the tool or inside it.
 k=b.flanges[side]
 target=b.geo['Shell','Paint']
 v,n,uv,f=target[k]
 xy=v[:,:2]
 xyf=xy[f]
 assert np.max(np.abs(b.wall(loop[:,0],loop[:,1],side)[:,:2]-loop))<.0002
 use=((xyf.max(1)>loop.min(0))&(xyf.min(1)<loop.max(0))).all(1)
 polygons=shapely.polygons(xyf[use])
 assert shapely.union_all(polygons).buffer(.0001).contains(ring),(b.slot,side)
 left=shapely.get_parts(shapely.difference(polygons,ring))
 keep=left[shapely.area(left)>.0000001]
 pieces=shapely.get_parts(shapely.constrained_delaunay_triangles(keep))
 tris=shapely.get_coordinates(pieces).reshape(-1,4,2)[:,:3,:]
 pts,ix=np.unique(tris.reshape(-1,2).round(7),axis=0,return_inverse=True)
 ix=ix.reshape(-1,3)
 # Keep original vertices if available. The other new vertices are all
 # on the outline of the cut, including intersections with old edges.
 edge=shapely.dwithin(shapely.points(pts),ring.exterior,.000002)
 x,y=pts[edge].T
 points=b.wall(x,y,side)
 path=b.wall(x+.35,y,side)-b.wall(x-.35,y,side)
 up=b.wall(x,y+.35,side)-b.wall(x,y-.35,side)
 norm=unit(side*np.cross(path,up))
 idx=np.empty(len(pts),int)
 idx[edge]=np.arange(len(points))+len(v)
 lookup={tuple(q):j for j,q in enumerate(np.round(xy,7))}
 idx[~edge]=[lookup[tuple(q)]for q in pts[~edge]]
 more=idx[ix]
 vv=np.vstack([v,points])
 tri=vv[more]
 flip=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])[:,2]*side<0.
 more[flip]=more[flip,::-1]
 extra=np.c_[.16+x*.000125,.42-y*.0002+points[:,2]*.000052]
 target[k]=(vv,np.vstack([n,norm]),np.vstack([uv,extra]),np.vstack([f[~use],more]))
 u=shapely.line_locate_point(ring.exterior,shapely.points(pts[edge]))
 seq=np.argsort(u);seq=np.r_[seq,seq[0]]
 centre=np.asarray(ring.centroid.coords[0]);plane=pts[edge][seq]
 rim=points[seq]
 basepts=centre+(plane-centre)*slope
 foot=b.wall(*basepts.T,side,-depth)
 arc=np.stack([rim,lerp(rim,foot,.13),lerp(rim,foot,.79),foot])
 j=len(b.geo['Shell',wall])
 b.sheet(wall,arc,rim[:-1].mean(0)[None,None,:]-arc,loop=[1])
 if not hasattr(b,'sideCuts'):b.sideCuts=[]
 b.sideCuts.append(dict(assembly=tag,floorMaterial=base,edges=len(seq)-1,depthMM=depth,returnMaterial=wall,batch=j))
 from flanges import backing
 backing(b,base,basepts,foot,lambda x,y:b.wall(x,y,side,-depth),[0,0,side],19.)
def intakes(b,sg):
 from fittings import note
 F=flank(b,sg)
 i=b.slot
 if i==9:
  if getattr(b,'nose06',False):
   from type930_nose import side_inlet
   return side_inlet(b,sg)
  # Factory power kit with a turned outer lip and three horizontal
  # black guides set directly into the flared haunch.
  opening=cv([(2595.,367.),(2645.,628.),(2664.,643.),(2756.,629.),(2858.,584.),(2848.,432.),(2785.,304.),(2682.,298.)],21.)
  cut(b,sg,opening,69.,'rear brake duct','Gloss',.701)
  F.seam('Paint',opening,5.3,1.1,12.,8)
  for j in range(3):
   y=378.+j*91.;s=np.linspace(-1.,1.,21)
   x=2727.+s*(105.-j*3.)+j*6.
   q=y+13.*s+6.5*(1.-s*s)
   e=b.wall(x,q,sg,18.+11.*(1.-s**4))
   g=b.wall(x,q,sg,-31.)
   v=np.stack([g-P(0,11,0),e-P(0,3.,0),e+P(0,3.5,0),g+P(0,9.,0)])
   b.sheet('Gloss',v,[0,0,sg]);b.tube('Gunmetal',e+P(0,3.,0),2.,6)
  return
 if i==8:return
 x,y={10:(1414.,704.),11:(1467.,675.),12:(1381.,682.),13:(1548.,687.),14:(1423.,448.)}[i]
 if i==10:
  if getattr(b,'db5press',False):
   from db5 import outlet
   return outlet(b,sg)
  # Twin horizontal slots divided by a bright, narrow spear.
  opening=rect(x,y,278.,95.,25.,7)
  cut(b,sg,opening,30.,'front wing vent','Gloss')
  F.seam('Paint',opening,2.1,1.3,12.)
  F.seam('Shadow',opening,1.24,.97,10.)
  for h in [-1.,1.]:
   F.seam('Steel',[(x-121.,y+25.*h),(x+121.,y+25.*h)],1.54,-17.,10.)
  F.seam('Bright',[(x-166.,y),(x+174.,y)],7.33,10.,9.,10)
  F.seam('Steel',[(x-158.,y-6.),(x+167.,y-6.)],2.51,7.,12.)
  F.plaque('Gloss',rect(x+171,348.,38.,69.,4.),3.,1.,2.3,'Bright')
  for z in (-15.,0.,15.):F.bar('Steel',x+171,348.+z,26.,3.,.5,5.14)
 if getattr(b,'nose540',False):
  # The early wing outlet is a simple canted slot crossed by one
  # blade. The narrow tablet is inset into its polished face.
  x,y=1424.,693.
  opening=cv([(1301.,650.),(1241.,735.),(1563.,735.),(1604.,650.)],9.)
  cut(b,sg,opening,49.,'wing gill','Shadow',.909)
  F.seam('Paint',opening,1.66,.42,7.)
  F.plaque('Bright',rect(x,y,385.,15.8,4.),14.,2.,1.,'Steel')
  F.fill('Gloss',rect(x,y,128.,16.3,3.),19.52,.18,6,9.,9.)
  F.art('script',x,y,120.,18.,21.24)
 elif i==11:
  opening=cv([(1297.,626.),(1350.,719.),(1639.,719.),(1580.,626.)],12.)
  cut(b,sg,opening,38.,'wing gill','Shadow',.856)
  F.seam('Paint',opening,2.,.95)
  F.seam('Bright',[(x-194.,y),(x+193.,y)],9.12,8.,12.,10)
  F.fill('Gloss',rect(x,y,119.,19.5,6.),21.24,.19,8,12.,8.)
  F.art('script',x,y,112.,18.,22.7)
 if getattr(b,'vh43',False):
  from vh43 import side_vent
  side_vent(b,F,sg)
 elif i==12:
  opening=cv([(1228.,711.),(1262.,650.),(1299.,637.),(1484.,637.),(1514.,651.),(1506.,715.),(1488.,730.),(1267.,729.)],23.)
  cut(b,sg,opening,32.,'front wing gill','Gunmetal',.87)
  F.seam('Paint',opening,2.6,.51,11.)
  F.seam('Bright',[(1208.,y-1.),(1275.,y),(1544.,y+6.)],8.85,10.,9.,10)
  F.seam('Steel',[(1225.,y-9.),(1535.,y-3.)],3.46,8.,10.)
 if getattr(b,'am6',False):
  from am6 import side_vent
  side_vent(b,F,sg)
 elif i==13:
  # On the new car the side trough curves under a black horizontal blade.
  opening=cv([(1376.,727.),(1401.,745.),(1568.,758.),(1629.,764.),(1650.,741.),(1645.,692.),(1605.,637.),(1562.,604.),
              (1517.,595.),(1482.,602.),(1440.,626.),(1402.,661.)],17.)
  cut(b,sg,opening,59.,'sculpted front wing outlet','Paint',.747)
  F.seam('Paint',opening,2.87,1.32,9.)
  F.seam('Gloss',open_cv([(1412.,685.),(1480.,617.),(1531.,609.),(1568.,618.)],17.),4.1,-8.)
  # Narrow floating lettering support continues towards the door line.
  F.bar('Gloss',1548.,684.,373.,22.,8.,17.1)
  F.art('lettering',1539.,685.,167.,12.9,19.7,26)
 if i==14:
  # The breather sits in the crook of the chrome rocker moulding.
  # Leave the dark diagonal outlet visible behind the swept leading
  # edge of the moulding, ending just short of the door joint.
  opening=cv([(1410.,321.),(1398.,453.),(1422.,478.),(1442.,461.),
              (1513.,364.),(1558.,327.),(1503.,308.),(1430.,299.)],10.)
  cut(b,sg,opening,27.,'air breather','Gloss',.882)
  F.seam('Gloss',opening,2.8,1.93,10.)
  # Sweep a tapered face between the traced edges. Connect it to the
  # horizontal rail with a real elbow and a dark gasket underneath.
  leading=np.array([[1353.,485.],[1381.,499.],[1416.,445.],[1468.,365.],
       [1506.,335.],[1570.,322.],[1662.,321.],[2760.,332.],[3413.,344.]])
  trailing=np.array([[1353.,485.],[1346.,471.],[1371.,414.],[1416.,304.],
       [1442.,272.],[1515.,276.],[1662.,279.],[2760.,294.],[3413.,306.]])
  from scipy.interpolate import PchipInterpolator
  station=.5*(leading+trailing)
  d=np.r_[0.,np.cumsum(mag(np.diff(station,axis=0)))]
  run=np.unique(np.r_[d,np.arange(0.,d[5],9.),np.arange(d[5],d[-1],18.)])
  a,c=[PchipInterpolator(d,k)(run) for k in [leading,trailing]]
  F.strip('Bright',a,c,14.2,16.4,4)
  # Return the exposed top and bottom edges into the sill.
  upper=np.stack([F.pts(a,-1.),F.pts(a,14.2)])
  lower=np.stack([F.pts(c,-1.),F.pts(c,16.4)])
  b.sheet('Gloss',upper,[0,1,0])
  b.sheet('Gloss',lower,[0,-1,0])
  b.sheet('Gloss',np.stack([upper[:,-1],lower[:,-1]]),[1,0,0])
  F.seam('Alloy',a,2.4,14.5,19.)
  F.seam('Steel',c,2.27,16.5,19.)
  F.seam('Gloss',c-[0.,4.2],2.8,16.,19.)
  F.art('mBadge',1501.,757.,61.,26.,4.93)
  x,y=1414.,403.
 note(b,'vent',b.wall(x,y,sg,8.))
