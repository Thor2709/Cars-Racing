"""DJ's transducers, an inset turntable and a semi-transparent printed window."""
from form import *
from PIL import Image
def install(b):
 b.voice={}
 for key,color,rough,metal in [('Kevlar','332945',.481,.211),('Spun alloy','5d5365',.249,.689),('Rubber','201923',.643,.06),('Felt','191626',.849,.034),('Turntable','1d1c2c',.239,.452),('Mesh','352741',.466,.32)]:
  b.spec(key,color,rough,metal)
 for key,col,em,power in [('Neon purple','9616ee','9900ff',2.03),('Cone lamp','48fff1','18f3ff',2.5),('Rear trace','09d055','0bec3d',2.03),('Axial','1db4fb','15a7eb',1.07),('Trim light','689acb','2576ff',.84),('Acoustic green','277363','02bf3e',.91),('Spectrum','5bf3f0','67eee2',2.1)]:
  b.spec(key,col,.255,.252,em,power)
 b.spec('Cobalt fibre','1148e2',.283,.193,'0d34ff',1.92)
 b.spec('Rib','7b7790',.233,.712,'376a76',.267)
 # Interlaced carbon-paper fibres in the diaphragm are separate from the rubber surround.
 i,j=np.meshgrid(np.arange(256),np.arange(256))
 k=(i//16+j//16)%2
 p=np.where(k,(i%16)/16.,(j%16)/16.)
 f=.67+.69*np.sin(p*pi)**2+.21*np.sin(p*14*pi)
 a=np.uint8(f[:,:,None]*[36,30,48])
 b.decals['Cone stock']=(Image.fromarray(a),dict(rough=.419,metal=.153,coat=.094))
def cone(b,c,a,r,n,angle):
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
 # Raised tips are hinged to the cast basket, leaving space for cone travel.
 if r>.044:
  for t in angle+np.arange(4)*pi/2:
   d=x*cos(t)+y*sin(t);wide=np.cross(a,d)
   V=[]
   for rad,tang,width,height in [(.153,0,.032,.121),(.279,.008,.083,.097),(.45,.033,.088,.072),(.72,.055,.127,.079),(.906,.029,.14,.094),(1.,0,.107,.066)]:
    M=c+r*(rad*d+tang*wide+height*a)
    V.append(M+r*np.array([[-width,-.058],[-width,-.008],[-.861*width,.009],[0.,.021],[.86*width,.009],[width,-.008],[width,-.058]])@np.array([wide,a]))
   b.sheet('Spun alloy',np.asarray(V))
   if b.hi:
    b.tube('Alloy',np.array(V)[:,3],r*.009,sides=5)
   if r>.076:
    C=V[-2][3]
    b.disc('Ink',C,a,r*.056,.002,12)
    b.bolt(C+.012*r*a,a,r*.036)
   phi=(t+.211,t+pi/2-.211)
   b.ring('Neon purple',c+.083*r*a,a,r*.841,r*.077,n//3,phi,sides=8)
   b.ring("Violet",c+.039*r*a,a,r*.946,r*.026,n//3,phi,sides=5)
 else:b.ring('Neon purple',c+.083*r*a,a,r*.804,r*.089,n,sides=6)
 # Short light pipes. A dark centre is visible between the cyan inserts.
 b.ring('Chrome',c+.098*r*a,a,.326*r,.02*r,n,sides=5)
 b.disc('Carbon',c+.107*r*a,a,.221*r,.094*r,n)
 for t in [angle+.22,angle+pi+.22]:
  b.lathe('Cone lamp',c,a,np.array([(.319,.079),(.313,.113),(.266,.128),(.141,.133),(.079,.12),(.073,.063)])*r,n//2,ang=(t,t+pi-.34))
 b.ring('Turntable',c+.129*r*a,a,r*.104,r*.037,n//2,sides=6)
 b.disc('Axial',c+.146*r*a,a,r*.052,.014*r,n//2)
def driver(b,c,a,r,angle):
 c=np.array(c);a=unit(a)
 n=58 if r>.114 else 42 if r>.067 else 28
 def sh(m,profile):b.lathe(m,c,a,np.array(profile)*r,n)
 sh('Void',[(.966,-.453),(1.054,-.199),(1.048,-.023),(.813,-.041),(.685,-.229),(0,-.247)])
 sh('Gunmetal',[(1.037,-.149),(1.033,.011),(1.006,.045),(.911,.041),(.875,.031),(.842,-.008)])
 sh('Turntable',[(1.04,-.036),(1.046,.028),(1.027,.047),(1.004,.051),(.983,.031)])
 cone(b,c,a,r,n,angle)
 if r>.061:b.glow(c+.15*r*a,'b20efb',1.61*r,.65)
def platter(b,c,y,a):
 p=c+y*.192+.033*a
 b.lathe("Acoustic green",p,a,[(.166,-.03),(.154,.008),(.145,.017),(0,.02)],62)
 b.lathe("Turntable",p,a,[(.145,.018),(.14,.032),(.129,.034),(.119,.042),(0,.043)],57)
 b.ring('Spun alloy',p+.042*a,a,.103,.0052,58)
 for k in range(5):b.ring('Rubber',p+.045*a,a,.097-.0067*k,.002,45,sides=5)
 for j in range(4):
  t=j*pi/2+.069
  m='Axial' if j%2 else 'Spectrum'
  b.lathe(m,p,a,[(.079,.045),(.078,.051),(.023,.052),(.022,.044)],24,ang=(t,t+1.45))
 # Stub arm and illuminated central spindle above the patterned platen.
 d=p-R*.149+y*.097
 b.disc('Seal',d+.035*a,a,.036,.065,28)
 b.tube('Turntable',[p+.077*a,p+.048*y-.092*R+.071*a,d+.054*a],.019,17,sides=8)
 b.ring('Spun alloy',d+.058*a,a,.019,.0041,29)
 b.disc('Carbon',p+.082*a,a,.034,.026,32)
 b.ring('Neon purple',p+.085*a,a,.022,.006,24)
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
 g[:,0]+=sign*.048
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

