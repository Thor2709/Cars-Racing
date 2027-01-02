"""Coachwork revision 1. Longitudinal sections, in millimetres.

x from the forward extremity, centre skin, high point over the wing,
outside width before rolling in the sill, local underside.
The end sections stop inside separate bumpers. Dimensions constrain the
finished shell, not every part of the bumper, wheel or light. Intermediate
stations are modelling estimates from the paired photos and side drawings.
"""
import numpy as np
from scipy.interpolate import make_smoothing_spline,CubicSpline
from forms import P,clamp,soften,lerp,unit,pi

stations={
# 944. A shallow waist under a nearly straight belt. The outer shoulder
# rises to the edge of the wraparound glass, below the rubber lip.
8:[
 (36,532,531,1407,282),(109,564,561,1503,238),(248,625,650,1581,208),
 (440,705,731,1663,191),(654,759,803,1716,169),(840,791,836,1735,168),
 (1120,838,866,1726,173),(1380,871,879,1681,177),(1580,892,878,1653,179),
 (1960,897,874,1640,180),(2410,899,875,1642,181),(2680,904,878,1668,180),
 (2990,909,885,1721,181),(3240,912,890,1735,188),(3490,910,893,1724,224),
 (3730,905,891,1709,249),(3900,895,884,1693,278),(4040,869,859,1632,310),
 (4176,834,811,1515,341)],
# 930. The pronounced rear flare grows *behind* the door and rolls away
# toward a narrow engine cover. Keep the pronounced trough below the lamps.
9:[
 (263,511,547,1334,260),(344,531,703,1439,241),(487,587,781,1536,220),
 (710,657,821,1625,205),(932,718,837,1655,201),(1195,782,850,1610,204),
 (1470,841,850,1545,203),(1675,866,848,1515,200),(1975,868,843,1501,199),
 (2220,860,839,1499,198),(2420,851,834,1512,197),(2600,840,831,1546,196),
 (2810,833,831,1675,199),(3020,830,834,1752,207),(3204,829,834,1775,217),
 (3440,855,826,1744,229),(3620,853,805,1725,243),(3830,816,765,1699,256),
 (4030,762,717,1632,277),(4170,661,651,1482,284)],
# DB5. The headlamp housings are proud of the lower front. A broad
# curving bonnet runs between them, then a rising fin flanks the boot.
10:[
 (83,578,598,1239,384),(169,702,739,1374,336),(309,795,815,1494,289),
 (494,866,850,1584,254),(722,911,875,1665,236),(868,928,883,1676,231),
 (1130,948,887,1664,225),(1420,949,885,1650,219),(1640,943,880,1634,217),
 (1880,928,875,1626,217),(2400,899,870,1625,217),(2840,883,869,1648,218),
 (3100,871,869,1670,226),(3277,864,870,1676,237),(3500,854,869,1672,255),
 (3740,844,868,1656,264),(4040,825,864,1614,278),(4250,787,862,1588,310),
 (4430,733,842,1497,334)],
# Early Newport Pagnell coupe with a short front air dam, restrained waist,
# separate rear lip and visible metal sill over a much darker pinch weld.
11:[
 (65,693,698,1497,175),(196,785,781,1651,174),(386,853,844,1762,174),
 (634,913,890,1811,180),(866,935,905,1829,189),(1130,945,912,1815,195),
 (1390,950,909,1774,198),(1670,944,906,1750,199),(2100,923,902,1739,200),
 (2510,911,905,1737,201),(2850,912,910,1762,200),(3160,918,917,1810,193),
 (3476,922,923,1829,192),(3790,899,906,1827,227),(4040,854,878,1816,264),
 (4260,821,855,1784,300),(4460,801,837,1725,333),(4572,787,818,1642,346)],
# VH 4.3. The nose is very round below the lamps. Narrow central section,
# high rear wheel arch and a taper below the small raised boot lip.
12:[
 (10,479,451,1444,193),(104,592,593,1573,168),(272,693,706,1702,154),
 (470,758,783,1801,148),(660,805,825,1850,141),(805,834,849,1866,137),
 (1160,879,868,1818,134),(1470,890,871,1750,133),(1710,891,873,1730,132),
 (2050,891,878,1720,132),(2470,913,907,1739,134),(2770,934,928,1786,137),
 (3070,941,941,1841,146),(3405,948,953,1866,163),(3650,950,947,1853,184),
 (3870,947,925,1824,210),(4100,934,906,1760,254),(4250,897,886,1683,286),
 (4335,849,831,1561,315)],
# Current Vantage. Broad front arches, strong hollow after the air outlet,
# high haunch, reduced rear overhang and flared sill plate.
13:[
 (20,605,586,1432,243),(143,696,699,1569,209),(346,779,798,1738,170),
 (638,834,867,1923,162),(925,866,900,1980,161),(1170,892,912,1958,164),
 (1470,918,913,1904,167),(1710,922,907,1853,169),(2090,921,912,1813,172),
 (2470,931,922,1814,175),(2780,941,940,1843,181),(3090,953,951,1930,181),
 (3400,959,956,1978,181),(3630,950,946,1980,184),(3890,927,925,1954,202),
 (4140,909,916,1899,222),(4330,914,924,1801,250),(4443,928,916,1663,277)],
# G11 M Sport. Lower the drooping leading corner and make the raised
# bonnet fall away ahead of the wheel. Nearly straight shoulder at the
# back doors. An earlier turn-in closes the boot at the rear lamps.
14:[
 (18,559,553,1514,263),(75,672,652,1592,236),(183,774,757,1691,203),
 (388,857,840,1790,184),(650,921,901,1870,175),(890,958,934,1902,170),
 (1180,986,949,1897,171),(1530,1002,962,1879,174),(1870,1007,968,1870,175),
 (2270,1011,978,1871,175),(2660,1018,990,1874,175),(3000,1024,999,1875,175),
 (3310,1031,1009,1880,176),(3620,1038,1017,1893,177),(3960,1045,1026,1902,182),
 (4320,1056,1035,1894,205),(4580,1063,1038,1860,239),(4770,1064,1032,1810,265),
 (4920,1045,1010,1732,284),(5031,1017,976,1647,302)]
}
# Arch clearance, width of the formed flange, projection beyond the sheet,
# wing crown fraction, transverse shoulder drop, front and rear wrap, in mm.
tooling={
 8:((33,31),18,4,.795,75,133,118),
 9:((47,29),16,5,.742,107,108,159),
 10:((35,31),10,3,.791,111,152,152),
 11:((37,36),19,4,.841,71,112,113),
 12:((28,26),13,3,.746,104,172,175),
 13:((37,32),15,4,.762,93,211,179),
 14:((36,37),17,4,.819,74,151,131)
}
def sections(b):
 x,centre,wing,width,ground=np.float64(stations[b.slot]).T
 x[0],x[-1]=b.nose,b.tail
 if b.slot==9 and b.revision>=6:
  centre[-5:]=[857.,823.,739.,642.,559.5]
  wing[-5:]=[824.,777.,717.,630.,557.5]
  width[-5:]=[1751.,1722.,1590.,1416.,1359.]
  ground[-5:]=[217.,219.,226.,233.,244.]
 def fair(y,length):
  # The curvature penalty suppresses dents from round-off on pixel traces.
  # Convert once so evaluation is cheap at all subsequent tessellation rates.
  g=make_smoothing_spline(x,y,lam=length**3)
  return CubicSpline(x,g(x),bc_type='natural')
 b.bon=fair(centre,57.)
 b.sash=fair(wing,62.)
 b.half=fair(width*.5,67.)
 b.rock=fair(ground,55.)
 gap,b.roll_width,b.roll_height,b.spinewidth,b.shoulder_drop,front,rear=tooling[b.slot]
 b.arch=b.rad+gap;b.turn=front,rear
 b.bands={1:20,2:28}.get(b.detail,12)

def overhang(b,x,y,z):
 # Follow the local sidewall rather than the plan width. Otherwise
 # flare at the arch twists the bumper into the wheel opening.
 radius=b.flank(x,y)
 q=np.abs(z)/radius
 def curl(k):
  # Rounded in plan, with increasing slope as the end meets the wing.
  # Limit trim which projects past that wing to stay in the same plane.
  p=clamp((q-.579)/.421)
  arc=(1.-np.sqrt(np.maximum(.00064,1-.99936*p*p)))/.9747
  return k*(.335*np.minimum(1.,q)**2+.665*arc)
 a,c=b.turn
 f=1.-soften((x-b.nose)/(b.fa-b.arch[0]-b.nose-12))
 r=1.-soften((b.tail-x)/(b.tail-b.ra-b.arch[1]-13))
 if getattr(b,'lift06',False):
  from type951 import offset
  if getattr(b,'tail951',False):
   from type951_tail import bend
   return x+offset(b,x,np.abs(z))+bend(x,q)
  return x+offset(b,x,np.abs(z))-r*(curl(c)+92.+16.*q*q)
 if b.slot==8:return x+f*(curl(a)+25.)-r*(curl(c)+92.+16.*q*q)
 if b.slot==10:
  if getattr(b,"db5press",False):return x-r*curl(c)
  # Headlamp recess in the pressed wing and a very slight undercut at the rear.
  xx=x+f*(curl(a)+59.)-r*curl(c)
  ph=np.maximum(.0,1.-((np.abs(z)-642.)/170.)**4-((y-687.)/207.)**4)
  return xx+np.maximum(355.-xx,0.)*soften(ph)
 if b.slot==11:
  if getattr(b,"nose540",False):return x-r*curl(c)
  # The four light bowls and painted centre blank occupy the overhang.
  return x+f*(curl(a)+109.+28.*(1.-soften((y-531.)/141.)))-r*curl(c)
 if b.slot==9 and b.revision>=6:
  from type930 import setback,turn
  span=clamp(np.abs(z)/np.maximum(radius,1.))
  if getattr(b,'nose06',False):
   from type930_nose import front_set
   return x+front_set(x,clamp(np.abs(z)/b.half(x)))-turn(b,x)*setback(span)
  return x+f*curl(a)-turn(b,x)*setback(span)
 face={12:65.,13:63.,14:92.}.get(b.slot,0.)
 return x+f*(curl(a)+face)-r*(curl(c)+(34.+54.*q*q if b.slot==12 else 0.))


def bonnet(b,x,t):
 x=clamp(x,b.nose,b.tail)
 a=np.abs(t);u=clamp(a/b.spinewidth)
 r=b.bon(x);shoulder=b.sash(x)
 # Five-power blend gives a flat centre tangent and a continuous ridge.
 k=u*u*u*(10+u*(-15+6*u))
 y=r+(shoulder-r)*k
 approach=1.-soften((x-b.fa+34)/(b.wind[0]-b.fa+81))
 tail=soften((x-b.ra+350)/680)
 valley=np.sin(pi*u)**2
 def bell(c,s):return np.exp(-((a-c)/s)**2)
 if b.slot==8:
  y-=valley*(4.1+6.*approach)
  y-=bell(.558,.088)*7.1*approach
 if b.slot==9:
  y-=valley*(7.+24.*approach)
  y-=11.*bell(.466,.122)*approach
  y+=valley*tail*8
 if b.slot==10:
  y-=valley*(13.+19.*approach)
  y+=16.*(1-soften((a-.14)/.146))*approach*soften((x-b.nose-117)/240)
  y-=tail*valley*19.
 if b.slot==11:
  y-=valley*(4.+12.*approach)
  y+=23.*(1.-soften((a-.168)/.125))*approach*soften((x-b.nose-133)/228)
  y-=tail*valley*6.
 if b.slot==12:
  y-=valley*(4.+8.5*approach)
  y+=11.*(1-soften((a-.363)/.212))*approach
  y+=bell(.569,.072)*8.*approach
 if b.slot==13:
  y-=valley*(7.+20.*approach)
  y+=12.*(1-soften((a-.307)/.188))*approach
  y+=valley*tail*9.
 if b.slot==14:
  y-=valley*(3.+8.*approach)
  y+=approach*(8.*bell(.419,.051)-6.*bell(.485,.059))
  y-=tail*valley*7.
  if getattr(b,'g11_optics',False):
   # Broad swept crown. Preserve the inboard crease and front seam.
   y+=approach*(10.*valley-3.6*bell(.419,.051)+3.1*bell(.485,.059))
 u=clamp((a-b.spinewidth)/(1.-b.spinewidth))
 # The rolling shoulder joins the side panel at a vertical tangent.
 ys=y-b.shoulder_drop*(1.-np.sqrt(np.maximum(0.,1.-u*u)))
 if b.slot==9 and b.revision>=6:
  # The rear cut folds over the top of the corner lenses. The taper
  # fades the conventional vertical shoulder as the fender turns in.
  end=soften((x-3672.)/(b.tail-3672.))
  flat=r-1.74*a*a+9.4*a**8-1.5*a**24
  ys=lerp(ys,flat,end)
  if getattr(b,'nose06',False):
   from type930_nose import crown
   ys=crown(b,x,a,ys)
 if getattr(b,'nose540',False):
  from v540 import deck
  ys=deck(b,x,a,ys)
 if getattr(b,'vh43',False):
  from vh43 import channel_height
  ys=channel_height(b,x,a,ys)
 if getattr(b,'am6',False):
  from am6 import crown
  ys=crown(b,x,a,ys)
 if getattr(b,'db5press',False):
  from db5 import bonnet_height
  ys=bonnet_height(b,x,a,ys)
 if getattr(b,'lift06',False):
  from type951 import surface
  ys=surface(b,x,a,ys)
  if getattr(b,'tail951',False):
   from type951_tail import shoulder
   ys=shoulder(b,x,a,ys)
 return ys

def flank(b,x,y):
 x=clamp(x,b.nose,b.tail)
 belt=b.crown(x);lower=b.rock(x)
 t=clamp((belt-y)/(belt-lower))
 wide=b.half(x)
 # A flared panel is governed by the radial distance to each wheel arch.
 full=np.zeros_like(t)
 widths=[(123,164),(196,261),(142,142),(187,178),(151,173),(185,197),(131,134)][b.a]
 for r,a,h,s in zip(b.arch,b.axles,b.rad,widths):
  distance=np.hypot(x-a,np.maximum(y-h,0.))
  f=1.-soften((distance-r-8.)/s)
  full=np.maximum(full,f)
 valley=1.-full
 # Use true body stations for side details so the shoulder is horizontal
 # on a profile view even where the leading or trailing end kicks up.
 if b.slot==8:
  inset=31*t**1.81+60*t**4
  line=565+12.*(x-b.axis)/b.wb
  edge=8.*soften((line+26-y)/62)+5.*np.exp(-((y-line)/24)**2)
  edge+=9.*soften((240.-y)/50.)
  if getattr(b,'tail951',False):
   # Fade the rubbing strip before *both* arches, not underneath them.
   edge*=soften((x-1114.)/291.)*soften((3020.-x)/328.)
 elif b.slot==9:
  inset=21*t**1.7+55*t**3.3
  edge=4.2*soften((658-y)/117.)+10.*soften((325-y)/58.)
 elif b.slot==10:
  inset=70*t**2.13+18.*t**6
  edge=4.5*np.sin(t*pi)**2
  if getattr(b,'rear5',False):
   swage=soften((x-1221.)/365.)*soften((3318.-x)/841.)
   # A long shallow cove, returned through the door just below the
   # bright spear. Let the rolling wing take it out before the tub.
   edge+=9.7*swage*np.exp(-((y-665.+.014*(x-1420.))/64.)**2)
 elif b.slot==11:
  inset=29.*t**1.52+50.*t**4.1
  edge=8*soften((790-y)/54.)-6.*soften((316-y)/52.)
  if getattr(b,'nose540',False):
   full*=1.-soften((y-549.)/262.)
   valley=1.-full
   edge=6.*soften((813.-y)/99.)-5.*soften((328.-y)/81.)
 elif b.slot==12:
  inset=34*t**1.77+67*t**3.9
  edge=11*soften((688.-y)/79.)-14*soften((346.-y)/108.)
  if getattr(b,'vh43',False):
   line=708.+.016*(x-1180.)
   # Vane runs out through the upper door into the rear haunch.
   band=soften((x-1059.)/297.)*(1.-soften((x-2430.)/707.))
   edge+=band*(6.6*soften((line-y)/44.)-6.5*soften((line-37.-y)/123.)
               -5.5*np.exp(-((line+5.-y)/42.)**2))
   edge*=1.-.6*soften((x-2892.)/355.)
 elif b.slot==13:
  shape=soften((x-b.fa-217)/315.)*(1.-soften((x-b.ra+931)/769.))
  inset=44.*t**1.38+62*t**4.
  line=718.+42.*(x-b.axis)/b.wb
  if getattr(b,'am6',False):
   # The crease rises from the vent and fades into the rear arch.
   # Form the light above it on an outward convex cheek.
   line=529.+.133*(x-1510.)
   shape=soften((x-1185.)/369.)*(1.-soften((x-2760.)/546.))
   inset=32.*t**1.91+68.*t**4.1
   edge=shape*(-18.*np.exp(-((y-line-67.)/144.)**2)
       -7.5*soften((y-line+16.)/42.)*(1.-soften((y-line-45.)/99.))
       +9.5*soften((340.-y)/96.))
  else:
   edge=shape*(49*soften((line-y)/121.)-34*soften((line-179.-y)/174.)+11*soften((293-y)/66.))
 else:
  inset=31*t**1.56+39*t**4.1
  line=853.+.029*(x-b.axis)
  edge=16*soften((line-y)/45.)-8*soften((568-y)/167.)+14.*soften((357-y)/58.)
  if getattr(b,'g11_optics',False):
   # Across the two wheelhouses wash out the swage in the direction
   # of the belt, before the lip starts to pull the shoulder down.
   fade=soften((x-1030.)/626.)*soften((4211.-x)/678.)
   full*=1.-soften((y-638.)/239.)
   valley=1.-full
   edge=fade*(13.*soften((line-y)/62.)-7.*soften((568.-y)/176.))
   edge+=11.*soften((357.-y)/63.)
 # Fade the swage into the pressed wheel surrounds, then return the lower
 # panel under the car. Preserve a clean boundary at the base of the wing.
 edge*=soften(t/.11)
 roll=.969-.542*soften((lower+177.-y)/185.)
 if getattr(b,'lift06',False):
  inset*=lerp(.147,1.,soften((x-b.nose)/416.))
 result=wide-inset*(1.-roll*full)-edge*valley
 if getattr(b,'tail951',False):
  from type951_fit import quarter
  result=quarter(b,x,y,wide,result)
 return result

def wing_lip(b,j,side):
 # Stamped flange with a folded return. The visible outer surface follows
 # the panel. The final two faces disappear inside the wheel tub.
 a=b.axles[j];h=b.rad[j];r=b.arch[j]
 theta=np.linspace(-pi*.5,pi*.5,73 if b.detail==1 else 117)
 width=b.roll_width;high=b.roll_height
 rows=[]
 for s,out in [(1.0,-.7),(.81,.37*high),(.34,high),(.14,high),(.036,.65*high),(0.,-1.4),(0.,-3.2)]:
  rad=r+width*s
  xx=a+np.sin(theta)*rad;yy=h+np.cos(theta)*rad
  left=b.rock(xx[0])+5.;right=b.rock(xx[-1])+5.
  xx=np.r_[np.repeat(xx[0],3),xx,np.repeat(xx[-1],3)]
  yy=np.r_[np.linspace(left,h,4)[:-1],yy,np.linspace(h,right,4)[1:]]
  rows.append(b.wall(xx,yy,side,out))
 b.sheet('Paint',np.stack(rows),[0,0,side])
 b.tube('Rubber',rows[-1],1.48,5,axis=[0,0,1])
 return rows[-1]
def deck(b,x,t):
 # Re-parameterize the top sheet around the actual daylight opening.
 # The old cut left a horizontal ledge at 54 percent of the half-width
 # under the steering column. Move the painted edge under the side rail.
 a=np.abs(t)
 ox=clamp(x,b.nose,b.tail)
 blend=soften((ox-b.wind[0]+21.)/163.)*(1.-soften((ox-b.ra+(246. if b.slot in (12,13) else 116.))/(357. if b.slot in (12,13) else 414.)))
 beam=b.pane_side(ox,b.rail_floor(ox),1,-17.)[...,2]
 edge=lerp(.54,clamp(beam/b.half(ox),.60,.917),blend)
 remap=np.where(a<=.54,a*edge/.54,1.-(1.-a)*(1.-edge)/.46)
 return b.top(x,np.sign(t)*remap)
def padding(b,side,stations,sill):
 # A round, padded upper rail and a band of armrest trim inside the door.
 # Keep the rear part away from the leading wall of the wheel tub.
 x=stations
 v=b.pane_side(x,b.rail_floor(x),side,-25.)
 line=sill.copy()
 line[:,2]=v[:,2]-side*9.
 line[:,1]=np.minimum(sill[:,1]-12.,v[:,1]+14.)
 l=clearance(b,line)
 tuck=soften((x-b.ra+701.)/364.)[:,None]*P(0.,15.,0.)
 arrays=[sill+P(0.,-4.,side*7.)-tuck,sill+P(0.,.41,side*3.)-tuck,
         l+P(0.,5.,-side*5.),l-P(0.,1.,side*13.),l-P(0.,67.,side*3.)]
 b.sheet('Dash',np.stack(arrays),[0,1,-side])
 b.tube('Suede',l-P(0.,5.,side*14.),2.1,5,axis=[0.,1.,0])
 if b.slot>=12:
  b.tube('Satin',l-P(0.,35.,side*11.),3.44,6,axis=[0.,1.,0])
def flank_gradient(b,x):
 grad=b.half(x,1)
 if getattr(b,'tail951',False):
  from type951_fit import station
  grad=grad/station(x,1)
 return grad

def top_sheet(b,X,T,side):
 if getattr(b,'lift06',False) and X[0]<100.:
  from type951 import forward
  if T[0]==0.:forward(b,X[X<=438.],side)
  X=X[X>=438.]
 x,t=np.meshgrid(X,T*side)
 g=deck(b,x,t)
 dx=deck(b,x+.15,t)-deck(b,x-.15,t)
 dt=deck(b,x,t+.00009)-deck(b,x,t-.00009)
 # Cross product is chosen for this grid's increasing column/row order.
 n=np.cross(dx,dt)*side
 shoulder=np.abs(t)>.99998
 if np.any(shoulder):
  got=n[shoulder];outer=g[shoulder]
  grad=flank_gradient(b,x[shoulder])
  sign=np.sign((got[:,2]*side).sum())
  n[shoulder]=P(-grad,0.,side)*sign
  if getattr(b,'tail951',False):
   from type951_fit import rail_normal
   n[shoulder]=rail_normal(b,x[shoulder],side)*sign
 if (b.slot==9 and b.revision>=6 or getattr(b,'tail951',False)) and T[0]>=.54:
  if not hasattr(b,'quarterPatches'):b.quarterPatches=[]
  b.quarterPatches.append(dict(first=sum(len(p[0])for p in b.geo['Shell','Paint']),
    start=int(np.searchsorted(X,3580.)),side=int(side),rows=len(T),columns=len(X)))
 b.sheet('Paint',g,[0,1,0],norm=n)


def clearance(b,pts):
 # The liner must pass between the upholstery and the tyre even under
 # bump. Pull side trim inboard of the rear tub, preserving the centre.
 x,y,z=pts.T
 span=np.abs(z)
 for j in (0,1):
  inner=b.track[j]*.5-b.tyres[j,0]*.58-133.
  radius=b.arch[j]+49.
  gap=np.hypot(x-b.axles[j],np.maximum(y-b.rad[j]-12,0.))
  influence=1.-soften((gap-radius)/109.)
  # Limit the width instead of scaling the seat spacing at the tunnel.
  clipped=np.minimum(span,inner-7.+(span-inner+7.)*.031)
  span+=(clipped-span)*influence
 return P(x,y,span*np.sign(z))

def cards(b,side,begin,end):
 # Trim returns end at the quarter light. Leather never crosses either
 # bumper or touches the lens faces, even with a full-length hatch.
 x0=max(begin,b.fa+b.arch[0]+38.)
 x1=min(end,b.ra+.71*b.arch[1],b.tail-539.)
 xx=np.linspace(x0,x1,87)
 p=b.pane_side(xx,b.rail_floor(xx),side,-33.)
 p1=p.copy()
 p1[:,1]=416
 p1[:,2]*=.864
 u=np.linspace(0.,1.,15)[:,None,None]
 q=lerp(p,p1,u)
 q=q.reshape(-1,3)
 b.sheet('Leather',clearance(b,q).reshape(len(u),-1,3),[0,0,-side])

def interior_limits(b):
 # Keep the seat bolsters out of the wheelhouses. Transform the surface
 # normals using the same Jacobian as the vertex positions.
 for (name,mat),groups in b.geo.items():
  if name!='Shell' or mat not in ('Cognac','Suede','Wood','Leather','Hide','Russet','Dash','Oak'):continue
  for k,(v,n,uv,ix) in enumerate(groups):
   v1=clearance(b,v)
   if not np.any(np.abs(v-v1)>1.e-6):continue
   gx,gy,gz=[(clearance(b,v+h)[:,2]-clearance(b,v-h)[:,2])/.1 for h in np.eye(3)*.05]
   nz=n[:,2]/np.maximum(gz,.025)
   n1=unit(P(n[:,0]-gx*nz,n[:,1]-gy*nz,nz))
   groups[k]=(v1,n1,uv,ix)


def bulkhead(b):
 # Form the rear bulkhead around the wheelhouses. Its folded upper lip
 # sits below the heated rear screen on the hatchbacks.
 x=min(b.wind[-1]-177.,b.tail-451.)
 edge=np.linspace(-1.,1.,35)[None,:]
 v=np.linspace(0.,1.,20)[:,None]
 y=lerp(405.,min(b.bon(x)-28.,b.rail_floor(x)-16.),v)
 s=P(x+58*v+edge**2*11,y,edge*b.rail0*.824)
 p=clearance(b,s.reshape(-1,3)).reshape(s.shape)
 b.sheet('Leather',p,[-1,0,0])
 b.tube('Suede',p[-1],7,7,axis=[1,0,0])
 b.sheet('Suede',np.stack([p[-1],p[-1]+[92,-9,0]]),[0,1,0])
