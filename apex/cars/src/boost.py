from optics import *
from labels import *
def tanks(b):
 from boost_trim import texture,body
 texture(b)
 # Three custom-spun pressure bottles, with a woven sleeve and recessed bases
 for s in [-1,0,1]:
  p=np.array([s*.20,1.103,-.65])
  q=np.array([s*.504,.924,-1.19]) if s else np.array([.018,.986,-1.395])
  a=unit(q-p);x,y,a=frame(a)
  r=.135 if s else .171;L=np.linalg.norm(q-p)
  body(b,s,p,q,a,x,y,r,L)
  b.lathe('Alloy',p,-a,[(r,-.088*L),(r,-.048*L),(.94*r,-.019*L),(.728*r,.004),(.435*r,.02),(.18*r,.026),(0,.026)],54)
  for t in [.061]:
   mount=p+a*t*L;join=mount-r*y*.89
   b.tube("Gunmetal",[join,join-U*.074],.026,sides=10)
   b.disc("Carbon",join-U*.052,U,.044,.035,18)
   axis=p+a*t*L
   b.lathe('Chrome',axis,a,[(r,-.011),(r+.003,-.009),(r+.003,.009),(r,.011)],44)
   b.ring('Carbon',axis+a*.006,a,r+.003,.0018,44,sides=5)
   b.bolt(axis+y*(r+.006),y,.0055)
  b.disc('Gunmetal',p-.049*a,-a,.036,.031,8)
  b.disc('Gold',p-.066*a,-a,.018,.018,12)
  bend=p-.081*a
  b.tube('Seal',[bend+a*.027,bend,bend-U*.054+F*.035,bend-U*.07+R*(.023 if s<=0 else -.023),p-U*.101],.01,13)
  b.ring('Violet LED',p+a*.036,a,r*.977,.002,40,sides=5)
def setup(b):
 from twill import setup as foil
 from boost_trim import trim
 from boost_tail import install
 trim(b);foil(b)
 b.spec('Brake','ff6c0b',.16,.32,'ff590d',3.2)
 b.spec('Stop','fe3c0c',.22,.32,'ff3d0b',1.7)
 b.spec('Red acrylic','5c1010',.19,.43)
 b.spec('Nitrous pearl','b7b0ce',.35,.29)
 install(b)
 tanks(b)
 nozzles(b)
 # Violet line immediately above crisp projector lamps. Tint drops toward the innermost element.
 for p,a,r in projectors(b,2,'Projector','Violet LED'):
  if abs(p[0])>.644:b.head(p+F*.032,a,.05)
 for s in (-1,1):
  b.tube('Magenta',[[s*.286,.569,2.233],[s*.448,.59,2.179],[s*.568,.608,2.128],[s*.683,.624,2.079],[s*.761,.634,2.036]],.006,27,sides=7)
  b.glow([s*.588,.612,2.166],'cf00ff',.246,.93)
  b.tube('Violet LED',[[s*.694,.816,.534],[s*.613,.91,.548],[s*.478,1.05,.399],[s*.452,1.086,.166],[s*.446,1.087,-.115],[s*.461,1.049,-.33],[s*.51,.941,-.558],[s*.565,.827,-.677]],.0056,41)
  zz=np.linspace(-.42,.96,57);b.tube('Magenta',b.surface(0,s)(.112,zz,.002),.006)
  for z in np.linspace(-.27,.885,12):
   b.bolt(b.surface(0,s)(.129,z,.001),s*R,.0034)
 b.tri('Carbon',[[-.476,.194,-1.41],[.476,.194,-1.41],[.469,.238,-1.772],[-.469,.238,-1.772]],U)
 b.tri('Carbon',[[-.469,.238,-1.772],[.469,.238,-1.772],[.469,.278,-1.73],[-.469,.278,-1.73]],B)
 # Six strakes in the carbon diffuser
 for x in [-.33,-.239,-.128,.128,.239,.33]:
  for s in (-.003,.003):
   b.tri('Carbon',[[x+s,.208,-1.597],[x+s,.246,-1.732],[x+s,.135,-1.77],[x+s,.133,-1.571]],np.sign(s)*R)
  b.tube('Gunmetal',[[x,.132,-1.57],[x,.132,-1.768],[x,.243,-1.738]],.004,sides=5)

def nozzles(b):
 b.spec('Black ceramic','21212b',.139,.67)
 b.spec('Cermet','40353c',.194,.76)
 b.spec('Marker filament','ffa238',.21,.14,'ff5906',2.04)
 for s in (-1,1):
  from boost_tail import pod
  from boost_layout import flange
  p,a=flange(s)
  pod(b,s,p,a)
  def box(name,profile):b.lathe(name,p,a,profile,68,shape=.421,aspect=1.126)
  box('Black ceramic',[(.104,-.62),(.125,-.473),(.138,-.416),(.141,-.237),(.142,-.117),(.139,-.087),(.134,-.079),(.124,-.063),(.121,-.023),(.115,0),(.084,0)])
  box('Gunmetal',[(.142,-.141),(.143,-.136),(.143,-.128),(.141,-.126)])
  box('Cermet',[(.123,-.046),(.125,-.038),(.125,-.036),(.123,-.034)])
  exhaust(b,p+a*.014,a,.106,2.081,1.161,.424,'Black ceramic','Carbon','Void',1.58)
  b.ring('Air gap',p+a*.016,a,.096,.0019,64,shape=.43,aspect=1.161)
  b.glow(p+a*.017,'a537ff',.28,.08)
  mark=p+U*.129+F*.088
  for j in (-1,1):
   b.tube('Gunmetal',[mark+R*j*.104,mark+R*j*.104+F*.096+U*.015],.009,sides=7)
  b.bar('Marker filament',mark+R*.074,mark-R*.074,.006,U)
