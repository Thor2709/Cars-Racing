"""V70 R P2. 2004 right-hand drive automatic in Magic Blue.
A drawing from the checked early-estate photographs, not a scanned shell.
"""
from estate_body import *
from pathlib import Path
from panels import wire
spec=dict(id=15,name='V70 R',title='2004 Volvo V70 R AWD',paint='Magic Blue',colour='101f39',
 dimensions=[4709,1803,1452,2756,939,1557,1542],tyres=[235,40,18,235,40,18],discs=[330,330])

class P2Side(Surface):
 # A 25 mm grid can land on either side of the shoulder radius. Use
 # extra rows on that roll so reflections follow the rising waist.
 def shell(self,outer,holes,step=25.):
  # The floor rises over the silencer. Continue the outer cladding
  # down to the lower lip, sharing the same surface and normals.
  area=outer.union(self.b.skirt)
  for name,hole in holes.items():
   if not area.contains(hole):raise ValueError((self.name,name,'out of panel'))
   area=area.difference(hole)
  scale=.72 if self.b.detail>1 else 1.
  y0,y1=area.bounds[1::2]
  rows=np.r_[np.arange(822.,y0-24.,-18.*scale)[::-1],np.arange(830.,1018.,8.*scale),
             np.arange(1020.,y1+32.,27.*scale)]
  region(self.b,'Paint',area,self.f,self.axis,cross=rows,step=.76*step*scale)

class P2(Estate):
 # (side station, height on the side, centre height, centre shift)
 # The front stops just above the lights. The tail lamps and the rear
 # screen span the tailgate, ending below the separate roof extension.
 profile=[
  (466,690,690,-396),(522,713,725,-370),(665,741,766,-310),
  (887,789,820,-247),(1120,833,864,-195),(1310,862,893,-155),
  # Turn up under the scuttle so the exposed glass has one continuous rake.
  (1376,885,901,-142),(1415,905,927,-139),(1600,1013,1045,-132),
  (1825,1146,1183,-122),(2020,1254,1288,-112),(2160,1310,1347,-104),
  (2335,1344,1381,-82),
  (2530,1357,1409,-63),(2780,1367,1423,-50),(3060,1376,1434,-34),
  (3380,1385,1445,-14),(3740,1390,1451,1),(3980,1391,1452,17),
  (4265,1393,1449,39),(4395,1395,1440,42),(4440,1399,1428,44),
  (4460,1410,1410,47)]
 tail_floor=[(4075,254),(4220,310),(4340,338),(4460,344)]
 skirt=Polygon([*tail_floor,(4460,282)])
 floorline=[(466,154),(622,147),(945,151),(1297,148),(1431,145),
            (3140,153),(3375,161),(3716,185),*tail_floor]
 arch=[355.,356.];arch_lift=[8.,11.]
 # The front end width is the unwrapped transverse ruler used to trace
 # the lamps. The actual edge rolls around the wing in depth and width.
 end_width=(840.,834.)
 return_shape=[(.322,.184,12),(.22,.20,10)]
 end_curve=[fit([(154,64),(171,40),(198,33),(246,45),(300,30),(328,17),(403,15),(467,20),(492,26),(515,39),(645,61),(690,70)]),
  fit([(225,4543),(252,4571),(282,4600),(303,4632),(333,4659),(410,4690),(430,4697),(550,4704),(614,4709),(650,4681),(693,4654),(854,4642),(965,4629),(1020,4618),(1150,4589),(1325,4534),(1371,4518),(1410,4507)])]
 # The waist broadens quickly beneath the side glass. Preserve the crease
 # just behind the front wing and the slight barrel of the doors.
 section=fit([(24,781),(138,801),(204,831),(254,841),(315,856),(400,869),(525,880),(661,884),(765,879),(819,872),(851,861),(870,844),(882,816),(893,795),(948,781),(1080,745),(1230,694),(1350,644),(1425,606),(1510,567)])
 waist=fit([(466,-47),(775,-20),(1260,-3),(1570,7),(1990,23),(2625,52),(3260,77),(3935,104),(4460,116)])
 inset=fit([(466,-24),(700,-11),(949,0),(1270,-3),(1500,0),(2490,1),(3120,1),(3716,0),(4132,-13),(4460,-37)])
 # The sill of the load compartment is substantially above the
 # passenger waist. Let the terminal post soften the shoulder transition.
 rear_post=fit([(853,857),(887,855),(927,841),(975,807),(1025,786),
   (1080,766),(1160,737),(1250,704),(1340,667),(1400,634),(1490,577)])
 def breadth(self,x,h):
  x,h=np.broadcast_arrays(x,h)
  ch=h-self.waist(x)*soften((h-264.)/575.)
  w=self.section(ch)+self.inset(x)*(1.-.58*soften((h-682.)/300.))
  for j,c in enumerate(self.axles):
   # Follow the lifted opening at its crown. A broader roll avoids a
   # corrugated reflection where the grid meets the circular cut.
   dy=np.maximum(h-self.rad[j],0.)*self.arch[j]/(self.arch[j]+self.arch_lift[j])
   r=np.hypot(x-c,dy)
   w+=(18.+16.*(1.-soften((h-255.)/300.)))*np.exp(-((r-self.arch[j])/74.)**2)
  w-=soften((x-744.)/-270.)*43.*soften((h-411.)/265.)
  # Let the windscreen posts roll in towards the roof, carrying the
  # taper past the header into the front door instead of a local hollow.
  w-=soften((ch-890.)/432.)*(30.-25.*soften((x-2200.)/920.))
  w-=soften((x-3970.)/360.)*(15.*soften((ch-865.)/246.)+33.*soften((420.-h)/170.))
  # The upper tail tapers evenly alongside the lamps. A pair of local
  # hollows here used to produce a wiggle through the glass and lenses.
  aft=soften((x-3860.)/529.)
  w+=aft*(24.*soften((ch-836.)/146.)*(1.-soften((ch-1124.)/176.))
          +32.*np.exp(-((h-552.)/126.)**2))
  w+=15.*soften((x-928.)/-320.)*soften((h-364.)/164.)
  blend=soften((x-3900.)/555.)*soften((h-826.)/105.)
  return lerp(w,self.rear_post(h),blend)
 def surface_setup(self):
  super().surface_setup()
  self.sides={s:P2Side(self,d.f,d.axis,d.name) for s,d in self.sides.items()}
 def __init__(self,detail=1):
  super().__init__(spec,detail)
  from transfer import prepare
  prepare(self)
  self.rig.update(neon=[],markers=[],gaze=[0,1,1,1])
  # Keep a single rising waist across both doors and the long P2 cargo
  # pane. The later estate has a higher sill and a wider terminal post.
  self.openings=[
   rounded([(1554,924),(1576,953),(1684,1025),(1865,1128),(2012,1203),(2140,1257),(2232,1282),(2390,1303),(2607,1327),(2506,952),(2485,949),(1755,925),(1556,918)],22),
   rounded([(2703,1330),(2860,1342),(3160,1349),(3330,1351),(3359,1196),(3376,1054),(3359,991),(3347,981),(2640,955),(2638,1002),(2668,1188)],22),
   rounded([(3421,1348),(3710,1353),(4135,1356),(4285,1346),(4337,1188),(4357,1061),(4349,1033),(4325,1017),(3524,988)],26)]
  # The screen tapers faster near the header. Lay both sides out from
  # the same curve, then turn the seal across the foot of the glass.
  edge=[(1423,677),(1447,687),(1610,687),(1760,682),(1890,676),
        (2000,661),(2068,643),(2108,615),(2132,572),(2142,514),(2147,372)]
  self.screens=[rounded([(x,-z) for x,z in edge]+[(2154,0)]+edge[::-1]+
                        [(1422,460),(1424,0),(1422,-460)],25)]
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
  # Both arms park towards the passenger side. Each has its own pivot
  # and sweep, with the shorter blade tucked under the driver's blade.
  for z,arm,blade in [
   (513,[(1446,476),(1475,353),(1503,285)],[(1487,585),(1503,285),(1498,-20)]),
   (62,[(1434,18),(1455,-181),(1466,-306)],[(1461,-32),(1466,-306),(1461,-575)])]:
   p=d.pos([1413,z],4.)
   self.ball('Gloss',p,[25,29,24],12,6)
   d.line('Gloss',[(1413,z),*arm],5.,9.,8,smooth=True)
   d.line('Rubber',blade,4.,-3.5,6,smooth=True)
   d.line('Gloss',blade,2.4,2.,6,smooth=True)
 handles=[(2360,823),(3239,852)]
 def sidecuts(self,s,holes):
  if s==1:holes['fuel']=panel(4009,716,4215,884,48.)
  for x,y in self.handles:
   holes[x]=rounded([(x-101,y-28),(x-88,y+31),(x-63,y+45),(x+93,y+46),
                     (x+94,y+7),(x+73,y-33),(x-87,y-44)],26)
 def sidetrim(self,s,d,holes):
  if 'fuel'in holes:
   a=holes['fuel'];d.fill('Shadow',a,-3.5);d.fill('Paint',a.buffer(-3.8),.4)
   d.outline('Rubber',a,1.28)
  # Front edge, door shuts, rear aperture and rocker.
  cuts=[
   [(1376,185),(1363,259),(1351,458),(1359,720),(1384,832),(1422,888),(1528,976),(1816,1141),(2025,1246),(2147,1292),(2365,1325),(2653,1343)],
   [(2653,1343),(2597,1077),(2559,937),(2548,704),(2545,439),(2556,203)],
   [(2653,1343),(2860,1355),(3160,1362),(3377,1356)],
   [(3377,1356),(3447,1110),(3464,957),(3481,859),(3454,744),(3365,611),(3310,465),(3301,242),(3277,207)],
   [(1381,189),(1640,190),(2534,203),(3296,207)]]
  for row in cuts:d.line('Shadow',row,2.05,.09,6,smooth=True)
  # Roll the painted pocket in behind the bridge. Only the two ends of
  # the handle return to the door, leaving clearance for the fingers.
  for x,y in self.handles:
   a=trace(holes[x],9.)
   b=[x,y]+(a-[x,y])*[.74,.47]
   bowl=np.stack([d.pos(lerp(a,b,t),-16.*soften(t)) for t in np.linspace(0.,1.,6)])
   self.sheet('Paint',bowl,d.axis,loop=[1])
   d.fill('Paint',Polygon(b),-16.,14.)
   for u in (-73,73):
    d.solid('Shadow',panel(x+u-9,y+6,x+u+9,y+28,5),6.,-15.)
   d.solid('Paint',rounded([(x-83,y+5),(x-43,y+1),(x+58,y+3),(x+84,y+7),
                            (x+81,y+32),(x-82,y+31)],10),17.,3.5,2.7)
  # Early car protection strips and repeater behind the front wheel.
  for band in (rounded([(1355,509),(1394,475),(2542,522),(2542,581),(1367,535)],9),
               rounded([(2549,522),(3332,554),(3361,613),(2549,581)],8)):
   d.solid('Paint',band,7.,-1.,1.15)
   d.outline('Shadow',band,1.82,1.)
  d.solid('Clear',panel(1374,494,1455,524,11),12.,5.,2.1)
  d.fill('Amber',panel(1391,502,1430,516,3.),9.)
  for spot in [rounded([(466,446),(528,448),(542,461),(540,489),(466,492)],9),
   rounded([(4104,641),(4136,588),(4460,605),(4460,662)],10)]:
   d.solid('Paint',spot,6.,-1.,1.)
   d.outline('Shadow',spot,1.73,1.)
  d.line('Gloss',[(1318,253),(1716,251),(2501,258),(3308,269)],5.1,2.)
  d.line('Paint',[(1335,180),(1644,177),(2588,184),(3328,194)],13.,4.)
  self.mirror(s,d)
 def mirror(self,s,d):
  p=d.pos([1701,966])
  a=rounded([(1556,908),(1579,952),(1767,1066),(1807,907)],9)
  d.solid('Rubber',a,11.,-14.)
  self.part='Mirrors';self.origins[self.part]=self.origins['Shell']
  o=p+P(9,31,s*145)
  self.ball('Gloss',p+P(-12,-9,s*60),[157,59,154],18,9,pow=.68)
  self.ball('Paint',o,[146,123,194],28,15,pow=.69)
  self.ball('Gloss',o+P(5,-39,0),[133,52,193],25,10,pow=.7)
  self.ball('Rubber',o+P(56,-2,0),[37,120,182],26,12,pow=.65)
  self.ball('Silvered',o+P(72,1.,0),[11,100,163],28,14,pow=.65)
  self.part='Shell'
 def front(self):
  d=self.ends[0]
  grille=rounded([(-309,591),(-296,611),(-251,616),(251,616),(296,611),(309,591),(283,501),(265,476),(207,472),(-207,472),(-265,476),(-283,501)],19)
  cooler=rounded([(-381,339),(-338,216),(-287,191),(287,191),(338,216),(381,339)],26)
  lens=rounded([(392,529),(399,564),(416,603),(438,636),(455,653),
                (471,664),(686,668),(768,665),(806,660),(815,617),
                (807,554),(785,544),(608,530),(417,528)],16)
  intk=rounded([(388,196),(384,210),(433,310),(777,315),(738,251),(695,215),(638,200),(530,194)],19)
  from shapely.affinity import translate
  grille=translate(grille,yoff=22.)
  lens=translate(lens,yoff=10.)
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
   p=grille.buffer(-11).intersection(shapely.LineString([(x,444),(x,672)]))
   d.line('Gloss',p.coords,1.84,-12.,6)
  for y in [521.,552.,582.,613.]:
   p=grille.buffer(-10.).intersection(shapely.LineString([(-345,y),(345,y)]))
   d.line('Gloss',p.coords,2.74,-12.,6)
  for y in np.arange(213.,295.,8.):
   p=cooler.buffer(-16.).intersection(shapely.LineString([(-377,y),(377,y)]))
   if not p.is_empty:d.line('Steel',p.coords,1.48,-71.,4)
  d.line('Gloss',[[-320,255],[320,255]],7.,-32.,8)
  d.line('Shadow',[[-292,210],[0,199],[292,210]],5.8,-4.,9,smooth=True)
  grille_face=Surface(self,lambda z,h:self.face(0,z,h+22.),[-1,0,0],'grille trim')
  d=grille_face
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
  d=self.ends[0]
  self.plate(d,False)
  for s in (-1,1):
   light=holes['lamp'+str(s)]
   optical=Surface(self,lambda z,h:self.face(0,z,h+10.),[-1,0,0],'optical housing')
   self.headlamp(optical,translate(light,yoff=-10.),s)
   a=holes['inlet'+str(s)]
   d.border('Paint',a,0.,-42.)
   d.fill('Well',a,-42.,14.)
   d.outline('Paint',a,4.7,-1.)
   # The slats and the housing share a centre. Allow the outer
   # bezel to clear the top edge after the 18 mm normal offset.
   fog=(642.*s,266.)
   for y in (226,253,282):
    p=a.buffer(-3.).intersection(shapely.LineString([(-889,y),(889,y)]))
    for seg in shapely.get_parts(p.difference(shapely.Point(fog).buffer(43.))):
     if seg.length>2:d.line('Gloss',seg.coords,4.8,-26.,6)
   f=d.pos(fog,-18.)
   for m,base,end,r in [('Gloss',17.,-2.,41.),('Bead',-2.,-4.,38.),('Fog lamp',-4.,-6.,31.)]:
    self.rod(m,f+P(base,0,0),f+P(end,0,0),r,29)
   for rr in (32.,28.,21.,10.):
    self.lathe('Bead' if rr>27 else 'Satin',f,[-1.,0.,0.],[(6.,rr),(7.,rr),(7.,rr-1.5)],32)
   self.ball('Clear',f+P(-7.,0,0),[19.,75.,75.],24,12)
   strip=symmetry(rounded([(350,458),(359,481),(401,494),(675,502),(840,492),(840,446),(615,453),(368,450)],17),s)
   d.solid('Gunmetal',strip,8.,.18,2.4)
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
  # The three apertures have their own rims. Leave space under the
  # common outer brightwork and between the two reflector bowls.
  lens=Polygon(samples([s*469.,583.],46.,44.))
  second=rounded([(523,552),(538,543),(559,543),(576,541),(613,541),
                  (626,544),(678,547),(685,557),(684,636),(674,646),
                  (620,646),(608,656),(580,656),(566,649),(534,649),
                  (522,637),(519,605)],12.)
  second=symmetry(second,s)
  amber=symmetry(rounded([(699,547),(698,653),(710,657),(762,654),
                          (788,647),(803,612),(797,563),(776,553)],13),s)
  chrome=centre.difference(lens.union(second).union(amber))
  d.fill('Gunmetal',chrome,-11.,8.)
  d.border('Bright',centre,-5.,-12.)
  # A parabolic return split into radial strips with real relief, behind
  # the dipped bulb. The shield is separate from the silvered bowl.
  for k,(aperture,z,h) in enumerate([(lens,469.,583.),(second,597.,595.)]):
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
  y=(756 if back else 399)
  dep=(-24. if back else 13.)
  d.solid('Shadow',panel(-266,y-60,266,y+60,8),dep-4.,dep-21.,2.3)
  d.solid('Plate yellow'if back else 'Ink',panel(-260,y-55,260,y+55,6),dep,dep-6.,1.)
  z=-238 if back else 238
  d.fill('Cobalt',panel(z-20,y-52,z+20,y+52,3),dep+1.)
  self.emblem(d,'back' if back else 'front',0.,y,517.,107.,dep+1.47)
  for s in (-1,1):
   pos=d.pos([s*139,y+43],dep+1.51)
   self.ball('Silvered',pos,[4,7,7],8,5)
 # The P2's twin left outlets pass through a notch in the valance.
 # The undertray ends at the upper return, clear of both exhausts.
 valance=fit([(-834,282),(-811,293),(-793,317),(-766,327),(-701,326),
              (-647,323),(-616,313),(-588,267),(-542,253),(-330,248),
              (0,245),(400,247),(654,258),(741,273),(806,281),(834,282)])
 def skirt_return(self,rim,z):
  # One continuous folded edge from arch to arch. Take both corners
  # through the same endpoints as the floor and the painted sides.
  x0,h0=np.asarray(self.tail_floor).T
  x=np.linspace(x0[0],self.R,38)
  h=np.interp(x,x0,h0)
  edge=self.sides[1].map(x,lerp(h0[0],282.,(x-x[0])/(self.R-x[0])))
  inside=P(x,h,edge[:,2]-23.)
  tray=P(self.R,h0[-1],inside[-1,2]*self.cross(z/self.end_width[1]))
  def join(side,back):
   return np.vstack((side[:-1]*[1.,1.,-1.],back,side[-2::-1]))
  lip=join(edge,rim)
  liner=join(inside,tray)
  fold=lerp(lip,liner,[.22,.055,.22])
  self.sheet('Paint',np.stack((lip,fold)),[0,-1,0])
  self.sheet('Well',np.stack((fold,liner)),[0,-1,0])
 def rear(self):
  d=self.ends[1]
  screen=rounded([(-682,913),(-700,1026),(-718,1176),(-725,1367),
    (-710,1396),(-611,1397),(611,1397),(710,1396),(725,1367),(718,1176),
    (700,1026),(682,913)],18)
  recess=rounded([(-394,862),(-379,693),(-369,656),(-332,646),
                  (332,646),(369,656),(379,693),(394,862)],18)
  stack=rounded([(678,675),(676,804),(690,914),(705,998),(727,1169),
    (734,1331),(735,1392),(786,1377),(806,1312),(807,1115),(800,1006),
    (809,937),(823,874),(823,715),(817,674)],10)
  holes=dict(glass=screen,tailgate=recess)
  for s in (-1,1):holes['cluster'+str(s)]=symmetry(stack,s)
  z=np.linspace(-834.,834.,181)
  lower=np.c_[z,self.valance(z)]
  outer=Polygon(np.vstack((lower,[[834.,1410.],[-834.,1410.]])))
  d.shell(outer,holes,18.)
  self.skirt_return(d.pos(lower),z)
  d.glazing(screen,'Privacy',8.5,8.)
  d.outline('Rubber',screen,2.3,-1.2)
  # A black header behind the glass connects the upper stop-lamp
  # housing to the hinges. Both rear photos show this lower edge.
  header=rounded([(-692,1381),(-665,1334),(-590,1298),(-464,1292),
                  (464,1292),(590,1298),(665,1334),(692,1381)],24)
  d.solid('Gloss',header,-12.,-35.,2.)
  for i in range(11):
   h=968+i*31.
   d.line('Heater',[(-614,h),(614,h)],.74,-10.2,4,20.)
  # Tailgate number plate tub and a separate upper handle/lamp plinth.
  d.border('Paint',recess,0.,-48.)
  d.fill('Paint',recess,-48.)
  d.outline('Paint',recess,3.65,1.37)
  self.plate(d,True)
  self.emblem(d,'lettering',-560.,728.,196.,28.,2.)
  self.emblem(d,'script',536.,728.,123.,32.,2.)
  self.emblem(d,'mBadge',628.,728.,58.,32.,2.)
  self.emblem(d,'mark',610.,689.,86.,21.,2.)
  shelf=rounded([(-408,850),(-405,860),(-326,872),(-172,880),(0,882),
                 (172,880),(326,872),(405,860),(408,850),(295,847),
                 (-295,847)],13)
  d.solid('Paint',shelf,23.,-12.,2.3)
  d.solid('Gloss',panel(-278,840,278,853,4),7.,-5.)
  for s in (-1,1):
   d.solid('Plate lamp',symmetry(panel(109,839,198,850,4),s),7.,-.4)
  # Lower lip, upper shut and pivot of the rear wiper.
  edge=[(686,670),(682,619),(675,582),(665,562),(649,550),(626,544),
        (588,540),(496,537),(302,535)]
  d.line('Shadow',[(-z,h) for z,h in edge]+[(0,534)]+edge[::-1],2.8,1.,7)
  step=rounded([(-833,542),(-831,601),(-727,598),(-681,547),
                (-636,525),(-514,520),(0,518),(514,520),(636,525),
                (681,547),(727,598),(831,601),(833,542),(756,526),
                (703,496),(612,485),(0,479),(-612,485),(-703,496),(-756,526)],15)
  d.solid('Gloss',step,6.,-1.,1.5)
  # Offset the blade from the spindle with a sprung arm. It parks to
  # the right as seen from behind, just clear of the bottom seal.
  p=d.pos([0.,976.],-11.)
  self.rod('Rubber',p,p+P(22.,0,0),19.,22)
  self.rod('Gloss',p+P(18.,0,0),p+P(37.,0,0),16.,22)
  d.line('Gloss',[(0,976),(68,970),(180,966),(321,956)],8.,15.,9,smooth=True)
  blade=[(100,960),(247,953),(398,947),(516,938)]
  d.line('Rubber',blade,4.,-4.,7,smooth=True)
  d.line('Gloss',blade,4.7,3.,7,smooth=True)
  d.solid('Gloss',panel(281,946,333,962,6),18.,1.,1.3)
  for s in [-1,1]:
   sh=holes['cluster'+str(s)]
   d.fill('Oxblood',sh,-23.,12.)
   d.outline('Rubber',sh,3.8,.2)
   d.border('Gloss',sh,.1,-24.)
   # Vertical stack, reversing and turn sections are clear on the early R.
   for low,high,mat,cover in [
    (669,746,'Reverse','Clear'),(748,855,'Brake','Red glass'),
    (857,959,'Dual','Red glass'),(961,996,'Reflector','Red glass'),
    (999,1112,'Rear guides','Red glass'),(1114,1226,'Light','Clear'),
    (1228,1391,'Rear guides','Red glass')]:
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
    if not edge.is_empty:d.line('Gloss'if low==999 else 'Lens',edge.coords,2.56 if low==999 else 1.6,2.3,5)
   split=sh.intersection(shapely.LineString([(-835,1051),(835,1051)]))
   d.line('Lens',split.coords,1.9,3.,6)
   wire(self,False,d.pos([753*s,802],8.),s*.04)
   d.line('Shadow',[(s*677,662),(s*830,655)],1.57,.7)
   wrap=symmetry(rounded([(693,610),(733,606),(834,605),(834,662),(703,662)],9),s)
   d.solid('Paint',wrap,6.,-1.,1.2)
   d.outline('Shadow',wrap,1.6,.9)
   for z in [233,625]:
    p=d.pos([z*s,498.],4.)
    self.rod('Shadow',p,p+P(4.,0,0),12.4,18)
    self.rod('Paint',p+P(3.,0,0),p+P(5.,0,0),10.2,16)
   pad=symmetry(rounded([(82,344),(95,318),(465,323),(481,342),(478,356),(83,355)],9),s)
   d.solid('Gloss',pad,6.,1.,1.)
  d.line('Shadow',[(-825,398),(0,387),(825,398)],2.25,.6,smooth=True)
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
  self.ball('Brake',[4626.,1412.,0.],[12.,18.,446.],29,10,pow=.45)
  # Follow the bumper in plan rather than letting both tips project
  # the full centreline length beyond the curved left corner.
  axis=unit(P(-1.,.045,.032))
  for x,z in [(4633.,-642.),(4607.,-724.)]:
   p=P(x,275.,z)
   self.lathe('Silvered',p,axis,[(-2,36),(-2,38),(1,39),(66,38),(112,35),(208,35)],34)
   self.lathe('Well',p,axis,[(-2,36),(89,35.),(90,.01)],32,inside=True)
   self.rod('Steel',p+axis*204.,P(4306.,285.,z+25.),34.,24)
   self.light('jets',p-2.*axis,*(-axis[::-1]),.039)
  self.ball('Steel',[4246,277,-546],[392,104,348],24,11,pow=.58)
  self.box('Well',[4372.,286.,73.],[290.,85.,1092.],31.)
  for t in np.arange(-385,620,81.):
   self.box('Well',[4410.,249.,t],[214.,23.,7.],2.)

 def interior(self):
  # Estate cabin and luggage floor. The right-hand position is from the
  # early Volvo with light beige leather and the dark dashboard.
  self.cabin_floor(1174.,4344.)
  self.box('Well',[2340,505,0],[1245,171,229],41)
  self.box('Leather',[2455,659,0],[468,192,215],41)
  self.box('Suede',[3898,684,0],[1030,74,1140],24)
  self.box('Hide',[3296,737,0],[182,566,1142],66,rot(2,-.235),2)
  self.box('Hide',[3055,492,0],[491,129,1312],56)
  self.ball('Dash',[1521,773,0],[483,219,1566],29,13,pow=.55)
  self.ball('Dash',[1661,866,386],[271,111,478],20,9,pow=.76)
  for s in (-1,1):
   for x,z in [(2185,401),(3130,423)]:
    self.box('Hide',[x,463,z*s],[509,149,515],57,cuts=2)
    self.ball('Hide',[x,530,z*s],[417,85,343],19,10,pow=.53)
    p=P(x+191,795,z*s)
    self.ball('Hide',p,[198,680,514],24,15,rot(2,-.234),.55)
    self.ball('Hide',p+P(-76,15,0),[81,590,377],21,16,rot(2,-.234),.62)
    for sign in (-1,1):
     self.ball('Hide',p+P(-43,-50,sign*203),[194,517,133],19,11,rot(2,-.201),.64)
     self.rod('Steel',p+P(56,215,sign*65),p+P(105,437,sign*65),6.,10)
    self.ball('Hide',p+P(93,345,0),[145,201,258],23,10,pow=.57)
   self.box('Gloss',[2612,710,s*656],[1049,83,104],26)
  from estate_controls import fit as install_controls
  install_controls(self)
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
