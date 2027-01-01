"""2005 VH 4.3 Vantage. Millimetres in body space.
New tooling for two pressings and the first series optical modules.
See the independent locked poses in vh43_view.py, docs/VH43.md.
"""
from optics import *
from scipy.interpolate import CubicSpline
from db5 import seal
from housings import cooler,numberplate,outlet
# Tool stations across the face. The return is flattened over the
# outer projector. The low front flange sweeps down towards centre.
nose=([0,361,600,764,919,1091],943.,[
 [131,  65,143,  89,141,359, 136,144,574, 195,146,693, 277,149,784, 146],
 [149,  35,149,  61,150,360, 122,152,574, 185,154,696, 269,155,787, 157],
 [167,  26,160,  49,162,361, 110,164,577, 175,167,698, 258,170,787, 171],
 [190,  34,182,  52,186,361, 104,190,579, 169,193,701, 250,196,789, 190],
 [272,  34,268,  57,270,359, 109,268,579, 168,263,707, 247,261,798, 257],
 [348,  30,348,  56,349,358, 111,348,581, 170,344,710, 249,340,807, 337],
 [435,  26,440,  51,440,358, 106,438,582, 165,436,713, 248,431,817, 426],
 [492,  27,496,  51,495,358, 105,493,583, 165,488,714, 250,483,822, 470],
 [557,  46,558,  63,555,361, 117,550,586, 175,544,718, 256,536,828, 520],
 [609,  87,602,  99,598,363, 145,592,588, 203,583,721, 277,574,832, 558],
 [676, 133,641, 144,638,365, 191,630,590, 246,622,722, 307,607,837, 576],
 [756, 205,675, 217,678,366, 256,666,593, 295,653,724, 340,632,841, 594],
 [835, 302,709, 312,709,371, 333,693,600, 354,679,735, 376,651,846, 612],
 [897, 368,727, 374,726,380, 385,713,609, 393,699,747, 398,659,853, 631]])
# Separate relief on the kick-up. The face recedes above the bumper
# rail. The bumper returns continue underneath the ends of the lamps.
tail=([0,367,608,788,975,1242],1160,[
 [149,159,193,177,198,364,199,199,590,265,202,705,369,212,783,238],
 [195,108,226,132,228,365,154,229,593,221,229,714,340,234,787,259],
 [263,63,284,86,286,365,128,287,594,203,291,720,320,291,798,291],
 [337,46,369,75,368,365,126,368,596,198,365,728,318,357,808,349],
 [421,26,456,56,457,365,119,460,597,195,455,735,318,442,818,423],
 [527,12,564,48,563,365,105,564,598,192,554,741,316,539,826,517],
 [603,8,633,43,634,365,101,630,602,188,619,745,315,604,830,574],
 [665,14,689,49,690,365,115,686,602,201,671,745,342,672,824,621],
 [696,38,726,67,724,365,138,720,601,221,707,744,357,709,824,652],
 [717,64,739,91,740,366,165,738,600,247,732,740,378,734,823,673],
 [758,71,782,99,782,366,174,781,600,260,774,739,384,768,823,714],
 [844,86,869,117,867,366,192,857,603,276,843,742,397,827,824,757],
 [883,82,908,108,906,366,182,896,606,268,874,743,393,854,825,774],
 [922,74,952,100,946,366,174,931,609,262,899,747,389,876,826,786],
 [956,72,981,105,976,367,183,950,614,267,919,752,392,892,826,796],
 [994,101,986,135,976,368,209,956,620,286,922,759,398,897,830,803],
 [1070,213,965,232,952,374,274,934,634,324,914,769,410,895,836,814]])
def setup(b):
 b.vh43=(nose,tail)
 b.atlas='12r6'
 b.frontFair=lambda mesh,s,q:polish(mesh,s,q,False)
 b.rearFair=lambda mesh,s,q:polish(mesh,s,q,True)
 k=b.sash.x
 high=b.sash(k);high[:7]=[495.,583.,675.,747.,821.,853.,878.]
 b.sash=CubicSpline(k,high,bc_type='natural')
 top=b.bon(k);top[:7]=[451.,592.,692.,739.,791.,829.,872.]
 b.bon=CubicSpline(k,top,bc_type='natural')
 width=b.half(k);width[:6]=[738.,783.,847.,905.,927.,933.]
 b.half=CubicSpline(k,width,bc_type='natural')
 # Reduce the inward fold near the lip of the rear deck.
 b.shoulder_drop=81.
 b.turn=(172.,151.)
def polish(g,s,h,rear):
 # Smooth reflections around the ends of both lamp pockets. Work on
 # regular stations with linear continuation past the joins, maintaining
 # centreline symmetry. Scales in millimetres of the surface parameters.
 from scipy.interpolate import RectBivariateSpline
 from scipy.ndimage import gaussian_filter
 def interp(M,x,y,u,v):
  return np.stack([RectBivariateSpline(y,x,a)(v,u) for a in M.transpose(2,0,1)],axis=-1)
 u=np.linspace(0.,s[-1],243);v=np.linspace(h[0],h[-1],241)
 m=interp(g,s,h,u,v)
 w=soften((v[:,None]-h[0])/87.)*(1.-soften((v[:,None]-h[-1]+125.)/125.))
 w=w*(1.-soften((u-s[-1]+155.)/155.))
 m0=m.copy()
 for scale in ([38.,53.] if rear else [38.,62.]):
  ext=np.pad(m,((40,40),(0,40),(0,0)),mode='reflect',reflect_type='odd')
  ext=np.pad(ext,((0,0),(40,0),(0,0)),mode='reflect')
  ext[:,:40,2]*=-1
  change=gaussian_filter(ext,[scale/(v[1]-v[0]),1.1*scale/(u[1]-u[0]),0])[40:-40,40:-40]-m
  top=soften((v[:,None]-652.)/87.)
  gain=soften((u-(431. if rear else 642.))/281.)
  weight=(.145+gain*(.63 if rear else .425)+top*(.03 if rear else .32))*w
  m+=change*weight[...,None]
 if not rear:
  s0=soften((u-418.)/365.)*(1.-soften((u-839.)/230.))
  f=soften((v[:,None]-411.)/215.)*(1.-soften((v[:,None]-796.)/147.))
  m[...,0]+=52.*s0*f*(1.-.47*soften((v[:,None]-753.)/139.))
  m[...,1]+=1.6*s0*f
  m[...,2]+=10.3*s0*f
  # Fair the transverse break into the leading curvature of the bonnet.
  a=soften((v[:,None]-691.)/90.)*(1.-soften((v[:,None]-844.)/99.))
  m[...,1]-=2.8*a*(1.-soften((u-492.)/455.))
  # Round the return into the flank. Keep longitudinal stations
  # increasing in the outboard region just outside the clear optic.
  beta=soften((u-742.)/214.)*(1.-soften((u-967.)/123.))
  alpha=soften((v[:,None]-585.)/230.)*(1.-soften((v[:,None]-902.)/41.))
  m[...,0]-=11.*beta*alpha
 else:
  lift=soften((u-578.)/324.)*(1.-soften((u-1028.)/214.))
  m[...,2]-=9.*lift*soften((v[:,None]-500.)/218.)*(1.-soften((v[:,None]-863.)/189.))
  m[...,0]-=16.*lift*soften((v[:,None]-550.)/156.)*(1.-soften((v[:,None]-857.)/147.))
  m[...,0]-=19.*soften((u-377.)/273.)*(1.-soften((u-704.)/221.))*soften((v[:,None]-162.)/91.)*(1.-soften((v[:,None]-349.)/139.))
  # Hold the lamp line, then roll the crease below it into the quarter.
  a=soften((u-705.)/219.)*(1.-soften((u-999.)/241.))
  m[...,1]+=5.6*a*soften((v[:,None]-504.)/263.)*(1.-soften((v[:,None]-913.)/218.))
 return g+interp(m-m0,u,v,s,h)

def spline(points,spacing=8.,closed=True):
 r=np.float64(points)
 if closed and mag(r[-1]-r[0])>.01:r=np.vstack([r,r[:1]])
 t=np.r_[0,np.cumsum(mag(np.diff(r,axis=0)))]
 return CubicSpline(t,r,bc_type='periodic' if closed else 'natural')(np.linspace(0,t[-1],round(t[-1]/spacing)+1))
def crosshatch(f,outline,pitch,angle,lift,r,ink='Steel'):
 # Clip both families of wires to the same inset contour. Uniform pitch
 # in parameter space follows the curvature out toward the corners.
 from housings import intersections
 a=np.asarray(outline)
 for side in (-1.,1.):
  m=side*angle
  poly=np.c_[a[:,0],a[:,1]+m*a[:,0]]
  for h in np.arange(poly[:,1].min()+1.,poly[:,1].max(),pitch):
   xs=intersections(poly,h)
   for x0,x1 in zip(xs[::2],xs[1::2]):
    if x1-x0<2.:continue
    uu=np.array([x0,x1])
    f.seam(ink,np.c_[uu,h-m*uu],r,lift+.24*side,16.,4)
def headlight(b,p,sg):
 f=p.side(sg)
 # Full sweep of the clear lens. Station 426 is the inner tip.
 # The washer plate has its own gilt gasket along the bottom edge.
 cap=spline([(420,573),(436,554),(475,545),(519,545),(626,560),(738,587),
  (791,610),(825,647),(853,727),(842,813),(807,879),(745,885),
  (693,856),(627,817),(569,766),(511,719),(482,682),(455,639),(437,606)])
 p.pocket(cap,169.,sg,'Shadow','Well',.955,[-1.,.103,sg*.06],'twin projector')
 seal(b,p,cap,['Paint','Shadow','Gloss','Gunmetal','Steel'],
   [(-2.4,-2.),(-1.6,.31),(.92,.9),(2.,1.32),(3.2,.8),(4.,-1.8)],sg)
 f.fill('Clear',cap,1.24,8.65,14,0.,9.)
 # Two distinct optics. The larger one is inboard. Both use the dark
 # projecting lens in a scalloped aluminium barrel. No yellow reflector.
 for j,(x,y,z,r) in enumerate([(325.,603.,603.,49.2),(347.,617.,711.,43.7)]):
  n=unit(P(-1.,.147,sg*.071))
  c=P(x,y,z*sg)
  b.lathe('Gunmetal',c,n,[(-63.,r*.81),(-41.,r*1.15),(-7.,r*1.158),(-3.,r*1.12)],42)
  b.lathe('Steel',c,n,[(-42.,r*1.15),(-7.,r*1.17),(2.,r*1.126),(5.,r*1.024),(6.,r*.952)],52)
  # Recessed squares along the spun portion, between the ribs.
  u=unit(np.cross(n,P(0.,1.,0.)));v=np.cross(u,n)
  for a in np.arange(12)*pi/6.:
   def a0(t):return np.cos(t)*u+np.sin(t)*v
   arc=np.stack([a0(a+d) for d in [-.083,0.,.083]])
   b.sheet('Shadow',np.stack([c+z0*n+arc*r*1.174 for z0 in (-33.,-20.)]),a0(a))
  roundlamp(b,c,n,r,'Full beam' if j else True,'Bright',True,False,mount=False)
  b.lathe('Projector lens',c,n,[(3.,r*.835),(9.,r*.73),(14.,r*.58),(18.,r*.37),(19.7,r*.15),(20.,.001)],51)
  if not j:wire(b,True,c+19.*n,.034*sg)
 # Stair-stepped prisms. The lit ribbon starts on the upper inside
 # edge of the optic then wraps down to the foot of the lamp.
 outer=np.array([[438,564],[447,612],[465,645],[483,672],[503,699],[529,727],[559,751],[585,773]])
 inner=np.array([[482,548],[482,592],[497,620],[511,650],[526,681],[542,710],[568,741],[589,764]])
 f.strip('Steel',outer,inner,-.66,-1.3,6)
 f.seam('Bright',outer,1.67,.24,8.,6)
 f.seam('Bead',inner,1.71,.45,8.,6)
 for j in range(len(inner)-1):
  a,l=outer[j:j+2];c,h=inner[j:j+2]
  near=np.array([a,c]);far=np.array([l,h]);d=far-near
  # Moulded steps with a silvered ridge between dark valleys.
  f.strip('Position',near+.097*d,far-.069*d,1.31,1.46,4)
  f.strip('Steel',near+.38*d,near+.56*d,1.83,2.2,3)
  f.strip('Gunmetal',near+.56*d,near+.62*d,2.12,1.82,2)
  t=np.linspace(.05,.96,6 if b.detail>1 else 4)[:,None]
  low=a*(1.-t)+t*c;high=l*(1.-t)+t*h
  for v,w in zip(low,high):
   f.seam('Bright',[v+.19*(w-v),w-.16*(w-v)],.81,2.58,6.,4)
  f.seam('Shadow',near,1.57,1.75,6.,5)
 # Dark-painted cap resting in the triangular break in the lens.
 washer=spline([(621,558),(636,577),(663,606),(682,617),(693,610),(706,604),
   (717,578),(703,572),(652,562)],4.6)
 f.fill('Shadow',washer,9.57,.54,6,9.,8.)
 face=washer*.927+[673.*.073,588.*.073]
 f.fill('Paint',face,10.59,.67,6,1.,7.)
 f.seam('Steel',face,.89,10.85,6.,5)
def front(b):
 p=b.press[0];f=p.field
 half=[(0.,558.),(142.,556.),(267.,548.),(307.,542.),(326.,529.),(353.,502.),(391.,481.),
  (437.,469.),(493.,461.),(518.,452.),(534.,434.),(531.,405.),(516.,374.),(493.,360.),(420.,353.),(241.,349.),(0.,352.)]
 rim=spline(half+[(-s,h)for s,h in half[-2:0:-1]])
 # There are eight full blades and seven narrow upright stays.
 cooler(p,rim,88.,np.linspace(374.,531.,8),np.arange(-3,4)*132.,'Steel','Gloss',10.6,'Gunmetal',2.09,2.03)
 seal(b,p,rim,['Paint','Gunmetal','Shadow'],[(-3.,-2.),(-1.21,1.12),(1.,.66),(2.5,-4.4)])
 half=[(0.,294.),(263.,296.),(447.,297.),(478.,292.),(490.,278.),(478.,240.),
 (456.,211.),(424.,199.),(315.,195.),(0.,190.)]
 lower=spline(half+[(-s,h)for s,h in half[-2:0:-1]])
 p.pocket(lower,99.,wall='Gloss',base='Well',taper=.943,label='lower diamond grille')
 seal(b,p,lower,['Paint','Shadow'],[(-2.,-3.),(.46,1.07),(1.64,-5.)])
 crosshatch(f,(lower-[0,238])*.968+[0,238],14.7 if b.detail>1 else 18.4,.912,-22.,.92,'Gunmetal')
 # Inner towing eye boss visible through the grille.
 n=unit(P(-1.,.01,.12));centre=p.offset(397.,253.,-16.)
 b.lathe('Gloss',centre,n,[(-62.,26.),(-12.,26.),(2.,25.5),(2.,13.),(-28.,12.)],25)
 b.lathe('Steel',centre,n,[(1.,24.6),(2.44,23.6),(1.,20.)],27)
 f.fill('Gloss',rect(0.,292.,532.,120.,8.),17.,1.,8,31.,16.)
 numberplate(p,0.,292.,520.,111.,22.4,True)
 f.art('crest',0.,672.,173.,108.,3.45,25)
 # Narrow body-colour undertray lip, relieved below the lower intake.
 line=spline([(-738,153),(-510,153),(-355,156),(0,155),(355,156),(510,153),(738,153)],11.,False)
 f.strip('Rubber',line,line+[0,-9.],2.1,-1.,3)
 f.seam('Paint',line,2.14,2.85,9.,6)
 for sg in [-1.,1.]:
  headlight(b,p,sg)
  m=p.side(sg)
  m.seam('Shadow',spline([(532,431),(666,435),(877,453),(1011,464),(p.max,468)],13.,False),1.37,1.02,10.,5)
  end=p.offset(sg*p.max,468.)
  x=np.linspace(p.join,b.fa-b.arch[0]+32.,14)
  b.tube('Shadow',b.wall(x,end[1],sg,1.25),1.34,5)

def side_vent(b,f,sg):
 from gills import cut
 # Wing outlet ends just before the trailing edge of the front panel.
 rim=cv([(1167,719),(1184,688),(1235,634),(1298,623),(1470,623),
         (1549,634),(1558,685),(1545,711),(1520,719)],18.)
 cut(b,sg,rim,45.,'front wing gill','Gunmetal',.889)
 f.seam('Paint',rim,2.07,.5,10.,7)
 f.seam('Gloss',rim,1.08,-1.8,9.,6)
 crosshatch(f,(rim-[1342.,670.])*.84+[1342.,670.],10.5,.781,-21.,.81,'Gunmetal')
 blade=cv([(1154,676),(1169,668),(1562,665),(1562,681),(1173,682)],5.)
 f.fill('Bright',blade,15.8,1.71,7,22.,10.)
 f.seam('Steel',[(1158,674),(1204,668),(1562,666)],1.31,15.62,11.)
def channel_height(b,x,t,y):
 # Wide shallow step, cutaway and raised swage alongside each bonnet mesh.
 d=clamp((x-535.)/665.)
 z=t*b.half(x)
 a=z-(234.+96.*d)
 swage=np.exp(-((a+27.)/26.)**2)
 fall=soften((x-488.)/335.)*(1.-soften((x-1192.)/185.))
 y=y+(7.7*swage-6.9*soften((a+19.)/46.)*(1.-soften((a-139.)/204.)))*fall
 radius=np.hypot(np.maximum(0.,abs(x-1031.)-152.),z-(359.+.065*(x-1031.)))
 return y-6.95*(1.-soften((radius-30.)/28.))
def hood_panels(b):
 p=b.press[0]
 for sg in (-1.,1.):
  f=hood(b,sg)
  v=p.side(sg)
  q=np.linspace(0.,p.max,140)
  target=np.interp(.567,p.upper_index(q),q)
  v.seam('Shadow',spline([(316.,540.),(332.,572.),(383.,676.),(456.,826.),(target,p.hi)],11.,False),1.48,1.21,10.,6)
  x=np.linspace(p.join,b.wind[0]+13.,71)
  t=clamp((x-p.join)/(b.wind[0]+13.-p.join))
  b.tube('Shadow',b.top(x,sg*(.567+.236*t**1.09),1.44),1.48,6)
  slot=rect(1031.,359.,376.,82.,31.,8)
  slot[:,1]+=(slot[:,0]-1031.)*.065
  f.fill('Well',slot,1.74,.06,11,4.,8.)
  f.seam('Gloss',slot,2.7,1.92,6.,6)
  f.seam('Paint',slot,1.43,3.41,6.,6)
  crosshatch(f,slot,10. if b.detail>1 else 12.,1.,3.35,.87,'Steel')
def tail_light(b,p,sg):
 m=p.side(sg)
 # Outer red wrap. The inner frame abuts the panel at the centre
 # of the hatch and the outer arc rolls around the swollen haunch.
 rim=cv([(336,708),(507,706),(651,710),(776,712),(862,718),(928,739),(964,763),
  (984,795),(966,817),(919,830),(846,834),(702,844),(526,852),(370,854)],14.)
 p.pocket(rim,40.,sg,'Gloss','Oxblood',.962,[1.,0.,sg*.34],'combination lamp')
 seal(b,p,rim,['Paint','Gloss','Oxblood'],[(-2.,-.45),(-.96,.65),(1.75,.89),(3.5,-2.5)],sg)
 m.fill('Oxblood',rim,-5.6,.67,10,0.,11.)
 m.seam('Shadow',rim,1.43,1.07,11.)
 # Split upper/lower optical stacks with narrow strips and dark separators.
 for row in [0,1]:
  s=np.array([344 if not row else 361,455,582,702,775,825,863,890,912,926])
  v=np.array([730,730,731,735,738,742,748,754,761,771]) if not row else np.array([827,827,824,819,813,808,804,802,799,792])
  h=np.array([18.,18.,18.,17.,16.,15.,14.,13.,12.,10.])
  border=cv(np.vstack([np.c_[s,v-h],np.c_[s[::-1],(v+h)[::-1]]]),6.)
  m.fill('Brake' if row else 'Rear guides',border,-1.93,.1,7,3.,12.)
  for j,t in enumerate(np.linspace(s[0]+9,s[-1]-5,56 if b.detail>1 else 39)):
   y=np.interp(t,s,v);dh=np.interp(t,s,h)
   if not row and 411.<t<523.:continue
   m.seam('Rear guides' if row else 'Oxblood',[(t-3.,y-dh),(t+3.,y+dh)],2.3,-1.,9.,5)
   if b.detail>1:
    m.seam('Brake',[(t-3.,y+8.),(t+3.,y+11.)],1.3,.51,8.,4)
 # Reversing lens is inset into the lower row and has its own clear
 # pane, cross ribs and two rectangular cells.
 rev=rect(470.,733.2,89.,32.,2.)
 m.fill('Steel',rect(470.,733.,95.,38.,3.),1.16,.19,5)
 m.fill('Reverse',rev,1.71,.35,5)
 m.seam('Bright',rev,.93,2.24,6.)
 for j in [-1,0,1]:
  s=470.+j*28.
  m.seam('Bright',[(s,718.),(s,748.)],.87,2.65,5.,5)
  for y in np.linspace(721.,746.,4):
   m.seam('Bead',[(s-12.,y),(s+11.,y+1.)],1.12,2.61,6.,5)
 # Red cover in two lobes. Keep actual clear glass over the white part.
 # Build two strips instead of fanning a concave outline across the clear pane.
 for a,c in [(342,425),(515,735)]:
  uu=np.linspace(a,c,20)
  lo=712.+.055*np.maximum(uu-534.,0.)
  m.strip('Garnet cover',np.c_[uu,lo],np.c_[uu,lo+39.],2.73,3.21,6)
 upper=cv([(354,752),(658,753),(734,752),(818,751),(835,726),(895,735),(935,747),
  (957,763),(959,785),(944,808),(893,822),(755,836),(542,847),(372,849)],11.)
 m.fill('Garnet cover',upper,2.73,.97,8,0.,8.)
 m.fill('Clear',rev,3.61,.64,6)
 # Painted centre tongue. Small radius at the tip, tapered outer end.
 blade=cv([(346,752),(538,751),(720,754),(798,756),(841,762),(853,772),(849,781),(826,789),
   (735,795),(590,801),(359,804)],7.)
 m.fill('Paint',blade,5.1,.59,9,8.,8.)
 m.seam('Gloss',blade,1.67,5.66,7.,6)
 wire(b,False,m.pts(P(627.,828.),9.),.103*sg)
 m.seam('Shadow',open_cv([(0,708),(335,708),(370,854),(532,852),(549,904),(551,972),
  (527,1051),(501,1146)],16.),1.73,1.41,9.)
 m.seam('Shadow',open_cv([(928,739),(978,701),(1039,692),(p.max,684.)],20.),1.64,1.3,10.)
 x=np.linspace(p.join,b.ra+b.arch[1]-28.,31)
 b.tube('Shadow',b.wall(x,p.offset(sg*p.max,684.)[1],sg,1.2),1.47,5)
def back(b):
 p=b.press[1];f=p.field
 f.art('crest',0.,796.,175.,112.,4.3,22)
 f.art('script',256.,742.,148.,42.,4.22,22)
 chamber(b,f,'Brake',0.,921.,220.,18.,3.,7.,14,'Gloss')
 q=p.offset(0.,893.,2.8)
 b.rod('Steel',q,q+P(5.,0.,0.),7.2,15)
 b.rod('Gloss',q+P(5.,0.,0.),q+P(7.,0.,0.),4.57,13)
 b.tube('Bright',[q+P(7.,-2.,0.),q+P(7.,2.,0.)],.72,5)
 for sg in [-1.,1.]:
  tail_light(b,p,sg)
  m=p.side(sg)
  # Red reflector, adjacent parking sensor and turned exhaust border.
  refl=cv([(515.,518.),(609.,518.),(628.,512.),(650.,494.),(655.,485.),(526.,481.)],5.5)
  refl[:,1]+=4.
  m.fill('Reflector',refl,2.14,2.,6)
  m.fill('Garnet cover',refl,4.33,.47,6)
  m.seam('Shadow',refl,2.12,1.93,8.)
  q=squircle(698.,505.,26.,25.,24)
  m.seam('Shadow',q,1.,1.02,6.)
  m.seam('Paint',q,1.16,2.11,6.)
  outlet(p,631.,330.,138.,103.,sg,'Bright',124.,-.024,1.,5.16)
  tip=p.offset(631.*sg,330.,1.66)
  b.rig['jets'].append([*((tip-b.origins['Shell'])[[2,1,0]]*.001),.079*sg,-.048,.996,.043])
 # Silver rolled edge under the dark diamond wire and sensor mountings.
 screen=cv([(-546,268),(-510,366),(-489,381),(-450,384),(450,384),(489,381),(510,366),
   (546,268),(465,311),(0,313),(-465,311)],16.)
 p.pocket(screen,82.,wall='Shadow',base='Well',taper=.95,label='mesh valance')
 crosshatch(f,(screen-[0.,335.])*.976+[0.,335.],12.1 if b.detail>1 else 16.,.59,-13.,.91,'Gunmetal')
 edge=spline([(-539,257),(-511,304),(-474,315),(-366,315),(0,318),(366,315),(474,315),(511,304),(539,257)],9.,False)
 for ink,u,v,d,e in [('Steel',0,7,6,8),('Gunmetal',7,32,8,4),('Gloss',32,49,4,-13)]:
  f.strip(ink,edge-[0,u],edge-[0,v],d,e,5)
 for sg in (-1.,1.):
  m=p.side(sg)
  m.bar('Gloss',275.,342.,57.,67.,5.,5.)
  m.seam('Shadow',squircle(275.,337.,31.,27.,28),2.,10.2)
  m.fill('Gunmetal',squircle(275.,337.,25.,24.,28),9.73,1.46,4)
 # UK plate and pockets beneath the number plate lights.
 outline=cv([(-305,534),(305,534),(296,462),(274,403),(-274,403),(-296,462)],13.)
 p.pocket(outline,36.,1,'Paint','Paint',.942,label='rear plate')
 numberplate(p,0.,465.,521.,110.,-14.1,False,'Gloss')
 for sg in (-1.,1.):
  f.bar('Light',175.*sg,524.,72.,8.,3.,-5.2)
def panels(b):
 front(b)
 hood_panels(b)
 back(b)
def build(path,detail=2):
 from body import Body
 from finish import dress
 from glb import export
 b=Body(12,detail,revision=6)
 setup(b)
 b.panels();b.cabin();dress(b)
 export(b,path)
if __name__=='__main__':
 import sys
 build(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 2)
