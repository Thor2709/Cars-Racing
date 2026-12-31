"""V70 R P2. 2004 right-hand drive automatic in Magic Blue.
A drawing from the checked early-estate photographs, not a scanned shell.
"""
from estate_body import *
from pathlib import Path
from panels import wire
spec=dict(id=15,name='V70 R',title='2004 Volvo V70 R AWD',paint='Magic Blue',colour='101f39',
 dimensions=[4709,1803,1452,2756,939,1557,1542],tyres=[235,40,18,235,40,18],discs=[330,330])
class P2(Estate):
 # (side station, height on the side, centre height, centre shift)
 # The front stops just above the lights. The tail lamps and the rear
 # screen span the tailgate, ending below the separate roof extension.
 profile=[
  (466,690,690,-396),(522,713,725,-370),(665,741,766,-310),
  (887,789,820,-247),(1120,833,860,-195),(1310,862,898,-152),
  (1415,903,913,-121),(1600,1010,1033,-132),(1825,1144,1171,-124),
  (2020,1254,1281,-114),(2160,1310,1347,-104),(2335,1344,1381,-82),
  (2530,1357,1409,-63),(2780,1367,1423,-50),(3060,1376,1434,-34),
  (3380,1385,1445,-14),(3740,1390,1451,1),(3980,1391,1452,17),
  (4265,1393,1449,39),(4395,1395,1440,42),(4440,1399,1428,44),
  (4460,1410,1410,47)]
 floorline=[(466,154),(622,147),(945,151),(1297,148),(1431,145),(3140,153),(3375,161),(3716,185),(4075,254),(4460,282)]
 arch=[355.,356.];arch_lift=[8.,11.]
 # The front end width is the unwrapped transverse ruler used to trace
 # the lamps. The actual edge rolls around the wing in depth and width.
 end_width=(840.,834.)
 return_shape=[(.322,.184,12),(.22,.20,10)]
 end_curve=[fit([(154,64),(171,40),(198,33),(246,45),(300,30),(328,17),(403,15),(467,20),(492,26),(515,39),(645,61),(690,70)]),
  fit([(282,4600),(303,4632),(333,4659),(410,4690),(430,4697),(550,4704),(614,4709),(650,4681),(693,4654),(854,4642),(965,4629),(1020,4618),(1150,4589),(1325,4534),(1371,4518),(1410,4507)])]
 # The waist broadens quickly beneath the side glass. Preserve the crease
 # just behind the front wing and the slight barrel of the doors.
 section=fit([(24,781),(138,801),(204,831),(254,841),(315,856),(400,869),(525,880),(661,884),(765,879),(819,872),(851,861),(870,844),(882,816),(893,795),(948,781),(1080,745),(1230,694),(1350,644),(1425,606),(1510,567)])
 waist=fit([(466,-47),(775,-20),(1260,-3),(1570,7),(1990,23),(2625,52),(3260,77),(3935,104),(4460,116)])
 inset=fit([(466,-24),(700,-11),(949,0),(1270,-3),(1500,0),(2490,1),(3120,1),(3716,0),(4132,-13),(4460,-37)])
 def breadth(self,x,h):
  x,h=np.broadcast_arrays(x,h)
  ch=h-self.waist(x)*soften((h-264.)/575.)
  w=self.section(ch)+self.inset(x)*(1.-.58*soften((h-682.)/300.))
  for j,c in enumerate(self.axles):
   r=np.hypot(x-c,np.maximum(h-self.rad[j],0.))
   w+=(18.+16.*(1.-soften((h-255.)/300.)))*np.exp(-((r-self.arch[j])/60.)**2)
  w-=soften((x-744.)/-270.)*43.*soften((h-411.)/265.)
  w-=soften((ch-910.)/400.)*(20.-15.*soften((x-2100.)/440.))
  w-=soften((x-3970.)/360.)*(15.*soften((ch-865.)/246.)+55.*soften((420.-h)/170.))
  w-=soften((x-3970.)/440.)*(32.*np.exp(-((h-1051.)/99.)**2)+12.*np.exp(-((h-1260.)/108.)**2))
  return w
 def __init__(self,detail=1):
  super().__init__(spec,detail)
  from transfer import prepare
  prepare(self)
  self.rig.update(neon=[],markers=[],gaze=[0,1,1,1])
  # Transparent side apertures, including the short vertical B post
  # and the long flat load-space pane. Both ends have individual seals.
  self.openings=[
   rounded([(1551,921),(1569,948),(1684,1026),(1865,1129),(2012,1203),(2140,1257),(2232,1282),(2390,1303),(2607,1327),(2506,942),(2486,935),(1755,916),(1555,909)],19),
   rounded([(2703,1330),(2860,1338),(3160,1344),(3330,1344),(3359,1196),(3376,1054),(3354,973),(3349,966),(2640,945),(2638,992),(2668,1188)],19),
   rounded([(3421,1340),(3710,1346),(4168,1352),(4327,1345),(4369,1193),(4386,1053),(4382,1018),(4361,1007),(3524,977)],24)]
  self.screens=[rounded([(1430,-669),(1443,-672),(1839,-671),(2047,-660),(2116,-647),(2138,-599),(2141,-372),(2142,0),(2141,372),(2138,599),(2116,647),(2047,660),(1839,671),(1443,672),(1430,669),(1421,421),(1418,0),(1421,-421)],18)]
 def emblem(self,d,tag,z,y,w,h,dep):
  u,v=uvgrid(24,9)
  g=d.map(z+w*(u-.5),y+h*(v-.5),dep)
  self.art(tag,g,d.axis)
 def rooftrim(self,d):
  # Hood turn-down, washer jets and screen scuttle.
  for s in (-1,1):
   d.line('Shadow',[(466,s*671),(618,s*631),(839,s*605),(1184,s*582),(1326,s*566),(1394,s*577)],2.36,.8,6,smooth=True)
   p=d.pos([1241,s*278],2.)
   self.ball('Rubber',p,[26,9,16],12,6,pow=.73)
   d.line('Gloss',[(2178,s*605),(2640,s*609),(3340,s*604),(4180,s*592),(4448,s*603)],4.3,1.5,7)
   # Low longitudinal roof rails on 003527. The second car is unrailed.
   self.part='Fittings';self.origins[self.part]=self.origins['Shell']
   pts=np.array([[2253,1],[2283,24],[2343,48],[2440,50],[2890,51],[3330,49],[3995,45],[4090,44],[4138,25],[4196,1.]])
   xx=np.linspace(2253,4196,85)
   y=fit(pts)(xx)
   path=d.map(xx,s*609)+P(0,y,0)
   self.tube('Gloss',path,12,10,axis=[0,0,1])
   for station in (2312,3335,4121):
    p=d.pos([station,s*609])
    self.ball('Gloss',p+P(0,16,0),[98,52,46],14,7,pow=.66)
   self.part='Shell'
  d.line('Shadow',[(1375,-597),(1376,0),(1375,597)],2.2,1.)
  d.solid('Rubber',rounded([(1380,-590),(1380,590),(1414,639),(1416,-639)],8),1.,-3.)
  for u in (-1.,1.):
   d.line('Gloss',[(1442,381*u),(1459,314*u),(1463,94*u),(1491,-154*u)],5.,11.,8,smooth=True)
   d.line('Rubber',[(1471,286*u),(1496,-4*u),(1503,-336*u)],4.,8.,6,smooth=True)
 def sidecuts(self,s,holes):
  if s==1:holes['fuel']=panel(4019,713,4225,887,23.)
 def sidetrim(self,s,d,holes):
  if 'fuel'in holes:
   a=holes['fuel'];d.fill('Shadow',a,-3.5);d.fill('Paint',a.buffer(-3.8),.4)
   d.outline('Rubber',a,1.28)
  # Front edge, door shuts, rear aperture and rocker.
  cuts=[
   [(1376,185),(1363,259),(1351,458),(1359,720),(1384,832),(1422,888),(1528,976),(1816,1141),(2025,1246),(2147,1292),(2365,1325),(2653,1343)],
   [(2653,1343),(2597,1077),(2559,937),(2548,704),(2545,439),(2556,203)],
   [(3377,1356),(3447,1110),(3464,957),(3481,859),(3454,744),(3365,611),(3310,465),(3301,242),(3277,207)],
   [(1381,189),(1640,190),(2534,203),(3296,207)]]
  for row in cuts:d.line('Shadow',row,2.05,.09,6,smooth=True)
  # Recess and bridge handles follow the actual local curvature.
  for x,y in [(2407,824),(3317,866)]:
   basin=rounded([(x-101,y-28),(x-88,y+31),(x-63,y+45),(x+93,y+46),(x+94,y+7),(x+73,y-33),(x-87,y-44)],26)
   d.outline('Shadow',basin,2.1,1.2)
   d.fill('Gloss',basin.buffer(-9),2.)
   d.solid('Paint',rounded([(x-77,y+8),(x-45,y-2),(x+61,y+3),(x+77,y+27),(x+72,y+34),(x-75,y+33)],10),17.,1.9,2.7)
  # Early car protection strips and repeater behind the front wheel.
  band=rounded([(1355,509),(1394,475),(3370,555),(3387,614),(1367,535)],17)
  d.solid('Paint',band,7.,-1.,1.15)
  d.outline('Shadow',band,1.82,1.)
  d.solid('Clear',panel(1374,494,1455,524,11),12.,5.,2.1)
  d.fill('Amber',panel(1391,502,1430,516,3.),9.)
  for spot in [rounded([(466,465),(528,462),(542,485),(540,515),(466,515)],9),
   rounded([(4137,586),(4162,537),(4460,552),(4460,610)],10)]:
   d.solid('Paint',spot,6.,-1.,1.)
   d.outline('Shadow',spot,1.73)
  d.line('Gloss',[(1297,234),(1716,236),(2501,241),(3327,255)],4.,1.)
  d.line('Paint',[(1335,180),(1644,177),(2588,184),(3328,194)],13.,4.)
  self.mirror(s,d)
 def mirror(self,s,d):
  p=d.pos([1701,966])
  a=rounded([(1556,908),(1579,952),(1767,1066),(1807,907)],9)
  d.solid('Rubber',a,11.,-14.)
  self.part='Mirrors';self.origins[self.part]=self.origins['Shell']
  o=p+P(9,17,s*145)
  self.ball('Gloss',p+P(-12,-11,s*60),[165,61,154],18,9,pow=.65)
  self.ball('Paint',o,[139,106,194],28,15,pow=.64)
  self.ball('Gloss',o+P(5,-34,0),[130,50,193],25,10,pow=.68)
  self.ball('Rubber',o+P(54,-2,0),[34,104,182],26,12,pow=.62)
  self.ball('Silvered',o+P(68,1.,0),[11,86,163],28,14,pow=.62)
  self.part='Shell'
 def front(self):
  d=self.ends[0]
  grille=rounded([(-309,591),(-296,611),(-251,616),(251,616),(296,611),(309,591),(283,501),(265,476),(207,472),(-207,472),(-265,476),(-283,501)],19)
  cooler=rounded([(-369,322),(-308,194),(-260,177),(260,177),(308,194),(369,322)],26)
  lens=rounded([(380,529),(389,564),(409,603),(436,646),(453,666),(686,668),(768,665),(801,660),(811,617),(800,554),(785,544),(608,530),(409,528)],16)
  intk=rounded([(388,196),(384,210),(433,310),(777,315),(738,251),(695,215),(638,200),(530,194)],19)
  holes=dict(grille=grille,cooler=cooler)
  for s in (-1,1):
   holes['lamp'+str(s)]=symmetry(lens,s)
   holes['inlet'+str(s)]=symmetry(intk,s)
  d.shell(self.endplate(0),holes,17.)
  for shape,dep,mat in [(grille,42.,'Bright'),(cooler,87.,'Paint')]:
   d.fill('Well',shape,-dep,16.)
   d.border('Paint',shape,0.,-dep)
   d.outline(mat,shape,4.9,1.,9)
   if shape is grille:
    d.outline('Bright',shape.buffer(-7),4.55,1.8,8)
    d.outline('Gloss',shape.buffer(-13),2.5,-7.,6)
  # Horizontal and vertical webs. Clip every rib to the actual aperture.
  for x in np.arange(-255.,256.,34.):
   p=grille.buffer(-11).intersection(shapely.LineString([(x,410),(x,630)]))
   d.line('Gloss',p.coords,1.84,-12.,6)
  for y in [500.,530.,560.,590.]:
   p=grille.buffer(-10.).intersection(shapely.LineString([(-345,y),(345,y)]))
   d.line('Gloss',p.coords,2.74,-12.,6)
  for y in np.arange(213.,295.,8.):
   p=cooler.buffer(-16.).intersection(shapely.LineString([(-377,y),(377,y)]))
   if not p.is_empty:d.line('Steel',p.coords,1.48,-71.,4)
  d.line('Gloss',[[-320,250],[320,250]],7.,-32.,8)
  d.line('Shadow',[[-292,193],[0,183],[292,193]],5.8,-4.,9,smooth=True)
  d.line('Silvered',[[131,478],[-131,610]],7.4,1.,10)
  d.line('Alloy',[[131,474],[-131,606]],2.,8.3,6)
  d.solid('Gloss',panel(-34,510,34,579,8),11.,-5.,1.7)
  p=d.pos([0.,545.],11.)
  for j,(radius,material) in enumerate([(31.,'Bright'),(27.,'Gloss'),(21.,'Satin'),(18.,'Gloss')]):
   self.rod(material,p+P(-j*2,0,0),p+P(-j*2-2.13,0,0),radius,36)
  d.solid('Cobalt',panel(-28,535,28,555,2),22.,7.,.81,8)
  self.emblem(d,'hub',0.,545.,62.,62.,23.1)
  d.solid('Gloss',panel(-243.,497.,-190.,531.,6.),-4.,-16.)
  self.emblem(d,'mBadge',-216.,514.,51.,31.,-3.)
  self.plate(d,False)
  for s in (-1,1):
   light=holes['lamp'+str(s)]
   self.headlamp(d,light,s)
   a=holes['inlet'+str(s)]
   d.border('Paint',a,0.,-42.)
   d.fill('Well',a,-42.,14.)
   d.outline('Paint',a,4.7,-1.)
   for y in (226,253,282):
    p=a.buffer(-3.).intersection(shapely.LineString([(-889,y),(889,y)]))
    for seg in shapely.get_parts(p.difference(shapely.Point(s*621.,259.).buffer(55.))):
     if seg.length>2:d.line('Gloss',seg.coords,4.8,-26.,6)
   f=d.pos([621*s,259],-18.)
   for m,base,end,r in [('Gloss',17.,-2.,49.),('Bead',-2.,-4.,41.),('Fog lamp',-4.,-6.,31.)]:
    self.rod(m,f+P(base,0,0),f+P(end,0,0),r,29)
   for rr in (32.,28.,21.,10.):
    self.lathe('Bead' if rr>27 else 'Satin',f,[-1.,0.,0.],[(6.,rr),(7.,rr),(7.,rr-1.5)],32)
   self.ball('Clear',f+P(-7.,0,0),[19.,75.,75.],24,12)
   strip=symmetry(rounded([(344,414),(351,461),(398,470),(675,470),(840,466),(840,421),(628,406),(361,404)],17),s)
   d.solid('Paint',strip,8.,.18,2.4)
   d.outline('Shadow',strip,1.64,2.)
   d.line('Paint',[(367*s,178),(626*s,193),(765*s,193),(840*s,181)],2.16,1.,7,smooth=True)
  d.outline('Gunmetal',panel(454,335,522,376,13),1.1)
  d.line('Shadow',[(-839,681),(-735,678),(-451,678),(0,689),(451,678),(735,678),(839,681)],2.47,1.,smooth=True)
 def headlamp(self,d,shape,s):
  # Blue-car photo 016. Main reflector has a high-aspect rectangular
  # perimeter, a round centre and vertical planar facets on its wings.
  d.border('Gloss',shape,1.,-65.)
  d.fill('Well',shape,-65.,12.)
  d.outline('Rubber',shape,4.36,1.44,9)
  d.outline('Bright',shape.buffer(-5.9),2.6,-3.9,8)
  d.outline('Alloy',shape.buffer(-10.8),2.4,-7.,7)
  centre=shape.buffer(-5.2)
  lens=Polygon(samples([s*468.,583.],53.,49.))
  second=rounded([(518,546),(531,538),(559,538),(576,531),(613,531),(626,540),(678,545),(685,557),(684,636),(674,646),(620,646),(608,656),(580,656),(566,649),(534,649),(515,637),(510,605)],12.)
  second=symmetry(second,s)
  amber=symmetry(rounded([(699,539),(698,658),(710,664),(762,664),(788,650),(803,612),(797,557),(776,548)],13),s)
  chrome=centre.difference(lens.union(second).union(amber))
  d.fill('Alloy',chrome,-11.,8.)
  d.border('Bright',centre,-5.,-12.)
  # A parabolic return split into radial strips with real relief, behind
  # the dipped bulb. The shield is separate from the silvered bowl.
  for k,(aperture,z,h) in enumerate([(lens,468.,583.),(second,597.,595.)]):
   d.outline('Bright',aperture,1.97,-9.3,7)
   a=trace(aperture,4.7 if self.detail<2 else 3.4)
   centre=np.array([s*z,h])
   for j,(lo,hi)in enumerate([(0.03,.325),(.325,.531),(.531,.741),(.741,.92),(.92,1.)]):
    r=np.linspace(lo,hi,4)[:,None]
    b=centre+(a[None,:,:]-centre)*r[...,None]
    depth=-51.+38.7*r*r+np.where(np.arange(len(a))%2==1,1.43,0)
    # The optical axis is forward, so no lateral displacement with depth.
    pos=d.pos(b)+P(-depth,0.,0.)
    self.sheet('Silvered'if j!=1 else 'Satin',pos,[-1.,0.,0.],loop=[1])
   for v in a[::2]:
    v0=centre+(v-centre)*np.linspace(.52,.985,5)[:,None]
    curve=d.pos(v0)+P(49.-38.*np.linspace(.52,.985,5)**2,0,0)
    if not k or abs(v[0]-s*597)>56:self.tube('Satin'if k else 'Gunmetal',curve,.53 if k else .35,4)
   p=d.pos(centre)+P(33.,0.,0.)
   self.lathe('Gunmetal',p,[-1.,0.,0.],[(-16.,4.),(-15.,20.),(8.,20.),(12.,18.),(11.,14.),(9.,13.)],28)
   self.lathe('Alloy',p,[-1,0,0],[(10.,18.),(11.,18.4),(13.,16.),(13.,12.)],32)
   self.rod('Full beam'if k else 'Lamp',p+P(-6,0,0),p+P(-14,0,0),12.8,24)
   self.rod('Steel',p+P(-14,0,0),p+P(-16,0,0),7.2,24)
   self.ball('Clear',p+P(-17.,0,0),[12.,30.,30.],25,12)
   if not k:wire(self,True,d.pos(centre,8.),s*.023)
  # Fluted indicator with a yellow bulb inside a chromed cup.
  d.solid('Silvered',amber,-29.,-46.)
  for w in (725,754,781):
   d.line('Gunmetal',[(w*s,556),(w*s,637)],2.6,-21.)
  p=d.pos([s*747,604.],-17.)
  self.ball('Amber',p,[22.,38.,36.],23,10)
  self.ball('Amber glass',p,[39.,56.,49.],22,12)
  for k in range(703,805,4):
   v=amber.intersection(shapely.LineString([(s*k,501),(s*k,679)]))
   if not v.is_empty and v.length>2:
    d.line('Clear',v.coords,2.2,-5.,6)
    d.line('Bead',v.coords,.49,-4.,4)
  d.line('Bead',[(s*691,540),(s*687,662)],3.8,-5.,6)
  d.fill('Clear',shape.buffer(-3.),1.91,9.)
  # Mechanical lamp wiper, joint, rubber lip, pivot and travel stop.
  d.line('Gloss',[(s*590,505),(s*567,517),(s*529,542),(s*499,539)],6.3,12.,10,smooth=True)
  d.line('Gunmetal',[(s*588,503),(s*571,513)],7.3,14.,10)
  d.line('Rubber',[(s*410,535),(s*505,539),(s*599,536)],4.52,8.,6)
  d.line('Gloss',[(s*416,539),(s*496,543),(s*585,539)],2.45,11.,6)
  d.solid('Gloss',symmetry(panel(611.,521.,627.,533.,4.),s),8.,-2.)
  p=d.pos([s*590,505],3.)
  self.rod('Shadow',p,p+P(-22.,3.,0.),10.7,16)
  self.rod('Gloss',p+P(-19.,3.,0.),p+P(-24.,3.,0.),8.,16)
 def plate(self,d,back):
  y=(774 if back else 381)
  dep=(-24. if back else 13.)
  d.solid('Shadow',panel(-266,y-60,266,y+60,8),dep-4.,dep-21.,2.3)
  d.solid('Plate yellow'if back else 'Ink',panel(-260,y-55,260,y+55,6),dep,dep-6.,1.)
  z=-238 if back else 238
  d.fill('Cobalt',panel(z-20,y-52,z+20,y+52,3),dep+1.)
  self.emblem(d,'back' if back else 'front',0.,y,517.,107.,dep+1.47)
  for s in (-1,1):
   pos=d.pos([s*139,y+43],dep+1.51)
   self.ball('Silvered',pos,[4,7,7],8,5)
 def rear(self):
  d=self.ends[1]
  screen=rounded([(-663,921),(-686,1069),(-671,1230),(-636,1393),(-586,1398),(586,1398),(636,1393),(671,1230),(686,1069),(663,921)],15)
  recess=rounded([(-398,868),(-372,686),(372,686),(398,868)],12)
  stack=rounded([(660,693),(652,814),(677,915),(688,979),(702,1047),(682,1238),(659,1378),(665,1397),(706,1376),(763,1304),(808,1068),(820,1001),(824,954),(816,697),(812,690)],9)
  skirt=rounded([(-660,346),(-612,331),(612,331),(660,346),(652,367),(-652,367)],6)
  holes=dict(glass=screen,tailgate=recess)
  for s in (-1,1):holes['cluster'+str(s)]=symmetry(stack,s)
  d.shell(self.endplate(1),holes,18.)
  d.glazing(screen,'Privacy',10.,8.)
  d.outline('Rubber',screen,2.3,-1.2)
  for i in range(12):
   h=968+i*31.
   d.line('Heater',[(-614,h),(614,h)],.74,-10.2,4,20.)
  # Tailgate number plate tub and a separate upper handle/lamp plinth.
  d.border('Paint',recess,0.,-48.)
  d.fill('Paint',recess,-48.)
  d.outline('Paint',recess,3.65,1.37)
  self.plate(d,True)
  self.emblem(d,'lettering',0.,901.,187.,24.,1.)
  self.emblem(d,'script',-558.,752.,151.,32.,1.)
  self.emblem(d,'mBadge',576.,763.,55.,32.,1.)
  self.emblem(d,'mark',565.,731.,81.,21.,1.)
  d.solid('Paint',panel(-391,858,391,890,11),14.,-12.,2.3)
  d.solid('Gloss',panel(-278,846,278,857,4),7.,-5.)
  for s in (-1,1):
   d.solid('Plate lamp',symmetry(panel(109,844,198,856,4),s),7.,-.4)
  # Lower lip, upper shut and pivot of the rear wiper.
  d.line('Shadow',[(-702,687),(-688,617),(-651,565),(-480,557),(0,554),(480,557),(651,565),(688,617),(702,687)],2.8,1.,7,smooth=True)
  d.solid('Gloss',rounded([(-750,525),(-734,582),(-664,578),(-638,550),(638,550),(664,578),(734,582),(750,525),(674,510),(-674,510)],11),6.,0.,1.)
  d.line('Rubber',[(0.,990.),(-28,958),(-239,952),(-440,951)],7.7,14.,8)
  d.line('Gloss',[(-198,956),(-485,957)],5.4,16.,6)
  p=d.pos([0.,990.],2.)
  self.rod('Gloss',p,p+P(24.,0,0),16.,18)
  for s in [-1,1]:
   sh=holes['cluster'+str(s)]
   d.fill('Oxblood',sh,-23.,12.)
   d.outline('Rubber',sh,3.8,.2)
   d.border('Gloss',sh,.1,-24.)
   # Vertical stack, reversing and turn sections are clear on the early R.
   for low,high,mat,cover in [(688,761,'Reverse','Clear'),(764,895,'Brake','Red glass'),(897,999,'Dual','Red glass'),(1006,1107,'Rear guides','Red glass'),(1109,1215,'Light','Clear'),(1218,1391,'Rear guides','Red glass')]:
    shape=sh.buffer(-3.).intersection(box(-837,low,837,high))
    if shape.area<2.:continue
    d.fill('Reflector' if cover=='Red glass' else 'Gunmetal',shape,-15.,13.)
    a,c,b,e=shape.bounds
    z=(a+b)*.5
    r=min((b-a)*.291,(e-c)*.397)
    t=Polygon(samples([z,(c+e)*.5],r,r))
    d.fill(mat,t,-6.,9.)
    d.outline('Lens' if cover=='Red glass' else 'Satin',t,2.6,-4.6)
    for u in np.arange(a+3.,b-2.,6.6):
     fg=shape.intersection(shapely.LineString([(u,c-10),(u,e+10)]))
     for seg in shapely.get_parts(fg):
      if seg.length>1.:d.line('Lens' if cover=='Red glass' else 'Bead',seg.coords,1.4,-2.9,5)
    d.fill(cover,shape,2.4,12.)
    d.outline('Red glass' if cover=='Red glass'else 'Clear',shape,1.81,3.,5)
    for y in np.arange(low+5,high-3,8.6 if self.detail<2 else 5.):
     g=shape.intersection(shapely.LineString([(-835,y),(835,y)]))
     if not g.is_empty and g.length>1:d.line('Oxblood' if cover=='Red glass' else 'Satin',g.coords,1.11,-1.9,4)
     if not g.is_empty and g.length>1:d.line(cover,g.coords,1.27,3.,4)
    # Reflective dividers between the fluted sections.
    edge=sh.intersection(shapely.LineString([(-835,low),(835,low)]))
    if not edge.is_empty:d.line('Gloss'if low==1006 else 'Lens',edge.coords,2.56 if low==1006 else 1.6,2.3,5)
   wire(self,False,d.pos([737*s,863],8.),s*.04)
   d.line('Shadow',[(s*674,688),(s*830,676)],1.57,.7)
   for z in [168,625]:
    p=d.pos([z*s,491.])
    self.rod('Shadow',p,p+P(5,0,0),12.4,18)
    self.rod('Paint',p+P(4,0,0),p+P(6,0,0),10.2,16)
   pad=symmetry(rounded([(82,344),(95,318),(465,323),(481,342),(478,356),(83,355)],9),s)
   d.solid('Gloss',pad,6.,1.,1.)
  d.line('Shadow',[(-825,414),(0,413),(825,414)],2.25,.6)
  # A projecting spoiler with a return surface and central stop strip.
  u,v=uvgrid(62,20)
  z=1264*(u-.5);k=v*pi*2.
  x=4518-53*(z/632)**2+107*np.cos(k)
  y=1427-25*(z/632)**2+18*np.sin(k)-12*np.cos(k)
  wing=P(x,y,z)
  self.sheet('Paint',wing,wing-wing[:-1].mean(0),loop=[0])
  for row in (0,-1):
   c=wing[:,row]
   self.sheet('Paint',np.stack([c,np.broadcast_to(c[:-1].mean(0),c.shape)]),[0,0,-1 if row==0 else 1])
  self.ball('Brake',[4626.,1412.,0.],[12.,18.,402.],27,10,pow=.45)
  for z in (-542.,-631.):
   p=P(4629,255,z);q=P(4306,268,z)
   self.lathe('Silvered',p,[-1,0,0],[(-2,39),(-2,41),(1,42),(66,41),(112,36),(244,36)],34)
   self.lathe('Well',p,[-1,0,0],[(-1,38.7),(90,37.),(91,.01)],28,inside=True)
   self.rod('Steel',p-P(222.,0,0),q,35.,24)
   self.light('jets',p,0.,-.048,1.,.044)
  self.ball('Steel',[4200,282,-546],[444,140,363],24,11,pow=.58)
  # Bumper return, drop the central deflector below the number plate.
  # The twin tips stay to the left of the ribbed central recess.
  z=np.linspace(-450.,671.,83)
  u=(z-110.)/561.
  y=246+36*u*u
  self.sheet('Paint',np.stack([P(4600.-43*u*u,282.,z),P(4593.-39*u*u,y,z),P(4505.,y-2.,z)]),[1,-1,0])
  for t in np.arange(-388,616,81.):
   yy=245+36*((t-110.)/560.)**2
   self.box('Well',[4438.,yy-10.,t],[216.,22.,7.],2.)
  self.box('Well',[4390.,273.,84.],[392.,87.,1127.],36.)
  for p in (-643.,-533.):
   self.rod('Well',[4452.,279.,p],[4519.,274.,p],47.,22)

 def interior(self):
  # Estate cabin and luggage floor. The right-hand position is from the
  # original dark car. None of the orange donor leather is transferred.
  self.box('Dash',[2759,366,0],[3170,110,1455],42)
  self.box('Well',[2340,505,0],[1245,171,229],41)
  self.box('Leather',[2455,659,0],[468,192,215],41)
  self.box('Suede',[3898,684,0],[1030,74,1265],24)
  self.box('Leather',[3296,737,0],[182,566,1377],66,rot(2,-.235),2)
  self.box('Leather',[3055,492,0],[491,129,1368],56)
  self.ball('Dash',[1521,773,0],[483,219,1566],29,13,pow=.55)
  self.ball('Dash',[1661,866,386],[271,111,478],20,9,pow=.76)
  for s in (-1,1):
   for x,z in [(2185,401),(3130,423)]:
    self.box('Leather',[x,463,z*s],[509,149,515],57,cuts=2)
    self.ball('Suede',[x,530,z*s],[417,85,343],19,10,pow=.53)
    p=P(x+191,795,z*s)
    self.ball('Leather',p,[198,680,514],24,15,rot(2,-.234),.55)
    self.ball('Suede',p+P(-76,15,0),[81,590,377],21,16,rot(2,-.234),.62)
    for sign in (-1,1):
     self.ball('Leather',p+P(-43,-50,sign*203),[194,517,133],19,11,rot(2,-.201),.64)
     self.rod('Steel',p+P(56,215,sign*65),p+P(105,437,sign*65),6.,10)
    self.ball('Leather',p+P(93,345,0),[145,201,258],23,10,pow=.57)
   self.box('Dash',[2443,687,718*s],[1749,408,84],28)
   self.box('Leather',[3763,678,698*s],[1207,542,119],36)
   self.box('Gloss',[2612,710,s*656],[1049,83,104],26)
  ctr=P(1925,845,377);normal=unit(P(1.,.364,0))
  self.rod('Gloss',ctr-201*normal,ctr,41.,17)
  _,e,f=normal_frame(normal)
  a=np.linspace(0.,pi*2.,73)
  self.tube('Leather',ctr+177.*(np.cos(a[:,None])*e+np.sin(a[:,None])*f),18.6,11,True,normal)
  for vec in [e,-e,-f]:self.rod('Leather',ctr,ctr+170*vec,22.,12)
  self.ball('Leather',ctr,[74,147,181],20,12,pow=.68)
  self.ball('Gloss',[2240,1219,0],[85,72,268],17,9,pow=.55)
  self.rod('Gloss',[2240,1238,0],[2122,1320,0],13.,8)
if __name__=='__main__':
 import argparse
 from glb import export
 opts=argparse.ArgumentParser()
 opts.add_argument('--master',action='store_true')
 opts.add_argument('--out',type=Path,default=root.parent/'dev'/'estate06'/'study'/'15.glb')
 args=opts.parse_args()
 car=P2(2 if args.master else 1).build()
 export(car,args.out)
 print(car.before_mm,'before calibration, millimetres',len(car.glass_mm),'panes')
