"""VF II SS V Redline Sportwagon, MY16 automatic, Red Hot.
Profile construction in mm, x from the front bumper towards the tailgate.
The Sportwagon owns all three apertures, both return surfaces and roofline.
"""
from estate_body import *
from pathlib import Path
from panels import wire
spec=dict(id=16,name='SS V Redline',title='2016 Holden Commodore VF II SS V Redline Sportwagon',paint='Red Hot',colour='cb1015',
 dimensions=[4937,1898,1474,2915,879,1593,1590],tyres=[245,40,19,275,35,19],discs=[355,360])
class VF(Estate):
 # Fields are the side station, height at side, height at centre, offset
 # at centre. All stations, including the bumper returns, are continuous.
 profile=[
  (456,811,811,-285),(561,824,842,-273),(770,849,878,-246),(971,870,894,-218),
  (1223,895,922,-170),(1421,918,953,-143),(1524,951,963,-125),
  (1707,1087,1099,-119),(1911,1209,1227,-108),(2121,1309,1333,-95),
  (2285,1367,1392,-83),(2460,1386,1425,-66),(2656,1406,1447,-46),
  (2911,1417,1463,-27),(3260,1425,1474,-2),(3552,1426,1472,15),
  (3977,1421,1461,27),(4248,1411,1446,40),(4380,1398,1429,36),(4452,1391,1410,21),(4486,1381,1381,9)]
 floorline=[(456,148),(578,146),(880,150),(1248,145),(1530,144),(2580,155),(3380,168),(3790,190),(4173,222),(4486,224)]
 arch=[373.,375.];arch_lift=[18.,14.]
 end_width=(885.,906.)
 return_shape=[(.335,.419,10),(.188,.226,9)]
 end_curve=[fit([(148,72),(174,34),(207,45),(260,62),(379,6),(423,1),(460,6),(504,27),(528,49),(557,47),(619,45),(686,51),(720,73),(745,91),(811,171)]),
  fit([(241,4850),(291,4882),(338,4904),(401,4926),(463,4937),(540,4932),(583,4908),(620,4885),(783,4889),(881,4874),(922,4866),(1015,4840),(1055,4809),(1101,4770),(1287,4563),(1356,4507),(1381,4495)])]
 section=fit([(30,850),(142,873),(183,890),(223,897),(245,894),(259,892),(286,899),(321,904),(362,900),(440,904),(621,918),(720,923),(808,926),(854,923),(896,909),(908,903),(920,874),(932,849),(959,840),(1080,803),(1224,750),(1360,691),(1410,651),(1456,613),(1493,588),(1595,548)])
 waist=fit([(456,-63),(821,-40),(1133,-21),(1504,0),(2040,18),(2740,45),(3215,65),(3617,81),(4148,92),(4486,95)])
 inset=fit([(456,-32),(744,-11),(920,1),(1430,0),(2250,0),(2940,2),(3432,-1),(3800,2),(4139,-12),(4486,-37)])
 def breadth(self,x,h):
  x,h=np.broadcast_arrays(x,h)
  ch=h-self.waist(x)*soften((h-265.)/628.)
  w=self.section(ch)+self.inset(x)*(1.-.68*soften((h-791.)/300.))
  for j,c in enumerate(self.axles):
   r=np.hypot(x-c,np.maximum(h-self.rad[j],0.))
   w+=(23.2+20.*(1.-soften((h-255.)/340.)))*np.exp(-((r-self.arch[j]-5.)/72.)**2)
   w+=3.4*np.exp(-((r-self.arch[j]-47.)/19.)**2)
  w+=7.6*soften((x-1180.)/300.)*soften((3440.-x)/337.)*np.exp(-((h-(254.+(x-1500.)*.011))/31.)**2)
  w+=6.7*np.exp(-((ch-833.)/21.)**2)
  w-=6.6*np.exp(-((ch-388.)/59.)**2)*soften((x-1390.)/359.)*soften((3300.-x)/500.)
  w-=soften((x-802.)/-330.)*22.*soften((h-502.)/285.)
  w-=soften((x-4040.)/361.)*(18.*soften((ch-880.)/285.)+41.*soften((444.-h)/193.))
  w-=soften((x-3840.)/458.)*(20.*np.exp(-((h-1111.)/145.)**2))
  for c,hc in self.handles:
   w-=7.8*np.exp(-((x-c)/203.)**4-((h-hc)/67.)**4)
  return w
 def __init__(self,detail=1):
  super().__init__(spec,detail)
  from transfer import prepare
  prepare(self)
  self.rig.update(neon=[],markers=[],gaze=[0,1,1,1])
  self.openings=[
   rounded([(1590,924),(1711,1028),(1849,1120),(2000,1202),(2162,1266),(2301,1313),(2459,1335),(2662,1343),(2587,969),(2548,967),(1781,932)],19.),
   rounded([(2666,971),(2746,1348),(2990,1358),(3307,1359),(3496,1351),(3632,1016)],12.),
   rounded([(3588,1350),(3794,1343),(3972,1329),(4100,1300),(4221,1245),(4303,1144),(4344,1060),(4338,1047),(3704,1016)],23.)]
  self.screens=[rounded([(1575,-641),(1603,-650),(1861,-646),(2014,-622),(2084,-606),(2119,-571),(2145,-298),(2155,0),(2145,298),(2119,571),(2084,606),(2014,622),(1861,646),(1603,650),(1575,641),(1528,431),(1526,0),(1528,-431)],33.)]
 def emblem(self,d,tag,z,y,w,h,dep):
  u,v=uvgrid(24,10)
  g=d.map(z+w*(u-.5),y+h*(v-.5),dep)
  self.art(tag,g,d.axis)
 def rooftrim(self,d):
  for s in (-1.,1.):
   # Hood outer creases, shoulder and inset vent with individual vanes.
   d.line('Shadow',[(456,639*s),(550,625*s),(776,605*s),(1102,577*s),(1311,565*s),(1422,579*s),(1512,643*s)],2.43,1.1,6,smooth=True)
   d.line('Paint',[(497,168*s),(798,174*s),(1100,194*s),(1465,201*s)],3.56,.88,6,smooth=True)
   slit=rounded([(1043,560*s),(1103,497*s),(1350,464*s),(1381,470*s),(1297,554*s)],13.)
   d.solid('Gloss',slit,2.,-3.,2.15)
   d.fill('Well',slit.buffer(-6.),3.21,16.)
   for n in range(5):
    x=1150+51*n
    line=slit.buffer(-5).intersection(shapely.LineString([(x-91,581*s),(x+43,441*s)]))
    if line.length>1.:
     d.line('Gunmetal',line.coords,4.47,5.5,7)
     d.line('Gloss',line.coords,2.34,8.6,7)
   d.line('Gloss',[(2253,s*641),(2799,s*637),(3163,s*636),(3748,s*628),(4406,s*615)],4.1,1.,7)
   d.line('Paint',[(2290,s*649),(2912,s*645),(3931,s*637),(4368,s*628)],3.7,1.9,6)
  d.line('Shadow',[(1472,-617),(1451,0),(1472,617)],2.3,1.3,smooth=True)
  d.solid('Rubber',rounded([(1472,-630),(1459,0),(1472,630),(1563,633),(1521,0),(1563,-633)],11),1.1,-4.)
  for s in (-1.,1.):
   d.line('Gloss',[(1550,s*482),(1561,s*412),(1593,s*127),(1599,-s*48)],5.2,10.5,8,smooth=True)
   d.line('Rubber',[(1587,s*274),(1608,s*131),(1611,-s*239)],5.1,6.6,7,smooth=True)
  self.part='Fittings';self.origins[self.part]=self.origins['Shell']
  p=d.pos([4103.,0.])
  self.ball('Gloss',p+P(-31,7,0),[118,33,51],18,9)
  self.rod('Rubber',p+P(0,18,0),p+P(54,73,0),7.6,10)
  self.rod('Gloss',p+P(52,71,0),p+P(270,269,0),3.61,7)
  self.part='Shell'
 handles=[(2431,858),(3438,905)]
 def sidecuts(self,s,holes):
  for x,y in self.handles:holes['handle'+str(x)]=Polygon(samples([x,y],66.,45.,42))
  if s==1:holes['fuel']=Polygon(samples([4074.,882.],88.,87.))
  holes['gill']=rounded([(1316,685),(1398,675),(1484,354),(1480,341),(1412,336),(1366,476)],13.)
 def sidetrim(self,s,d,holes):
  if 'fuel'in holes:
   a=holes['fuel'];d.border('Shadow',a,0.,-9.);d.fill('Shadow',a,-9.)
   d.fill('Paint',a.buffer(-3.86),1.1);d.outline('Paint',a.buffer(-4.8),1.61,.3)
  a=holes['gill']
  d.fill('Well',a,-17.)
  d.border('Gloss',a,1.,-17.)
  d.outline('Bright',a,4.25,1.6,8)
  d.outline('Gloss',a.buffer(-6.),2.51,1.54,6)
  for t in range(5):
   x=1331.+t*14.
   d.line('Gloss',[(x,668-1.8*t),(x+27,538),(x+89,351)],3.12,-5.7,7,smooth=True)
  lens=rounded([(1339,621),(1409,614),(1416,583),(1346,590)],3.)
  d.solid('Satin',lens,1.4,-11.,1.88)
  d.fill('Amber',panel(1365,594,1385,611,2),3.)
  d.solid('Clear',lens,5.6,1.)
  for t in range(14):
   x=1344.+t*4.77
   d.line('Clear',[(x,617-t/2.),(x+6,593-t/2.)],1.23,5.89,5)
  # Bright window strip follows the complete arc of the fixed rear glass.
  head=[(1576,934),(1703,1041),(1842,1130),(1994,1215),(2153,1278),(2295,1326),(2622,1357),(3070,1372),(3544,1365),(3837,1357),(3968,1342),(4107,1311),(4235,1256),(4315,1149),(4351,1054),(4342,1033)]
  waist=[(4342,1033),(4098,1022),(3671,1006),(3028,972),(2659,962),(2186,946),(1806,926),(1583,920)]
  for row in [head,waist]:
   d.line('Gloss',row,8.05,1.3,7,smooth=True)
   d.line('Bright',row,4.02,6.8,7,smooth=True)
  # Separate dark B, C pillars, and a small opening behind rear door glass.
  for v in [[(2585,967),(2663,1346),(2746,1347),(2666,970)],[(3492,1351),(3591,1350),(3714,1023),(3630,1013)]]:
   d.solid('Gloss',rounded(v,4.),3.1,-2.,1.15)
  d.line('Gloss',[(3478,1012),(3410,1355)],10.51,.3,8)
  d.line('Rubber',[(3466,1008),(3397,1351)],2.84,1.6,6)
  for row in [
   [(1529,251),(1504,557),(1511,759),(1532,890),(1580,956),(1725,1076),(1994,1228),(2282,1334),(2702,1370)],
   [(2694,1369),(2620,969),(2612,933),(2594,605),(2601,259)],
   [(3541,1375),(3602,1211),(3670,1011),(3597,888),(3482,729),(3354,571),(3289,403),(3241,302),(3174,278),(3039,271)],
   [(1529,251),(2169,255),(2604,259),(3041,271)],
   [(4486,745),(4431,642),(4409,603),(4208,591),(4065,604)]]:
   d.line('Shadow',row,2.19,1.14,6,smooth=True)
  # Stamp the recess through an opening in the door. Sweep the return
  # behind the bridge so the grip stays within the width of the wings.
  for x,y in self.handles:
   recess=holes['handle'+str(x)]
   d.outline('Paint',recess,1.43,-.3)
   z=np.linspace(0.,1.,11)[:,None];a=np.linspace(0.,2*pi,43)
   px=x+(66.-65.99*z)*np.sin(a);py=y+(45.-44.99*z)*np.cos(a)
   self.sheet('Paint',d.map(px,py,-32.*np.sin(.5*pi*z)**1.41),d.axis,loop=[1])
   g=np.linspace(-1.,1.,25);p=d.map(x+101*g,y+3.8*(1.-g*g),2.1+7.1*(1.-g**4))
   self.tube('Paint',p,11.48,11)
   self.tube('Bright',p+P(0,4.6,7.92*s),4.1,8)
   for sign in (-1.,1.):
    o=d.pos([x+sign*91,y],3.)
    self.ball('Paint',o,[38.,32.,31.],14,7,pow=.69)
   if x<2600 and s==1:
    d.outline('Silvered',Polygon(samples([x+93,y],6.7,6.7)),1.91,17.6)
  d.line('Paint',[(1261,168),(1485,161),(2797,172),(3390,185)],11.,3.)
  d.line('Shadow',[(1272,244),(1537,248),(2594,257),(3155,270),(3409,271)],1.91,1.)
  self.emblem(d,'script',3181,408,159,38,1.9)
  self.mirror(s,d)
 def mirror(self,s,d):
  p=d.pos([1771.,981.])
  d.solid('Rubber',rounded([(1592,943),(1699,1029),(1764,1072),(1857,955),(1852,939)],12.),11.,-10.,1.)
  self.part='Mirrors';self.origins[self.part]=self.origins['Shell']
  o=p+P(26.,34.,s*159.)
  self.ball('Gloss',p+P(-11,-6,s*67),[129,58,161],21,9,pow=.58)
  self.ball('Paint',o,[176,117,224],27,14,pow=.54)
  self.ball('Gloss',o+P(9.,-37.,0.),[154,51,216],23,11,pow=.63)
  self.ball('Rubber',o+P(66.,-3.,0.),[33,107,213],26,13,pow=.56)
  self.ball('Silvered',o+P(81.,-3.,0.),[13,92,196],27,14,pow=.6)
  self.part='Shell'
 def grille_web(self,d,area,lo,hi,dep,pitch=27):
  # Wide, staggered hexagons with an inset perimeter and matching lower grille.
  # Fill across the curvature in the same coordinates as the clipped lip.
  for k,h in enumerate(np.arange(lo,hi+pitch,pitch)):
   for z in np.arange(-720,721,74.)+37.*(k%2):
    cell=Polygon([[z-31,h-12],[z+31,h-12],[z+37,h],[z+31,h+12],[z-31,h+12],[z-37,h]])
    for seg in shapely.get_parts(area.intersection(cell.exterior)):
     if seg.length>3.:
      d.line('Gloss',seg.coords,2.23,dep,5,21.)
   if self.detail>1:
    for seg in shapely.get_parts(area.intersection(shapely.LineString([[-731,h],[731,h]]))):
     if seg.length>8.:d.line('Gloss',seg.coords,1.18,dep-2.,4,18.)
 def front(self):
  d=self.ends[0]
  grille=rounded([(-407,675),(-376,712),(-342,719),(342,719),(376,712),(407,675),(385,619),(349,590),(218,567),(0,555),(-218,567),(-349,590),(-385,619)],24.)
  cooler=rounded([(-503,433),(-482,475),(-439,506),(-310,500),(0,497),(310,500),(439,506),(482,475),(503,433),(475,361),(436,267),(401,215),(356,190),(175,178),(0,174),(-175,178),(-356,190),(-401,215),(-436,267),(-475,361)],36.)
  lens=rounded([(448,572),(467,628),(498,696),(640,746),(785,798),(821,804),(849,792),(870,769),(880,741),(874,698),(847,642),(813,615),(779,606),(726,602),(646,606),(525,582),(464,574)],13.)
  inlet=rounded([(497,206),(521,258),(551,308),(521,356),(544,424),(659,474),(761,502),(813,500),(857,427),(865,287),(839,230),(758,209),(652,197)],24.)
  holes=dict(grille=grille,cooler=cooler)
  for s in (-1,1):
   holes['lamp'+str(s)]=symmetry(lens,s)
   holes['inlet'+str(s)]=symmetry(inlet,s)
  d.shell(self.endplate(0),holes,14.)
  d.fill('Well',grille,-49.,14.);d.border('Gloss',grille,0.,-49.)
  d.outline('Gloss',grille,9.6,-3.7,8)
  d.outline('Satin',grille.buffer(-5.),3.08,1.93,8)
  d.outline('Gloss',grille.buffer(-16.),5.29,-2.5,8)
  self.grille_web(d,grille.buffer(-14.),574,708,-9.)
  d.fill('Well',cooler,-97.);d.border('Gloss',cooler,1.,-97.)
  d.outline('Gloss',cooler,7.82,1.6,8)
  d.outline('Satin',cooler.buffer(-7.1),3.92,3.9,8)
  d.outline('Gloss',cooler.buffer(-13.2),4.73,1.9,8)
  # Duct returns, fins, lower slats and a separate black centre carrier.
  for h in np.arange(205,479,11.):
   for seg in shapely.get_parts(cooler.buffer(-19.).intersection(shapely.LineString([[-600,h],[600,h]]))):
    if seg.length>10.:d.line('Steel',seg.coords,1.12,-79.,4)
  self.grille_web(d,cooler.buffer(-14.).intersection(box(-600,180,600,331)),198,311,-29.)
  for h in [452,469]:
   d.line('Gloss',[(-441,h),(-182,h-9),(0,h-10),(182,h-9),(441,h)],4.82,-26.,7,smooth=True)
  for z in np.arange(-427.,435.,79.):
   d.line('Gloss',[(z,432),(z,484)],2.93,-33.,5)
  rail=rounded([(-478,430),(-399,413),(-155,407),(0,404),(155,407),(399,413),(478,430),(434,325),(341,306),(-341,306),(-434,325)],11.)
  d.solid('Gloss',rail,.8,-35.,1.71,12.)
  d.line('Gloss',[(-411,303),(-226,300),(0,292),(226,300),(411,303)],6.7,-6.,8,smooth=True)
  # Pressed plate housing, bonnet edge and the upper lion.
  self.plate(d,False)
  roundel=Polygon(samples([0.,637.],78.,78.,77))
  d.solid('Gloss',roundel,9.4,-16.,2.1,13.)
  self.emblem(d,'crest',0.,637.,153.,153.,11.3)
  d.outline('Bright',roundel.buffer(-3.5),2.34,11.8,9)
  self.emblem(d,'paint',-382.,383.,119.,31.,3.62)
  d.line('Shadow',[(-814,810),(-773,803),(-649,756),(-516,713),(-421,681),(-382,717),(-343,726),(-120,727),(0,727),(120,727),(343,726),(382,717),(421,681),(516,713),(649,756),(773,803),(814,810)],2.37,1.71,7)
  for s in (-1,1):
   self.headlamp(d,holes['lamp'+str(s)],s)
   a=holes['inlet'+str(s)]
   d.fill('Well',a,-69.)
   d.border('Gloss',a,0.,-69.)
   d.outline('Paint',a,3.87,1.53,7)
   d.outline('Gloss',a.buffer(-6.),4.91,-1.,7)
   # The recessed return above the light is body colour.
   brow=symmetry(rounded([(518,351),(521,424),(605,461),(730,493),(802,501),(814,469),(807,388),(695,365),(610,343),(537,325)],14.),s)
   d.solid('Paint',brow,2.14,-48.,2.64)
   d.line('Gloss',[(s*535,337),(s*604,337),(s*704,357),(s*807,384)],6.66,1.8,7,smooth=True)
   d.line('Shadow',[(s*542,335),(s*622,354),(s*760,375),(s*844,392)],2.71,1.92,7,smooth=True)
   d.line('Bright',[(s*526,217),(s*572,217),(s*679,220),(s*768,233),(s*818,255),(s*839,324)],10.76,2.29,9,smooth=True)
   d.line('Gloss',[(s*530,224),(s*624,230),(s*738,239),(s*801,255),(s*831,315)],8.74,1.4,7,smooth=True)
   side=symmetry(rounded([(559,263),(575,307),(597,326),(806,365),(807,336),(791,307),(750,292),(608,265)],11.),s)
   d.solid('Gloss',side,1.,-41.,3.61)
   bar=symmetry(rounded([(575,278),(596,318),(791,355),(785,325),(773,314),(625,281)],9.),s)
   d.solid('Steel',bar,1.86,-15.)
   d.outline('Silvered',bar,1.64,4.,6)
   for t in range(6):
    z=609+29*t;h=301+5.6*t
    p=d.pos([s*z,h],3.4)
    self.ball('Satin',p,[19,31,31],13,7)
    d.solid('Daylight',Polygon(samples([s*z,h],10.7,8.91,18)),11.,8.)
    for i in [-9,-4,1,6,11]:d.line('Bead',[(s*(z+i),h-11),(s*(z+i+1),h+11)],.85,12.,4)
    d.line('Bead',[(s*(z-12),h-12),(s*(z-7),h+12)],1.1,11.,5)
   d.fill('Clear',bar.buffer(-1.),14.,7.)
   d.solid('Gloss',symmetry(panel(635.,240.,777.,277.,13.),s),-14.,-38.)
   for z,h,dep in [(817,477,1.9),(325,329,2.4)]:
    k=Polygon(samples([s*z,h],10.6,10.6,22))
    d.outline('Shadow',k,1.65,dep,6)
    d.fill('Gloss' if z<500 else 'Paint',k,dep+.8)
  d.line('Gloss',[(-878,162),(-784,177),(-562,164),(0,162),(562,164),(784,177),(878,162)],8.1,2.3,9,smooth=True)
 def headlamp(self,d,sh,s):
  # The wide reflector sits inboard. The dipped projector is surrounded by
  # a twin bezel. The turn bulb is behind the ribbed outside corner.
  gasket=symmetry(rounded([(449,573),(410,577),(403,594),(429,665),(490,689),(457,615)],7.),s)
  d.solid('Gloss',gasket,1.8,-3.,1.2)
  d.fill('Well',sh,-88.,12.);d.border('Gloss',sh,2.,-88.)
  d.outline('Rubber',sh,4.47,1.14,8)
  d.outline('Bright',sh.buffer(-5.6),2.21,-3.,7)
  core=sh.buffer(-9.)
  d.solid('Gunmetal',core,-58.,-76.)
  main=symmetry(rounded([(493,624),(508,672),(529,699),(581,712),(614,706),(630,665),(619,625),(607,615),(516,610)],16.),s)
  centre=np.array([562.*s,660.])
  d.outline('Silvered',main,3.87,-9.,8)
  a=trace(main,4.2 if self.detail<2 else 2.42)
  r=np.linspace(.01,1.,13)[:,None]
  b=centre+(a[None,:,:]-centre)*r[...,None]
  depth=54.-43.*r*r+np.where(np.arange(len(a))%2==1,1.85,0.)
  self.sheet('Silvered',d.pos(b)+P(depth,0.,0.),[-1.,0.,0.],loop=[1])
  for p in a[::3]:
   ts=np.linspace(.22,.96,6)
   q=centre+(p-centre)*ts[:,None]
   self.tube('Bead',d.pos(q)+P(51.-42.*ts**2,0.,0.),.91,5)
  for z in np.arange(500.,628.,8.35):
   v=main.intersection(shapely.LineString([(s*z,584),(s*z,736)]))
   if v.length>4:d.line('Alloy',v.coords,1.68,-8.,5)
  pos=d.pos(centre)+P(42.,0.,0.)
  self.rod('Full beam',pos,pos+P(-21.,0.,0.),14.,24)
  self.ball('Clear',pos+P(-21.,0.,0.),[12.,36.,37.],23,12)
  # The small forward-facing cup follows only part of the wing sweep.
  centre=np.array([s*716.,678.])
  p=d.pos(centre,-36.)
  axis=unit(P(-1.,.001,s*.303))
  self.lathe('Gloss',p,axis,[(-43.,37.),(-42.,68.),(-37.,71.),(8.,67.),(16.,56.),(26.,51.),(26.,32.),(13.,30.),(-17.,31.)],48)
  self.lathe('Bright',p,axis,[(-26.,65.),(-6.,64.),(12.,56.),(22.,50.),(24.,49.),(22.,46.),(19.,44.),(21.,43.),(24.,43.),(25.,41.),(24.,38.)],52)
  self.lathe('Satin',p,axis,[(22.,40.),(28.,39.),(29.,38.),(28.,35.1),(23.,34.)],48)
  self.rod('Lamp',p+axis*16.,p+axis*24.,35.2,41)
  for k in range(3):
   # Concentric rings and the shield behind the projector lens.
   self.lathe('Satin' if k%2==0 else 'Gloss',p,axis,[(24.2,32.-k*4.4),(25.6,31.-k*4.4),(25.,29.6-k*4.4)],38)
  self.lathe('Silvered',p,axis,[(8.,64.),(13.,61.),(25.,54.),(24.,52.)],47)
  self.lathe('Lamp',p,axis,[(25.,22.),(29.,13.),(32.,6.),(33.,.1)],32)
  self.lathe('Silvered',p,axis,[(31.,14.),(31.4,13.),(31.3,12.)],30, start=.8,stop=2.25)
  self.ball('Projector glass',p+axis*21.,[32.,73.,73.],32,17,rot(1,s*.21))
  d.line('Bright',[(s*624,611),(s*649,680),(s*671,714),(s*709,739),(s*762,749)],3.6,-6.,8,smooth=True)
  wire(self,True,d.pos(centre,7.),s*.091)
  brow=symmetry(rounded([(484,658),(511,697),(805,792),(826,772),(801,758),(716,743),(573,696),(516,678)],7.),s)
  d.solid('Silvered',brow,-7.,-38.)
  d.line('Bright',[(s*502,683),(s*625,720),(s*757,756),(s*814,772)],3.11,-3.1,7,smooth=True)
  d.line('Position',[(s*512,693),(s*623,727),(s*746,769),(s*803,780)],3.86,-1.24,8,smooth=True)
  edge=symmetry(rounded([(777,642),(794,748),(814,778),(839,757),(862,702),(851,662),(825,634),(791,615)],11.),s)
  d.solid('Bright',edge,-22.,-49.)
  # Stamped prism border and a shielded amber bulb, behind the clear corner.
  for y in np.arange(627.,764.,7.8):
   for seg in shapely.get_parts(edge.intersection(shapely.LineString([(733*s,y-11),(873*s,y+12)]))):
    if seg.length>1:d.line('Satin',seg.coords,1.22,-12.,5)
  d.outline('Silvered',edge,3.9,-4.2,8)
  d.solid('Amber',Polygon(samples([823.*s,684.],14.7,18.1,32)),-13.,-24.)
  d.fill('Amber glass',symmetry(rounded([(801,669),(839,689),(839,659),(810,630),(788,637)],7.),s),-8.)
  for z in np.arange(778.,854.,7.):
   v=edge.intersection(shapely.LineString([(s*(z-8),570),(s*(z+7),773)]))
   if v.length>2.:
    d.line('Clear',v.coords,2.6,-3.,6)
    d.line('Bead',v.coords,.71,-4.,5)
  d.line('Silvered',[(s*460,583),(s*632,610),(s*758,611),(s*828,630),(s*864,684)],3.82,-2.8,8,smooth=True)
  d.fill('Clear',sh.buffer(-1.8),2.81,8.)
 def plate(self,d,back):
  h=767. if back else 342.
  depth=-22. if back else 13.
  # Number plate is a separate flat part, slightly clear of the carrier.
  c=d.pos([0.,h],depth)
  n=1. if back else -1.
  if not back:c[0]=-1.
  self.box('Gloss',c+P(-7.*n,0,0),[22.,138.,388.],5.)
  self.box('Ink',c+P(4.*n,0,0),[2.,126.,372.],.9)
  u,v=uvgrid(6,3)
  self.art('back' if back else 'front',c+P(5.6*n,(v-.5)*126.,(u-.5)*372.),[n,0,0])
  for j in (-1.,1.):
   p=c+P(5.55*n,53.,139*j)
   self.rod('Steel',p,p+P(1.44*n,0.,0.),3.83,9)
 def rear(self):
  d=self.ends[1]
  glass=rounded([(-633,1060),(-664,1104),(-685,1289),(-671,1339),(-583,1343),(583,1343),(671,1339),(685,1289),(664,1104),(633,1060)],16.)
  tub=rounded([(-316,857),(-292,685),(-256,669),(256,669),(292,685),(316,857)],21.)
  tail=rounded([(630,753),(629,811),(627,865),(621,938),(619,993),(751,1005),(816,993),(855,958),(881,904),(903,757),(827,750),(738,748)],12.)
  cuts=dict(window=glass,plate=tub)
  for s in (-1,1):cuts['lamp'+str(s)]=symmetry(tail,s)
  d.shell(self.endplate(1),cuts,16.)
  d.glazing(glass,'Privacy',11.,7.2)
  for k in range(12):
   h=1076+22*k
   d.line('Heater',[(-614,h),(0,h-1.),(614,h)],.86,-9.1,4)
  d.border('Paint',tub,0.,-50.);d.fill('Paint',tub,-50.)
  d.outline('Paint',tub,3.4,1.2)
  self.plate(d,True)
  d.solid('Satin',panel(-624,839,624,883,4.),10.,-12.,1.7)
  d.line('Silvered',[(-626,879),(0,875),(626,879)],4.92,9.,7,smooth=True)
  d.line('Bright',[(-626,846),(0,842),(626,846)],3.72,8.4,7,smooth=True)
  d.solid('Gloss',panel(-226,827,226,839,5.),5.,-12.)
  for s in [-1,1]:
   d.solid('Plate lamp',symmetry(panel(105,826,168,839,3.),s),7.,-1.,1.9)
  self.emblem(d,'crest',0.,959.,116.,116.,3.1)
  self.emblem(d,'script',-483.,810.,163.,40.,2.)
  self.emblem(d,'mBadge',486.,809.,107.,32.,2.)
  # Single arm, pivot, heater and blade at the base of the steep backlight.
  d.line('Rubber',[(0,1097),(-47,1091),(-226,1086),(-390,1082)],7.7,13.,8,smooth=True)
  d.line('Gloss',[(-161,1079),(-381,1077),(-569,1076)],5.27,10.,7)
  p=d.pos([0.,1097.],3.)
  self.rod('Gloss',p,p+P(28,16,0),14.2,19)
  d.line('Shadow',[(-697,1077),(-639,1038),(-616,987),(-620,846),(-618,732),(-594,567),(-579,548),(-536,543),(-278,538),(0,536),(278,538),(536,543),(579,548),(594,567),(618,732),(620,846),(616,987),(639,1038),(697,1077)],2.41,.95,7)
  d.line('Shadow',[(-639,1038),(-280,1034),(280,1034),(639,1038)],2.11,1.6,7,smooth=True)
  for s in (-1,1):
   self.tail_light(d,s,cuts['lamp'+str(s)])
   d.line('Shadow',[(s*635,744),(s*756,739),(s*855,742),(s*906,746)],1.87,.6,6,smooth=True)
   for z in (204,652,826):
    p=d.pos([s*z,504. if z!=826 else 470.])
    self.rod('Shadow',p,p+P(4.,0.,0.),12.2,18)
    self.rod('Paint',p+P(3.,0.,0.),p+P(5.,0.,0.),10.6,18)
  # Body coloured roof spoiler with a lower lip, a hidden stop bar
  # and an upper surface that curves around both sides of the glazing.
  u,v=uvgrid(58,18)
  z=1294*(u-.5)
  x=4474.-54.*(z/647.)**2+125.*np.cos(2*pi*v)
  y=1419.-26.*(z/647.)**2+22.*np.sin(2*pi*v)-13.*np.cos(2*pi*v)
  wing=P(x,y,z)
  self.sheet('Paint',wing,wing-wing[:-1].mean(0),loop=[0])
  for row in (0,-1):
   c=wing[:,row]
   self.sheet('Paint',np.stack([c,np.broadcast_to(c[:-1].mean(0),c.shape)]),[0,0,-1 if row==0 else 1])
  self.ball('Gloss',[4591.,1394.,0.],[27.,17.,466.],28,12,pow=.44)
  self.ball('Brake',[4601.,1394.,0.],[13.,15.,416.],26,11,pow=.44)
  # Textured black valance curving up around two pairs of exhaust tips.
  apron=rounded([(-800,245),(-779,301),(-717,341),(-552,349),(552,349),(717,341),(779,301),(800,245),(528,249),(492,276),(-492,276),(-528,249)],16.)
  d.solid('Shadow',apron,7.,-11.,3.4)
  for j in range(3):
   h=289+20*j
   d.line('Gloss',[(-500,h+1),(0,h-1),(500,h+1)],5.,8.,7,smooth=True)
  for s in (-1.,1.):
   a=symmetry(rounded([(533,327),(553,349),(694,346),(743,332),(728,318),(558,317)],6.),s)
   d.solid('Lens',a,12.,6.,1.)
   d.fill('Red glass',a.buffer(-2.),13.4)
   self.ball('Steel',[4371.,282.,s*569.],[497.,145.,314.],26,13,pow=.58)
   for z in (566.,668.):
    root=d.pos([z*s,244.]);p=P(root[0]+16.,239.,root[2])
    q=P(4466.,248.,p[2]*.95)
    axis=unit(q-p)
    self.lathe('Bright',p,axis,[(-2.,43.),(-2.,45.),(2.,46.),(61.,46.),(85.,40.),(143.,40.)],36)
    self.lathe('Well',p,axis,[(-1.,42.5),(80.,40.9),(129.,21.),(132.,.1)],36,inside=True)
    self.rod('Steel',p+axis*126.,q,38.,20)
    self.light('jets',p,0.,-.075,1.,.043)
  z=np.linspace(-462.,462.,69)
  h=214+34*(z/462.)**4
  edge=d.map(z,np.zeros_like(z)+250.,4.)
  self.sheet('Well',np.stack([edge,edge+P(-11,h-250.,0.),edge+P(-260,h-250.,0.)]),[1,-1,0])
  for z in np.arange(-384,386,96):
   self.box('Shadow',[4666.,226.,z],[224.,45.,7.],2.6)
 def tail_light(self,d,s,sh):
  d.fill('Oxblood',sh,-42.,14.);d.border('Gloss',sh,0.,-43.)
  d.outline('Rubber',sh,4.17,1.3,7)
  d.outline('Lens',sh.buffer(-5.),3.2,-2.7,7)
  core=sh.buffer(-9.1)
  bar=symmetry(rounded([(639,840),(639,880),(772,881),(789,868),(799,835)],6.),s)
  below=core.intersection(box(-909,735,909,837))
  above=core.intersection(box(-909,883,909,992))
  d.solid('Reflector',core,-22.,-39.)
  for stack,z,h,mat in [(below,724.,795.,'Brake'),(above,724.,925.,'Dual')]:
   ring=Polygon(samples([z*s,h],61.,33.))
   d.fill(mat,ring,-11.,7.)
   d.outline('Lens',ring,4.5,-11.,7)
   for m in (.69,.87):
    d.outline('Reflector',Polygon(samples([z*s,h],61.*m,33.*m)),1.9,-8.,6)
   for n in np.arange(640.,900.,7. if self.detail==1 else 4.6):
    g=stack.intersection(shapely.LineString([(n*s,706),(n*s,995)]))
    for seg in shapely.get_parts(g):
     if seg.length>5.:d.line('Red glass',seg.coords,2.01,-4.2,5)
   for n in np.arange(712.,975.,8.):
    g=stack.intersection(shapely.LineString([(-910,n),(910,n)]))
    if g.length>4.:d.line('Lens',g.coords,1.04,-6.7,4)
  d.solid('Satin',bar,-13.,-24.,1.2)
  d.fill('Reverse',symmetry(panel(644.,844.,723.,876.,3.),s),-4.)
  d.fill('Amber',symmetry(panel(731.,846.,767.,867.,7.),s),-8.)
  for n in np.arange(644.,797.,6.):
   g=bar.intersection(shapely.LineString([(s*n,796),(s*n,920)]))
   if g.length>3.:d.line('Bead',g.coords,1.72,-2.,5)
  d.fill('Clear',bar,3.72,9.)
  # Deep barrel, return bevels and reflector flutes. Directly visible
  # through the clear reversing lens and both red cover sections.
  for n in np.arange(843.,881.,5.6):
   path=bar.intersection(shapely.LineString([[-808,n],[808,n]]))
   if path.length>1.:d.line('Bright',path.coords,1.53,-.4,5)
  for n in (876,855,837):
   d.line('Oxblood',[(s*799,n),(s*842,n+2),(s*862,n+6)],2.34,.95,6)
  for n in range(7):
   z=655.+n*17.6
   for h in [917.,938.]:
    tile=Polygon(samples([s*z,h],7.45,8.2,12))
    d.fill('Rear guides',tile,-1.,5.)
    d.outline('Lens',tile,1.44,.6,6)
  d.line('Oxblood',[(s*640,894),(s*747,893),(s*775,889),(s*804,867)],3.42,1.63,7,smooth=True)
  d.line('Oxblood',[(s*645,831),(s*758,829),(s*796,812),(s*796,790),(s*740,779)],3.73,1.43,7,smooth=True)
  for t in (0.,4.7,9.35):
   d.line('Rear guides',[(s*650,966+t),(s*751,961+t),(s*813,929+t),(s*(842+t),879),(s*(872+t),785),(s*849,773+t)],3.6,1.4,7,smooth=True)
  d.outline('Bright',bar,1.47,3.85,6)
  d.line('Lens',[(s*658,969),(s*764,967),(s*802,933),(s*827,874),(s*838,815),(s*807,781),(s*762,769),(s*667,770)],7.25,-3.,8,smooth=True)
  d.line('Bright',[(s*772,952),(s*793,920),(s*808,882),(s*819,851)],1.59,1.52,6,smooth=True)
  d.line('Lens',[(s*779,962),(s*813,920),(s*823,865),(s*842,791)],2.45,6.,6,smooth=True)
  d.fill('Red glass',sh.buffer(-3.).difference(bar),3.52,10.)
  wire(self,False,d.pos([s*728.,782.],8.),s*.067)
 def interior(self):
  # Estate cabin and luggage floor. The right-hand position is from the
  # stock Redline cabin. Hold the dashboard to the photographed right side.
  self.box('Dash',[2906,366,0],[3322,110,1455],42)
  self.box('Well',[2478,505,0],[1245,171,229],41)
  self.box('Leather',[2534,659,0],[468,192,215],41)
  self.box('Suede',[4012,684,0],[1030,74,1265],24)
  self.box('Leather',[3466,737,0],[182,566,1377],66,rot(2,-.235),2)
  self.box('Leather',[3208,492,0],[491,129,1368],56)
  self.ball('Dash',[1648,773,0],[483,219,1566],29,13,pow=.55)
  self.ball('Dash',[1783,866,386],[271,111,478],20,9,pow=.76)
  for s in (-1,1):
   for x,z in [(2294,401),(3291,423)]:
    self.box('Leather',[x,463,z*s],[509,149,515],57,cuts=2)
    self.ball('Suede',[x,530,z*s],[417,85,343],19,10,pow=.53)
    p=P(x+191,795,z*s)
    self.ball('Leather',p,[198,680,514],24,15,rot(2,-.234),.55)
    self.ball('Suede',p+P(-76,15,0),[81,590,377],21,16,rot(2,-.234),.62)
    for sign in (-1,1):
     self.ball('Leather',p+P(-43,-50,sign*203),[194,517,133],19,11,rot(2,-.201),.64)
     self.rod('Steel',p+P(56,215,sign*65),p+P(105,437,sign*65),6.,10)
    self.ball('Leather',p+P(93,345,0),[145,201,258],23,10,pow=.57)
   self.box('Dash',[2527,687,718*s],[1749,408,84],28)
   self.box('Leather',[3888,678,698*s],[1207,542,119],36)
   self.box('Gloss',[2724,710,s*656],[1049,83,104],26)
  ctr=P(2041,845,377);normal=unit(P(1.,.364,0))
  self.rod('Gloss',ctr-201*normal,ctr,41.,17)
  _,e,f=normal_frame(normal)
  a=np.linspace(0.,pi*2.,73)
  self.tube('Leather',ctr+177.*(np.cos(a[:,None])*e+np.sin(a[:,None])*f),18.6,11,True,normal)
  for vec in [e,-e,-f]:self.rod('Leather',ctr,ctr+170*vec,22.,12)
  self.ball('Leather',ctr,[74,147,181],20,12,pow=.68)
  self.ball('Gloss',[2325,1266,0],[85,72,268],17,9,pow=.55)
  self.rod('Gloss',[2325,1276,0],[2247,1351,0],13.,8)
if __name__=='__main__':
 import argparse
 from glb import export
 opts=argparse.ArgumentParser()
 opts.add_argument('--master',action='store_true')
 opts.add_argument('--out',type=Path,default=root.parent/'dev'/'estate06'/'study'/'16.glb')
 args=opts.parse_args()
 car=VF(2 if args.master else 1).build()
 export(car,args.out)
 print(car.before_mm,'before calibration, millimetres',len(car.glass_mm),'panes')
