"""Side elevation control points measured in the unscaled source views.
Read in the indicated direction. Panels are rebuilt from these dimensions in
millimetres. The references have different aspect and wheelbase errors. For
each view independently pin both axle centres, the ends, ground and roof.
All side cuts run from the A pillar to the tail even on a right-facing view.

sections: horizontal pixel, centre hood or deck pixel, shoulder pixel, full
 body width at this slice (mm), pixel at the sill or bottom of the bumper.
canopy: centreline roof trace including both screens. Windows deliberately
end short of the outside contour for structural posts and the roof rail.
"""
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator, CubicSpline
root=Path(__file__).resolve().parent
specs=json.loads((root/'dimensions.json').read_text())
traces=[
# 944 Turbo. The rear window wraps round the C post. The upper black
# spoiler and rubber impact inserts are separate parts.
dict(
 sections=[(12,87,91,1390,116),(21,79,81,1490,125),(44,73,68,1624,127),(70,66,59,1706,129),(99,61,54,1735,130),(128,56,51,1724,130),(159,52,50,1661,131),(190,48,50,1637,132),(246,48,51,1639,132),(307,48,50,1655,132),(357,47,49,1721,132),(383,46,48,1735,131),(413,45,48,1727,126),(453,43,47,1674,121),(475,44,48,1580,118),(485,49,56,1470,113)],
 canopy=[(176,49),(190,44),(212,32),(232,20),(252,8),(265,5.9),(288,5.1),(315,5.8),(345,8.4),(365,11.6),(377,14.2),(405,20.1),(433,27.2),(461,36),(474,45.5)],
 panes=[[(210,49),(216,43),(257,16),(268,12),(286,11),(319,13),(313,51),(242,50)],[(327,14),(351,17),(358,20),(368,39),(363,43),(323,50)]],
 wind=(180,254,370,470),glass=(710,575,67),door=[(201,49),(189,57),(185,70),(186,103),(189,115),(306,115),(316,95),(321,74),(322,50)],
 handle=(304,65),lip=(17,7),hips=(39,71),corners=(130,100),arch=(31,32),seam=86),
# 930 Turbo. Raised peaks over the headlights, narrow doors inside the
# expanded rear arches. The tea tray and exposed bumpers are separate.
dict(
 sections=[(35,93,93,1360,126),(44,89,72,1470,128),(56,82,62,1560,129),(79,74,59,1630,130),(112,66,55,1658,131),(145,59,53,1625,130),(178,55,54,1550,130),(203,51,54,1522,131),(262,53,55,1511,131),(302,55,55,1546,131),(337,57,56,1695,131),(378,57,57,1775,130),(406,57,58,1754,128),(446,61,65,1672,125),(465,71,74,1615,124),(483,86,88,1512,121)],
 canopy=[(176,54),(197,46),(212,32),(227,15),(236,7),(251,5),(279,5.5),(310,8.5),(338,13),(370,21),(400,30),(425,39),(451,53),(460,67)],
 panes=[[(211,53),(216,44),(238,19),(244,15),(259,13.5),(290,15),(320,20),(309,54)],[(326,21),(346,26),(376,39),(386,46),(386,52),(373,54),(317,54)]],
 wind=(186,237,348,437),glass=(687,561,63),door=[(206,53),(182,54),(174,65),(172,82),(174,117),(283,117),(293,113),(306,79),(315,55)],
 handle=(297,68),lip=(14,9),hips=(27,59),corners=(104,132),arch=(31,33),seam=119),
# DB5 saloon. Sweep the boot and adjacent fin shoulders back to the lamps.
dict(
 sections=[(488,87,88,1250,110),(481,73,67,1360,112),(469,65,60,1440,116),(447,52,56,1526,122),(423,48,55,1655,126),(399,46,54,1676,127),(368,44,53,1653,128),(322,43,53,1639,129),(310,47,53,1632,129),(247,51,53,1634,129),(179,54,54,1669,127),(139,55,55,1676,125),(106,56,56,1668,125),(55,57,58,1630,122),(15,62,60,1553,115)],
 canopy=[(329,44),(319,38),(304,25),(292,12),(282,7),(267,5),(240,4),(201,5),(176,7),(151,12),(130,22),(96,35),(57,49),(33,58)],
 panes=[[(281,52),(262,23),(253,20),(214,19),(184,20),(189,54)],[(178,21),(156,23),(134,33),(114,47),(112,53),(181,54)]],
 wind=(322,289,151,39),glass=(683,600,90),door=[(287,53),(310,57),(314,69),(313,119),(197,117),(184,66),(182,53)],
 handle=(199,65),lip=(9,8),hips=(52,46),corners=(122,140),arch=(32,32),seam=106),
# 1977 V8 Vantage, before the later integrated valances and wheel style.
dict(
 sections=[(490,214,216,1520,272),(476,205,207,1650,271),(452,199,201,1760,273),(403,191,195,1829,269),(354,190,194,1800,269),(310,191,195,1760,269),(270,194,195,1740,269),(219,195,195,1735,269),(160,194,195,1795,270),(125,193,194,1829,271),(90,195,196,1824,266),(51,201,200,1770,259),(22,202,203,1680,254)],
 canopy=[(334,192),(317,187),(303,179),(281,165),(259,153),(248,151),(206,151),(182,152),(155,157),(117,168),(83,181),(46,195),(27,202)],
 panes=[[(300,195),(293,187),(257,160),(248,159),(209,159),(178,162),(182,193)],[(174,162),(157,166),(139,174),(138,184),(142,191),(177,193)]],
 wind=(332,256,152,37),glass=(761,634,65),door=[(306,195),(309,221),(305,257),(184,257),(180,195)],
 handle=(191,209),lip=(16,9),hips=(38,54),corners=(96,92),arch=(36,38),seam=260),
# Original 4.3-litre VH Vantage.
dict(
 sections=[(470,92,95,1510,121),(462,75,79,1574,124),(442,65,64,1712,125),(416,58,57,1815,128),(389,53,51,1866,128),(349,48,48,1814,129),(316,46,49,1744,130),(281,47,49,1728,130),(245,47,48,1730,130),(203,45,46,1765,130),(162,44,45,1808,130),(101,45,46,1866,128),(66,45,47,1856,121),(37,44,45,1776,114),(19,48,51,1609,106)],
 canopy=[(335,46.5),(316,41),(278,25),(246,14),(221,9.7),(196,8),(164,8.8),(135,12),(107,19),(74,29),(47,38),(26,42),(20,48)],
 panes=[[(301,48),(287,41),(250,26),(225,20),(196,16),(164,20),(175,42)],[(161,20),(125,28),(130,35),(139,39),(170,41)]],
 wind=(331,244,126,46),glass=(749,603,74),door=[(303,48),(308,60),(309,95),(306,111),(215,110),(191,104),(176,72),(169,42)],
 handle=(194,57),lip=(15,9),hips=(45,68),corners=(157,130),arch=(24,25),seam=109),
# Current production coupe. Sampled on the factory Racing Green car.
dict(
 sections=[(191,225,230,1430,299),(210,207,211,1570,303),(243,193,194,1732,308),(287,184,181,1928,309),(332,179,174,1980,309),(384,174,168,1953,308),(442,169,171,1880,307),(488,169,173,1832,307),(573,168,170,1814,306),(653,166,169,1822,305),(723,163,166,1907,305),(792,164,165,1972,306),(841,167,168,1980,305),(896,172,173,1938,303),(935,173,172,1835,301),(965,168,169,1670,289)],
 canopy=[(429,169),(452,159),(500,137),(546,119),(580,110),(615,105),(658,104),(707,108),(762,117),(824,134),(873,149),(916,164),(934,172)],
 panes=[[(494,172),(532,150),(567,134),(608,122),(657,119),(692,122),(712,127),(706,166),(534,171)],[(717,128),(761,138),(795,151),(779,156),(716,164)]],
 wind=(438,570,758,907),glass=(764,595,86),door=[(484,172),(472,194),(466,228),(467,293),(611,291),(690,293),(716,247),(729,201),(724,164)],
 handle=(687,191),lip=(13,9),hips=(46,76),corners=(180,152),arch=(23,25),seam=282),
# G11, short wheelbase. Use both side glazing apertures and rear side light.
dict(
 sections=[(25,219,220,1530,269),(32,190,193,1584,271),(54,176,178,1680,275),(90,164,168,1810,279),(130,155,160,1881,282),(167,152,156,1902,284),(215,149,154,1893,284),(278,145,152,1872,284),(333,145,151,1879,284),(459,144,147,1876,284),(569,141,145,1879,284),(671,139,143,1902,284),(734,137,140,1896,280),(790,134,138,1868,270),(828,137,140,1811,265),(850,141,146,1708,260)],
 canopy=[(262,146),(295,122),(338,96),(384,77),(415,70),(454,67),(501,66),(563,68),(617,77),(660,92),(704,108),(761,129),(801,136)],
 panes=[[(304,150),(346,119),(387,97),(425,86),(480,83),(457,145)],[(500,82),(546,83),(588,88),(629,101),(656,116),(656,129),(642,142),(492,145)]],
 wind=(264,410,606,768),glass=(799,671,64),door=[(306,150),(286,166),(277,199),(281,261),(468,262),(462,184),(468,145)],door2=[(468,145),(462,184),(468,262),(580,262),(661,142)],
 handle=(439,160),handle2=(610,157),lip=(17,7),hips=(34,34),corners=(123,98),arch=(35,37),seam=257)
]


def clamp(x,a=0.,b=1.):
 return np.clip(x,a,b)
def soften(t):
 t=clamp(t);return t*t*(3.-2.*t)

class Trace:
 def __init__(self,slot):
  index=slot-8;self.slot=slot;self.spec=specs[index]
  (self.L,self.W,self.H,self.wb,self.fa,self.tf,self.tr)=self.spec['dimensions']
  self.ra=self.fa+self.wb;self.axis=.5*(self.fa+self.ra)
  self.track=np.float64([self.tf,self.tr])
  self.tyres=np.array(self.spec['tyres']).reshape(2,3)
  self.rad=self.tyres[:,2]*12.7+self.tyres[:,0]*self.tyres[:,1]*.01
  self.rim=self.tyres[:,2]*12.7
  self.axles=np.array([self.fa,self.ra])
  self.ref=q=traces[index]
  x0,x1,x2,x3,roof,ground=self.spec['anchors']
  self.xsense=int(np.sign(x3-x0));self.pin=self.xsense*np.float64([x0,x1,x2,x3])
  self.length=np.float64([0,self.fa,self.ra,self.L])
  self.hscale=self.H/(ground-roof);self.ground=ground
  X,B,Y,W,S=np.array(q['sections']).T
  A=self.x(X)
  self.nose,self.tail=A[0],A[-1]
  self.bon=PchipInterpolator(A,self.y(B))
  self.sash=PchipInterpolator(A,self.y(Y))
  self.half=PchipInterpolator(A,W/2)
  self.rock=PchipInterpolator(A,self.y(S))
  self.arch=self.rad+np.array(q['arch'])
  x,y=np.array(q['canopy']).T
  self.roofStart,self.roofEnd=self.x(x[[0,-1]])
  self.roof=CubicSpline(self.x(x),self.y(y),bc_type='natural')
  self.wind=self.x(q['wind'])
  self.windows=[self.trace(p) for p in q['panes']]
  self.sides=[self.trace(q[k]) for k in ('door','door2') if k in q]
  self.grips=[self.trace([q[k]])[0] for k in ('handle','handle2') if k in q]
  assert 0<=self.nose<self.fa<self.ra<self.tail<=self.L
  assert np.all(np.diff(self.wind)>0)
 def x(self,px):return np.interp(np.asarray(px)*self.xsense,self.pin,self.length)
 def y(self,py):return (self.ground-np.asarray(py))*self.hscale
 def trace(self,L):
  x,y=np.asarray(L).T;return np.c_[self.x(x),self.y(y)]
 def pixel(self,s,h):
  return np.interp(s,self.length,self.pin)*self.xsense,self.ground-np.asarray(h)/self.hscale
 def dimensions(self):
  return ' '.join([self.spec['name'], 'axles',str(self.axles),'radii',str(self.rad),'ground',str(np.rint(self.rock(self.axis))), 'fender at crown',str(np.rint(self.sash(self.axles))), 'tyre clearance to shoulder',str(np.rint(self.sash(self.axles)-self.rad-self.arch))])
if __name__=='__main__':
 for slot in range(8,15):print(Trace(slot).dimensions())

