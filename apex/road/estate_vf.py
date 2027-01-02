"""VF II SS V Redline Sportwagon, MY16 automatic, Red Hot.
Profile construction in mm, x from the front bumper towards the tailgate.
The Sportwagon owns all three apertures, both return surfaces and roofline.
"""
from estate_body import *
from pathlib import Path
from panels import wire
spec=dict(id=16,name='SS V Redline',title='2016 Holden Commodore VF II SS V Redline Sportwagon',paint='Red Hot',colour='cb1015',
 dimensions=[4937,1898,1474,2915,879,1593,1590],tyres=[245,40,19,275,35,19],discs=[355,360])
class OuterPanel(Surface):
 # Common heights keep the side-to-end joints closed across the swage.
 # Insets and curved hardware retain their own sampling intervals.
 def fill(self,mat,shape,offset=0.,step=31.):
  if mat!='Paint' or offset:
   return super().fill(mat,shape,offset,step)
  spacing=step*(.72 if self.b.detail>1 else 1.)
  heights=np.linspace(136.,1444.,117 if self.b.detail>1 else 77)
  # Match both end panels to the canopy's transverse coordinates.
  # region pads its station grid by 2 mm at each edge. Keep the full
  # grid on the nose and spoiler joins, every other row on the roof.
  count=176 if self.b.detail>1 else 128
  mapper=self.f
  if self.name=='canopy':
   rows=np.linspace(-702.,702.,count+1)
   heights=rows[::2]
   edge=np.clip(rows,-700.,700.)
   rim=[(self.b.F,z) for z in edge]+[(self.b.R,z) for z in edge[::-1]]
   shape=Polygon(rim,shape.interiors)
  elif self.name in ('front','rear'):
   from shapely.affinity import scale
   factor=shape.bounds[2]/700.
   shape=scale(shape,xfact=1./factor,origin=(0.,0.))
   mapper=lambda z,h:self.f(z*factor,h)
   spacing=1400./(count-.5)
  return region(self.b,mat,shape,mapper,self.axis,cross=heights,step=spacing)

class VF(Estate):
 def surface_setup(self):
  super().surface_setup()
  def outer(d):return OuterPanel(self,d.f,d.axis,d.name)
  self.upper=outer(self.upper)
  self.sides={s:outer(d) for s,d in self.sides.items()}
  self.ends=[outer(d) for d in self.ends]

 # Fields are the side station, height at side, height at centre, offset
 # at centre. All stations, including the bumper returns, are continuous.
 profile=[
  (456,811,811,-285),(561,824,842,-273),(770,858,898,-246),(971,884,915,-218),
  (1223,905,936,-170),(1421,923,953,-143),(1524,951,963,-125),
  (1707,1087,1099,-119),(1911,1209,1227,-108),(2121,1309,1333,-95),
  (2285,1367,1392,-83),(2460,1394,1435,-66),(2656,1414,1454,-46),
  (2911,1424,1468,-27),(3260,1425,1474,-2),(3552,1433,1473,15),
  (3977,1425,1464,27),(4198,1413,1448,38),(4328,1404,1431,34),(4384,1399,1418,23),(4412,1393,1393,9)]
 floorline=[(456,148),(578,146),(880,150),(1248,145),(1530,144),(2580,155),(3380,168),(3790,190),(4173,222),(4412,224)]
 arch=[373.,375.];arch_lift=[18.,14.]
 end_width=(885.,906.)
 return_shape=[(.335,.635,10),(.188,.226,9)]
 end_curve=[fit([(148,72),(174,34),(207,45),(260,62),(379,6),(423,1),(460,6),(504,27),(528,49),(557,47),(619,45),(686,51),(720,73),(745,91),(781,117),(800,143),(811,171)]),
  fit([(241,4850),(291,4882),(338,4908),(387,4930),(423,4937),(456,4930),(499,4906),(534,4897),(603,4892),(783,4889),(881,4874),(922,4866),(1015,4840),(1055,4807),(1101,4757),(1258,4552),(1356,4444),(1393,4421)])]
 section=fit([(30,850),(142,873),(183,890),(223,897),(245,894),(259,892),(286,899),(321,904),(362,900),(440,904),(621,918),(720,923),(808,926),(854,923),(896,909),(908,903),(920,874),(932,849),(959,840),(1080,803),(1224,750),(1360,691),(1410,651),(1456,613),(1493,588),(1595,548)])
 waist=fit([(456,-63),(821,-40),(1133,-21),(1504,0),(2040,18),(2740,45),(3215,65),(3617,81),(4148,92),(4412,95)])
 inset=fit([(456,-32),(744,-11),(920,1),(1430,0),(2250,0),(2940,2),(3432,-1),(3800,2),(4139,-12),(4327,-30),(4412,-34)])
 post=fit([(850,892),(911,896),(954,891),(979,883),(1004,868),
           (1030,843),(1051,827),(1080,815),(1130,796),(1180,773)])
 def breadth(self,x,h):
  x,h=np.broadcast_arrays(x,h)
  ch=h-self.waist(x)*soften((h-265.)/628.)
  w=self.section(ch)+self.inset(x)*(1.-.68*soften((h-791.)/300.))
  for j,c in enumerate(self.axles):
   r=np.hypot(x-c,np.maximum(h-self.rad[j],0.))
   w+=(23.2+20.*(1.-soften((h-255.)/340.)))*np.exp(-((r-self.arch[j]-5.)/72.)**2)
   w+=2.4*np.exp(-((r-self.arch[j]-47.)/36.)**2)
  w+=7.6*soften((x-1180.)/300.)*soften((3440.-x)/337.)*np.exp(-((h-(254.+(x-1500.)*.011))/31.)**2)
  w+=6.7*np.exp(-((ch-833.)/21.)**2)
  w-=2.5*np.exp(-((ch-388.)/59.)**2)*soften((x-1390.)/359.)*soften((3300.-x)/500.)
  w-=soften((x-802.)/-330.)*19.*soften((h-502.)/285.)
  w+=14.*soften((835.-x)/375.)*soften((701.-h)/223.)
  w-=soften((x-4040.)/361.)*(18.*soften((ch-880.)/285.)+41.*soften((444.-h)/193.))
  # Keep a defined break under the backlight with a soft rolled D post.
  w+=5.*soften((x-3580.)/622.)*soften((h-1050.)/229.)
  w-=10.*soften((x-4050.)/400.)*np.exp(-((h-963.)/78.)**2)
  w-=29.*soften((x-3910.)/502.)*soften((h-1084.)/323.)
  blend=soften((x-4143.)/269.)*soften((h-856.)/80.)*soften((1147.-h)/58.)
  w=lerp(w,self.post(h)+.052*(4412.-x),blend)
  for c,hc in self.handles:
   w-=7.8*np.exp(-((x-c)/203.)**4-((h-hc)/67.)**4)
  return w
 def __init__(self,detail=1):
  super().__init__(spec,detail)
  self.vf_redline=True
  from transfer import prepare
  prepare(self)
  self.rig.update(neon=[],markers=[],gaze=[0,1,1,1])
  self.openings=[
   rounded([(1588,934),(1718,1022),(1854,1101),(2002,1188),(2162,1257),(2301,1307),(2459,1345),(2672,1370),(2588,1005),(2561,1003),(1781,947)],17.),
   rounded([(2718,1023),(2802,1376),(3030,1383),(3310,1387),(3574,1382),(3659,1070)],14.),
   rounded([(3656,1372),(3807,1357),(3980,1328),(4117,1283),(4218,1223),(4314,1103),(4305,1087),(3738,1071)],20.)]
  self.screens=[rounded([(1602,-625),(1628,-629),(1889,-621),(2148,-611),
    (2257,-597),(2293,-552),(2314,-291),(2321,0),(2314,291),(2293,552),
    (2257,597),(2148,611),(1889,621),(1628,629),(1602,625),
    (1585,436),(1580,0),(1585,-436)],33.)]
 def emblem(self,d,tag,z,y,w,h,dep):
  u,v=uvgrid(24,10)
  g=d.map(z+w*(u-.5),y+h*(v-.5),dep)
  self.art(tag,g,d.axis)
 # The pressed centre rises continuously up to the scuttle. The two
 # shallow folds taper out before the leading edge, between the wings.
 bonnet=fit([(456,0),(561,2.5),(770,5.5),(971,18.6),(1100,26.),
             (1223,33.),(1360,40.),(1421,44.),(1490,45.),(1524,43.),
             (1580,27.),(1675,0.),(4412,0.)])
 def top(self,x,z):
  p=super().top(x,z)
  u=z/700.
  press=soften((x-533.)/484.)*soften((1512.-x)/135.)
  ridge=158.+44.*soften((x-628.)/882.)
  h=4.4*soften((ridge-np.abs(z)+17.)/35.)
  shoulder=5.3*np.exp(-((np.abs(z)-567.)/44.)**2)
  p[...,1]+=self.bonnet(x)*(1.-.2*u**2-.8*u**14)+press*(h+shoulder)*(1.-u**14)
  # Match the end panel tangent across the nose and fade at the wing seam.
  front=np.maximum(x-456.,-1.)
  slope=(.041+.217*u**2+.183*u**4+.2*u**6+.145*u**8+.22*u**14+.68*u**16)*(1.-u**32)
  p[...,1]+=slope*front*np.exp(-front/17.)
  return p
 def rooftrim(self,d):
  for s in (-1.,1.):
   # Hood outer creases, shoulder and inset vent with individual vanes.
   d.line('Shadow',[(456,625*s),(550,615*s),(776,609*s),(1102,613*s),(1311,615*s),(1422,625*s),(1512,643*s)],2.43,1.1,6,smooth=True)
   # Mirror in panel space. Both long edges diverge towards the A posts.
   # The five transverse louvers sit inside a raised, rolled bezel.
   slit=rounded([(990,465*s),(1095,540*s),(1344,583*s),(1440,598*s),
                 (1442,536*s),(1324,511*s)],12.)
   d.solid('Gloss',slit,6.2,-3.,2.25)
   d.fill('Well',slit.buffer(-5.8),7.15,15.)
   for n in range(5):
    x=1117+61*n
    line=slit.buffer(-5).intersection(shapely.LineString([(x-46,440*s),(x+42,630*s)]))
    if line.length>1.:
     d.line('Gunmetal',line.coords,4.47,8.5,7)
     d.line('Gloss',line.coords,2.34,11.6,7)
   d.line('Gloss',[(2253,s*641),(2799,s*637),(3163,s*636),(3748,s*628),(4331,s*615)],4.1,1.,7)
   d.line('Paint',[(2290,s*649),(2912,s*645),(3931,s*637),(4316,s*628)],3.7,1.9,6)
  d.line('Shadow',[(1472,-617),(1451,0),(1472,617)],2.3,1.3,smooth=True)
  d.solid('Rubber',rounded([(1472,-630),(1459,0),(1472,630),(1597,633),(1576,0),(1597,-633)],11),1.1,-4.)
  for s in (-1.,1.):
   d.line('Gloss',[(1591,s*482),(1603,s*412),(1635,s*127),(1640,-s*48)],5.2,10.5,8,smooth=True)
   d.line('Rubber',[(1632,s*274),(1653,s*131),(1656,-s*239)],5.1,6.6,7,smooth=True)
  self.part='Fittings';self.origins[self.part]=self.origins['Shell']
  p=d.pos([4103.,0.])
  self.ball('Gloss',p+P(-31,7,0),[118,33,51],18,9)
  self.rod('Rubber',p+P(0,18,0),p+P(54,73,0),7.6,10)
  self.rod('Gloss',p+P(52,71,0),p+P(270,269,0),3.61,7)
  self.part='Shell'
 handles=[(2431,894),(3450,946)]
 def sidecuts(self,s,holes):
  for x,y in self.handles:holes['handle'+str(x)]=Polygon(samples([x,y],66.,45.,42))
  if s==1:holes['fuel']=Polygon(samples([4046.,906.],88.,87.))
  holes['gill']=rounded([(1311,692),(1378,692),(1474,390),(1465,371),(1404,371),(1361,483)],13.)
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
   x=1325.+t*11.
   d.line('Gloss',[(x,668-1.8*t),(x+27,538),(x+90,378)],3.12,-5.7,7,smooth=True)
  lens=rounded([(1332,621),(1394,614),(1403,583),(1340,590)],3.)
  d.solid('Satin',lens,1.4,-11.,1.88)
  d.fill('Amber',panel(1365,594,1385,611,2),3.)
  d.solid('Clear',lens,5.6,1.)
  for t in range(14):
   x=1336.+t*4.22
   d.line('Clear',[(x,617-t/2.),(x+6,593-t/2.)],1.23,5.89,5)
  # Bright window strip follows the complete arc of the fixed rear glass.
  head=[(1576,941),(1703,1034),(1842,1115),(1994,1201),(2153,1270),(2295,1320),(2452,1357),(2670,1382),(3070,1395),(3347,1399),(3585,1394),(3808,1370),(3981,1341),(4121,1296),(4230,1232),(4326,1111),(4323,1080),(4306,1074)]
  waist=[(4306,1074),(4100,1067),(3671,1057),(3028,1027),(2659,1004),(2186,967),(1806,936),(1583,925)]
  # Ceramic border on the inside of the fixed quarter window.
  quarter=self.openings[2].buffer(-9.)
  d.fill('Gloss',quarter.difference(quarter.buffer(-23.)),-9.4,19.)
  for row in [head,waist]:
   d.line('Gloss',row,8.05,1.3,7,smooth=True)
   d.line('Bright',row,4.02,6.8,7,smooth=True)
  # Separate dark B, C pillars, and a small opening behind rear door glass.
  for v in [[(2586,1003),(2670,1371),(2804,1378),(2720,1017)],[(3572,1382),(3658,1374),(3740,1070),(3657,1066)]]:
   d.solid('Gloss',rounded(v,4.),3.8,-2.,1.15,15.)
  d.line('Gloss',[(3462,1060),(3418,1382)],10.51,.3,8)
  d.line('Rubber',[(3450,1058),(3405,1381)],2.84,1.6,6)
  for gap in [[(2735,1375),(2651,1013)],[(3613,1381),(3656,1222),(3698,1060)]]:
   d.line('Shadow',gap,1.84,4.1,6,smooth=True)
  for row in [
   [(1529,251),(1504,557),(1511,759),(1532,890),(1580,956),(1725,1076),(1994,1228),(2282,1334),(2476,1373),(2735,1401)],
   [(2651,1013),(2630,944),(2601,609),(2601,259)],
   [(3698,1060),(3618,906),(3519,754),(3381,564),(3280,402),(3226,316),(3171,286),(3039,271)],
   [(1529,251),(2169,255),(2604,259),(3041,271)],
   [(4412,731),(4375,656),(4350,629),(4210,621),(4063,610)]]:
   d.line('Shadow',row,2.16,1.7,6,11.,smooth=True)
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
  self.emblem(d,'script',3174,461,177,37,1.9)
  self.mirror(s,d)
 def mirror(self,s,d):
  p=d.pos([1771.,981.])
  d.solid('Rubber',rounded([(1592,943),(1699,1029),(1764,1072),(1857,955),(1852,939)],12.),11.,-10.,1.)
  self.part='Mirrors';self.origins[self.part]=self.origins['Shell']
  o=p+P(26.,36.,s*150.)
  self.ball('Gloss',p+P(-11,-6,s*62),[129,53,157],21,9,pow=.63)
  self.ball('Paint',o,[158,116,210],28,14,pow=.66)
  self.ball('Gloss',o+P(7.,-35.,0.),[151,55,208],24,12,pow=.64)
  self.ball('Rubber',o+P(67.,-3.,0.),[37,110,209],26,13,pow=.62)
  self.ball('Silvered',o+P(84.,-3.,0.),[13,93,191],27,14,pow=.62)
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
  grille=rounded([(-419,692),(-380,726),(-340,728),(340,728),(380,726),(419,692),(383,620),(331,592),(207,571),(0,557),(-207,571),(-331,592),(-383,620)],21.)
  cooler=rounded([(-523,440),(-467,505),(-310,499),(0,498),(310,499),(467,505),(523,440),(474,332),(425,237),(382,202),(334,193),(183,177),(0,168),(-183,177),(-334,193),(-382,202),(-425,237),(-474,332)],32.)
  lens=rounded([(458,576),(463,607),(494,697),(635,747),(766,796),(792,798),(810,781),(825,740),(819,674),(800,642),(770,619),(710,603),(618,597),(514,580)],11.)
  inlet=rounded([(476,197),(507,215),(530,269),(551,304),(587,330),(696,355),(743,371),(754,381),(758,484),(776,508),(796,507),(815,475),(831,387),(833,314),(818,267),(785,227),(680,198),(579,185),(508,184)],22.)
  holes=dict(grille=grille,cooler=cooler)
  for s in (-1,1):
   holes['lamp'+str(s)]=symmetry(lens,s)
   holes['inlet'+str(s)]=symmetry(inlet,s)
  d.shell(self.endplate(0),holes,14.)
  d.fill('Well',grille,-49.,14.);d.border('Gloss',grille,0.,-49.)
  d.outline('Gloss',grille,9.6,-3.7,8)
  d.outline('Silvered',grille.buffer(-4.),5.47,4.7,8)
  d.outline('Gloss',grille.buffer(-16.),5.29,-2.5,8)
  self.grille_web(d,grille.buffer(-14.),574,708,-9.)
  # Align the deep duct with the airflow. Offsetting the turned lower
  # edge along the local normal would fold the throat back on itself.
  duct=Surface(self,lambda z,h:d.map(z,h)+P(97.,0.,0.),[-1,0,0],'duct')
  throat=trace(cooler,11.)
  duct.fill('Well',cooler,0.,16.)
  self.sheet('Gloss',np.stack([d.pos(throat,1.),duct.pos(throat)]),loop=[1])
  d.outline('Gloss',cooler,7.82,1.6,8)
  d.outline('Gloss',cooler.buffer(-6.9),5.9,4.6,8)
  d.outline('Silvered',cooler.buffer(-6.9),2.41,9.2,7)
  for strip in shapely.get_parts(cooler.buffer(-6.9).exterior.intersection(box(-540,150,540,487))):
   d.line('Silvered',strip.coords,5.1,6.2,8)
  d.outline('Gloss',cooler.buffer(-13.2),4.73,1.9,8)
  # Duct returns, fins, lower slats and a separate black centre carrier.
  for h in np.arange(205,479,11.):
   for seg in shapely.get_parts(cooler.buffer(-19.).intersection(shapely.LineString([[-600,h],[600,h]]))):
    if seg.length>10.:duct.line('Gunmetal',seg.coords,1.12,6.,4,16. if self.detail>1 else 31.)
  self.grille_web(d,cooler.buffer(-14.).intersection(box(-600,180,600,331)),198,311,-29.)
  for h in [452,469]:
   d.line('Gloss',[(-441,h),(-182,h-9),(0,h-10),(182,h-9),(441,h)],4.82,-26.,7,smooth=True)
  for z in np.arange(-427.,435.,79.):
   d.line('Gloss',[(z,432),(z,484)],2.93,-33.,5)
  rail=rounded([(-478,430),(-399,413),(-155,407),(0,404),(155,407),(399,413),(478,430),(434,325),(341,306),(-341,306),(-434,325)],11.)
  d.solid('Gloss',rail,.8,-18.,1.71,12.)
  d.line('Gloss',[(-411,303),(-226,300),(0,292),(226,300),(411,303)],6.7,-6.,8,smooth=True)
  # Pressed plate housing, bonnet edge and the upper lion.
  self.plate(d,False)
  roundel=Polygon(samples([0.,637.],68.,68.,77))
  d.solid('Gloss',roundel,9.4,-16.,2.1,13.)
  self.emblem(d,'crest',0.,637.,133.,133.,11.3)
  d.outline('Bright',roundel.buffer(-3.5),2.34,11.8,9)
  self.emblem(d,'paint',-382.,383.,119.,31.,3.62)
  d.line('Shadow',[(-792,810),(-764,802),(-643,754),(-496,703),(-421,692),(-382,732),(-343,735),(0,735),(343,735),(382,732),(421,692),(496,703),(643,754),(764,802),(792,810)],2.37,1.71,7)
  for s in (-1,1):
   self.headlamp(d,holes['lamp'+str(s)],s)
   a=holes['inlet'+str(s)]
   d.fill('Gloss',a,-14.,17.)
   d.border('Gloss',a,0.,-14.)
   d.outline('Paint',a,3.87,1.53,7)
   d.outline('Gloss',a.buffer(-6.),4.91,-1.,7)
   # The L-shaped garnish wraps up the outside of the running light.
   # Leave the painted return above the lamp continuous with the cheek.
   side=symmetry(rounded([(545,255),(571,307),(595,322),(750,360),(769,352),(762,307),(709,283),(570,254)],10.),s)
   d.solid('Gloss',side,-1.,-16.,2.88)
   for j in (0,1):
    d.line('Gloss',[(s*554,248.+j*22),(s*622,257.+j*22),(s*707,273.+j*22),(s*749,290.+j*22)],4.2,-2.4,7,smooth=True)
   blade=symmetry(rounded([(481,198),(527,203),(582,206),(671,218),(742,233),(770,251),(801,311),
                           (798,275),(784,247),(760,228),(696,209),(600,191),(532,186)],6.),s)
   d.solid('Bright',blade,3.1,-14.,2.1,9.)
   bar=symmetry(rounded([(561,283),(586,317),(732,358),(737,351),(722,323),(597,285)],7.),s)
   d.solid('Position',bar,1.86,-15.)
   d.outline('Silvered',bar,1.64,4.,6)
   for t in range(6):
    z=595+24*t;h=302.5+6.65*t
    p=d.pos([s*z,h],3.4)
    self.ball('Satin',p,[19,31,31],13,7)
    d.solid('Daylight',Polygon(samples([s*z,h],10.7,8.91,18)),11.,8.)
    for i in [-9,-4,1,6,11]:d.line('Bead',[(s*(z+i),h-11),(s*(z+i+1),h+11)],.85,12.,4)
    d.line('Bead',[(s*(z-12),h-12),(s*(z-7),h+12)],1.1,11.,5)
   d.fill('Clear',bar.buffer(-1.),14.,7.)
   for z,h,dep in [(708,461,1.4),(325,329,2.4)]:
    k=Polygon(samples([s*z,h],10.6,10.6,22))
    d.outline('Shadow',k,1.65,dep,6)
    d.fill('Gloss' if z<500 else 'Paint',k,dep+.8)
  # The chin has a body-colour rolled edge with a short central air dam.
  d.line('Paint',[(-861,160),(-753,152),(-510,154),(0,156),(510,154),(753,152),(861,160)],7.,2.3,8,smooth=True)
  z=np.linspace(-630.,630.,63)
  lip=d.map(z,np.full_like(z,151.),1.)
  drop=P(21.,-25.+19.*(z/630.)**4,0.)
  self.sheet('Rubber',np.stack([lip,lip+drop,lip+drop+P(29.,0.,0.)]),[-1,-1,0])
 def headlamp(self,d,sh,s):
  # The wide reflector sits inboard. The dipped projector is surrounded by
  # a twin bezel. The turn bulb is behind the ribbed outside corner.
  gasket=symmetry(rounded([(458,574),(451,578),(455,605),(487,688),(498,699),(468,609)],5.),s)
  d.solid('Gloss',gasket,1.8,-3.,1.2)
  d.fill('Well',sh,-88.,12.);d.border('Gloss',sh,2.,-88.)
  d.outline('Rubber',sh,4.47,1.14,8)
  d.outline('Bright',sh.buffer(-5.6),2.21,-3.,7)
  core=sh.buffer(-9.)
  d.solid('Gunmetal',core,-58.,-76.)
  main=symmetry(rounded([(485,618),(506,670),(519,686),(591,702),(605,695),(612,649),(605,624),(587,621),(504,607)],10.),s)
  centre=np.array([551.*s,655.])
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
  centre=np.array([s*703.,674.])
  p=d.pos(centre,-45.)
  axis=unit(P(-1.,.026,s*.482))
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
  d.line('Bright',[(s*614,604),(s*635,665),(s*654,703),(s*686,731),(s*754,746)],3.6,-6.,8,smooth=True)
  wire(self,True,d.pos(centre,7.),s*.091)
  brow=symmetry(rounded([(494,676),(505,699),(782,790),(799,774),(786,767),(713,745),(570,695),(518,684)],7.),s)
  d.solid('Silvered',brow,-7.,-38.)
  d.line('Bright',[(s*501,687),(s*625,723),(s*747,765),(s*795,778)],3.11,-3.1,7,smooth=True)
  d.line('Position',[(s*506,694),(s*623,731),(s*746,773),(s*790,784)],3.86,-1.24,8,smooth=True)
  edge=symmetry(rounded([(759,643),(776,730),(791,763),(807,747),(810,706),(801,663),(789,642),(773,628)],11.),s)
  d.solid('Bright',edge,-22.,-49.)
  # Stamped prism border and a shielded amber bulb, behind the clear corner.
  for y in np.arange(627.,764.,7.8):
   for seg in shapely.get_parts(edge.intersection(shapely.LineString([(733*s,y-11),(873*s,y+12)]))):
    if seg.length>1:d.line('Satin',seg.coords,1.22,-12.,5)
  d.outline('Silvered',edge,3.9,-4.2,8)
  d.solid('Amber',Polygon(samples([793.*s,682.],14.7,18.1,32)),-13.,-24.)
  d.fill('Amber glass',symmetry(rounded([(770,663),(804,687),(803,664),(790,642),(770,651)],7.),s),-8.)
  for z in np.arange(761.,811.,7.):
   v=edge.intersection(shapely.LineString([(s*(z-8),570),(s*(z+7),773)]))
   if v.length>2.:
    d.line('Clear',v.coords,2.6,-3.,6)
    d.line('Bead',v.coords,.71,-4.,5)
  d.line('Silvered',[(s*467,582),(s*620,603),(s*729,614),(s*778,631),(s*807,670)],3.82,-2.8,8,smooth=True)
  d.fill('Clear',sh.buffer(-1.8),2.81,8.)
 def plate(self,d,back):
  h=742. if back else 322.
  depth=-22. if back else 13.
  # Number plate is a separate flat part, slightly clear of the carrier.
  c=d.pos([0.,h],depth)
  n=1. if back else -1.
  if back:
   self.box('Gloss',c+P(-24.,0.,0.),[31.,115.,321.],5.)
  else:
   c[0]=-1.
   self.box('Gloss',c+P(43.,0.,0.),[66.,91.,333.],6.)
  self.box('Gloss',c+P(-7.*n,0,0),[22.,138.,388.],5.)
  self.box('Ink',c+P(4.*n,0,0),[2.,126.,372.],.9)
  u,v=uvgrid(6,3)
  self.art('back' if back else 'front',c+P(5.6*n,(v-.5)*126.,(u-.5)*372.),[n,0,0])
  for j in (-1.,1.):
   p=c+P(5.55*n,53.,139*j)
   self.rod('Steel',p,p+P(1.44*n,0.,0.),3.83,9)
 def face(self,i,z,y):
  p=super().face(i,z,y)
  if i:
   # Roll the tailgate into its lower seal and return the undertray
   # forward behind the open exhaust pockets.
   a=np.abs(z)
   t=a/self.end_width[1]
   # Keep depth under the outer end of the hatch bar before the return
   # sweeps around the fluted outside corner of the lens.
   p[...,0]+=82.*t**4*(1.-t**8)*soften((y-540.)/210.)*soften((1110.-y)/157.)
   dist=np.hypot(np.maximum(a-619.,0.),np.maximum(557.-y,0.))-69.
   p[...,0]-=6.1*np.exp(-(dist/18.)**2)*soften((735.-y)/115.)
   pocket=soften((a-456.)/49.)*soften((767.-a)/45.)*soften((277.-y)/51.)
   p[...,0]=lerp(p[...,0],4540.,pocket)
  return p
 def rear(self):
  d=self.ends[1]
  glass=rounded([(-717,1046),(-720,1074),(-725,1197),(-729,1328),(-721,1356),(-693,1371),
                 (-561,1380),(-286,1387),(0,1389),(286,1387),(561,1380),(693,1371),
                 (721,1356),(729,1328),(725,1197),(720,1074),(717,1046),(0,1048)],16.)
  tub=rounded([(-365,835),(-338,654),(-320,636),(-290,629),(290,629),(320,636),(338,654),(365,835)],14.)
  tail=rounded([(696,729),(694,821),(690,914),(684,983),(759,990),(829,985),(864,958),(882,917),
                (894,854),(901,761),(883,742),(835,733),(751,729)],11.)
  cuts=dict(window=glass,plate=tub)
  for s in (-1,1):cuts['lamp'+str(s)]=symmetry(tail,s)
  stock=self.endplate(1)
  for s in (-1,1):
   stock=stock.difference(symmetry(box(452.,200.,770.,286.),s))
  d.shell(stock,cuts,15.)
  d.glazing(glass,'Privacy',11.,7.2)
  clear=rounded([(-594,1079),(-578,1275),(-565,1308),(-530,1321),(-462,1328),
                 (-239,1334),(0,1336),(239,1334),(462,1328),(530,1321),(565,1308),
                 (578,1275),(594,1079)],19.)
  d.fill('Gloss',glass.buffer(-10.).difference(clear),-9.3,20.)
  d.outline('Rubber',clear,2.1,-9.8)
  for k in range(6):
   h=1104+34*k
   d.line('Heater',[(-577,h),(0,h-1.),(577,h)],.84,-8.2,4)
  d.border('Paint',tub,0.,-50.);d.fill('Paint',tub,-50.)
  d.outline('Paint',tub,3.4,1.2)
  self.plate(d,True)
  d.solid('Silvered',panel(-691,847,691,889,4.),10.,-12.,1.7)
  d.line('Silvered',[(-690,886),(0,884),(690,886)],4.92,9.,7,smooth=True)
  d.line('Bright',[(-692,850),(0,849),(692,850)],3.72,8.4,7,smooth=True)
  d.solid('Gloss',panel(-226,833,226,847,5.),5.,-12.)
  for s in [-1,1]:
   d.solid('Plate lamp',symmetry(panel(105,832,168,844,3.),s),7.,-1.,1.9)
  self.emblem(d,'crest',0.,965.,96.,96.,3.1)
  self.emblem(d,'script',-547.,802.,157.,36.,2.)
  self.emblem(d,'mBadge',534.,803.,107.,32.,2.)
  # The blade parks to the right when viewed from behind the wagon.
  arm=rounded([(-7,1108),(40,1118),(171,1117),(304,1110),(424,1097),(432,1088),(313,1093),
               (182,1098),(63,1097),(-5,1092)],7.)
  d.solid('Gloss',arm,16.,4.,2.3,9.)
  d.line('Rubber',[(122,1091),(254,1092),(382,1091),(481,1081)],4.9,-1.8,8,smooth=True)
  d.line('Gloss',[(144,1097),(260,1099),(395,1096),(464,1086)],5.2,4.3,8,smooth=True)
  p=d.pos([0.,1099.],-7.)
  self.rod('Gloss',p,p+P(34,21,0),17.8,20)
  # Follow the backlight down to the inboard corners of the tail lamps.
  for s in (-1,1):
   d.line('Shadow',[(s*718,1052),(s*701,1026),(s*685,1001),(s*677,982),(s*681,918),(s*688,826),(s*688,729),
                    (s*688,557),(s*681,527),(s*666,506),(s*645,493),(s*619,488),(s*411,487),(0,486)],3.36,1.26,7,smooth=True)
   self.tail_light(d,s,cuts['lamp'+str(s)])
   d.line('Shadow',[(s*692,723),(s*758,724),(s*852,730),(s*906,731)],2.15,.9,6,smooth=True)
   for z,h in [(299,428),(652,429),(826,411)]:
    p=d.pos([s*z,h])
    n=d.normal(s*z,h)
    self.rod('Shadow',p-n*2.,p+n*2.3,12.,18)
    self.rod('Paint',p+n*1.9,p+n*3.,9.7,18)
  # The visor has a swept leading edge, softened ends and a black
  # underside continuing around the recessed centre stop lamp.
  u,v=uvgrid(66,20)
  a=2*u-1.
  tip=np.sqrt(1.-np.maximum((np.abs(a)-.91)/.09,0.)**2)
  z=a*592.
  x=4404.-30.*a**2+(76.+20.*tip)*np.cos(2*pi*v)
  y=1407.-23.*a**2-7.*a**8+(13.+12.*tip)*np.sin(2*pi*v)-15.*np.cos(2*pi*v)
  wing=P(x,y,z)
  self.sheet('Paint',wing,wing-wing[:-1].mean(0),loop=[0])
  for row in (0,-1):
   c=wing[:,row]
   self.sheet('Paint',np.stack([c,np.broadcast_to(c[:-1].mean(0),c.shape)]),[0,0,-1 if row==0 else 1])
  self.ball('Gloss',[4466.,1371.,0.],[79.,21.,1140.],38,12,pow=.68)
  self.ball('Gloss',[4493.,1373.,0.],[37.,23.,354.],28,12,pow=.44)
  self.ball('Brake',[4508.,1373.,0.],[12.,16.,305.],26,11,pow=.44)
  self.valance()
 def valance(self):
  # Keep the exhausts clear through the whole opening, including the
  # undertray. Each folded return terminates well inside the bumper.
  d=Surface(self,lambda z,y:Estate.face(self,1,z,y),[1,0,0],'valance')
  apron=rounded([(-791,212),(-784,279),(-767,308),(-732,328),(-577,331),(577,331),(732,328),
                 (767,308),(784,279),(791,212),(514,210),(476,223),(-476,223),(-514,210)],15.)
  for s in (-1.,1.):
   mouth=np.array([(487,181),(491,235),(507,259),(537,274),(580,279),(676,279),
                   (704,276),(728,264),(748,239),(752,181)])*[s,1.]
   aperture=Polygon(mouth)
   apron=apron.difference(aperture)
   lip=d.pos(refine(mouth,10.),3.4)
   back=lip.copy()
   back[:,0]=4539.
   self.sheet('Well',np.stack([lip,back]),P(4600.,224.,568.*s)-lip)
   floor=back.copy();floor[:,1]=164.
   self.sheet('Well',np.stack([back,floor]),[1,0,0])
   self.tube('Gloss',lip,4.5,7)
  d.solid('Shadow',apron,7.,-11.,2.3,12.)
  for h,w in [(259,487),(277,491),(300,503),(317,511)]:
   d.line('Gloss',[(-w,h+1),(0,h-1),(w,h+1)],4.7,8.,7,smooth=True)
  for s in (-1.,1.):
   a=symmetry(rounded([(505,302),(514,326),(693,325),(728,316),(741,305),(680,302)],6.),s)
   d.solid('Lens',a,12.,6.,1.)
   d.fill('Red glass',a.buffer(-2.),13.4)
   self.ball('Steel',[4371.,282.,s*569.],[497.,145.,314.],26,13,pow=.58)
   for z in (582.,680.):
    root=d.pos([z*s,224.]);p=P(root[0]+48.,215.,root[2])
    q=P(4466.,227.,p[2]*.96)
    axis=unit(q-p)
    self.lathe('Bright',p,axis,[(11.,36.),(2.,36.),(-1.,37.),(-2.,41.),(0.,43.),(59.,43.),(85.,40.),(143.,40.)],36)
    self.lathe('Well',p,axis,[(10.,36.),(80.,35.8),(120.,21.),(124.,.1)],36,inside=True)
    self.rod('Steel',p+axis*127.,q,38.,20)
    self.light('jets',p,0.,-.075,1.,.043)
  z=np.linspace(-481.,481.,69)
  h=199+11.*(z/481.)**4
  edge=d.map(z,np.zeros_like(z)+236.,5.)
  self.sheet('Well',np.stack([edge,edge+P(-8,h-236.,0.),edge+P(-260,h-236.,0.)]),[1,-1,0])
  for z in (-453.,-154.,154.,453.):
   p=d.pos([z,230.],4.)
   section=rounded([(-185.,226.),(-4.,232.),(2.,219.),(-7.,180.),(-36.,180.),(-185.,198.)],5.)
   vane=Surface(self,lambda x,y:P(p[0]+x,y,p[2]),[0,0,1],'fin')
   vane.solid('Shadow',section,6.,-6.,1.6)
   vane.fill('Shadow',section,-6.)
 def tail_light(self,d,s,sh):
  d.fill('Oxblood',sh,-42.,14.);d.border('Gloss',sh,0.,-43.)
  d.outline('Rubber',sh,4.17,1.3,7)
  d.outline('Lens',sh.buffer(-5.),3.2,-2.7,7)
  core=sh.buffer(-9.1)
  bar=symmetry(rounded([(700,845),(700,888),(825,889),(852,877),(863,843)],6.),s)
  below=core.intersection(box(-909,735,909,842))
  above=core.intersection(box(-909,892,909,992))
  d.solid('Reflector',core,-22.,-39.)
  for stack,z,h,mat in [(below,777.,791.,'Brake'),(above,777.,935.,'Dual')]:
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
  d.fill('Reverse',symmetry(panel(708.,849.,785.,884.,3.),s),-4.)
  d.fill('Amber',symmetry(panel(791.,850.,828.,876.,7.),s),-8.)
  for n in np.arange(708.,859.,6.):
   g=bar.intersection(shapely.LineString([(s*n,796),(s*n,920)]))
   if g.length>3.:d.line('Bead',g.coords,1.72,-2.,5)
  d.fill('Clear',bar,3.72,9.)
  # Deep barrel, return bevels and reflector flutes. Directly visible
  # through the clear reversing lens and both red cover sections.
  for n in np.arange(849.,887.,5.6):
   path=bar.intersection(shapely.LineString([[-860,n],[860,n]]))
   if path.length>1.:d.line('Bright',path.coords,1.53,-.4,5)
  for n in (876,855,837):
   d.line('Oxblood',[(s*864,n),(s*873,n+2),(s*886,n+6)],2.34,.95,6)
  for n in range(7):
   z=713.+n*17.6
   for h in [917.,938.]:
    tile=Polygon(samples([s*z,h],7.45,8.2,12))
    d.fill('Rear guides',tile,-1.,5.)
    d.outline('Lens',tile,1.44,.6,6)
  d.line('Oxblood',[(s*704,900),(s*809,897),(s*839,892),(s*865,878)],3.42,1.63,7,smooth=True)
  d.line('Oxblood',[(s*707,837),(s*817,835),(s*849,810),(s*840,780),(s*791,771)],3.73,1.43,7,smooth=True)
  for t in (0.,4.7,9.35):
   d.line('Rear guides',[(s*704,966+t),(s*791,966+t),(s*843,944+t),(s*(871+t),883),(s*(878+t),788),(s*849,761+t)],3.6,1.4,7,smooth=True)
  d.outline('Bright',bar,1.47,3.85,6)
  d.line('Lens',[(s*706,969),(s*798,966),(s*845,933),(s*865,874),(s*873,815),(s*855,778),(s*801,764),(s*714,764)],7.25,-3.,8,smooth=True)
  d.line('Bright',[(s*808,954),(s*838,920),(s*855,885),(s*866,851)],1.59,1.52,6,smooth=True)
  d.line('Lens',[(s*792,962),(s*839,920),(s*865,865),(s*869,791)],2.45,6.,6,smooth=True)
  d.fill('Red glass',sh.buffer(-3.).difference(bar),3.52,10.)
  wire(self,False,d.pos([s*777.,789.],8.),s*.067)
 def interior(self):
  # Estate cabin and luggage floor. The right-hand position is from the
  # stock Redline cabin. Hold the dashboard to the photographed right side.
  self.cabin_floor(1245.,4567.)
  self.box('Well',[2478,505,0],[1245,171,229],41)
  self.box('Leather',[2534,659,0],[468,192,215],41)
  self.box('Suede',[4012,684,0],[1030,74,1178],24)
  self.box('Leather',[3466,737,0],[182,566,1178],66,rot(2,-.235),2)
  self.box('Leather',[3208,492,0],[491,129,1312],56)
  self.ball('Dash',[1648,773,0],[483,219,1566],29,13,pow=.55)
  self.ball('Dash',[1783,866,386],[271,111,478],20,9,pow=.76)
  for s in (-1,1):
   for x,z in [(2294,401),(3221,389)]:
    self.box('Leather',[x,463,z*s],[509,149,515],57,cuts=2)
    self.ball('Suede',[x,530,z*s],[417,85,343],19,10,pow=.53)
    p=P(x+191,795,z*s)
    self.ball('Leather',p,[198,680,514],24,15,rot(2,-.234),.55)
    self.ball('Suede',p+P(-76,15,0),[81,590,377],21,16,rot(2,-.234),.62)
    for sign in (-1,1):
     self.ball('Leather',p+P(-43,-50,sign*203),[194,517,133],19,11,rot(2,-.201),.64)
     self.rod('Steel',p+P(56,215,sign*65),p+P(105,437,sign*65),6.,10)
    self.ball('Leather',p+P(93,345,0),[145,201,258],23,10,pow=.57)
   self.box('Gloss',[2724,710,s*656],[1049,83,104],26)
  from estate_controls import fit as install_controls
  install_controls(self)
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
