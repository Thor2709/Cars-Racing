"""944 Turbo S survey. See lab/review13/panels.json, panels 17 to 20.
Coordinates in the longitudinal tooling plane are in mm from the nose.
"""
import numpy as np
from scipy.interpolate import CubicSpline
from forms import soften,clamp,lerp,P,refine

def fit(b):
 # Fit the belt between the arch crests, without pinching the metal
 # straight above either tyre. Keep the factory wheelbase and tracks.
 leading=CubicSpline(
  [64.,157.,315.,524.,708.,840.,1030.,1260.,1530.,1880.,2210.,2530.,2820.,3100.,3240.],
  [763.,773.,793.,840.,866.,867.,845.,803.,773.,766.,765.,778.,816.,857.,868.],
  bc_type=('natural',(1,0.)))
 def half(x,nu=0):
  t=(station(x)-b.ra)/738.
  if nu==0:
   aft=868.-(67.*t**2+15.*t**4+22.*t**7)
  else:
   assert nu==1
   aft=-(134.*t+60.*t**3+154.*t**6)*station(x,1)/738.
  return np.where(x<=b.ra,leading(np.minimum(x,b.ra),nu),aft)
 b.half=half
 b.arch=b.rad+[48.,46.]
 b.roll_width=21.
 b.roll_height=3.6
 # The quarter must not inherit the door crease or the rapid rise of
 # the undertray. Define a separate, uninterrupted fall below the belt.
 base=b.rock
 b.rock=lambda x:base(x)-29.*soften((x-904.)/396.)*soften((3020.-x)/387.)
 sash=b.sash
 b.sash=lambda x,nu=0:sash(x,nu)-(1 if nu==0 else 0)*(
  12.*soften((x-540.)/297.)*soften((1260.-x)/337.)
  +25.*soften((x-1390.)/608.)*soften((3880.-x)/532.))
 b.rail0=712.
 b.rail1=567.
 b.bow=.31
 # Recut both apertures together. With the original bowed hatch hinge
 # the roof was too short in the middle to accept the removable panel.
 b.forward=141.
 b.aft=0.
 b.crown_drop=34.
 b.screens=((1340.,1992.,.96,.969,36.,12.,47.),(3077.,4023.,.989,.985,0.,-48.,152.))
 b.wind[:]=[v for slot in b.screens for v in slot[:2]]
 b.roofStart=1282.
 b.roof=CubicSpline(
  [1282.,1340.,1504.,1650.,1840.,1992.,2116.,2230.,2420.,2570.,2810.,3077.,3210.,3390.,3620.,3842.,3986.,4058.],
  [840.,867.,936.,1005.,1099.,1178.,1224.,1251.,1272.,1274.,1257.,1226.,1195.,1149.,1079.,998.,942.,878.],
  bc_type='natural')
 b.windows[0]=np.float64([(1769.,854.),(1858.,931.),(2104.,1090.),(2204.,1140.),
  (2335.,1166.),(2527.,1171.),(2687.,1169.),(2629.,846.),(2195.,851.)])
 b.windows[1]=np.float64([(2732.,1160.),(2910.,1161.),(2987.,1145.),
  (3120.,981.),(3110.,938.),(3042.,914.),(2904.,896.),(2690.,860.)])
 b.sides[0]=np.float64([(1734.,875.),(1592.,804.),(1543.,676.),(1550.,477.),
   (1584.,306.),(2606.,306.),(2661.,478.),(2694.,665.),(2681.,871.)])

 # A single smooth edge defines both the side return and the glass.
 b.hatch_width=CubicSpline(
  [2500.,2750.,2890.,3010.,3077.,3150.,3230.,3300.,3375.,3460.,3610.,3800.,3945.,4058.],
  [569.,572.,578.,585.,596.,625.,664.,685.,690.,686.,672.,643.,619.,596.],
  bc_type='natural')

def hatch_weight(x):
 t=clamp((x-2600.)/466.)
 return t**3*(10.+t*(-15.+6.*t))

def descent(x,z):
 # Bend in physical space, not by a varying fraction of the pane width.
 # The gradient and second derivative are continuous across the shoulder.
 # All transverse sections are convex, even next to the C-pillar.
 step=np.maximum(0.,(np.abs(z)-513.-.045*(x-3083.))/176.)
 return 14.*(z/676.)**2+185.*step**2.5

def pillar(b,x,y,z):
 width=b.hatch_width(clamp(x,2500.,4058.))
 edge=b.roof(x)-descent(x,width)
 return lerp(z,width+(.334-.00018*(edge-y))*(edge-y),hatch_weight(x))

def glass(b,x,a,drop):
 w=hatch_weight(x)
 return lerp(drop,descent(x,b.hatch_width(clamp(x,2500.,4058.))*a),w),w

def station(x,derivative=0):
 # Roll the last 576 mm of tooling smoothly onto the rear pressing.
 # The *projected* station controls the section, so the outline can
 # never reverse curvature when the rear corner starts to turn.
 d=np.maximum(0.,x-3600.)
 v=np.minimum(1.,d/144.)
 if derivative:return 1.-198./504.*v
 return x-198./504.*(np.maximum(0.,d-144.)+72.*v*v)

def quarter(b,x,y,wide,base):
 # Outward crown in both directions. Normalising by the moving sill or
 # carrying an arch-distance term behind the tub creates a depression.
 # The tangent at the widest point is vertical at about the middle of
 # the lamp stack. The painted shoulder has already turned in by the
 # time it meets the rubber lip. Measure both on the clean rear view.
 edge=wide+roll(y)
 return lerp(base,edge,soften((x-b.ra+440.)/497.))

def roll(y):
 return -9.4*((y-594.)/170.)**2-10.*np.maximum(0.,(y-669.)/146.)**3

def deck_width(b,x,t,y):
 # Keep the centre of the deck, boot seams and glass datum fixed. The
 # outer rail and its return share a position AND a tangent at t = 1.
 blend=soften((x-b.ra+440.)/497.)*soften((np.abs(t)-.72)/.28)
 return b.half(x)*t+np.sign(t)*blend*roll(y)

def rail_normal(b,x,side):
 # Differentiate the common boundary rather than the undeformed section.
 def edge(x):
  return b.wall(x,b.crown(x),side)
 dx=edge(x+.19)-edge(x-.19)
 dy=edge(x)-b.wall(x,b.crown(x)-.12,side)
 return np.cross(dx,dy)*side

def panel():
 from panels import rect
 import shapely
 return shapely.Polygon(rect(2603.,0.,676.,1112.,97.,12))

def sunroof(b,rail,polygon,roof,cuts):
 from upper import region
 from weatherstrip import close
 # A separate body-colour insert sits in the aperture with a rolled
 # black seal. Both sides of the joint follow the actual crowned roof.
 def recess(x,z):return rail(x,z)-P(0.,2.1,0.)
 piece=region(b,'Paint',polygon,recess,[0,1,0],cuts)
 close(b,roof,piece,polygon,'Paint','Removable roof')
 contour=refine(np.asarray(polygon.exterior.coords),11.)
 b.tube('Rubber',rail(*contour.T)+[0.,.32,0.],2.58,7,True,[0.,1.,0.])
