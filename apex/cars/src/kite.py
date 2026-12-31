"""Five tapered aerofoils and the swept taillight carriers on Wingo."""
from optics import *
from wingo_layout import blades,sheet,tails,back,nozzle
def cascade(b):
 b.spec('Pear green','75ce18',.227,.42)
 b.spec('Kiwi edge','8ae135',.26,.24)
 b.spec('Leaf underside','41851b',.28,.42)
 for k in range(len(blades)):
  # Closed trailing section. A rounded nose and a sharp, dark aft edge.
  across=np.linspace(-1,1,b.seq(51)+1)
  v=np.linspace(0,pi,b.seq(24)+1)
  x,t=np.meshgrid(across,v)
  u=.5*(1-np.cos(t))
  centre=sheet(k,x,u)
  depth=.029*np.sin(t)*(1.34-.88*u)*(.988-.052*k)
  top=centre+depth[:,:,None]*U
  bottom=centre-depth[:,:,None]*U
  b.sheet('Pear green',top)
  b.sheet('Leaf underside',bottom,flip=True)
  b.tube('Kiwi edge',top[0],.0043,sides=6)
  b.tube('Pear green',top[-1],.0023,sides=6)
  for s in (-1,1):
   # Seat each blade in the sidewall. Two independently fitted bosses
   # connect the camber line to the outside skin on each end.
   idx=0 if s==-1 else -1
   seam=np.r_[top[:,idx],bottom[-2::-1,idx]]
   b.sheet('Leaf underside',np.array([seam,seam*0+seam.mean(0)]),closed=True)
   for u0 in [.154,.74]:
    _,y,z=sheet(k,float(s),u0)
    face=b.surface(0,s);p=face(y,z,.0003)
    a=face.normal(y,z)
    b.disc('Seal',p+a*.0009,a,.0107,.014,18)
    b.disc('Pear green',p+a*.0018,a,.0086,.008,16)
    b.bolt(p+a*.0027,a,.0054)
 # Thin reflected lip on the tall loop, including both curves across the roof
 for s in (-1,1):
  l=np.array([[.673,1.023,-1.048],[.625,1.276,-1.353],[.609,1.427,-1.41],[.58,1.783,-1.439],[.518,2.267,-1.456],[.473,2.51,-1.465],[.412,2.644,-1.464],[.311,2.698,-1.449],[.141,2.719,-1.429],[-.041,2.732,-1.416]])
  l[:,0]=-.041+(l[:,0]+.041)*s
  b.tube('Kiwi edge',l,.005,64,sides=6)
def cluster(b):
 b.spec('Brake','ff971e',.21,.15,'ff7814',2.61)
 b.spec('Stop','fc7011',.19,.22,'ff4a08',2.09)
 b.spec('Cherry','791b0c',.174,.25)
 b.spec('Black resin','160c14',.23,.14)
 b.spec('Cuprous','a05225',.233,.76)
 x0=-.045
 for s in (-1,1):
  # The original lenses rake toward both quarter panels.
  def socket(u,y,r,large=False):
   p=back(s,u,y)
   a=unit(B+R*((.189 if large else .086)*s)+U*.235)
   x,z,a=frame(a)
   b.lathe('Black resin',p,a,np.array([(1.15,-.76),(1.16,-.29),(1.1,-.057),(.966,.011),(.883,-.136),(0,-.16)])*r,46)
   b.disc('Cherry',p-a*.0004,a,r,.006,39)
   b.ring('Cuprous',p,a,.974*r,.029*r,34,sides=4)
   if large:b.stop(p+a*.019,a,r*1.8)
   # Alternating vertical chip rows in the original 2291 close-up.
   pitch=r/(5.42 if large else 2.59)
   cap=pitch*.419
   limit=6 if large else 3
   for col in range(-limit,limit+1):
    dx=col*pitch*.919
    for row in range(-limit,limit+1):
     dy=(row+.5*(col%2))*pitch
     rr=(dx*dx+dy*dy)/(r*r)
     if rr>.79:continue
     center=p+a*(.0013+.0011*(1-rr))+dx*x+dy*z
     fill='Brake' if col%3 else 'Stop'
     if b.hi:
      b.lathe(fill,center,a,[(cap,-.003),(cap,.0001),(.864*cap,.0011),(.53*cap,.0016),(0,.00177)],8,aspect=.847)
     else:b.disc(fill,center,a,cap*1.061,0,6,aspect=.861)
   if large:
    b.ring('Stop',p+.001*a,a,1.039*r,.041*r,43,ang=(-2.82,1.06) if s==1 else (2.081,5.96),sides=6)
  socket(.774,.8015,.0492,True)
  for u,y,r in tails():socket(u,y,r)
  # Return light pipe at the base of each large red surround.
  p=back(s,.716,.774)+.002*B
  q=back(s,.692,.774)+.003*B
  b.bar('Stop',p,q,.0026,B)
  for j in [0,1]:
   a=unit(B+R*(.116*s)+U*.216)
   p=np.array([x0+s*.833,.757+j*.089,-1.769+j*.03])
   b.disc('Black resin',p,a,.0062,.021,14)
   b.bolt(p+a*.0005,a,.0034)
  # Match the illuminated rear rim. Keep the forward face smoked.
  cx=.852*s-.014
  def track(z,y,h,r,m,a):
   b.bar(m,[cx-h,y,z],[cx+h,y,z],r,a)
  track(.621,1.037,.046,.0113,'Pear green',F)
  track(.565,1.037,.043,.0172,'Roof pearl',B)
  track(.558,1.037,.042,.0094,'Smoke',B)
  track(.555,1.037,.037,.0056,'Optical black',B)
  track(.583,1.013,.042,.0027,'Gunmetal',F)
  b.glow([cx,1.038,.528],'12ff77',.181,.89)
  # Recessed tracing around the number-plate window
  b.bar('Mint',[x0+.17*s,.462,-1.841],[x0+.17*s,.607,-1.841],.005,B)
  b.glow([x0+.162*s,.523,-1.901],'00ff62',.256,1.16)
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
 c=nozzle.copy()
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
