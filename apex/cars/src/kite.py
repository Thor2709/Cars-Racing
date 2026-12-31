"""Five tapered aerofoils and the swept taillight carriers on Wingo."""
from optics import *
def cascade(b):
 b.spec('Pear green','75ce18',.227,.42)
 b.spec('Kiwi edge','a3f226',.26,.24)
 b.spec('Leaf underside','58a316',.28,.42)
 for k,y0 in enumerate([1.529,1.768,2.018,2.264,2.51]):
  # Measured at the outer and inner skins of the two tapered side fences.
  z0,z1=([(-1.414,-1.919),(-1.44,-1.885),(-1.449,-1.849),(-1.456,-1.808),(-1.466,-1.767)][k])
  w0,w1=[(.646,.564),(.613,.546),(.58,.533),(.55,.506),(.509,.467)][k]
  across=np.linspace(-1,1,b.seq(51)+1)
  v=np.linspace(0,pi,b.seq(24)+1)
  x,t=np.meshgrid(across,v)
  u=.5*(1-np.cos(t))
  W=(w0+(w1-w0)*u)
  X=-.042+x*W
  Y=y0+.037*(1-x*x)+.028*u-.012+.009*np.sin(u*pi)
  Z=z0+(z1-z0)*u
  depth=.032*np.sin(t)*(1.22-.772*u)*(.988-.052*k)
  top=np.stack([X,Y+depth,Z],2)
  bottom=np.stack([X,Y-depth,Z],2)
  b.sheet('Pear green',top)
  b.sheet('Leaf underside',bottom,flip=True)
  b.tube('Kiwi edge',top[0],.0059,sides=6)
  b.tube('Laser' if k==4 else 'Kiwi edge',top[-1],.0038,sides=6)
  # Captive rivets are set into the vertical plates. A rubber seal around each boss.
  for s in (-1,1):
   for u0 in [.164,.728]:
    y=y0+.028*u0-.012+.009*sin(u0*pi);z=z0+(z1-z0)*u0
    face=b.surface(0,s);p=face(y,z,.001)
    a=face.normal(y,z)
    b.disc('Seal',p+a*.001,a,.012,.0125,18)
    b.disc('Pear green',p+a*.002,a,.0105,.008,16)
    b.bolt(p+a*.003,a,.0064)
 # Thin reflected lip on the tall loop, including both curves across the roof
 for s in (-1,1):
  l=np.array([[.673,1.023,-1.048],[.625,1.276,-1.353],[.609,1.427,-1.41],[.58,1.783,-1.439],[.518,2.267,-1.456],[.473,2.51,-1.465],[.412,2.644,-1.464],[.311,2.698,-1.449],[.141,2.719,-1.429],[-.041,2.732,-1.416]])
  l[:,0]=-.041+(l[:,0]+.041)*s
  b.tube('Kiwi edge',l,.005,64,sides=6)
def cluster(b):
 b.spec('Brake','ff730c',.21,.15,'ff650a',3.41)
 b.spec('Stop','fd6206',.19,.22,'ff4903',2.83)
 b.spec('Cherry','791b0c',.174,.25)
 b.spec('Black resin','160c14',.23,.14)
 b.spec('Cuprous','a05225',.233,.76)
 x0=-.045
 for s in (-1,1):
  # The original lenses rake toward both quarter panels.
  def socket(u,y,r,large=False):
   cz=-1.802+(u-.53)*.055+(y-.8)*.223+max(0,u-.653)*.114-(s<0)*.00055
   p=np.array([x0+s*u,y,cz])
   a=unit(B+R*((.189 if large else .086)*s)+U*.235)
   x,z,a=frame(a)
   b.lathe('Black resin',p,a,np.array([(1.15,-.76),(1.16,-.29),(1.1,-.057),(.966,.011),(.883,-.136),(0,-.16)])*r,46)
   b.disc('Cherry',p-a*.0004,a,r,.006,39)
   b.ring('Cuprous',p,a,.974*r,.029*r,34,sides=4)
   if large:b.stop(p+a*.019,a,r*1.8)
   count=7 if large else 4
   # Use a single disc array in game. High meshes also have a convex lens on every chip.
   for j in range(count):
    rr=r*.886*j/(count-1);le=r*.388/(count-1)
    num=max(1,round(j*6.41));theta=tau*np.arange(num)/num+j*.171
    for angle in theta:
     center=p+a*(.0009+.002*(1-j/count))+rr*(x*cos(angle)+z*sin(angle))
     if b.hi:
      b.lathe('Brake' if (j+1)%3 else 'Stop',center,a,[(le,-.003),(le*.97,.0),(.82*le,.0011),(0,.0016)],8)
     else:b.disc('Brake' if (j+1)%3 else 'Stop',center,a,le,0,6)
  socket(.774,.8015,.0492,True)
  for j in range(3):
   for k in range(2):
    socket(.54+j*.0702+(1-k)*.015,.831-.057*k,.0209)
  for j in [0,1]:
   a=unit(B+R*(.116*s)+U*.216)
   p=np.array([x0+s*.833,.757+j*.089,-1.769+j*.03])
   b.disc('Black resin',p,a,.0062,.021,14)
   b.bolt(p+a*.0005,a,.0034)
  # The side mirrors have separate loops front and back
  cx=.852*s-.014
  for a,z in [(F,.622),(B,.568)]:
   b.bar('Mint',[cx-.042,1.037,z],[cx+.042,1.037,z],.0134,a)
   b.bar('Smoke',[cx-.041,1.037,z+a[2]*.007],[cx+.041,1.037,z+a[2]*.007],.0068,a)
  b.glow([cx,1.038,.646],'34ff86',.177,.63)
  # Recessed tracing around the number-plate window
  b.bar('Mint',[x0+.17*s,.462,-1.841],[x0+.17*s,.607,-1.841],.005,B)
  b.glow([x0+.162*s,.523,-1.861],'00ff62',.203,.31)
 b.bar('Laser',[x0-.17,.609,-1.84],[x0+.17,.609,-1.84],.004,B)
 b.bar('Laser',[x0-.17,.451,-1.84],[x0+.17,.451,-1.84],.004,B)
def intake(b):
 # Cell walls in the twin bumper inlets
 for s in (-1,1):
  for j in range(3):
   for k in range(15):
    x=.052+k*.0126+(j%2)*.0063
    y=.62+.01088*j
    if y>.652-(x/.334)**2*.028:continue
    p=np.array([x*s,y,2.125+.094*x*x])
    theta=np.linspace(pi/6,2*pi+pi/6,7)
    b.tube('Gunmetal',p+.00727*(np.outer(np.cos(theta),R)+np.outer(np.sin(theta),U)),.00056,sides=5,closed=True)
def can(b):
 # Concentric sleeve, heat bands, joint bolts and a visible flared lip
 b.spec('Heat treatment','385080',.196,.845)
 b.spec('Smoked titanium','27212c',.15,.87)
 b.spec('Pale gold','c49666',.183,.77)
 c=np.array([.607,.345,-2.248])
 a=B
 b.lathe('Smoked titanium',c,a,[(.137,-.679),(.142,-.619),(.146,-.563),(.148,-.229),(.15,-.159),(.149,-.122),(.144,-.112),(.127,-.101),(.119,-.086),(.118,-.062),(.113,-.056),(.106,-.051)],91)
 for name,w,z0,z1 in [('Gunmetal',.152,-.406,-.39),('Chrome',.151,-.21,-.201),('Violet',.151,-.179,-.169),('Heat treatment',.152,-.169,-.143),('Pale gold',.151,-.143,-.139),('Gunmetal',.15,-.136,-.12),('Carbon',.118,-.082,-.072)]:
  b.lathe(name,c,a,[(w-.009,z0-.002),(w,z0),(w,z1),(w-.005,z1+.002)],84)
 for t in np.linspace(0,tau,12,endpoint=False):
  rad=R*cos(t)+U*sin(t)
  b.bolt(c-.196*a+.15*rad,rad,.0045)
  b.disc('Alloy',c-.111*a+.137*rad,a,.0039,0,9)
 exhaust(b,c,B,.113,2.491,1.016,1.,'Chrome','Smoked titanium',back=1.81)
 b.ring('Heat treatment',c-.033*B,B,.113,.003,69)
 b.ring('Pale gold',c-.014*B,B,.114,.002,64)
 b.glow(c,'27ffbf',.212,.097)

