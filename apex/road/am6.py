"""Production Vantage 2024 onward, two-piece front lamp and return skin.

All stations in millimetres from the foremost point. Selection, fitting
and review information is in docs/AM6.md. This file builds both meshes.
"""
from optics import *
from db5 import seal
from scipy.interpolate import CubicSpline
from housings import cooler,numberplate,outlet,seamtop

# Wheelhouse returns and the outer ends of the lighting units are in
# different planes. Run the joint across the bonnet behind the lens.
nose=([0,398,607,771,973,1176],1085,[
 [135, 143,146, 161,149,397, 221,159,597, 282,166,719, 350,173,818, 166],
 [160,  84,158, 112,160,396, 166,165,593, 229,178,728, 309,185,822, 180],
 [187,  52,181,  86,181,396, 142,189,593, 212,203,727, 309,214,823, 201],
 [232,  47,230,  78,231,396, 136,233,591, 213,242,725, 323,246,826, 227],
 [327,  39,331,  73,330,396, 134,331,593, 213,333,726, 341,340,841, 315],
 [391,  41,390,  74,390,396, 136,391,594, 217,392,725, 341,392,849, 369],
 [441,  48,440,  78,438,396, 137,435,595, 218,431,724, 342,433,854, 411],
 [491,  54,490,  82,487,397, 142,487,595, 222,489,724, 340,493,854, 459],
 [536,  62,536,  90,531,397, 146,531,595, 227,534,725, 338,538,855, 496],
 [571,  68,571,  97,566,397, 159,563,595, 243,567,725, 350,570,856, 523],
 [611,  76,608, 112,602,397, 190,595,595, 278,595,725, 370,602,858, 552],
 [657, 103,647, 155,640,397, 247,624,596, 328,621,726, 405,633,860, 578],
 [712, 157,677, 204,670,397, 301,650,597, 384,646,727, 431,653,863, 599],
 [783, 223,708, 265,702,397, 372,685,599, 439,679,730, 451,685,869, 619],
 [855, 287,739, 325,735,397, 432,721,599, 496,714,733, 453,717,874, 640],
 [930, 350,769, 390,768,397, 498,757,603, 558,753,737, 460,754,883, 659],
 [1006,416,790, 470,795,401, 578,793,609, 628,795,748, 503,786,888, 676]])
tail=([0,420,651,851,1040,1234],1136,[
 [139, 206,158,226,159,411,267,169,630,342,178,737,407,191,836,216],
 [175, 141,181,178,182,414,219,196,633,309,205,748,382,221,849,233],
 [215, 111,223,136,219,416,185,235,636,277,244,759,366,257,850,253],
 [285,  92,284,116,287,417,167,284,639,253,291,765,349,301,852,309],
 [351,  78,351,108,351,417,157,353,639,240,357,766,340,358,848,364],
 [406,  68,401,104,407,417,153,409,639,234,413,769,331,419,852,399],
 [476,  60,470, 91,473,416,146,476,637,231,479,768,324,479,851,454],
 [539,  57,536, 88,533,415,146,536,635,230,539,766,319,539,851,511],
 [589,  45,586, 85,586,415,148,584,635,232,585,764,328,586,851,568],
 [662,  18,665, 54,662,416,112,656,637,191,655,770,289,653,864,636],
 [693,  18,691, 50,688,417,108,686,638,187,687,771,281,682,872,672],
 [729,  39,725, 62,723,418,115,724,639,196,724,775,285,715,878,710],
 [786,  74,775, 83,777,419,125,774,643,202,772,780,281,761,878,742],
 [833,  66,821, 77,816,419,119,813,643,195,808,780,276,794,880,751],
 [881,  43,879, 58,867,419,111,853,642,194,838,778,283,815,883,763],
 [920,  28,916, 55,907,419,135,892,642,221,865,782,313,832,893,773],
 [949,  32,932, 69,922,419,170,909,648,253,884,794,334,848,900,782],
 [1018,139,926,166,927,426,236,917,664,309,900,808,354,872,913,789]])

def setup(b):
 b.am6=(nose,tail)
 b.atlas='13r6'
 b.frontFair=lambda mesh,s,q:polish(mesh,s,q,False)
 b.rearFair=lambda mesh,s,q:polish(mesh,s,q,True)
 t=b.sash.x
 high=b.sash(t);high[:7]=[570.,653.,727.,803.,854.,882.,900.]
 b.sash=CubicSpline(t,high,bc_type='natural')
 low=b.bon(t);low[:7]=[607.,667.,773.,831.,857.,883.,901.]
 b.bon=CubicSpline(t,low,bc_type='natural')
 b.shoulder_drop=73.
 # The black frit starts lower on the cowl than the old daylight cut.
 b.screens=((1482.,2194.,.933,.934,21.,-21.,61.),(3252.,3983.,.867,.697,49.,-77.,119.))
 b.wind=np.array([1488.,2210.,3217.,4002.])
 x=b.roof.x;y=b.roof(x);y[1:4]-=[19.,11.,8.]
 b.roof=CubicSpline(x,y,bc_type='natural')
 b.rail0=807.
 b.rail1=621.
 # Move only the end of the top patch, leaving all arch vertices fixed.
 original=b.top
 def hood_join(x,t,rise=0.):
  a=abs(t)
  skew=(1.-soften((x-471.)/538.))*soften((a-.27)/.458)*(1.-soften((a-.84)/.16))
  return original(x+244.*skew,t,rise)
 b.top=hood_join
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
 for scale in ([22.,41.] if rear else [27.,48.]):
  ext=np.pad(m,((40,40),(0,40),(0,0)),mode='reflect',reflect_type='odd')
  ext=np.pad(ext,((0,0),(40,0),(0,0)),mode='reflect')
  ext[:,:40,2]*=-1
  change=gaussian_filter(ext,[scale/(v[1]-v[0]),1.1*scale/(u[1]-u[0]),0])[40:-40,40:-40]-m
  top=soften((v[:,None]-652.)/87.)
  gain=soften((u-(431. if rear else 642.))/281.)
  weight=(.145+gain*(.63 if rear else .425)+top*(.03 if rear else .32))*w
  m+=change*weight[...,None]
 if not rear:
  # Open up the volume behind the projectors without a crease on the crown.
  blend=soften((u-483.)/157.)*(1.-soften((u-838.)/205.))*soften((v[:,None]-406.)/281.)*(1.-soften((v[:,None]-830.)/228.))
  m[...,0]+=13.*blend
  m[...,1]-=7.8*blend
 else:
  # The outer vent is a recessed shoulder under a short horizontal fold.
  blend=soften((u-630.)/295.)*(1.-soften((u-955.)/274.))*soften((v[:,None]-227.)/230.)*(1.-soften((v[:,None]-541.)/118.))
  m[...,0]-=31.*blend
  # Offset the upper badge land inside the loop of the rear guide.
  e=soften((v[:,None]-795.)/43.)*(1.-soften((v[:,None]-864.)/49.))
  m[...,0]-=27.2*e*(1.-soften((u-130.)/200.))
  r=soften((u-498.)/186.)*(1-soften((u-721.)/159.))*soften((v[:,None]-215.)/135.)*(1.-soften((v[:,None]-396.)/119.))
  m[...,0]-=9.4*r
  # The outer pipe is cut on an angle. Ease the exit into the
  # quarter rather than stopping the bright ring parallel to the plate.
  flank=soften((u-564.)/95.)*(1.-soften((u-752.)/104.))*soften((v[:,None]-288.)/70.)*(1.-soften((v[:,None]-412.)/68.))
  m[...,0]+=(-6.5+12.*(v[:,None]-377.)/78.-18.*(u-693.)/143.)*flank
  # Press out the local shoulder of the air exit just above the mesh.
  band=soften((u-733.)/239.)*(1.-soften((u-1070.)/161.))
  lip=np.exp(-((v[:,None]-601.+.0003*(u-848.)**2)/21.)**2)
  m[...,0]+=7.8*lip*band
  m[...,2]+=2.9*lip*band
  m[...,2]-=16.*blend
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

def lamp(b,p,sg):
 f=p.side(sg)
 # Three refractors above a white blade and two tinted projector barrels.
 shell=spline([(590,618),(571,628),(563,671),(562,729),(572,795),
   (595,854),(624,906),(667,949),(717,988),(766,1020),(788,1028),(812,1012),
   (855,959),(889,898),(904,836),(894,775),(871,721),(839,675),
   (787,646),(717,633),(652,624)])
 p.pocket(shell,128.,sg,'Gloss','Well',.918,[-1.,.17,sg*.132],'three LED headlight')
 seal(b,p,shell,['Paint','Shadow','Gloss','Gunmetal','Shadow'],
   [(-3.,-.52),(-2.2,.84),(.17,1.33),(3.54,1.19),(5.34,-.55),(7.,-4.3)],sg)
 f.fill('Clear',shell,1.95,9.,13,0.,10.)
 inner=(shell-[725.,798.])*.967+[725.,798.]
 # A blackout margin separates the reflectors from the bright return.
 f.fill('Gloss',inner,-13.,-10.,12,0.,9.)
 f.seam('Gunmetal',inner,2.36,-5.,8.,7)
 # Long faceted lower return. The individual facets remain visible
 # through the outer clear shell under side lighting.
 out=np.float64([(601,627),(655,641),(719,657),(773,676),(813,702),
                 (852,743),(880,798),(895,843),(896,868)])
 ins=np.float64([(625,676),(673,672),(725,681),(771,694),(803,720),
                 (841,759),(871,807),(888,850),(891,867)])
 def run(c):return CubicSpline(np.arange(len(c)),c)(np.linspace(0,len(c)-1,95))
 ri,ro=run(ins),run(out)
 f.strip('Bead',ro,ri,-1.,-.34,4)
 f.seam('Steel',ri,1.54,.3,8.,4)
 f.seam('Light',ro,1.52,.5,8.,5)
 for i in range(2,len(ri)-2,2 if b.detail==2 else 3):
  f.seam('Steel',[ri[i+1],ro[i-1]],.88,.84,9.,4)
 # Clear sweep up towards the light blade. It starts at the silver tip.
 f.strip('Bead',run([(601,627),(577,652),(578,725),(593,790),(609,802)]),
        run([(625,676),(610,687),(600,720),(599,780),(609,802)]),-.5,-1.,4)
 for j,(s,h,rx,ry) in enumerate([(672.,741.,45.,41.),(783.,778.,33.,37.)]):
  # The black chamfer, polished rim, aperture and front lens use
  # independent materials for switching dipped and main beams.
  for mat,scale,dep,z,form in [('Shadow',1.53,-12.,.1,.73),('Gunmetal',1.23,-10.1,.4,.64),
                             ('Steel',1.06,-8.,.4,.76),('Gloss',1.,-6.2,.24,.79)]:
   r=squircle(s,h,rx*2*scale,ry*2*scale,43,form,.17)
   f.fill(mat,r,dep,z,4,0.,6.)
   f.seam(mat,r,1.56,dep+.5,8.,6)
  cut=squircle(s,h,rx*1.89,ry*1.84,43,.69,.16)
  f.fill('Full beam' if not j else 'Lamp',cut,-4.7,.22,6,0.,5.)
  f.fill('Projector glass',r,-2.5,10.,8,0.,5.)
  f.seam('Steel',cut,1.62,-1.12,6.,6)
  f.seam('Bead',[(s-.81*rx,h-5),(s-.61*rx,h+5),(s+.31*rx,h+10),(s+.72*rx,h+6)],1.56,3.2,10.,4)
  f.seam('Gunmetal',[(s-.8*rx,h-4),(s,h-9),(s+.6*rx,h-4)],2.,3.93,9.,5)
  if not j:wire(b,True,p.offset(sg*s,h,8.),.061*sg)
 # The white blade nearly touches the outer end, rising toward the wing.
 rail=spline([(587,781),(599,797),(628,805),(683,816),(748,832),(824,851),(869,865),(895,876)],6.,False)
 f.seam('Gloss',rail,14.,-5.,9.,8)
 f.strip('Light',rail-[1.,9.],rail+[1.,9.],-.6,.64,5)
 f.strip('Daylight',rail-[.7,6.],rail+[.7,6.],5.23,6.65,5)
 f.seam('Daylight',rail,5.46,8.03,8.,7)
 f.seam('Bright',rail-[0.,7.],1.32,1.59,6.,6)
 # Three luminous upper cells. The upper edges follow the swept cover.
 for w in range(20):
  u=677.+w*10.4
  h=1012.-.0086*(782.-u)**2
  f.seam('Gunmetal',[(u-8,h-33.),(u,h)],2.,-9.,7.,5)
 for i,face in enumerate([[(624,822),(679,834),(701,879),(650,864)],
   [(695,839),(759,855),(781,920),(720,906)],
   [(779,860),(857,881),(874,946),(803,928)]]):
  strip=cv(face,5.1)
  f.fill('Steel',strip,-4.1,1.,6,0.,7.)
  f.seam('Bead',strip,1.83,-1.9,7.)
  a,c,d,e=np.float64(face)
  for r in np.linspace(.055,.945,14):
   f.seam('Gunmetal',[(1.-r)*a+r*c,(1.-r)*e+r*d],1.15,-1.38,12.,5)
  for r in [.07,.48,.94]:
   f.seam('Daylight',[(1-r)*a+r*e,(1-r)*c+r*d],2.16,-.37,9.,5)
  for left,right in [(a,e),(c,d)]:f.seam('Light',[left,right],1.88,-1.1,9.)
def front(b):
 p=b.press[0];f=p.field
 half=[(0,590),(201,587),(263,580),(316,568),(348,542),(385,524),
       (522,481),(614,451),(649,426),(673,387),(689,328),(689,303),
       (677,286),(639,273),(561,263),(379,249),(159,236),(126,233),(98,219),(68,217),(0,217)]
 aperture=spline(half+[(-s,h)for s,h in half[-2:0:-1]])
 cooler(p,aperture,128.,[],[-648,-562,-454,-341,-217,-98,0.,98,217,341,454,562,648],
      'Steel','Steel',11.,'Gunmetal',6.16,2.14,'main cooling')
 seal(b,p,aperture,['Paint','Steel','Gloss','Shadow'],
   [(-3.,-1.),(-1.,1.1),(1.,1.4),(4.,-4.),(6.,-9.)],1)
 # Five thin rolled bars, bright on the face and dark behind.
 for j,(hw,y,sag) in enumerate([(318.,540.,3.),(437.,485.,5.),(588.,426.,13.),
     (653.,362.,14.),(673.,294.,11.)]):
  s=np.linspace(-hw,hw,75)
  h=y+sag*(s/hw)**2
  edge=np.c_[s,h]
  for ink,u,v,d,e in [('Gunmetal',-4.3,-3.2,-37.,-9.),('Steel',-3.2,-2.1,-9.,-6.5),
                      ('Bright',-2.1,2.,-6.5,-6.5),('Steel',2.,4.,-6.5,-8.7),
                      ('Gunmetal',4.,3.9,-8.7,-36.)]:
   f.strip(ink,edge+[0,u],edge+[0,v],d,e,3)
  f.seam('Bead',edge+[0.,1.45],.83,-6.,8.,5)
 f.fill('Well',aperture,-75.,1.4,11,0.,14.)
 # Radiator cores behind the horizontal planks.
 for j in np.arange(264,535,7 if b.detail>1 else 12):
  x=min(555.,327.+(535.-j)*1.51)
  f.seam('Shadow',[(-x,j),(x,j)],1.55,-65.,39.,5)
 # Satin finish on the rolled lower flange behind the radar.
 c=np.array([[-685.,297.],[-565.,267.],[-370.,247.],[-106.,236.],[0.,221.],[106.,236.],[370.,247.],[565.,267.],[685.,297.]])
 rim=spline(c,10.,False)
 f.strip('Shadow',rim,rim+[0.,12.],-4.,-78.,10)
 # Dark lower screen and folded floor close the brightly lit return.
 arch=np.linspace(-1.,1.,101)
 s=664.*arch
 h=236.+42.*arch**2+13.*arch**8
 skirt=p.offset(s,h,-12.)
 b.sheet('Well',np.stack([skirt,skirt+P(19.,7.,0.),skirt+P(21.,41.,0.),skirt+P(54.,153.,0.)]),[-1,0,0])
 # Lower radar, central camera, two concealed parking sensors.
 radar=rect(0.,270.,187.,81.,6.)
 f.fill('Gloss',radar,-3.6,.91,5,4.,11.)
 f.seam('Shadow',radar,3.18,-2.31,12.)
 f.fill('Gunmetal',rect(0.,570.,72.,28.,7.),-6.,1.5,5,0.,9.)
 f.fill('Gloss',squircle(0.,568.,20.,19.,25),-3.6,1.,6,0.)
 f.art('crest',0.,665.,238.,164.,3.3,24)
 # Separate carbon front blade and a turn-up behind the outer inlet.
 t=np.linspace(-1.,1.,159);q=abs(t)
 c=P(16.+164.*q*q+157.*q**6+111.*q**29,159.+25.*q**5-8.*q**12,920.*t)
 mid=p.sample(t*p.max,170.)
 lip=np.stack([mid+[21.,10.,0.],mid-[.5,1.,0.],c+[29.,9.,0.],c+[4.,3.,0.],c,c+[7.,-7.,0.],c+[32.,-9.,0.],mid+[59.,-15.,0.]])
 b.sheet('Carbon edge',lip,[-.7,1,0])
 b.tube('Gloss',c+[2.,0.,0.],2.6,7)
 for sg in [-1.,1.]:
  m=p.side(sg)
  lamp(b,p,sg)
  m.fill('Gloss',rect(338.,403.,51.,44.,9.),-15.,2.,4)
  m.seam('Gunmetal',squircle(338.,403.,28.,27.,22),4.5,-8.)
  m.fill('Rubber',squircle(338.,403.,20.,19.,22),-9.,1.5,5)
  # Side intake with an extended shoulder and vanes in shadow.
  air=spline([(515,555),(602,558),(683,557),(759,555),(837,550),(911,539),
   (948,521),(982,490),(1027,422),(1079,353),(1121,294),(1129,272),(1109,263),
   (1065,274),(1004,302),(943,356),(885,423),(841,489),(802,516),
   (772,524),(694,536),(600,545)])
  p.pocket(air,102.,sg,'Shadow','Well',.876,[-.72,.051,.68*sg],'front brake duct')
  seal(b,p,air,['Paint','Shadow','Gloss'],[(-1.9,-.7),(.76,1.4),(1.6,.31),(3.3,-4.)],sg)
  for j in range(3):
   v=open_cv([(893+j*47,487-j*67),(970+j*39,488-j*67),(1000+j*36,504-j*67)],16.)
   m.strip('Gloss',v,v+[33.,-19.],-21.,-52.,5)
   m.seam('Gunmetal',v,2.61,-19.,9.)
  m.seam('Shadow',squircle(757.,433.,21.,23.,24),1.9,1.6,5.)
  m.seam('Paint',squircle(757.,433.,17.,19.,24),1.,1.24,6.)
  m.seam('Shadow',spline([(0,693),(222,692),(399,687),(475,678),(559,707)],10.,False),1.62,1.4,11.)
  m.seam('Shadow',open_cv([(872.,778.),(995.,812.),(p.max,874.)],28.),1.65,1.36,11.)
  seamtop(b,0,788.,1033.,sg,b.wind[0]+3.,.833)

def upper(b):
 for sg in [-1.,1.]:
  # Sculpted return below each door with a carbon edge disappearing
  # behind the rear wheel. The side crease follows the lower swage.
  s=flank(b,sg)
  x=np.linspace(1351.,3204.,103)
  u=(x-x[0])/(x[-1]-x[0])
  y=b.rock(x)+64.+54.*u**2
  a=b.wall(x,y,sg,2.2)
  r=b.rock(x)+8.
  v=b.wall(x,r,sg,22.)
  z=v+P(0.,-11.,sg*11.)
  b.sheet('Carbon edge',np.stack([a,v,z,z-P(0.,7.,sg*94.)]),[0,0,sg])
  b.tube('Gloss',a,2.82,6)
  b.tube('Gunmetal',z,2.37,6)
  m=hood(b,sg)
  vent=cv([(766,254),(808,239),(1024,258),(1276,295),(1301,312),
    (1294,345),(1255,354),(1057,335),(801,303)],21.)
  m.fill('Well',vent,1.1,.3,8,1.,12.)
  m.seam('Gloss',vent,3.,1.82,7.)
  m.seam('Paint',vent,1.6,4.22,7.)
  for i in np.linspace(806.,1268.,24):
   x=(i-806.)/462.
   v=272.+54.*x
   m.seam('Gunmetal',[(i+4.,v-21.),(i-7.,v+19.)],1.6,3.1,8.)
  m.seam('Gloss',[(775.,268.),(859.,262.),(1130.,292.),(1292.,319.)],3.2,4.,15.,6)
def side_vent(b,f,sg):
 from gills import cut
 aperture=cv([(1381.,698.),(1402.,717.),(1511.,730.),(1665.,739.),(1671.,616.),
  (1668.,522.),(1642.,506.),(1561.,507.),(1474.,579.),(1403.,665.)],11.6)
 cut(b,sg,aperture,55.,'sculpted front wing outlet','Gunmetal',.905)
 f.seam('Paint',aperture,2.5,1.12,9.)
 f.seam('Gloss',aperture,1.44,-1.86,9.)
 f.seam('Gloss',open_cv([(1427.,630.),(1512.,543.),(1572.,512.),(1666.,522.)],15.),4.5,-6.)
 # Flush bright insert over a black floating strake.
 blade=cv([(1314.,641.),(1337.,636.),(1642.,644.),(1668.,653.),(1650.,665.),
   (1391.,655.),(1322.,650.)],6.)
 f.plaque('Steel',blade,14.,1.,3.,'Gloss')
 f.fill('Bright',blade,16.,1.,4)
 f.seam('Light',[(1314.,644.),(1420.,648.),(1664.,658.)],1.33,17.,13.)
 f.seam('Shadow',[(1634.,735.),(1730.,742.),(1841.,751.)],1.21,1.52,9.)
def taillamp(b,p,sg):
 m=p.side(sg)
 # Distinct outer light and the movable inner rail on the tailgate.
 u=np.float64([271,316,366,402,450,508,557,650,803,924,992,1045,1092])
 h=np.float64([893,891,886,875,847,815,799,800,806,815,818,820,823])
 w=np.float64([14,14,15,17,21,27,31,30,27,21,15,9,1.1])
 s=np.linspace(u[0],u[-1],128)
 y=CubicSpline(u,h)(s);r=CubicSpline(u,w)(s)
 rail=np.r_[np.c_[s,y+r],np.c_[s[::-1],(y-r)[::-1]]]
 p.pocket(rail,38.,sg,'Gloss','Well',.982,label='tail light surround')
 m.seam('Shadow',np.r_[rail,rail[:1]],2.1,.8,9.)
 v=np.linspace(-1.,1.,11)[:,None]
 b.sheet('Gunmetal',m.pts(P(s,y+v*r),-3.1+5.1*(1-v**2)),[1,0,sg*.58])
 b.sheet('Clear',m.pts(P(s,y+v*r),5.6+7.2*(1-v**2)),[1,0,sg*.58])
 # Curved diffuser, upper stop strip, reverse and fine reflector prisms.
 wave=np.c_[s,y]
 m.seam('Gloss',wave,8.51,-1.34,9.,9)
 i=s<1018.
 b.tube('Lens',m.pts(wave[i],4.3),np.minimum(5.25,r[i]*.36),9,axis=[0,1,0])
 m.seam('Light',wave[i]+[0.,2.3],2.15,9.52,7.,5)
 i=(s>=560.)&(s<=930.)
 m.seam('Brake',np.c_[s[i],y[i]+r[i]*.558],3.56,4.31,9.,6)
 i=(s>=581.)&(s<=757.)
 m.seam('Reverse',np.c_[s[i],y[i]-r[i]*.51],3.67,5.,7.,6)
 for k in range(45,len(s)-6,1 if b.detail==2 else 2):
  a=s[k];t=y[k];e=r[k]
  m.seam('Steel',[(a-3,t-.86*e),(a+2,t-.21*e)],.76,4.16,5.,4)
 wire(b,False,m.pts(P(624.,807.),16.),.117*sg)
 m.seam('Gloss',[(550.,763.),(559.,828.)],3.64,7.2,9.)
 m.seam('Shadow',spline([(0,804),(271,804),(404,796),(502,779),(552,771)],12.,False),1.88,1.54,8.)
 m.seam('Shadow',open_cv([(557.,829.),(567.,879.),(591.,957.),(603.,1025.),(550.,1136.)],15.),1.93,1.36,9.)
 m.seam('Shadow',[(1092.,824.),(1206.,842.),(1234.,865.)],1.74,1.42,10.)
def back(b):
 import shapely
 from upper import region
 p=b.press[1];f=p.field
 # Centre segment ends at the two fine dark interruptions to the arc.
 mid=np.linspace(-290.,290.,73)
 strip=893.-2.31*(mid/290.)**2
 center=np.c_[mid,strip]
 f.seam('Gloss',center,13.42,1.88,9.,12)
 f.strip('Brake',center-[0.,4.],center+[0.,4.],14.24,14.24,6)
 f.seam('Clear',center,6.84,9.04,7.,8)
 f.seam('Steel',center+[0.,6.3],1.31,14.8,9.)
 f.art('crest',0.,844.,201.,133.,3.,29)
 f.art('lettering',0.,776.,508.,45.,2.85,34)
 # Numeral panel just below the overhang.
 pocket=cv([(-415.,557.),(-306.,422.),(-280.,406.),(-245.,404.),(245.,404.),
            (284.,406.),(307.,422.),(415.,557.)],17.)
 pocket[:,1]+=12.
 p.pocket(pocket,45.,wall='Paint',base='Paint',taper=.928,axis=[1.,0.,0.],label='registration panel')
 numberplate(p,0.,484.,521.,119.,-13.,False,'Gloss')
 b.ball('Gloss',p.offset(0.,548.,-9.),[41.,20.,54.],19,11)
 for a in (-166.,166.):
  b.box('Plate lamp',p.offset(a,548.,-12.),[24.,10.,44.],3.1)
 curve=[(0.,376.),(231.,376.),(295.,391.),(361.,446.),(443.,493.),(541.,523.),
  (684.,546.),(737.,535.),(784.,509.),(847.,446.),(953.,337.),(1077.,239.),(1184.,212.)]
 edge=spline([(-a,c)for a,c in curve[:0:-1]]+curve,9.,False)
 cut=shapely.Polygon(np.vstack([edge,[1190.,158.],[-1190.,158.]]))
 for sg in (-1.,1.):
  for x0,y0 in [(550.,381.),(695.,377.)]:
   cut=cut-shapely.Polygon(squircle(x0,y0,116. if x0<600 else 141.,91.,49,.974,-.012)*[sg,1.])
 region(b,'Gloss',cut,lambda s,h:p.offset(s,h,7.),p.normal,step=21 if b.detail==1 else 14)
 v=np.linspace(0.,1.,10)[:,None]
 wid=17.+32.*soften((abs(edge[:,0])-302.)/259.)
 q=edge[:,1]-v*wid
 d=9.+np.sin(v*pi)*10.+v*8.
 blade=p.offset(edge[:,0],q,d)
 b.sheet('Gloss',blade,[1,0,0]);b.tube('Gunmetal',blade[0],2.3,6)
 b.tube('Steel',blade[-1],1.68,6)
 # Diffuser floor tapers in plan and turns under the valance.
 z=np.linspace(-1.,1.,99)
 q=np.array([[112.,260.,872.],[82.,223.,886.],[74.,210.,905.],[85.,185.,907.],[117.,166.,898.],
             [353.,145.,767.],[483.,153.,699.]])
 floor=np.stack([P(b.L-x-156.*z*z-99*z**10,y+21.*z**8,z*w)for x,y,w in q])
 from tubs import tray
 floor=tray(b,floor,1)
 b.sheet('Gloss',floor,[1,-.22,0])
 for k,sg in [(0,-1.),(-1,1.)]:
  end=floor[:,k];inner=end-P(0.,0.,sg*121.)
  b.sheet('Rubber',np.stack([end,inner]),[0,-1,0])
  m=p.side(sg)
  taillamp(b,p,sg)
  # Deep, screened air exit behind the wheel. Two separate sensors.
  air=spline([(941,556),(959,578),(999,584),(1036,583),(1072,579),
   (1101,554),(1122,520),(1130,478),(1133,438),(1117,425),(1093,428),
   (1064,452),(1032,479),(1004,506),(971,532)])
  p.pocket(air,66.,sg,'Gloss','Well',.9,[.631,.035,.775*sg],'rear quarter outlet')
  seal(b,p,air,['Paint','Shadow','Gloss'],[(-3.,-.8),(-.31,.4),(2.,-.61),(4.,-5.7)],sg)
  crosshatch(m,(air-[1045.,511.])*.94+[1045.,511.],7.8 if b.detail==2 else 10.3,.88,-10.,1.14,'Gloss')
  m.seam('Paint',open_cv([(804,591),(976,597),(1054,595),(1102,570),(1128,506)],18.),2.25,1.15,9.)
  for a,k,z in [(619,575,3.),(861,476,19.),(266,351,12.)]:
   m.seam('Shadow',squircle(a,k,23.,24.,24),2.87,z)
   m.fill('Gunmetal',squircle(a,k,16.,17.,24),z+.58,.76,4,0.,6.)
  # Prismatic reflector, crown above the exhausts.
  patch=cv([(627.,464.),(755.,457.),(766.,459.),(743.,480.),(730.,489.),(618.,492.)],6.)
  m.fill('Reflector',patch,15.,2.3,7,3.,8.)
  m.seam('Gloss',patch,3.,18.,9.)
  m.fill('Garnet cover',patch,19.,1.43,5,1.,7.)
  for j in np.arange(626,753,3 if b.detail>1 else 5):
   m.seam('Garnet cover',[(j,462.),(j,487.-.38*max(j-707,0))],.82,19.81,6.,4)
  for a,k in [(549.,381.),(691.,383.)]:
   outlet(p,a,k,116. if a<600. else 133.,99.,sg,'Bright',136.,-.012,.974)
   frame=squircle(a,k,121.,103.,49,.974,-.012)
   m.seam('Gloss',frame,6.3,6.,8.)
   tip=p.offset(a*sg,k,2.)
   b.rig['jets'].append([*((tip-b.origins['Shell'])[[2,1,0]]*.001),.084*sg,-.046,.995,.041])
  # Blanked mesh between each exhaust pair and the centre exit.
  for j in range(6):
   y=336.+9.*j
   x=414.+j%2*5.2
   for k in range(7):
    m.fill('Well',squircle(x+k*10.,y,5.,5.,6),9.2,.3,2,0.,7.)
  lip=spline([(369.,296.),(485.,300.),(667.,302.),(819.,318.),(861.,324.)],12.,False)
  m.seam('Gloss',lip,9.5,13.,12.)
  m.seam('Gunmetal',lip+[0,6.2],1.81,19.,13.)
  # Lower central tunnel with two lifting strakes.
  if sg>0:
   ch=np.linspace(-1.,1.,92)
   t=np.linspace(0.,1.,16)[:,None]
   spread=390.+20.*t
   a=P(4430.-16.*ch*ch-19.*t,302.-134.*t-24.*ch**12,spread*ch)
   b.sheet('Rubber',a,[1,0,0])
   b.tube('Gloss',a[0],5.6,7)
   b.tube('Gloss',a[-1],6.9,7)
   for j in [0,-1]:
    u=np.linspace(0.,1.,9)[:,None,None]
    b.sheet('Gloss',a[:,j]+u*np.array([-172.,6.,10.*np.sign(j+.5)]),[0,0,1])
    b.tube('Gloss',a[:,j],10.,9)
  for x0 in (422.,563.,706.):
   b.box('Gloss',P(b.L-255,177.,x0*sg),[345.,81.,10.],4.,rot(2,.063))

def forged(q):
 from alloys import spoke,casting,cup
 z=q.lip;R=q.R;C=q.c
 casting(q,'Gloss',[0.,41.,59.,73.,90.],[C-2.,C+.6,C-1.,C-1.6,C-6.],pi/5.,lip=13.)
 # Paired spokes are machined only on the outer bevel. The inside
 # of each spoke and the points around the bolt seats stay graphite.
 q.ring('Steel',[(z-.1,R-8.),(z+.4,R-6.),(z+.4,R-4.),(z-.6,R-3.)])
 q.ring('Gloss',[(z-58.,R-18.),(z-17.,R-18.),(z-13.,R-13.),(z-8.,R-10.)],inside=True)
 for a in np.arange(5)*.4*pi:
  t=np.array([43.,51.,66.,92.,142.,188.,219.,244.,R-9.])
  r=np.array([10.5,12.,12.,11.,11.,11.,10.7,11.2,11.9])
  depth=np.array([C+5.,C+7.5,C+9.,C+11.,C+12.,z-3.,z-2.,z-2.,z-2.])
  for side in [-1.,1.]:
   c=np.array([.495,.417,.308,.235,.17,.136,.12,.119,.127])*side
   spoke(q,a,t,r,depth,c,31.,'Gloss',edge='Gunmetal',channel=-.225)
   path=q.face(depth+1.31,t,a+c-side*r*.537/t)
   q.b.tube('Steel',path,1.43,5)
   phi=c+side*r*.66/t
   # Straight, slim bevel each side, carried round the curved rim.
   pts=path.copy()
   for j in range(len(t)):pts[j]=q.face(depth[j]+1.19,t[j],a+phi[j])
   q.b.tube('Bright',pts,2.62,7)
   arc=np.linspace(phi[-1],.62831853*side,22)
   q.b.tube('Bright',np.stack([q.face(z+.75,R-9.5,a+u)for u in arc]),2.55,7)
  q.pin('Steel',a+pi/5.,q.pcd,C+3.,7.1,16.,6)
 cup(q,C+8.1,'Gloss',66.)
def panels(b):
 front(b)
 upper(b)
 back(b)
def build(path,detail=2):
 from body import Body
 from finish import dress
 from glb import export
 b=Body(13,detail,revision=6)
 setup(b)
 b.panels();b.cabin();dress(b)
 export(b,path)
if __name__=='__main__':
 import sys
 build(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 2)
