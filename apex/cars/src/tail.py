"""Two moving sections in Sally's 996 tail. The deck and the thin inner
panel retract about different pivots and at different rates."""
from optics import *
from labels import svg,Image

def striping(b):
 # Trace one half of the original symmetrical pinstriping from UV 0.485-0.54.
 # The ink is mapped onto the curved deployable panel, not a transparent billboard.
 w,h=2048,512
 paths='''<g id="src" fill="#242539">
 <path d="M600 206 Q581 144 593 79 Q588 177 616 198 L599 216Z"/>
 <path d="M603 199 Q541 132 533 73 Q541 82 546 105 Q564 151 600 181Z"/>
 <path d="M587 160 Q554 110 506 85 C473 68 442 85 466 103 C498 124 591 111 639 144 C588 97 491 117 471 96 Q472 80 507 98 Q549 110 587 160Z"/>
 <path d="M525 131 Q503 130 477 163 Q455 181 471 184 Q503 159 525 131Q490 193 455 191 Q431 181 459 157 Q484 135 525 131Z"/>
 <path d="M556 207 C546 105 427 108 358 56 Q396 56 457 95 C337 13 265 65 158 39 C283 80 353 32 454 115 Q479 129 503 131 Q457 125 387 90 Q472 139 493 145 Q523 161 556 207Z"/>
 <path d="M497 199 Q435 107 322 91 C260 82 154 95 105 79 Q116 89 133 95 Q82 89 41 70 Q123 121 255 109 C353 99 428 132 497 199Z"/>
 <path d="M445 195 Q412 121 337 128 Q286 131 236 119 Q280 142 331 143 Q375 138 445 195Z"/>
 <path d="M338 164 Q301 170 275 156 C229 126 194 166 136 134 Q179 172 219 162 Q269 156 315 198 Q301 183 289 178 Q321 181 338 164Z"/>
 </g>'''
 pic=svg(1200,300,'<rect width="1200" height="300" fill="#7ca8de"/>'+paths+'<use href="#src" xmlns:xlink="http://www.w3.org/1999/xlink" xlink:href="#src" transform="translate(1200 0) scale(-1 1)"/>',2).convert('RGB')
 pic=pic.resize((w,h) if b.hi else (1024,256),Image.Resampling.LANCZOS)
 b.decals['Pinstripe']=(pic,dict(rough=.289,metal=.34,coat=.71))
def cover(b):
 # Positive X is to the left of the driver in unexported local coordinates.
 b.spec('Blue silver','80afe7',.282,.36)
 b.spec('Vent silver','7aa5d9',.29,.431)
 b.spec('Vent inner','2e4f7e',.398,.47)
 b.spec('Light lens','940f0a',.157,.44)
 b.spec('Hydraulic','8b939b',.21,.72)
 b.spec('Centre brake','c5221b',.22,.26,'ff1803',2.6)
 b.spec('Deck brake','c2221b',.22,.26,'ff1803',2.6)
 b.spec('Deck lenses','db3928',.22,.26,'ff0b02',1.81)
 striping(b)
 cx=-.002
 a=np.array([cx,.96,-1.763])
 h=np.array([cx,.783,-1.99])
 b.pivots={'Deck':a,'Inlay':h}
 def curve(u,t,drop=0):
  u,t=np.broadcast_arrays(u,t)
  x=cx+u*(.415-.002*t-.01*np.sin(t*pi))
  y=.966+.041*t+.0195*np.sin(t*pi*.924)-.023*u**2-.013*u**4-drop
  z=-1.763-.301*t+.031*u**2+.013*u**4
  return np.stack((x,y,z),axis=-1)
 # fixed lens below the rear screen
 b.bar('Light lens',[cx-.145,.99,-1.703],[cx+.145,.99,-1.703],.012,B)
 b.bar('Centre brake',[cx-.141,.991,-1.712],[cx+.141,.991,-1.712],.007,B)
 b.w=5
 # Formed edge with a perimeter radius and a vented upper grille
 X,T=np.meshgrid(np.linspace(-1,1,b.seq(70)+1),np.linspace(0,1,b.seq(33)+1))
 b.sheet(0,curve(X,T),np.stack((X*.004+.522,T*.004+.065),axis=2))
 b.sheet('Vent inner',curve(X,T,.023),flip=True)
 top=curve(X,T)
 rim=np.vstack((top[:,0],top[-1,1:],top[-2::-1,-1],top[0,-2::-1]))
 b.sheet('Blue silver',np.stack([rim,rim-U*.005,rim-U*.018,rim-U*.023]),closed=True)
 b.tube('Blue silver',rim,.0052,closed=True,sides=8)
 b.tube('Vent silver',rim-U*.021,.0036,closed=True,sides=6)
 # Individual raised louvers, with a dark cut beneath each rib
 u=np.linspace(-.873,.873,b.seq(74)+1)
 for j in range(9):
  k=.064+.086*j
  D,T=np.meshgrid(u,np.array([0.,.063])+k)
  b.sheet('Vent inner',curve(D,T,-.0011))
  D,T=np.meshgrid(u,np.array([.013,.026,.047,.061,.07])+k)
  b.sheet('Vent silver',curve(D,T,-np.array([[.0013],[.006],[.0068],[.005],[.0011]])))
 for s in (-1,1):
  b.tube('Blue silver',curve(s*.871,np.linspace(.049,.823,22),-.0012),.0038,sides=7)
  b.tube('Seal',curve(s*.944,np.linspace(0,1,22),.024),.007,sides=6)
 # Auxiliary lamp moving with the lid.
 p=curve(0,1,.01)+B*.005
 b.bar('Light lens',p-R*.146,p+R*.146,.013,B)
 b.bar('Deck brake',p-R*.14+B*.01,p+R*.14+B*.01,.007,B)
 for i in range(31):
  b.disc('Deck lenses',p+R*(i-15)*.00896+B*.015,B,.003,0,7)
 # Small actuator feet descend a short distance into the original body recess.
 for s in (-1,1):
  c=np.array([s*.366+cx,.929,-1.91])
  b.tube('Hydraulic',[c+U*.054,c+U*.027,c-U*.036+B*.016],.012,sides=12)
  b.disc('Seal',c,s*R,.020,.011,22)
  b.bolt(c+s*R*.001,s*R,.0085)
 b.w=6
 # Retractable inner face, trimmed away around each actuator
 X,T=np.meshgrid(np.linspace(-1,1,b.seq(60)+1),np.linspace(0,1,b.seq(26)+1))
 U0=.5+X*.5
 V0=1.-T
 def lining(x,t):
  height=.195*t-.023*t*x*x
  return np.stack([cx+.349*x,.781+height,-1.993-.013*t+.015*np.sin(t*pi)+.035*x*x+.019*x**4],axis=-1)
 P=lining(X,T)
 b.sheet('Pinstripe',P,np.stack([U0,V0],-1),flip=True)
 for arr in (P[:,0],P[:,-1],P[0],P[-1]):
  b.tube('Vent inner',arr,.0035,sides=5)
 for s in (-1,1):
  p=np.array([s*.366+cx,.797,-1.936])
  b.tube('Seal',[p,p+U*.048,p+U*.121+F*.013],.018,sides=12)
  b.disc('Hydraulic',p+U*.11+F*.011,U,.019,.017,25)
  b.bolt(p+s*R*.018+U*.022,s*R,.0056)
 b.w=0

