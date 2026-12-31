"""Hardware traced on the supplied Superbird from 00370, 00392, 01367,
01374, and the two high resolution composites 066 and 067. Metre units.
"""
from form import *
from labels import svg
from scipy.interpolate import PchipInterpolator

def number(deep=True):
 # Coordinates in the right-hand door crop of 00370. The right shoulder of
 # the 3 is in motion, so use the stopped 01367 for the notch and the tail.
 outline="""<path fill-rule="evenodd" d="
 M 327 12 H 507 L 410 300 H 481 L 451 390 H 380 L 333 538 H 187 L 235 390 H 77 L 22 292 Z
 M 120 300 L 326 114 L 259 300 Z
 M 553 68 Q 671 2 777 4 C 944 6 1002 164 847 265
 C 969 383 824 606 564 536 Q 501 523 449 492 L 504 409
 Q 652 486 708 392 C 746 326 702 299 573 307 L 609 211
 C 690 221 742 202 754 162 Q 777 74 575 153 Z"/>"""
 # Rotate the planar figure for the roof in the donor UV island, leaving
 # a narrow graphite key line and the broad shadow to camera left.
 sh=''
 if deep:
  sh=f'<g fill="#171721" stroke="#171721" stroke-width="8" stroke-linejoin="round" transform="translate(-30 14)">{outline}</g><g fill="#26232b" stroke="#212029" stroke-width="6">{outline}</g>'
 return svg(1072,616,'<g transform="translate(53 22)">'+sh+'<g fill="#fffdf9">'+outline+'</g></g>',2)

def racewheel(b,c,a,r):
 # Turned outer bead, continuous deep cup, and centre stamping. A stationary
 # brake calliper lives inboard of the spinning pan. No false black slots.
 white=b.spec('Enamelled steel','d8d3cd',.32,.544)
 ink=b.spec('Blued steel','23202a',.265,.651)
 blue=b.spec('Grease cover','333146',.344,.475)
 x,y,a=frame(a)
 def press(name,profile,n=116):b.lathe(name,c,a,np.array(profile)*r,n)
 press(white,[(1.016,-.575),(1.016,-.08),(1.013,-.027),(1.01,-.004),(1.005,.008),(.994,.013),(.98,.013),(.969,.011),(.966,.004),(.956,.004),(.953,.007),(.931,.006),(.916,-.003),(.909,-.017),(.905,-.071),(.898,-.17),(.885,-.289),(.869,-.335),(.843,-.386),(.808,-.408),(.737,-.424),(.673,-.418),(.632,-.396),(.601,-.353),(.57,-.247),(.555,-.189),(.541,-.163),(.517,-.144),(.492,-.14),(.47,-.154),(.458,-.173),(.443,-.217),(.427,-.228),(.285,-.23),(.209,-.217),(.181,-.208),(0,-.209)])
 press('Gunmetal',[(.965,.003),(.962,.006),(.958,.006),(.954,.005)])
 press(ink,[(.213,-.225),(.21,-.207),(.198,-.174),(.188,-.161),(.185,-.131),(.191,-.119),(.186,-.11),(.18,-.102),(.178,.11),(.172,.125),(.148,.129),(.141,.125),(.128,.11),(0,.107)],72)
 press(blue,[(.143,.122),(.133,.133),(.103,.138),(0,.14)],64)
 b.ring('Gunmetal',c-a*r*.113,a,.188*r,.006*r,66,sides=5)
 b.ring('Chrome',c-a*r*.152,a,.19*r,.007*r,62,sides=6)
 # Five tapered seats with individual nuts and visible stud ends.
 for j in range(5):
  t=tau*j/5+.297;d=x*cos(t)+y*sin(t)
  p=c+r*(.329*d-.222*a)
  b.lathe(white,p,a,np.array([(.107,-.01),(.09,.017),(.079,.017),(.071,.001)])*r,28)
  b.disc(ink,p+.024*r*a,a,.076*r,.029*r,26)
  b.lathe(ink,p,a,np.array([(.07,.019),(.07,.083),(.06,.097),(.033,.096),(.029,.072)])*r,6 if b.hi else 11)
  b.disc('Carbon',p+.095*r*a,a,.038*r,.031*r,20)
  b.disc('Gunmetal',p+.103*r*a,a,.03*r,.011*r,19)
  if b.hi:b.disc(ink,p+.104*r*a,a,.012*r,.004*r,6)
 v=c+r*(.872*(x*cos(-.926)+y*sin(-.926))-.253*a)
 b.lathe('Seal',v,a,np.array([(.036,-.092),(.032,.008),(.018,.021),(.014,.098),(.019,.102),(.018,.14),(0,.14)])*r,18)
 b.ring('Alloy',v+a*.095*r,a,.016*r,.004*r,18,sides=6)

def plate(b,s):
 # Flush riveted cover and circular blank below it. Offset the shallow
 # pressed sheet along X, retaining the donor's pronounced shoulder crown.
 from shapely import Polygon,constrained_delaunay_triangles
 P=b.surface(0,s);a=s*R
 clr=b.spec('Door aluminium','b6b8b8',.342,.69)
 mat=b.spec('Fibre packing','23313c',.51,.24)
 anchor=-.272 if s<0 else -.291
 mid=.842 if s<0 else .871
 # Distance from the trailing edge towards the leading edge, height
 outline=np.array([[0,0],[.001,.011],[.004,.015],[.01,.017],[.162,.017],[.17,.015],[.174,.011],[.176,.005],[.174,-.001],[.17,-.006],[.16,-.008],[.074,-.008],[.064,-.009],[.058,-.011],[.053,-.017],[.051,-.028],[.048,-.035],[.042,-.039],[.012,-.039],[.006,-.037],[.002,-.032],[0,-.026]])
 def point(a0,h,d):return P(h+mid,a0+anchor,d)
 for name,t,depth in [(mat,1.023,.0034),(clr,1.,.0057)]:
  poly=(outline-[.078,-.011])*t+[.078,-.011]
  pos=point(*poly.T,depth)
  # Add a support just behind the front face on any rounded corner.
  edge=np.arange(len(poly)+1)%len(poly)
  b.sheet(name,np.array([pos[edge]-a*.004,pos[edge]]),closed=True,flip=s<0)
  idx={tuple(p):i for i,p in enumerate(poly)}
  tris=np.array([[idx[tuple(p)]for p in list(q.exterior.coords)[:3]]for q in constrained_delaunay_triangles(Polygon(poly)).geoms])
  T=pos[tris];back=(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0])@a)<0
  tris[back]=tris[back,::-1]
  b.add(name,pos,np.array([P.normal(y+mid,z+anchor,.014)for z,y in poly]),tris)
 for z,y in [(.009,.007),(.048,.007),(.094,.007),(.136,.007),(.166,.005),(.043,-.004),(.042,-.029),(.009,-.028),(.008,-.008)]:
  p=point(z,y,.007)
  n=P.normal(mid+y,anchor+z,.014)
  b.disc(mat,p,n,.0029,.0027,18)
  b.disc('Pin',p+n*.0007,n,.00194,.0011,14)
  if b.hi:b.disc('Carbon',p+n*.00081,n,.00081,.00021,10)
 c=point(.022,-.068,.0052);n=P.normal(mid-.068,anchor+.022,.014)
 b.disc(mat,c,n,.0183,.0081,39)
 b.lathe(clr,c,n,[(.0167,-.004),(.0167,.001),(.016,.002),(.013,.0027),(0,.0031)],44)
 b.ring('Stainless',c+.002*n,n,.0159,.0007,41,sides=5)

def scoop(b,s):
 # Follow the folded lip already on the donor. Add the dark, rolled inner
 # return on the aft wall and round the two corners as in 00392 and 015.
 P=b.surface(0,s)
 # Take a section through the stamped return. Leave a short body-colour
 # fade into the door on both edges.
 Y=np.linspace(.67,.811,b.seq(42))
 H=np.linspace(-.725,-.58,213)
 depths=s*P.sample(Y[:,None],H[None,:])
 ix=np.argmin(np.gradient(depths,axis=1),1)
 frame=H[ix]
 ok=np.ptp(depths,axis=1)>.02
 frame=frame[ok];Y=Y[ok]
 if len(Y)>10 and np.ptp(frame)<.096:
  from scipy.ndimage import gaussian_filter1d
  Z=gaussian_filter1d(frame,1.9)
  q=np.linspace(0,1,len(Y))
  # Return each end of the short hem into the inset, following its wall.
  Z+=.009*np.abs(q*2-1)**5
  profile=P(Y,Z,.0014)
  b.tube('Base pad',profile,.0012+.0019*np.sin(q*pi)**.63,sides=7)

def blister(b,s):
 # Raised duct lip above each front tyre. Fit the rim in the donor's hood
 # surface and return it into the mouth at the trailing end.
 x0=-.793 if s<0 else .852
 P=b.surface(1,1)
 q=np.linspace(-1.,1.,b.seq(42))
 X=x0+.098*q
 z0=1.15+.025*q*q
 z1=1.488-.087*q*q
 profile=np.linspace(0,1,b.seq(25))[:,None]
 Z=z0+profile*(z1-z0)
 X=X[None]+0*Z
 U0=P.sample(X,Z)
 arch=np.maximum(0,1.-q**4)**.51
 # The back and lip follow the original upper relief down into the bonnet.
 base=.936-.019*profile
 crown=.063*(1.-profile**1.56)*arch
 y=np.maximum(base+crown,U0+.0018)
 k=(1.-q**8)*(1.-profile**7)
 y=U0+(y-U0)*k-.0011*(1.-k)
 shell=np.stack([X,y,Z],2)
 b.sheet('Dinoco blue',shell,flip=True)
 # Hem of the opening has a visible elliptical rolled edge and a shroud.
 edge=shell[0]
 lip=edge-U*.0045+F*.002
 inner=P(edge[:,0],edge[:,2]-.003,.0003)
 b.sheet('Corner seal',np.stack((inner,lip,edge)),flip=True)
 b.tube('Dinoco blue',edge,.001+.0019*arch,sides=7)

def sponsors(b,name,im,s,top):
 # Project onto the finished panel instead of the UV island. The old UVs
 # terminate in the middle of the Cup lettering along both fender seams.
 # Follow the arch. The small lower strip narrows around the front tyre.
 from PIL import Image
 P=b.surface(0,s)
 t=np.linspace(0.,1.,b.seq(117 if top else 60))
 u,v=np.meshgrid(t,np.linspace(0.,1.,b.seq(23 if top else 56)))
 d=(1.-u) if s>0 else u
 if top:
  z=.771+.794*d
  bulge=np.exp(-((z-1.355)/.223)**2)
  y=.902-.102*v+bulge*(.011+.034*v)
 else:
  z=.778+d*(.252-.116*v)
  y=.807-.218*v
 pts=P(y,z,.0035)
 normals=P.normal(y,z,.008)
 assert np.min(pts[:,:,0]*s)>.776,(name,np.min(pts[:,:,0]*s))
 # Do not introduce the old UV seam in the normal field.
 b.sheet(name,pts,np.stack((u,v),2),N=normals)
 if not b.hi:im=im.resize(tuple(max(24,round(a*.52))for a in im.size),Image.Resampling.LANCZOS)
 b.decals[name]=(im,dict(rough=.328,metal=.077,coat=.319,alphaMode='MASK',alphaCutoff=.411))
