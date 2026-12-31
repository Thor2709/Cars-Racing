"""DJ's transducers, an inset turntable and a semi-transparent printed window."""
from form import *
from PIL import Image
def install(b):
 b.voice={}
 b.spec('Smoked titanium','2e2832',.324,.53)
 b.spec('Dark enamel','211438',.25,.53)
 b.spec('Frosted dome','c6e0eb',.32,.051,'9af1ff',3.26)
 b.spec('Rear violet','7454ad',.25,.19,'9747ff',1.19)
 for key,color,rough,metal in [('Kevlar','332945',.481,.211),('Spun alloy','5d5365',.249,.689),('Rubber','201923',.643,.06),('Felt','191626',.849,.034),('Turntable','1d1c2c',.239,.452),('Mesh','352741',.466,.32)]:
  b.spec(key,color,rough,metal)
 for key,col,em,power in [('Neon purple','6d0dd6','9000ff',2.25),('Cone lamp','15fad9','00ffd9',3.21),('Rear trace','09d055','04c12f',1.54),('Axial','1db4fb','15a7eb',1.07),('Trim light','689acb','2576ff',.84),('Acoustic green','277363','02bf3e',.91),('Spectrum','5bf3f0','67eee2',2.1)]:
  b.spec(key,col,.255,.252,em,power)
 b.spec('Cobalt fibre','1148e2',.283,.193,'0d34ff',1.92)
 b.spec('Copper band','997459',.297,.689,'80472c',.49)
 b.spec('Perimeter','88b9ff',.216,.16,'366bff',2.06)
 b.spec('Wing blade','bdeeff',.202,.21,'0cbaff',3.32)
 b.spec('Rib','7b7790',.233,.712,'376a76',.267)
 # Interlaced carbon-paper fibres in the diaphragm are separate from the rubber surround.
 i,j=np.meshgrid(np.arange(256),np.arange(256))
 k=(i//16+j//16)%2
 p=np.where(k,(i%16)/16.,(j%16)/16.)
 f=.67+.69*np.sin(p*pi)**2+.21*np.sin(p*14*pi)
 a=np.uint8(f[:,:,None]*[36,30,48])
 b.decals['Cone stock']=(Image.fromarray(a),dict(rough=.419,metal=.153,coat=.094))
def cone(b,c,a,r,n,angle,style):
 x,y,_=frame(a)
 # The outer gasket is fixed. The inner roll and paper cone can move in 3D.
 positions=[(.909,.004,0),(.842,.021,0),(.811,.047,0),(.771,.053,.071),(.725,.038,.27),(.682,.01,.59),(.647,-.039,1)]
 def add(mat,prof):
  v=np.asarray(prof)
  b.lathe(mat,c,a,v[:,:2]*r,n)
  m,w,Q,N,T,F0=b.geo[-1]
  q=len(Q)//len(v)
  b.voice[id(Q)]=np.repeat(v[:,2],q)[:,None]*a*.078*r
  if mat=='Cone stock':
   T[:,0]=np.linspace(0.,4.,q)[np.arange(len(Q))%q]
   T[:,1]=np.repeat(np.linspace(.01,1.1,len(v)),q)
 add('Rubber',positions)
 add('Cone stock',[(.656,-.02,.873),(.626,-.043,.998),(.576,-.083,1),(.535,-.103,1),(.434,-.142,1),(.339,-.183,1),(.245,-.2,1),(0,-.216,1)])
 add('Spun alloy',[(.233,-.195,1),(.214,-.149,1),(.19,-.116,1),(.15,-.1,1),(0,-.096,1)])
 crown(b,c,a,r,n,angle,style)

def lens_pair(b,c,a,x,y,r,n,orientation):
 # Cast C-shaped cyan light pipes. Each lens has a round cap at both
 # ends. They surround a dark central bore without intersecting it.
 for arc in (orientation,orientation+pi):
  t=np.linspace(arc+.773,arc+pi-.773,max(10,b.seq(n//2)))
  ray=np.cos(t)[:,None]*x+np.sin(t)[:,None]*y
  line=c+r*(.218*ray+.113*a)
  # Flatten the optical dome in the axial direction. The line ends
  # terminate in hemispheres, not an open edge to a tube.
  angles=np.linspace(0,tau,11 if b.hi else 8)
  cross=np.array([np.cos(angles)*.103,np.sin(angles)*.046]).T
  shell=line[:,None,:]+r*(ray[:,None,:]*cross[None,:,0:1]+a*cross[None,:,1:2])
  b.sheet('Cone lamp',shell,closed=True,flip=True)
  for k,sg in [(0,-1),(-1,1)]:
   tangent=np.cross(a,ray[k])*sg
   lng=np.linspace(0,pi*.5,6 if b.hi else 4)
   caps=line[k]+r*(np.cos(lng)[:,None,None]*(ray[k]*cross[None,:,0:1]+a*cross[None,:,1:2])+.103*np.sin(lng)[:,None,None]*tangent)
   b.sheet('Cone lamp',caps,closed=True,flip=k!=0)
 b.disc('Carbon',c+.120*r*a,a,r*.115,.04*r,20)
 b.ring('Dark enamel',c+.117*r*a,a,.111*r,r*.009,n//2,sides=5)

def crown(b,c,a,r,n,angle,style):
 x,y,_=frame(a)
 side=style=='side'
 # Independent quarter arcs and four satin bridges with recessed bosses.
 for t in angle+np.arange(4)*pi/2:
  d=x*cos(t)+y*sin(t);wide=np.cross(a,d)
  if r>.043:
   V=[]
   dims=[(.163,0,.033,.059),(.301,.016,.056,.067),(.51,.026,.072,.074),(.73,.024,.077,.08),(.924,.013,.101,.084),(1.,.0,.068,.046)]
   for rad,tang,width,rise in dims:
    if side:width*=.7
    elif r>.115:width*=1.42
    M=c+r*(rad*d+tang*wide+rise*a)
    V.append(M+r*np.array([[-width,-.042],[-width,-.003],[-.72*width,.011],[0.,.015],[.72*width,.011],[width,-.003],[width,-.042]])@np.array([wide,a]))
   b.sheet('Smoked titanium' if side else 'Spun alloy',np.asarray(V))
   if b.hi and r>.062:
    b.tube('Gunmetal',np.array(V)[:,4],r*.0048,sides=5)
    center=V[-2][3]
    b.disc('Ink',center,a,r*.038,.011*r,13)
    b.bolt(center+.006*r*a,a,r*.024)
  gap=.238 if side else .201
  phi=(t+gap,t+pi/2-gap)
  shell='Neon purple' if side else 'Rear violet'
  b.ring(shell,c+.074*r*a,a,r*.842,r*(.092 if side else .043),n//3,phi,sides=9)
  b.ring('Violet',c+.037*r*a,a,r*.947,r*.024,n//3,phi,sides=6)
  if b.hi:
   # Bevelled end beads and an inner clear reflector ridge, sized to
   # leave all four gaps visibly open.
   for theta in phi:
    axis=cos(theta)*x+sin(theta)*y
    dist=.092 if side else .043
    delta=np.linspace(-pi/2,pi/2,7)
    p=c+.074*r*a+.842*r*axis
    b.lathe(shell,p,np.cross(a,axis),np.c_[np.cos(delta),np.sin(delta)]*r*dist,10)
   b.ring('Dark enamel',c+.061*r*a,a,r*(.739 if side else .79),r*.007,n//3,phi,sides=5)
 if side:
  b.ring('Dark enamel',c+.097*r*a,a,.343*r,.018*r,n,sides=6)
  lens_pair(b,c,a,x,y,r,n,angle+pi*.5)
 else:
  # A separate annulus of pale light at the base of the X, visible
  # between the four arms. The dark centre is still open in the image.
  b.lathe('Frosted dome',c,a,r*np.array([(.583,-.062),(.567,-.004),(.523,.027),(.453,.049),(.269,.066),(.166,.072),(.145,.063),(.143,.018)]),n)
  b.ring('Chrome',c+.029*r*a,a,.568*r,.016*r,n,sides=6)
  b.ring('Spectrum',c+.07*r*a,a,.145*r,.019*r,n//2,sides=5)
  b.disc('Carbon',c+.06*r*a,a,r*.135,.035*r,n//2)
  b.ring('Dark enamel',c+.064*r*a,a,.105*r,.011*r,n//2,sides=5)
def driver(b,c,a,r,angle,style):
 c=np.array(c);a=unit(a)
 n=58 if r>.114 else 42 if r>.067 else 28
 def sh(m,profile):b.lathe(m,c,a,np.array(profile)*r,n)
 sh('Void',[(.966,-.453),(1.054,-.199),(1.048,-.023),(.813,-.041),(.685,-.229),(0,-.247)])
 sh('Gunmetal',[(1.037,-.149),(1.033,.011),(1.006,.045),(.911,.041),(.875,.031),(.842,-.008)])
 sh('Turntable',[(1.04,-.036),(1.046,.028),(1.027,.047),(1.004,.051),(.983,.031)])
 cone(b,c,a,r,n,angle,style)
 if r>.061:b.glow(c+.15*r*a,'b20efb',1.61*r,.65)
def platter(b,c,y,a):
 from dj_layout import platter_height
 p=c+y*platter_height(True)+.033*a
 b.lathe("Acoustic green",p,a,[(.166,-.03),(.154,.008),(.145,.017),(0,.02)],62)
 b.lathe("Turntable",p,a,[(.145,.018),(.14,.032),(.129,.034),(.119,.042),(0,.043)],57)
 b.ring('Spun alloy',p+.042*a,a,.103,.0052,58)
 for k in range(5):b.ring('Rubber',p+.045*a,a,.097-.0067*k,.002,45,sides=5)
 for j in range(4):
  t=j*pi/2+.069
  m='Dark enamel' if j%2 else 'Turntable'
  b.lathe(m,p,a,[(.079,.045),(.078,.051),(.023,.052),(.022,.044)],24,ang=(t,t+1.45))
 # Stub arm and illuminated central spindle above the patterned platen.
 d=p-R*.149+y*.097
 b.disc('Seal',d+.035*a,a,.036,.065,28)
 b.tube('Turntable',[p+.077*a,p+.048*y-.092*R+.071*a,d+.054*a],.019,17,sides=8)
 b.ring('Spun alloy',d+.058*a,a,.019,.0041,29)
 b.disc('Carbon',p+.082*a,a,.034,.026,32)
 b.ring('Rear violet',p+.085*a,a,.022,.005,28)
 for k in (0,1,2,3):b.ring('Gunmetal',p+.053*a,a,.048+k*.007,.0012,48,sides=5)
 b.disc('Violet',p+.084*a,a,.0173,.004,24)
def glass(b):
 # Bring the original printed lightning bolt over the sealed speaker window.
 _,_,v,n,t,f=b.part(4)
 i0=f[v[f,2].mean(1)<0]
 sign=np.sign(v[:,0])
 # Recessed baffle and smooth, lightly tinted cover in front.
 P=v.copy()
 P[:,0]-=sign*.033
 b.add('Felt',P,n,i0)
 g=v.copy()
 g[:,0]+=sign*.0535
 a=np.asarray(Image.open('cache/1-3-4096.base').convert('RGB'))[3170:4040,2400:3820]
 r,green,blue=np.float32(a).transpose((2,0,1))
 stripe=np.clip((green-blue-66)/47,0,1)*np.clip((green-105)/72,0,1)
 base=np.empty((len(a),a.shape[1],4),'uint8')
 # Frit dots and a printed, semi-transparent metallic green-gold ink.
 I,J=np.meshgrid(np.arange(a.shape[1]),np.arange(a.shape[0]))
 dots=((I%9-4)**2+(J%9-4)**2<8.)
 base[:,:,:3]=np.uint8(np.clip([15,29,63]+stripe[:,:,None]*np.array([157,156,15]),0,255))
 base[:,:,3]=np.clip(22+dots*7+stripe*(55+dots*26),0,255)
 im=Image.fromarray(base)
 if not b.hi:im=im.resize((809,497),Image.Resampling.LANCZOS)
 b.decals['Printed glass']=(im,dict(rough=.204,metal=.17,coat=.365,alphaMode='BLEND'))
 b.add('Printed glass',g,n,i0,(t*4096-[2400,3170])/[1420,870])
 return_seal(b,g,P,i0)
 # Thin black weather strip follows the actual polygon, not its bounding box.
 for s in [-1,1]:
  C=g[np.unique(i0)]
  C=C[s*C[:,0]>0]
  from scipy.spatial import ConvexHull
  H=ConvexHull(C[:,1:])
  q=C[H.vertices]
  b.tube('Seal',np.vstack([q,q[0]]),.0079,sides=7,closed=True)


def rack(b):
 # Lower rear baffle, stamped diamond grille and forward-set light pipe.
 x=np.linspace(-.538,.528,61)
 y=np.array([.864,.886,.926,1.026,1.073])
 z=np.array([-1.431,-1.453,-1.477,-1.461,-1.433])[:,None]+.055*x*x
 v=np.stack(np.broadcast_arrays(x,y[:,None],z),2)
 i,j=np.meshgrid(np.arange(256),np.arange(256))
 u=np.cos((i+j)*tau/16.)*np.cos((i-j)*tau/16.)
 f=.37+.931*np.clip((u+.26)*4.,0.,1.)+.223*u
 J=Image.fromarray(np.uint8(f[:,:,None]*[41,33,49]))
 b.decals["Mesh grille"]=(J,dict(rough=.466,metal=.24,coat=.012))
 b.sheet('Mesh grille',v,np.stack(np.broadcast_arrays(x*6.12,y[:,None]*6.12),2),True)
 path=np.array([[-.536,.986,-1.469],[-.315,.955,-1.479],[-.166,.989,-1.487],[.159,.989,-1.487],[.304,.955,-1.479],[.529,.986,-1.47]])
 path[:,2]+=.020
 b.tube('Turntable',path,.012,sides=8)
 b.tube('Rear trace',path-.009*F,.0089,sides=8)
 for s in [-1,1]:
  p=path[0 if s<0 else -1]
  b.disc("Carbon",p,s*R,.015,.021,15)
 # A fine internal screen behind the two lower banks.
 for k in (-1,1):
  n=unit(B+k*R*.074)
  c=np.array([k*.561,.536,-1.434])
  for i in range(9):
   p=c+R*k*(-.144+i*.035)+F*.024
   b.tube('Seal',[p-.069*U,p+.044*U+.037*R*k],.0039,sides=7)


def contour_path():
 # Fillet the transitions from the glass to the lamp saddles, the vertical
 # jambs and the exhaust notch, before sweeping a single continuous seal.
 half=np.array([[0,1.593,1.239],[.29,1.594,1.228],[.502,1.594,1.214],
      [.577,1.584,1.208],[.607,1.558,1.216],[.655,1.44,1.254],[.716,1.306,1.301],
      [.783,1.142,1.358],[.799,1.088,1.389],[.783,1.078,1.397],[.664,1.076,1.413],
      [.571,1.074,1.434],[.553,1.064,1.452],[.56,.966,1.486],[.566,.837,1.51],
      [.573,.795,1.516],[.6,.752,1.522],[.652,.728,1.515],[.692,.72,1.494],
      [.695,.682,1.493],[.699,.56,1.478],[.701,.407,1.465],[.692,.379,1.471],
      [.622,.374,1.489],[.419,.374,1.558],[.381,.382,1.583],[.353,.453,1.628],
      [.327,.471,1.654],[.242,.474,1.668],[0,.474,1.669]])
 # Each side of the supplied hatch has a slight offset in depth.
 half[:,2]*=-1
 outline=np.r_[half,half[-2:0:-1]*[-1,1,1]]
 outline[:,2]-=.0065*outline[:,0]
 outline[:,0]-=.004
 from dj_layout import cover_relief
 outline[:,2]-=cover_relief(outline[:,1])[0]*np.clip((outline[:,1]-.705)/.342,0,1)
 for _ in range(2):
  tail=np.roll(outline,-1,axis=0)
  outline=np.stack([outline*.8+tail*.2,outline*.2+tail*.8],axis=1).reshape(-1,3)
 return np.vstack([outline,outline[0]])
def contour(b):
 guide=contour_path()
 b.tube('Smoked titanium',guide+.006*F,.0101,sides=7,closed=True)
 b.tube('Perimeter',guide,.0073,sides=9,closed=True)
 # The aqua line is visible across the complete back edge in the
 # low rear still. Seat it in the extrusion on the lip of the foil.
 x=np.linspace(-1.01,1.012,51)
 line=np.c_[x,1.834-.0024*x,-1.419-.0043*x]
 b.tube('Gunmetal',line+.012*F,.0168,sides=9)
 b.tube('Wing blade',line,.012,sides=10)
 for sign in (-1,1):
  b.tube('Perimeter',np.array([[.74,.722,1.56],[.794,.727,1.598],[.886,.732,1.549],[.929,.776,1.475],[.936,.796,1.364]])*[sign,1,-1]+[-.004,0,-.006*sign],.0064,22)

def return_seal(b,p,q,triangles):
 # Weld spatial seams on the two original sheets for the edge test. UVs
 # duplicate the same corners. Keep their texture topology untouched.
 v,remap=np.unique(p.round(5),axis=0,return_inverse=True)
 remap=remap.ravel()
 indices=triangles[:,[[0,1],[1,2],[2,0]]].reshape(-1,2)
 groups=np.sort(remap[indices],axis=1)
 edges,at,cnt=np.unique(groups,axis=0,return_index=True,return_counts=True)
 singles=indices[at[(cnt==1)&(edges[:,0]!=edges[:,1])]]
 # Link front, rebate and rear in the original winding order.
 # Culled sides use the same PBR finish as the return.
 for a,z in singles:
  band=np.stack([p[[a,z]],p[[a,z]]*.94+q[[a,z]]*.06,q[[a,z]]])
  b.sheet('Felt',band,flip=True)
  b.sheet('Felt',band)
