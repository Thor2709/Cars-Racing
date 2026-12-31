"""Snot Rod: new air box, two-lobe Roots casing, butterfly shaft and open side headers."""
from form import *
from optics import exhaust
def stadium(x,r,num=42):
 # Counterclockwise, looking from the nose. Long straight walls transition
 # to semicircular cheeks continuously, without the flat spots of a superellipse.
 t=np.linspace(-pi/2,pi/2,num,endpoint=True)
 side=np.c_[np.cos(t)*r+x,np.sin(t)*r]
 return np.vstack([side,-side,side[0]])
def shell(b,name,y,sections):
 V=[]
 for z,x,r,h in sections:
  ring=stadium(x,r,b.seq(45))
  V.append(np.c_[ring[:,0],ring[:,1]+y+h,ring[:,0]*0+z])
 b.sheet(name,np.asarray(V),closed=True)
def throttle(b):
 y=1.493
 z=1.983
 b.pivots={'Butterflies':[0,y,z],'Blower pulley':[.072,.994,2.121]}
 b.spec('Red enamel','b91a12',.27,.296)
 b.spec('Mercury','d8d7cc',.155,.907)
 b.spec('Inside alloy','696464',.328,.748)
 b.spec('Honed','a59b86',.293,.761)
 b.spec('Cadmium','b98843',.241,.647)
 b.spec('Black iron','4b4041',.472,.613)
 b.spec('Plug','893332',.494,.22)
 b.spec('Blades','391613',.287,.63)
 # The rolled lip is continuous all the way across the three bores.
 shell(b,'Mercury',y,[
 (1.241,.005,.002,-.022),(1.246,.155,.043,-.018),(1.261,.225,.096,-.014),
 (1.297,.245,.137,-.012),(1.353,.25,.147,-.007),(1.477,.255,.153,-.004),
 (1.63,.26,.153,-.001),(1.817,.26,.156,0),(1.998,.26,.161,0),
 (2.078,.26,.162,0),(2.096,.26,.159,0),(2.103,.26,.154,0),
 (2.105,.26,.148,0),(2.101,.26,.144,0),(2.084,.26,.141,0)])
 shell(b,'Inside alloy',y,[(2.084,.26,.141,0),(2.067,.26,.137,0),(2.031,.259,.134,0),(1.95,.259,.133,0),(1.891,.259,.13,0)])
 shell(b,'Carbon',y,[(1.891,.259,.13,0),(1.882,.229,.104,0),(1.878,.002,.002,0)])
 for j in [-1,0,1]:
  p=R*.233*j+U*(y+.161)
  K=np.linspace(1.391,2.064,11)
  Y=.014*np.sin(np.linspace(0,pi,11))+.016
  # Three low folded ribs in the scoop roof.
  x=np.array([-.026,-.021,-.013,.014,.019,.026])
  v=np.array([-.013,.33,1.,1.,.35,-.27])
  A=p+R*x[None,:,None]+U*(Y[:,None,None]*v[None,:,None]-.007)+F*K[:,None,None]
  b.sheet('Alloy',A,flip=True)
  for end in [0,-1]:
   b.tri('Gunmetal',A[end],F if end else B)
 # Peripheral carburettor throats. Nothing pierces the barrel at full throttle.
 for k in [-1,0,1]:
  c=R*.251*k+U*y+F*z
  b.disc('Void',c-.126*F,F,.119,.022,51)
  b.lathe('Black iron',c,F,[(.126,-.109),(.123,.033),(.12,.046),(.117,.044),(.116,-.117)],74)
  b.ring('Alloy',c+.035*F,F,.121,.0029,61,sides=5)
  b.w=5
  b.lathe('Red enamel',c,F,[(0,-.0037),(.106,-.0037),(.112,-.002),(.113,.0004),(.11,.0038),(0,.0038)],64)
  b.ring('Blades',c+.004*F,F,.109,.00146,61,sides=5)
  # Shaft and all of its retaining screws rotate with the throttle.
  b.tube("Platinum",[c-.126*R,c+.126*R],.0085,sides=11)
  for j in [-1,1]:
   q=c+.044*j*R+.0098*F
   b.disc('Alloy',q,F,.0085,.0044,19)
   b.tube('Gunmetal',[q-.0042*R+.00047*F,q+.0042*R+.00047*F],.00086,sides=5)
  b.w=0
 for s in [-1,1]:
  c=R*.429*s+U*y+F*z
  b.disc('Chrome',c,R*s,.018,.059,22)
  b.disc('Cadmium',c+R*s*.0025,R*s,.0133,.0048,6)
  b.bolt(c+R*.006*s,R*s,.007)
  p=c-F*.099
  b.disc('Alloy',p,R*s,.0138,.023,22)
  b.bolt(p+.006*R*s,s*R,.007)
 # Cast intake neck and two flanges with ten fasteners apiece.
 q=np.array([0,1.219,1.724])
 b.lathe('Gunmetal',q,U,[(.207,-.096),(.187,-.046),(.181,.053),(.215,.114),(.228,.157)],64,aspect=.484,shape=.525)
 for h in [-.063,.11]:
  p=q+U*h
  b.lathe('Mercury',p,U,[(.235,-.019),(.24,-.016),(.24,.002),(.235,.006),(.218,.006),(.217,.014)],60,aspect=.638,shape=.26)
  for s in [-1,1]:
   for j in [-.173,-.091,0,.091,.173]:b.bolt(p+R*.132*s+F*j+U*.01,U,.007)
 # Link rod and a wound return spring, on the throttle side.
 upper=U*y+F*z+R*.422
 arm=upper-.104*F-.035*U
 b.bar('Honed',upper,arm,.009,R)
 b.disc('Alloy',arm+.0036*R,R,.014,.017,21)
 b.tube('Platinum',[arm,arm-.024*U,arm-.136*U-.045*F,U*1.059+F*1.55+R*.321],.0046,sides=6)
 p=np.linspace(0,1,193 if b.hi else 94)
 line=arm-.252*F*p[:,None]-.137*U*p[:,None]
 b.tube('Black iron',line+.0085*(R*np.cos(p[:,None]*tau*13)+unit(U-F*.46)*np.sin(p[:,None]*tau*13)),.0024,sides=5)

def blower(b):
 y=.98
 shell(b,"Black iron",y,[(1.192,.111,.126,0),(1.226,.124,.156,0),(1.298,.133,.159,0),(1.819,.133,.16,0),(1.888,.12,.144,0),(1.912,.103,.131,0),(1.914,.003,.002,0)])
 for j,z in enumerate([1.273,1.424,1.577,1.731,1.866]):
  shell(b,'Honed' if j in [1,2,3] else 'Platinum',y,[(z-.031,.126,.145,0),(z-.026,.132,.16,0),(z-.021,.132,.17,0),(z+.021,.132,.17,0),(z+.028,.132,.161,0),(z+.031,.126,.14,0)])
  for s in [-1,1]:
   mid=np.array([.288*s,y,z])
   b.bar('Honed',mid+.116*U,mid-.11*U,.027,R*s)
   for h in [-.079,.017,.083]:
    b.disc('Black iron',mid+R*s*.025+h*U,R*s,.0134,.0094,17)
    b.bolt(mid+R*s*.03+h*U,R*s,.01)
 for s in [-1,1]:
  r=R*s
  c=np.array([.11*s,y,1.968])
  b.lathe('Honed',c,F,[(.139,-.082),(.147,-.068),(.141,-.026),(.112,-.003),(.088,.004),(0,.004)],64)
  b.ring('Mercury',c-F*.017,F,.13,.0053,53)
  for t in np.arange(11)*tau/11:
   if s*cos(t)<-.547:continue
   p=c+.121*(cos(t)*R+sin(t)*U)-F*.006
   b.disc('Carbon',p,F,.012,.012,15);b.bolt(p+F*.004,F,.0088)
  if s<0:
   b.disc('Black iron',c+F*.007,F,.064,.008,32)
   b.disc('Alloy',c+F*.019,F,.036,.018,24)
   b.bolt(c+F*.023,F,.016)
  # Real metal feed lines. Some disappear into the hood cut-out.
  for k in range(4):
   j=1.331+k*.143
   c=r*.222+U*1.105+F*j
   out=c+.054*r+.013*U
   b.disc('Cadmium',c+.006*U,U,.016,.026,6)
   b.tube('Alloy',[c,c+U*.022,out,out+.016*r-.075*U+F*.018,out-r*.019-.257*U+F*.068],.009,16,sides=6)
   b.tube('Plug',[out-r*.06,out+.033*U-r*.035,out+.021*U+r*.024-F*.009,out-.187*U+r*.048-F*.043],.0061,14,sides=7)
   b.bolt(c+r*.019,U,.0056)
  b.tube('Carbon',[[s*.106,1.19,1.658],[s*.149,1.16,1.468],[s*.237,1.096,1.303],[s*.267,.892,1.261]],.017,21,sides=9)


def drive(b):
 q=np.array([.072,.994,2.121])
 b.disc('Carbon',q-F*.065,F,.097,.121,38)
 b.disc('Alloy',q-F*.059,F,.066,.146,37)
 b.w=6
 b.lathe('Gunmetal',q,F,[(.118,-.079),(.121,-.068),(.12,-.017),(.115,-.002),(.105,.003),(.086,.002),(.072,-.009),(0,-.009)],66)
 for r in [.115,.107,.097,.085]:
  b.ring('Platinum',q+F*(.004 if r>.091 else 0),F,r,.0019,64,sides=6)
 for t in np.arange(7)*tau/7:
  d=cos(t)*R+sin(t)*U
  b.disc('Void',q-.006*F+.054*d,F,.014,0,23)
  b.ring('Honed',q-.006*F+.054*d,F,.0141,.0018,21,sides=6)
  b.bolt(q+F*.006+.091*d,F,.0041)
 b.disc('Cadmium',q+F*.011,F,.031,.032,6)
 b.bolt(q+F*.018,F,.014)
 b.w=0
 # Back of the belt, separate V ribs, a front flange and lower drive wheel.
 for k in range(7):
  x=.072
  z=2.05+k*.008
  lower=np.array([.023,.691,z])
  path=[[x+.117*cos(t),.994+.117*sin(t),z] for t in np.linspace(.053,pi-.081,41)]
  path+=list(lower+np.cos(np.linspace(pi,2*pi,32))[:,None]*R*.079+np.sin(np.linspace(pi,2*pi,32))[:,None]*U*.079)
  path.append(path[0])
  b.tube('Seal',path,.0044,sides=6,closed=True)
  if not k:b.disc('Gunmetal',lower+F*.054,F,.084,.072,31)
 # Small cast fins of the belt guard.
 for s in [-1,1]:
  p=np.array([.072+s*.121,.991,2.022])
  b.tube('Alloy',[p+U*.051-F*.076,p+U*.088,p-.124*U-F*.057],.0051,sides=6)
def headers(b):
 for s in [-1,1]:
  for j in range(4):
   x=1.164-.013*j
   a=unit(R*s+U*.536+B*.103)
   c=np.array([x*s,.432-.009*j,.001+.1366*j])+a*.012
   r=.0578
   exhaust(b,c,a,r,1.56+.06*(3-j),1.02,1,'Platinum','Chrome',back=1.033)
   b.extra['jets'][-1][3:6]=list(unit(R*.837*s+U*.71+B*.26))
   b.ring('Gunmetal',c-a*.029,a,.0577,.0016,36,sides=5)
   # The exposed elbow curves back under the rocker towards a common manifold.
   path=[c-a*.037,c-a*.096,[s*(.962-j*.013),.199-j*.006,.073+j*.136],
         [s*.839,.174-j*.006,.136+j*.136],[s*.701,.193+j*.009,.224+j*.136],
         [s*(.577-.02*j),.239,.226+j*.148],[s*(.426-.026*j),.258+.006*j,.415+j*.119],
         [s*(.293-.021*j),.312+.007*j,.671+j*.131],[s*(.282-.017*j),.391+.008*j,.904+j*.151],
         [s*(.237-.008*j),.624,1.182+j*.156],[s*.19,.897,1.271+j*.142]]
   b.tube('Chrome',path,r*.977,31 if b.hi else 19,sides=28 if b.hi else 18)
   o=unit(np.array(path[3])-path[4])
   b.ring('Honed',path[3],o,.0596,.0039,27,sides=6)
   b.ring('Alloy',c-.069*a,a,.0564,.001,25,sides=5)
  # Underbody mounting frame between the sill and the visible collector.
  for j in range(2):
   p=np.array([s*.748,.182,.143+j*.406])
   b.tube('Gunmetal',[p,p-.149*s*R+.157*U-F*.069,p-.232*s*R+U*.259],.019,sides=8)
def setup(b):
 throttle(b);blower(b);drive(b);headers(b)

