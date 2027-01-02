"""Roof, screens and daylight openings from independent profile and perspective traces.
Dimensions are millimetres. Screen corners use a local 600 mm parameter for
the half-width of the roof. It is mapped to the rolled skin before export.
"""
from forms import *
import shapely
from scipy.interpolate import PchipInterpolator

# Centerline roof profile. Move the deck joint forward on the DB5 and give
# the 944 a wraparound hatch. No change to wheelbase, height or tyre sizes.
crowns={
8:[(1481,877),(1605,940),(1770,1032),(1963,1145),(2115,1226),(2221,1258),(2405,1275),(2590,1272),(2777,1254),(2980,1231),(3150,1211),(3440,1157),(3710,1088),(3910,1019),(3973,979),(4023,903),(4058,856)],
9:[(1465,838),(1607,916),(1767,1044),(1903,1183),(1989,1251),(2098,1272),(2290,1280),(2464,1274),(2709,1253),(2946,1211),(3190,1152),(3440,1051),(3667,959),(3826,873),(3920,797),(3950,738)],
10:[(1547,933),(1620,974),(1744,1090),(1887,1224),(2012,1293),(2173,1314),(2380,1320),(2604,1319),(2812,1310),(3028,1291),(3170,1259),(3291,1213),(3464,1143),(3628,1063),(3765,975),(3847,909),(3947,820)],
11:[(1517,918),(1649,975),(1837,1091),(2023,1207),(2211,1296),(2330,1322),(2518,1327),(2740,1326),(2977,1312),(3205,1272),(3471,1209),(3729,1129),(3950,1035),(4120,938),(4248,878),(4355,817)],
12:[(1307,866),(1469,951),(1728,1063),(1951,1150),(2130,1204),(2320,1238),(2519,1254),(2710,1255),(2895,1249),(3115,1213),(3325,1175),(3530,1127),(3734,1079),(3891,1033),(3994,995),(4053,965),(4095,928),(4116,884)],
13:[(1451,895),(1580,972),(1790,1075),(2018,1167),(2230,1246),(2410,1269),(2574,1275),(2778,1274),(3050,1250),(3260,1213),(3450,1140),(3660,1081),(3858,1018),(4048,962),(4150,924),(4205,883)],
14:[(1449,988),(1621,1113),(1877,1277),(2138,1397),(2298,1441),(2508,1468),(2758,1478),(3028,1477),(3278,1465),(3457,1440),(3632,1390),(3880,1307),(4081,1238),(4318,1146),(4486,1082),(4604,1046),(4660,1010)]
}
# Lower rail, upper rail, corner drop, tumblehome datum height, bow,
# longitudinal tuck-in, forward and rear corner sweep, central bearing point.
profile={
8:(709,577,39,879,.183,12,103,71,2560),
9:(678,540,48,852,.184,29,107,75,2490),
10:(698,580,55,886,.151,30,141,43,2530),
11:(775,631,57,896,.197,29,131,88,2660),
12:(768,596,28,903,.255,20,146,48,2596),
13:(794,628,39,913,.243,24,153,124,2691),
14:(820,682,43,981,.208,17,161,100,2970)
}
# Front and back cut. Centre starts and ends. Half-widths at the beginning
# and end of each cut, sweep correction in mm, corner radius in millimetres.
openings={
8:((1539,2131,.927,.942,28,11,34),(3026,3996,.981,.972,60,-35,63)),
9:((1574,1985,.941,.929,12,-8,35),(2770,3564,.763,.724,101,-22,79)),
10:((1618,1971,.953,.93,21,9,48),(3133,3650,.713,.681,93,-4,95)),
11:((1584,2249,.967,.961,38,21,43),(3258,4040,.861,.858,48,-13,57)),
12:((1369,2114,.936,.903,36,-21,59),(3116,3992,.707,.702,38,-93,128)),
13:((1556,2373,.955,.964,42,-15,66),(3298,4013,.825,.781,37,-24,61)),
14:((1529,2328,.951,.917,24,-14,51),(3497,4321,.807,.771,33,-49,92))
}
# Side apertures from measure_glass.py. Intermediate controls fair the
# reflections and retain width at the pillars. End each loop at the sill.
lights={
8:[[(1861,895),(1921,981),(2147,1152),(2268,1209),(2400,1231),(2553,1234),(2685,1226),(2806,1210),(2673,882),(2178,890)],
   [(2853,1199),(2982,1181),(3052,1157),(3134,1025),(3120,953),(3060,929),(2933,914),(2729,891)]],
9:[[(1746,867),(1817,943),(2028,1157),(2089,1191),(2177,1210),(2322,1217),(2528,1208),(2730,1191),(2641,886),(2112,873)],
   [(2784,1179),(2921,1157),(3069,1126),(3274,1049),(3353,991),(3333,950),(3217,921),(2956,894),(2691,891)]],
10:[[(1880,924),(2091,1184),(2187,1225),(2302,1231),(2511,1231),(2699,1224),(2912,1207),(2830,920),(2190,920)],
    [(2971,1202),(3142,1177),(3281,1146),(3468,1081),(3638,987),(3656,941),(3594,923),(2885,918)]],
11:[[(2017,910),(2108,1003),(2314,1191),(2392,1240),(2487,1254),(2773,1244),(3044,1216),(3030,926),(2395,917)],
    [(3091,1213),(3254,1177),(3426,1125),(3470,1051),(3432,970),(3353,946),(3081,941)]],
12:[[(1836,905),(1889,986),(2168,1143),(2366,1210),(2568,1224),(2745,1220),(2887,1209),(3041,1189),(2949,1017),(2653,982),(2356,948),(2062,924)],
    [(3081,1177),(3213,1147),(3375,1100),(3334,1076),(3199,1054),(3001,1030)]],
13:[[(1789,922),(2031,1057),(2216,1149),(2359,1195),(2510,1224),(2729,1229),(2924,1217),(3051,1195),(2975,962),(2223,939)],
    [(3095,1180),(3246,1131),(3379,1064),(3340,1042),(3204,1009),(3016,970)]],
14:[[(1641,966),(1731,1046),(1935,1196),(2209,1317),(2398,1371),(2552,1398),(2786,1412),(2555,1013),(2110,990)],
    [(2904,1412),(3108,1414),(3341,1403),(3547,1375),(3702,1332),(3825,1254),(3871,1190),(3824,1119),(3732,1058),(3534,1038),(2685,1022)]]
}
def init(b):
 slot=b.slot
 x,y=np.asarray(crowns[slot],dtype='d').T
 if slot==9 and b.revision>=6:
  # Measure the base of the backlight jointly with the intercooler.
  # The previous continuation of the roof cut through the upper grille.
  x,y=np.float64([p for p in crowns[slot] if p[0]<=2709]+[
   (2852.,1228.),(2970.,1197.),(3170.,1114.),(3360.,1028.),
   (3500.,950.),(3560.,914.),(3620.,868.),(3707.,772.)]).T
 b.roofStart,b.roofEnd=x[0],x[-1]
 b.roof=CubicSpline(x,y,bc_type='natural')
 b.rail0,b.rail1,b.crown_drop,b.waist,b.bow,b.tuck,b.forward,b.aft,b.pivot=profile[slot]
 b.screens=openings[slot]
 layout=lights[slot]
 if slot==9 and b.revision>=6:
  b.screens=(b.screens[0],(2931.,3547.,.784,.721,58.,-17.,76.))
  layout=[layout[0],[(2780.,1168.),(2915.,1141.),(3063.,1094.),(3261.,1014.),
    (3310.,976.),(3292.,931.),(3173.,902.),(2922.,890.),(2691.,888.)]]
 if slot==14 and b.revision>=6:
  from bmw06 import daylight
  b.screens,layout=daylight(b.screens[0])
 front,back=b.screens
 b.wind=np.asarray([*front[:2],*back[:2]],dtype='d')
 b.windows=[np.float64(group) for group in layout]
 # Follow the front and rear edge of the newly measured door frame.
 for side,st in enumerate(b.sides):
  path=st.copy()
  if not side:
   delta=layout[0][0][0]-path[0,0]
   path[0,0]+=delta*.67
   if slot!=14:
    edge=b.windows[1][-1,0]-[28,24,26,25,31,24][b.a]
    change=edge-path[-1,0]
    path[-1,0]=edge
    path[-2,0]+=.65*change
    path[-3,0]+=.38*change if len(path)>6 else .0
  b.sides[side]=path
 if slot!=14:
  edge=b.windows[1][-1,0]
  b.grips[0][0]=edge-[126,156,155,153,183,171,130][b.a]
def sweep(b,x):
 a,k,c,d=b.wind
 return (1.-soften((x-a)/(k-a)))*b.forward-soften((x-c)/(d-c))*b.aft
# Front and rear post fades. Measured from the centre of each axle.
# Use a rolled return onto the shoulder where the rear wings meet the pillar.
pillar={
 8:(3120,3787,66,19,.869),
 9:(2930,3523,112,72,.883),
 10:(3160,3661,118,62,.843),
 11:(3375,3912,111,56,.864),
 12:(3048,3550,156,108,.873),
 13:(3080,3600,146,101,.887),
 14:(3722,4180,148,71,.865)}
def flare(b,x,y,w):
 a,z,height,throw,dest=pillar[b.slot]
 rear=soften((x-a)/(z-a))
 front=1.-soften((x-b.roofStart-119)/337.)
 # Draw the seam round the wing where the two projections intersect.
 # Keep it off the door glass along the straight part of the waist.
 floor=b.sash(x)
 r=np.maximum(0.,(floor+height-y)/(height+22))
 drive=r**2.72*(rear+.31*front)
 # A hard clamp here leaves a crease where the two envelopes cross.
 # Roll through that intersection and match the angular velocity at both ends.
 room=b.half(x)*dest-w
 span=11.+.5*(room+np.hypot(room,18.))
 return w+span*np.tanh(drive*throw/span)

def waist(b,x,y,side,off):
 level=clamp((y-b.waist)/(b.H-b.crown_drop-b.waist),-.6,1.14)
 tumble=(1.-b.bow)*level+b.bow*level**2
 squeeze=b.tuck*((x-b.pivot)*.00088)**2
 w=b.rail0-(b.rail0-b.rail1)*tumble-squeeze
 if getattr(b,'nose06',False):
  w=w+(15.6-6.7*tumble)*(1.-soften((x-1586.)/481.))
 z=flare(b,x,y,w)
 if hasattr(b,'rear5'):
  from db5_tail import post
  z=post(x,y,z)
 if getattr(b,'tail951',False):
  from type951_fit import pillar
  z=pillar(b,x,y,z)
 return P(x,y,side*(z+off))
def skin(b,x,t,rise=0):
 # Carry a shallow crown out into the post. The last station matches
 # both the position and tangent plane of the side at the same X and Y.
 a=np.abs(t)
 X=x+sweep(b,x)*a**2.25
 if hasattr(b,'rear5'):
  from db5_tail import wrap
  X=wrap(b,x,a,X)
 u=clamp((a-.796)/.204)
 drop=b.crown_drop*(.55*a**2+.45*u**3.3)
 if getattr(b,'tail951',False):
  # Curved rear glass continues down the flank almost to the waist.
  # Use the same height function when unrolling the side aperture.
  from type951_fit import glass
  drop,blend=glass(b,x,a,drop)
 Y=b.roof(x)-drop
 width=waist(b,X,b.roof(x)-b.crown_drop,1,0)[...,2]
 outer=waist(b,X,Y,1,0)[...,2]
 match=u**3
 # At a = 1, radial derivative of the first term is zero. The
 # remaining width derivative follows the unbroken pillar exactly.
 radial=(a+(1.-a)*match)*lerp(width,outer,match)
 if getattr(b,'tail951',False):
  # Use physical transverse stations on the hatch, including the edge
  # cut and all conductors. The outer rail meets the side exactly.
  end,_=glass(b,x,1.,b.crown_drop)
  track=waist(b,X,b.roof(x)-end,1,0)[...,2]
  radial=lerp(radial,a*track,blend)
 return P(X,Y+rise,np.sign(t)*radial)


def region(b,label,polygon,mapper,facing,cross=None,step=None,edge=None):
 # A constrained triangulation in the flat tooling plane is cut at regular
 # stations. This keeps a long sweep from turning into a single flat chord.
 if polygon.is_empty:return
 xmin,ymin,xmax,ymax=polygon.bounds
 dx=step or (27 if b.detail>1 else 41)
 x=np.linspace(xmin-2,xmax+2,max(3,1+int(np.ceil((xmax-xmin)/dx))))
 y=(np.linspace(ymin-2,ymax+2,max(3,1+int(np.ceil((ymax-ymin)/dx)))) if cross is None else cross)
 a,c=np.meshgrid(x[:-1],y[:-1]);d,e=np.meshgrid(x[1:],y[1:])
 boxes=shapely.box(a.ravel(),c.ravel(),d.ravel(),e.ravel())
 parts=shapely.get_parts(shapely.intersection(polygon,boxes))
 parts=parts[shapely.area(parts)>1e-6]
 tri=shapely.get_parts(shapely.constrained_delaunay_triangles(parts))
 if not len(tri):return
 uv=shapely.get_coordinates(tri).reshape(-1,4,2)[:,:3]
 p,idx=np.unique(uv.reshape(-1,2).round(6),axis=0,return_inverse=True)
 xy=p[:,0],p[:,1];v=mapper(*xy)
 h=.13
 du=mapper(xy[0]+h,xy[1])-mapper(xy[0]-h,xy[1])
 dv=mapper(xy[0],xy[1]+h)-mapper(xy[0],xy[1]-h)
 n=unit(np.cross(du,dv))
 if dot(n,facing).sum()<0:n=-n
 ix=idx.reshape(-1,3)
 pts=v[ix]
 orientation=dot(np.cross(pts[:,1]-pts[:,0],pts[:,2]-pts[:,0]),n[ix].mean(1))
 ix[orientation<0]=ix[orientation<0,::-1]
 if edge is not None:
  from stitch import register
  sign,locate=edge
  register(b,len(b.geo['Shell','Paint']),locate(*xy),sign)
 b.add(label,v,n,ix)
 return p,v,ix

def fillet(controls,radius):
 # Bezier arcs with line tangency at both endpoints. Preserve the measured
 # bottom corners of quarter glass even on the frameless VH doors.
 v=np.asarray(controls,dtype=float)
 p=np.roll(v,1,axis=0)-v;q=np.roll(v,-1,axis=0)-v
 r=np.minimum(radius,.446*np.minimum(mag(p),mag(q)))[:,None]
 left=v+unit(p)*r;right=v+unit(q)*r
 t=np.linspace(0.,1.,6)[None,:,None]
 arc=left[:,None,:]*(1.-t)**2+2*t*(1.-t)*v[:,None,:]+right[:,None,:]*t**2
 pts=arc.reshape(-1,2)
 return refine(np.vstack([pts,pts[0]]),17.)
def screen(rule):
 a,c,w1,w2,h,k,r=rule
 # Shape each end of the glass using the arc of the windscreen surround.
 def end(x,w,s,t):
  return (x+s*t*t,t*w*600.)
 # Use one continuous cut, with the four end corners radiused more generously.
 points=[end(a,w1,h,t) for t in np.linspace(-1,1,15)]
 points+=[end(c,w2,k,t) for t in np.linspace(1,-1,15)]
 return fillet(points,r)
def seal(b,path,frame,orient,label,side=False,major=False):
 if not side:
  def shift(d):
   x,y=path.T
   # Offset the gasket along the local normal of the surface.
   a=frame(x+.1,y)-frame(x-.1,y)
   c=frame(x,y+.1)-frame(x,y-.1)
   n=unit(np.cross(a,c))
   if n[:,1].sum()<0:n=-n
   return frame(x,y)+n*d
 else:
  def shift(d):
   return frame(*path.T)+P(0.,0.,d*orient[2])
 rim=shift(0)
 # No reverse loops or collapsed angular spans on tiny side windows.
 keep=np.r_[True,mag(np.diff(rim,axis=0))>.08]
 lip=shift(-1.6)[keep]
 b.tube('Rubber',lip,8.6 if major else 6.,7,True,orient)
 b.tube(label,shift(3.7)[keep],4.4 if label=='Bright' else 4.8 if major else 3.25,7,True,orient)
 # Inner seal and the dark ceramic margin in the daylight opening.
 inset=shapely.Polygon(path).buffer(-10. if side else -14.,join_style='round',quad_segs=4)
 if not inset.is_empty and inset.geom_type=='Polygon':
  q=np.float64(inset.exterior.coords)
  q=q[np.r_[True,mag(np.diff(q,axis=0))>.22]]
  pts=frame(*q.T)
  pts+=P(*(np.array(orient)*(-2.9 if side else -.38)))
  b.tube('Gloss',pts,3.66 if side else 3.7,5,True,orient)

def roof(b):
 b.front_lt=b.wind[0];b.back_lt=b.wind[3]
 def rail(x,z):
  return skin(b,x,clamp(z/600.,-1.,1.))
 def laminated(x,z):return rail(x,z)-P(0.,2.7,0.)
 slots=b.screens
 paths=[screen(slot) for slot in slots]
 if hasattr(b,'rear5'):
  # Vary the corner radii independently of the tessellation step.
  # The constant-radius fillet of a densely sampled rim is clamped
  # to half of the shortest segment and leaves tiny square corners.
  a,c,w1,w2,ga,gc,_=slots[1]
  phase=np.linspace(-np.pi,np.pi,109 if b.detail>1 else 81)
  power=np.where(np.sin(phase)>0.,.235,.333)
  u=np.sign(np.cos(phase))*np.abs(np.cos(phase))**power
  t=(1.+np.sign(np.sin(phase))*np.abs(np.sin(phase))**power)*.5
  paths[1]=refine(P(lerp(a+ga*u*u,c+gc*u*u,t),600.*lerp(w1,w2,t)*u),17.)
  paths[1][-1]=paths[1][0]
 boundaries=[shapely.Polygon(s)for s in paths]
 sheet=shapely.box(b.roofStart,-600,b.roofEnd,600)
 for polygon in boundaries:
  assert polygon.is_valid and sheet.contains(polygon)
  sheet=sheet.difference(polygon)
 if getattr(b,'tail951',False):
  from type951_fit import panel,sunroof
  insert=panel()
  assert sheet.contains(insert)
  sheet=sheet.difference(insert)
 coords=np.r_[np.arange(0,470,31 if b.detail>1 else 45),478.,497.,523.,548.,570.,586.,595.,599.,600.002]
 cuts=np.r_[-coords[:0:-1],coords]
 roof_patch=region(b,'Paint',sheet,rail,[0,1,0],cuts,edge=(0,lambda x,z:{s:np.flatnonzero(s*z>599.99995)for s in [-1,1]}))
 if getattr(b,'tail951',False):
  sunroof(b,rail,insert,roof_patch,cuts)
 for j,(loop,polygon,slot) in enumerate(zip(paths,boundaries,slots)):
  label='Privacy' if j and b.slot in (8,12,13,14) else 'Glass'
  from weatherstrip import close
  pane=region(b,label,polygon,laminated,[0,1,0],cuts)
  close(b,roof_patch,pane,polygon,label,'Backlight' if j else 'Windscreen')
  seal(b,loop,rail,[0,1,0],'Bright' if b.slot in (10,11) else 'Gloss',major=True)
  if j and not hasattr(b,'rear5'):
   a,c,w1,w2,ga,gc,_=slot
   n=18 if getattr(b,'tail951',False) else 11 if b.slot<12 else 13
   t=np.linspace(-.925,.925,38)
   for s in np.linspace(.111,.917,n):
    x=lerp(a+ga*t*t,c+gc*t*t,s)
    grid=b.roof_skin(x,t*lerp(w1,w2,s),-3.88)
    if getattr(b,'tail951',False):
     # Follow the curved surface at a small constant inset. Extra
     # samples stop long chords dipping through the rolled section.
     fine=np.linspace(-.922,.922,83)
     station=lerp(a+ga*fine*fine,c+gc*fine*fine,s)
     grid=b.roof_skin(station+3.5*fine*fine,fine*lerp(w1,w2,s),-1.36)
    b.tube('Heater',grid,.57,4,axis=[0.,1.,0.])
 # Pale underside with a black reveal along each edge of the headliner.
 lo=slots[0][1]+max(0.,slots[0][5])+9.
 hi=slots[1][0]+min(0.,slots[1][4])-9.
 x=np.linspace(lo,hi,36)
 T,X=np.meshgrid(np.linspace(-.972,.972,27),x)
 b.sheet('Suede',b.roof_skin(X,T,-21.),[0,-1,0])
 for sign in (-1,1):
  # Tuck the vertical return underneath the upholstery to close the seam.
  line=b.roof_skin(np.linspace(b.roofStart,b.roofEnd,111),sign)
  if b.slot<12:b.tube('Paint',line,3.6,7,axis=[0,0,1])
  for left,right in [b.wind[:2],b.wind[2:]]:
   x=np.linspace(left,right,33)
   roofline=b.roof_skin(x,sign*.988)
   if b.slot in (10,11):b.tube('Bright',roofline,3.,6,axis=[0,0,1])
   if b.slot in (8,9,10,11):b.tube('Rubber',roofline+[0,-4,0],4.,5,axis=[0,0,1])
 for x,sg in [(b.roofStart,-1),(b.roofEnd,1)]:
  pts,vertices,_=roof_patch
  subset=np.where(np.abs(pts[:,0]-x)<.0001)[0]
  lip=vertices[subset[np.argsort(pts[subset,1])]]
  assert len(lip)>15 and np.ptp(lip[:,2])>b.rail0
  q=lip.copy()
  q[:,1]=np.minimum(q[:,1]-13,b.hood(q[:,0],q[:,2]/b.half(q[:,0]))-21.)
  b.sheet('Paint',np.stack([lip,q]),[sg,0,0])

def sides(b):
 import forming
 stations=np.linspace(b.roofStart,b.roofEnd,209)
 xs=stations+b.arc_shift(stations)
 b.unroll=PchipInterpolator(xs,stations)
 top=b.top_rail(stations);foot=np.minimum(b.rail_floor(xs),top-2.)
 # Reserve a minimum painted return along the rail before cutting the glass.
 safe_top=top-8.3
 safe_floor=foot+9.
 mask=np.c_[xs,safe_top]
 base=np.c_[xs,safe_floor]
 outline=shapely.Polygon(np.vstack([np.c_[xs,top],np.c_[xs,foot][::-1]]))
 allowed=shapely.Polygon(np.vstack([mask,base[::-1]])).buffer(0.)
 if not outline.is_valid:outline=outline.buffer(0)
 if allowed.is_empty:raise ValueError('Invalid daylight opening')
 windows=[]
 for n,path in enumerate(b.windows):
  radius=49. if n and b.slot in [10,11,14] else 34.
  if b.slot==14 and b.revision>=6:radius=(26.,19.,18.)[n]
  ring=fillet(path,radius)
  mask=shapely.Polygon(ring).intersection(allowed)
  if mask.geom_type!='Polygon':mask=max(shapely.get_parts(mask),key=lambda a:a.area)
  mask=mask.simplify(.15,preserve_topology=True)
  if mask.is_empty or not outline.contains(mask):raise ValueError('Side light outside shell')
  outline=outline.difference(mask);windows.append(mask)
 b.window_curves=[]
 for side in [-1,1]:
  def casting(x,y):return b.pane_side(x,y,side)
  def pane(x,y):return b.pane_side(x,y,side,-5.2)
  facing=[0,0,side]
  surround=region(b,'Paint',outline,casting,facing,edge=(side,lambda x,y:np.flatnonzero(abs(y-np.interp(x,xs,top))<.00005)))
  # Padded inner face of the windscreen pillar.
  lining=outline.intersection(shapely.box(b.wind[0]+89.,b.waist+11.,b.wind[1]+89.,b.H-35.))
  region(b,'Dash',lining,lambda x,y:b.pane_side(x,y-9.,side,-13.),[0,0,-side],step=29.)
  rail='Bright' if b.slot in [10,11,12] else 'Gloss'
  for j,w in enumerate(windows):
   path=refine(np.float64(w.exterior.coords),16.)
   path=path[np.r_[True,mag(np.diff(path,axis=0))>.1]]
   if side==1:b.window_curves.append(casting(*path.T))
   if j and b.slot in (8,12,13,14):label='Privacy'
   else:label='Glass'
   from weatherstrip import close
   glass=region(b,label,w,pane,facing)
   close(b,surround,glass,w,label,('Right'if side>0 else'Left')+' '+str(j+1))
   seal(b,path,casting,facing,rail,True)
   if b.slot==14 and b.revision>=6 and j==2:
    from bmw06 import finisher
    finisher(b,side,windows,casting)
   if b.slot==14 and b.revision<6 and j:
    # Fixed rear quarter pane ahead of the return in the C pillar.
    segment=w.intersection(shapely.LineString([(3583,943.),(3472,1440.)]))
    if segment.geom_type=='LineString' and not segment.is_empty:
     pts=refine(np.float64(segment.coords),18.)
     b.tube('Gloss',casting(*pts.T),7.2,7,axis=[0,0,1])
   if b.slot in (9,11) and not j:
    # Quarterlight guide in the forward corner.
    x0=[1923,2176][int(b.slot==11)]
    segment=w.intersection(shapely.LineString([(x0,859.),(x0+14,1261)]))
    if not segment.is_empty and segment.geom_type=='LineString':
     pts=refine(np.float64(segment.coords),16.)
     b.tube('Gloss',casting(*pts.T),6.8,7,axis=[0,0,1])
     if b.slot==11:b.tube('Bright',casting(*pts.T)+P(0,0,side*6.),3.9,6,axis=[0,0,1])
  forming.cards(b,side,xs[0],xs[-1])
def cabin(b):
 from stitch import stitch
 b.pieces={}
 roof(b)
 sides(b)
 stitch(b)
