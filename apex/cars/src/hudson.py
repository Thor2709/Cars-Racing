"""Swept chrome, deep grille, moulded badging and lenses for the supplied Hudson.
Dimensions are in metres before the final body fit. See doc_measure.py for the
five independently fixed views and doc06.json for inspection landmarks.
"""
from form import *
from labels import svg,flat,typeface
from scipy.interpolate import PchipInterpolator

def rail(b,mat,path,width,depth,up=F,shape=.67):
 # A shaped die pulled along a spatial curve. Depth points out of the car.
 # The outside has a rolled edge and the face has a shallow crown.
 tangent=unit(np.gradient(path,axis=0))
 top=unit(np.cross(up,tangent))
 normal=unit(np.cross(tangent,top))
 a=np.linspace(0,tau,21 if b.hi else 13)[:,None,None]
 def rc(x):return np.sign(x)*np.abs(x)**shape
 v=(rc(np.cos(a))*np.asarray(width).reshape(-1,1)*top+
    rc(np.sin(a))*np.asarray(depth).reshape(-1,1)*normal)
 # Close along rows, matching both seam normals.
 b.sheet(mat,(path+v).transpose(1,0,2),closed=True)
 for side,sgn in [(0,-1),(-1,1)]:
  P=(path+v)[:,side]
  b.tri(mat,P[:-1],sgn*tangent[side])

def grille(b):
 b.spec('Dark air','040408',.87,.005)
 b.spec('Back of blade','302d33',.55,.325)
 b.spec('Reflector','dde1ea',.123,.86)
 b.spec('Plate','e2e3e3',.172,.87)
 # The well sits behind the lip of the original outer reveal.
 t=np.linspace(-.726,.726,b.seq(117))
 y=np.interp(abs(t),[0,.102,.184,.382,.52,.609,.701,.726],[.856,.841,.832,.81,.776,.723,.654,.607])
 u=np.linspace(0,1,7)[:,None]
 Y=.599+(y-.599)*u
 Z=2.388-.268*t*t+.003*u
 b.sheet('Dark air',np.stack([np.broadcast_to(t,Y.shape),Y,Z],2))
 # Sill moulding, flattened at each end. Face radius is continuous through
 # the centreline, including at the high-curvature return into the turn lamps.
 x=np.linspace(-.72,.72,b.seq(151))
 a=abs(x)
 p=np.c_[x,.62+.009*a*a,2.405-.246*x*x-.076*x**4]
 rail(b,'Plate',p,.036+.0023*a,.0361+.009*a,shape=.671)
 # Elliptic inner bar. The fourth order shoulder flattens its upper edge.
 t=np.linspace(-pi/2,pi/2,b.seq(131))
 x=.503*np.sin(t)
 h=.644+.110*np.cos(t)*(1.+.207*np.sin(t)**2)
 z=2.403-.257*x*x
 rail(b,'Plate',np.c_[x,h,z],.0189+.0028*np.sin(t)**2,.0208,shape=.775)
 # Splayed supports cross in FRONT of the inner bar.
 for sign in [-1,1]:
  t=np.linspace(0,1.128,b.seq(57))
  x=.157-.09*t+.0042*np.sin(pi*t)
  h=.646+.182*t
  z=2.424-.004*t+.0048*np.sin(pi*t)-.007*np.maximum(0.,(t-1.)/.128)**2
  rail(b,'Plate',np.c_[sign*x,h,z],.0148+.0057*t+.019*np.maximum(0.,(t-.947)/.181)**1.65,.017+.002*t,shape=.662)
  # Plated foot with a small radius at the joint.
  b.lathe('Platinum',[sign*.156,.655,2.425],U,[(.019,-.009),(.017,-.0009),(.015,.003),(0,.003)],31,aspect=1.16,shape=.77)
 # Outer surround shadow seam and a bright leading edge. Retain the donor hood.
 crest(b)

def shield(b,name,c,a,w,h,apex=False):
 # Rounded enamel insert, with subtly tapering sides and a bevel.
 x,y,a=frame(a)
 t=np.linspace(0,tau,b.seq(83)+1)
 yy=np.sign(np.sin(t))*np.abs(np.sin(t))**.735
 xx=np.sign(np.cos(t))*np.abs(np.cos(t))**.681*(.92-.18*yy)
 edge=xx[:,None]*x*w/2+yy[:,None]*y*h/2
 levels=[(1.102,-.008),(1.106,-.002),(1.077,.0003),(1.025,.0027),(.988,.0027),(.964,.001),(.924,.001)]
 b.sheet('Nickel',np.stack([c+edge*r+a*z for r,z in levels]),closed=True)
 # Project the enamel onto the slight dome, carrying the chip-free bright rim.
 rad=np.linspace(1,.001,9)
 S=np.stack([c+r*edge+a*(.00174+.0019*(1-r*r)) for r in rad])
 uv=np.stack([np.c_[.5+.453*r*xx,.5-.499*r*yy] for r in rad])
 b.sheet(name,S,uv,closed=True)
 if apex:
  # A tiny nickel ridge supports the inlay.
  b.tube('Nickel',c+edge*1.016+a*.00253,.00094,sides=5,closed=True)

def crest(b):
 # The opening in the period insert is WHITE with two small charges each
 # side, a downward point and six separately spaced letters at its base.
 red='#b80b10';white='#fff9df'
 art='<rect width="480" height="520" fill="'+red+'"/>'
 art+='<path d="M157 48 Q237 31 324 48 L240 465 Z" fill="'+white+'"/>'
 for cx in (113,367):
  art+=f'<g transform="translate({cx} 0)" fill="{white}"><path d="M-16 188 L-12 144 L-19 140 L-19 129 L-11 129 L-11 136 L-4 136 L-4 127 L4 127 L4 136 L11 136 L11 129 L19 129 L19 140 L12 144 L16 188 Z M-22 190 H22 V199 H-22 Z"/>'
  art+='<path d="M0 224 L24 255 L9 251 L31 275 L12 271 L39 294 L6 291 V316 H-6 V291 L-39 294 L-12 271 L-31 275 L-9 251 L-24 255 Z M-44 318 Q-22 309 0 317 T44 315 V322 Q23 330 0 323 T-44 325 Z"/></g>'
 pic=svg(480,520,art,2)
 for ch,x in zip('HUDSON',[43,99,158,294,351,403]):typeface(pic,ch,x*2,744,66,68,white,edge=1)
 b.decals['Hudson enamel']=(pic,dict(rough=.184,metal=.17,coat=.74))
 q=np.array([0,.868,2.475])
 a=unit(F+.036*U)
 shield(b,'Hudson enamel',q,a,.083,.091,True)
 # A finger of chrome behind the central emblem hides the old painted badge.
 b.lathe('Nickel',q,a,[(.058,-.042),(.057,-.024),(.054,-.011),(.051,-.005),(.049,-.003),(0,-.003)],51,aspect=.934,shape=.856)

def beam(b,s):
 # Replace the projector with a sealed glass face, individually angled
 # horizontal optical prisms, glare shield and a single filament boss.
 c=np.array([s*.742,.886,2.309]);a=unit(F+s*R*.079+.035*U)
 x,y,a=frame(a)
 b.spec('Dipped','ccd2cd',.135,.841,'ffe0a8',.806)
 b.spec('Halo','e6e9e4',.131,.621,'ffdc8e',.36)
 b.spec('Projector','e1dfd0',.145,.518,'ffdb86',4)
 b.spec('Diode','cac6b8',.246,.48,'ffd891',.294)
 b.head(c+.025*a,a,.101)
 b.lathe('Nickel',c,a,[(.111,-.048),(.111,-.034),(.109,-.021),(.104,-.011),(.099,-.005),(.096,-.003),(.093,-.002),(.091,-.004),(.09,-.01)],85)
 b.ring('Back of blade',c-a*.0025,a,.0901,.00186,81,sides=6)
 b.ring('Chrome',c-a*.0005,a,.089,.0014,85,sides=6)
 b.lathe('Dipped',c,a,[(.09,-.006),(.089,.0),(.085,.005),(.075,.011),(.051,.017),(.026,.0208),(0,.022)],83)
 # One physical fluted face above the bowl. Different groups of ridges have
 # different cuts to spread the dipped light across the lane.
 def rise(u,v):return np.interp(np.hypot(u,v),[0,.026,.051,.075,.085,.089],[.022,.0208,.017,.011,.005,0])+.00036
 for j,(v,l,r) in enumerate([(.055,-.042,.046),(.044,-.058,.028),(.035,-.051,.067),(.019,-.08,.06),(.014,-.07,.079),(.006,-.079,.077),(-.005,-.073,.082),(-.014,-.069,.065),(-.029,-.078,.035),(-.038,-.066,.073),(-.049,-.054,.052),(-.061,-.034,.029)]):
  u=np.linspace(l,r,25 if b.hi else 11)
  z=rise(u,v)
  path=c+u[:,None]*x+v*y+z[:,None]*a
  b.tube('Halo' if j%3 else 'Dipped',path,.00204 if abs(v)<.04 else .00107,sides=5)
 b.lathe('Platinum',c+a*.021,a,[(.012,-.002),(.011,.003),(.009,.005),(0,.005)],34)
 b.lathe('Projector',c+a*.026,a,[(.007,-.003),(.006,.001),(.004,.003),(0,.004)],29)
 # A separate rectangular marker lamp is recessed into a polished frame,
 # above the blade. Its central rivet remains visible at racing resolution.
 c=np.array([s*.742,.63,2.326]);a=unit(F+.41*R*s+.013*U)
 x,y,a=frame(a)
 b.lathe('Nickel',c,a,[(.05,-.088),(.052,-.026),(.052,-.01),(.051,.0),(.047,.005),(.043,.006),(.034,.003),(.029,.003),(.026,-.002),(.025,-.006),(0,-.006)],64,shape=.159,aspect=1.623)
 b.lathe('Back of blade',c,a,[(.032,-.005),(.031,.002),(0,.001)],56,shape=.138,aspect=1.916)
 b.lathe('Diode',c,a,[(.028,-.001),(.027,.003),(0,.003)],49,shape=.143,aspect=2.065)
 for j in range(-4,5):
  q=c+.0056*j*y+.003*a
  b.bar('Dipped' if j%3 else 'Nickel',q-.055*x,q+.055*x,.00187,a)
 b.lathe('Plate',c+.004*a,a,[(.008,0),(.007,.002),(.004,.004),(0,.0044)],24)
 for sign in [-1,1]:
  p=c+.048*y*sign
  b.bar('Plate',p-.078*x,p+.078*x,.004,a)

def mascot(b):
 # A gold open V is supported at both ends by a polished midrib.
 c=np.array([0.,1.16,2.11])
 t=np.linspace(-1,1,b.seq(47));sections=np.sqrt(1.-t*t*.998)
 def spear(p,w,d,h):
  axis=np.array(p,float)+F*d*t[:,None]+U*(.0035*t[:,None])
  a=np.linspace(0,2*pi,17 if b.hi else 11)
  edge=sections**.822*(1.-.163*t)
  b.sheet('Plate',axis[:,None]+edge[:,None,None]*(R*w*np.cos(a)[:,None]+U*h*np.sin(a)[:,None]),closed=True)
  base=b.surface(1,1)
  q=base(axis[:,0],axis[:,2],-.004)
  lo=int(len(q)*.176);hi=int(len(q)*.79)
  center=.5*(axis+q)
  rail(b,'Platinum',center[lo:hi],.008,np.maximum(.004,.5*np.abs(axis[:,1]-q[:,1]))[lo:hi],U,.73)
 spear(c,.029,.134,.0148)
 for s in [-1,1]:
  spear([s*.757,1.049,2.102],.032,.126,.019)
  # An arched two-tone enamel spear on each fender.
  base=b.surface(0,s)
  q=base(.748,1.765,.003)
  a=unit(s*R+.176*U+.039*F)
  b.lathe('Nickel',q,a,[(.018,-.012),(.022,.003),(.021,.012),(.019,.015),(.016,.016),(0,.016)],36,aspect=1.876,shape=.74)
  x,y,a=frame(a)
  b.tri('Red acrylic',[q+.0164*a-X*s*x+Y*y for X,Y in [(-.016,.014),(.014,.009),(-.005,-.012)]],a)
 # The open centre stands above the plinth and spans its own two feet.
 for s in [-1,1]:
  start=c+.029*s*R+.011*U+.058*F
  end=c+.055*U+.067*F
  rail(b,'Gold',np.linspace(start,end,b.seq(11)),.0048,.016,F,.55)
  b.disc('Nickel',start,U,.007,.005,14)
 # Ball-and-socket mirror, die-cast arm and thin rolled lip.
 p=np.array([.918,1.149,.534])
 a=unit(B-.27*R+.025*U)
 mount=np.array([.77,1.116,.645])
 b.lathe('Nickel',mount,R,[(.019,-.038),(.021,.005),(.017,.021),(0,.022)],28,aspect=1.615)
 b.tube('Plate',[mount,mount+.059*R-.029*F,p-a*.025],.00616,21,sides=9)
 b.lathe('Nickel',p,a,[(0,-.033),(.013,-.031),(.027,-.026),(.036,-.019),(.041,-.011),(.043,-.006),(.043,.001),(.041,.004),(.039,.003),(.037,0),(0,-.002)],49)
 b.disc('Reflector',p+a*.002,a,.039,0,47)
 b.ring('Chrome',p+a*.002,a,.0415,.0018,54,sides=7)
 b.lathe('Plate',p-a*.026,-a,[(.012,-.001),(.013,.003),(.01,.009),(0,.011)],28)

def medallion(b,s):
 # Plated rocket over crossed upright strokes, reading from outside either door.
 q=b.surface(0,s)(.584,1.145,.004)
 a=R*s;x,y,a=frame(a)
 if 'Hornet script' not in b.decals:
  pic=svg(912,214,'<rect width="912" height="214" fill="#e1dcd4"/>')
  typeface(pic,'HORNET',72,28,796,158,'#8e160c',edge=5)
  b.decals['Hornet script']=(pic,dict(rough=.293,metal=.399,coat=.483))
 for off in [.024,.054]:
  p=q+off*F+.004*a
  b.bar('Plate',p+.037*U+.008*F,p-.036*U-.006*F,.007,a)
 # sides and end caps of the small jet badge
 t=np.linspace(-1.,1.,b.seq(42))
 width=.027*(.98-.17*t)*np.sqrt(1.-np.maximum(0,t)**3.5*.997)
 path=q+F*.113*t[:,None]+a*.008
 rail(b,'Silver hornet',path,width,.011,a,.65)
 for k in (-1,1):
  b.tri('Nickel',[q+.016*a+X*F+Y*k*U for X,Y in [(-.123,.034),(-.079,.008),(-.046,.026)]],a)
 flat(b,'Hornet script',q+.0198*a,a,.134,.031)
 b.tube('Nickel',[q+.072*F+.013*a,q+.123*F+.005*a],.0048,sides=7)

def valance(b):
 # The front apron folds back behind the bumper. Relief near both wheels
 # leaves the full swept volume free of the steel inner return.
 b.spec('Inner apron','10111a',.676,.172)
 x=np.linspace(-.834,.834,b.seq(127))
 r=abs(x)/.834
 h=.316+.119*r**3
 z=2.311-.244*x*x
 S=np.stack([np.c_[x,h+dy,z+dz]for dy,dz in [(0,-.11),(.01,-.037),(.034,-.021),(.051,-.011),(.079,-.005),(.112,.014),(.142,.032),(.169,.032)]])
 b.sheet('Inner apron',S)
def setup(b):
 valance(b)
 b.spec('Silver hornet','ded8d4',.222,.473)
 for s in (-1,1):
  beam(b,s)
  medallion(b,s)
 mascot(b)
