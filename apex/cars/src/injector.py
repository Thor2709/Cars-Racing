"""Snot Rod: new air box, two-lobe Roots casing, butterfly shaft and open side headers."""
from form import *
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
def opening(x,r,num,curve=.78):
 v=stadium(x,r,num)
 side=np.sign(v[:,0])*x
 u,vv=(v[:,0]-side)/r,v[:,1]/r
 return np.c_[side+r*np.sign(u)*abs(u)**curve,r*np.sign(vv)*abs(vv)**curve]

def rolled(b,name,y,stations):
 rings=[]
 for z,x,r,h,curve in stations:
  x0=opening(x,r,b.seq(53),curve)
  rings.append(np.c_[x0[:,0],x0[:,1]+y+h,x0[:,1]*0+z])
 b.sheet(name,np.array(rings),closed=True)
def seat(b,y,z):
 # One polished insert, with three circular cut-outs and a single depth
 # shared by the rotating butterflies. Rear seat and front bead use the
 # same diameter. Avoid three visibly freestanding carburettors.
 import shapely
 contour=opening(.254,.142,b.seq(53))[:-1]
 q=np.linspace(0,tau,b.seq(82),endpoint=False)
 outside=.1203*np.c_[np.cos(q),np.sin(q)]
 gasket=shapely.Polygon(contour,[outside+[i*.251,0]for i in [-1,0,1]])
 triangles=shapely.constrained_delaunay_triangles(gasket)
 area=0.
 for tri in shapely.get_parts(triangles):
  p=np.array(tri.exterior.coords)[:3]
  b.tri('Seat',np.c_[p[:,0],y+p[:,1],p[:,0]*0+z+.006],F)
  area+=tri.area
 assert abs(gasket.area-area)<1e-8

def butterflies(b):
 from PIL import Image
 # Amber reflection is concentrated at the shaft. Retain red lacquer and
 # a dark peripheral falloff. Both faces have the same pivot-relative UVs.
 u,v=np.meshgrid(*[np.linspace(-1.04,1.04,256)]*2)
 hot=np.exp(-abs(v)*3.2)*(.72+.24*u)+.36*(1-u*u-v*v)
 tex=np.array([118,48,8])+hot[:,:,None]*np.array([104,50,9])
 b.decals['Butterfly lacquer']=(Image.fromarray(np.clip(tex,0,255).astype('uint8')),dict(metal=.32,rough=.39,coat=.26))
def disc_face(b,c):
 n=b.seq(75)
 t=np.linspace(0,tau,n+1)
 ring=np.cos(t[:,None])*R+np.sin(t[:,None])*U
 for front in [-1,1]:
  p=np.vstack([np.zeros(3),.1138*ring])
  tri=np.array([[0,i+1,i+2] for i in range(n)])
  if front<0:tri=tri[:,::-1]
  b.add('Butterfly lacquer',p+c+front*.00392*F,np.tile(F*front,(n+2,1)),tri,.5+p[:,:2]/.237)
 b.lathe('Red enamel',c,F,[(.1137,-.0039),(.11435,-.0026),(.11435,.0026),(.1137,.0039)],75)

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
 b.spec('Seat','50535d',.331,.766)
 b.spec('Shaft','94180b',.263,.575,'fe1a07',.39)
 b.spec('Drawn steel','9fa9be',.294,.932)
 b.spec('Cut edge','d0c99b',.245,.879)
 # 36 mm leading return ahead of the pivot, rounded cheeks rather
 # than the previous full-radius semicircle. Heights are pre-cage.
 rolled(b,'Mercury',y,[
 (1.241,.005,.002,-.022,1.),(1.246,.155,.043,-.018,1.),(1.261,.225,.096,-.014,.98),
 (1.297,.245,.137,-.012,.935),(1.353,.25,.147,-.007,.91),(1.477,.255,.153,-.004,.88),
 (1.63,.256,.153,-.001,.82),(1.817,.255,.156,0,.8),(1.961,.254,.163,.001,.78),
 (2.003,.254,.164,.001,.78),(2.012,.254,.163,.001,.78),(2.019,.254,.158,.001,.78),
 (2.021,.254,.154,.001,.78),(2.018,.254,.148,.001,.78),(2.013,.254,.144,.001,.78)])
 rolled(b,'Inside alloy',y,[(2.013,.254,.144,.001,.78),(2.006,.254,.142,.001,.78),(1.991,.254,.141,.001,.78),(1.984,.254,.141,.001,.78)])
 seat(b,y,z)
 butterflies(b)
 for j in [-1,0,1]:
  p=R*.233*j+U*(y+.161)
  K=np.linspace(1.391,1.982,11)
  Y=.014*np.sin(np.linspace(0,pi,11))+.016
  # Three low folded ribs in the scoop roof.
  x=np.array([-.026,-.021,-.013,.014,.019,.026])
  v=np.array([-.013,.33,1.,1.,.35,-.27])
  A=p+R*x[None,:,None]+U*(Y[:,None,None]*v[None,:,None]-.007)+F*K[:,None,None]
  b.sheet('Alloy',A,flip=True)
  for end in [0,-1]:
   b.tri('Gunmetal',A[end],F if end else B)
 # A throttle disc can rotate to either end stop inside this bore.
 for k in [-1,0,1]:
  c=R*.251*k+U*y+F*z
  b.disc('Void',c-.14*F,F,.123,.021,55)
  b.lathe('Black iron',c,F,[(.123,-.139),(.123,.004),(.12,.006),(.1187,.004),(.1187,-.14)],82)
  b.ring('Honed',c+.0055*F,F,.1208,.0018,82,sides=6)
  b.w=5
  disc_face(b,c)
  b.tube('Shaft',[c-.126*R,c+.126*R],.00865,sides=12)
  for j in [-1,1]:
   q=c+.033*j*R+.0098*F
   b.disc('Black iron',q,F,.0085,.0044,19)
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

 # The hose arcs just over the upper pulley in frame 2280. Wind the
 # two crossing steel strands on a parallel-transported basis.
 p=spline([[-.012,1.084,2.101],[-.039,1.152,2.063],[-.044,1.208,1.983],[-.027,1.226,1.873],[.001,1.232,1.783]],123 if b.hi else 62)
 b.tube('Black iron',p,.013,sides=11)
 along=unit(np.gradient(p,axis=0))
 side=unit(np.cross(along,R))
 v=np.cross(side,along)
 for sign in [-1,1]:
  n=3 if b.hi else 1
  for k in range(n):
   t=(np.linspace(0,sign*tau*12,len(p))[:,None]+tau*k/n)
   b.tube('Honed',p+.013*(side*np.cos(t)+v*np.sin(t)),.00195 if b.hi else .0028,sides=5)
 for point,d in [(p[0],along[0]),(p[-1],along[-1])]:
  b.disc('Cadmium',point+.009*d,d,.017,.028,6)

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
# Centres along one bank from rear to front. Saw-cut normal differs from
# the pipe tangent. Preserve circular cross-sections along the sweep and
# shear only the last stations at the oblique end.
def port(j,s=1):
 c=np.array([s*(1.161+.008*j),.408-.0083*j,-.062+.13*j])
 axis=unit(1.026*s*R+1.413*U+B)
 cut=unit(1.529*s*R+.337*U+B)
 return c,axis,cut,.0555
def slash(c,axis,cut,r,n=73):
 x,y,_=frame(axis)
 t=np.linspace(0,tau,n)
 v=r*(x*np.cos(t[:,None])+y*np.sin(t[:,None]))
 return v, -np.outer(v@cut,axis)/(cut@axis)
def headers(b):
 for s in [-1,1]:
  for j in range(4):
   c,a,cut,r=port(j,s)
   plane,shift=slash(c,a,cut,r,b.seq(54)+1)
   def end(label,values):
    b.sheet(label,np.array([c+u*(plane+k*shift)+v*a for u,v,k in values]),closed=True)
   end('Drawn steel',[(.973,-.112,0),(.982,-.089,.07),(.995,-.049,.8),(1,-.016,1),(1,-.004,1)])
   end('Cut edge',[(1,-.004,1),(1,-.0017,1),(.992,-.0006,1),(.974,0,1),(.95,0,1),(.939,-.0015,1)])
   end('Void',[(.939,-.0015,1),(.916,-.005,1),(.91,-.047,.83),(.86,-.085,0),(.31,-.103,0),(.001,-.11,0)])
   # Direct the burst up and aft. The particle ray starts inside the lip.
   b.jet(c-.004*a,unit(R*s*.68+U*1.255+B*.39),r*.904,2.81+.046*(3-j),1.)
   # A swept collector, with a thinner turning section where all four
   # tubes pass the sill. Keep a rolled bead below the lower return.
   path=[c-.111*a,c-.155*a,[s*(1.013+.008*j),.222-.008*j,.081+j*.13],
         [s*(.872+.005*j),.171-.004*j,.151+j*.131],[s*.751,.158-.004*j,.222+j*.136],
         [s*(.585-.014*j),.203,.273+j*.14],[s*(.435-.019*j),.257+.006*j,.419+j*.126],
         [s*(.293-.021*j),.312+.007*j,.671+j*.131],[s*(.282-.017*j),.391+.008*j,.904+j*.151],
         [s*(.237-.008*j),.624,1.182+j*.156],[s*.19,.897,1.271+j*.142]]
   b.tube('Drawn steel',path,.973*r,54 if b.hi else 32,sides=42 if b.hi else 24)
   o=unit(np.array(path[4])-path[5])
   b.ring('Honed',path[4],o,.0541,.002,32,sides=6)
  # Underbody mounting frame between the sill and the visible collector.
  for j in range(2):
   p=np.array([s*.638,.206,.255+j*.406])
   b.tube('Gunmetal',[p,p-.149*s*R+.157*U-F*.069,p-.232*s*R+U*.259],.019,sides=8)
def setup(b):
 throttle(b);blower(b);drive(b);headers(b)
