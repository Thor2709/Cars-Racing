"""Controls and instruments for the two right-hand drive wagons.

Volvo views p2vc-080 to 085, Holden vfr15-013, vfr16-010, vfex-003.
The shared switchgear references show layout. Positions in mm, inferred
from photographs and the seat coordinates. Both production GLBs use the
same pivots, journal axes and angular spans.
"""
from forms import *
from controls import frame,graphic,quad,outline,vent
from transfer import layouts

def mark(b,p,n,key,w,h,mat='Art'):
 x,y,u,v=layouts[key];a,c,_=frame(p,n)
 s,t=uvgrid(1,1)
 b.sheet(mat,p+(s-.5)[...,None]*a*w+(t-.5)[...,None]*c*h,n,
         uv=P(x+s*u,y+(1.-t)*v)/4096.)

def dial(b,p,n,r,speed):
 volvo=b.slot==15
 U,V,f=frame(p,n)
 # Bevel, independent housing and an air gap for the pointer.
 b.lathe('Dash',p,n,[(-76,r-12),(-39,r+5),(-9,r+6),(5,r+4),(9,r+2),(9,r),(4,r),(-8,r-3)],48)
 b.rod('Well',p-n*17,p,r,48)
 b.lathe('Satin',p,n,[(.1,r+2),(7.,r+2),(9.7,r+1.),(10.,r),(9.7,r-1.),(5.,r-1.)],56)
 mark(b,p+n*.43,n,'dial' if speed else 'rotor',r*2.04,r*2.04,'Gauges')
 pivot=p+n*4.
 name='SpeedHand' if speed else 'TachHand'
 b.part=name;b.origins[name]=pivot
 d=(-U-V)/np.sqrt(2.)
 b.tube('Needle',[pivot-d*9,pivot,pivot+d*r*.88],[1.66,1.48,.68],7,axis=n)
 b.rod('Well',pivot-n*2.3,pivot+n*3.,6.65,17)
 b.rod('Gunmetal',pivot+n*2.91,pivot+n*3.65,4.42,16)
 b.part='Shell'
 key='speed'if speed else'tach'
 maxval=(180. if volvo else 260.)if speed else 8000.
 b.rig['cockpit'][key]=[maxval,1.5*pi,('MPH'if volvo else'km/h')if speed else'rpm']
def mini(b,p,n,r):
 U,V,f=frame(p,n)
 b.rod('Steel',p-n*17,p+n*4,r,27)
 b.rod('Cobalt' if b.slot==15 else 'Gloss',p+n*4,p+n*4.6,r-2,27)
 for a in np.linspace(-1.72,1.72,9):
  u,v=np.sin(a),np.cos(a)
  b.rod('Ivory',f(u*r*.79,v*r*.79,5.),f(u*r*.924,v*r*.924,5.),.55,5)
 b.rod('Needle',f(1.,-4.,6.),f(-r*.25,r*.72,6.),1.1,7)
def hub(b,p,n):
 volvo=b.slot==15
 U,V,f=frame(p,n)
 # Blue leather seam and lower R on the Volvo, silver arms on the Holden.
 w=86 if volvo else 77
 tilt=np.arcsin(n[1])
 rotator=rot(2,tilt)
 if volvo:
  a=np.array([[-74,41],[-51,57],[0,61],[51,57],[74,41],[67,3],[37,-41],[19,-99],[0,-112],[-19,-99],[-37,-41],[-67,3]])
 else:
  a=np.array([[-72,42],[-53,61],[0,67],[53,61],[72,42],[61,-19],[46,-71],[24,-98],[0,-105],[-24,-98],[-46,-71],[-61,-19]])
 a=smooth_loop(a,5,True)
 a=np.vstack([a,a[0]])
 for j in range(3):
  t1,t2=[(.01,.91),(.91,1.),(1.,.91)][j]
  h1,h2=[(33.,32.),(32.,23.),(23.,-6.)][j]
  b.sheet('Leather',np.stack([f(a[:,0]*t1,a[:,1]*t1,h1),f(a[:,0]*t2,a[:,1]*t2,h2)]),n)
 b.tube('Cobalt'if volvo else'Bead',f(a[:,0]*.89,a[:,1]*.89,32.54),.86,5,True,n)
 b.ball('Leather',p+V*3,[58,101,123],19,12,rotator,.59)
 r=18.5 if volvo else 23.
 b.rod('Gunmetal',f(0,12,31),f(0,12,35),r+.75,30)
 mark(b,f(0,12,35.6),n,'hub',r*2,r*2)
 if volvo:mark(b,f(0,-76,34),n,'mBadge',22.,10.)
 for sign in (-1,1):
  b.ball('Leather',f(sign*103,1,0),[47,68,126],18,9,rotator,.608)
  b.ball('Gloss',f(sign*(103 if volvo else 111),6,18),[19,49,65 if volvo else 78],18,10,rotator,.44)
  b.tube('Gunmetal' if volvo else 'Bright',f(sign*np.array([73,117,151,161]),np.array([-23,-17,-12,-6]),22.),2.4,7,axis=n)
  for row in range(2):
   for col in range(3):
    x=sign*(84.+col*19.);y=15.-17.*row
    b.ball('Rubber',f(x,y,26.),[7.,15.,17.],9,5,rotator,.43)
    quad(b,'Ivory',f(x,y,30.),U*6,V*1.13,n)
    if col==1 and row==0:quad(b,'Ivory',f(x,y,30.),U*1.13,V*6,n)
  b.tube('Leather',f(sign*np.array([68,37,24]),np.array([15,-43,-172]),np.array([-5,-2,0.])),[29,22,17],9,axis=n)
  b.tube('Suede' if volvo else 'Satin',f(sign*np.array([60,43,32]),np.array([-44,-77,-147]),np.array([21,18,14])),[2.2,3.7,4.4],7,axis=n)

def wheel(b,ctr,n):
 volvo=b.slot==15
 U,V,f=frame(ctr,n)
 b.rod('Dash',ctr-211*n,ctr-23*n,35.6,22)
 b.rod('Gloss',ctr-122*n,ctr-56*n,47.,24)
 for side in (-1,1):
  b.tube('Dash',[f(32*side,0,-91),f(91*side,7,-86),f(152*side,19,-65)],8.6,8)
  b.rod('Gloss',f(124*side,14,-72),f(165*side,19,-60),13.,12)
  for t in range(3):
   quad(b,'Ivory',f((132+8*t)*side,18,-49+t*2.),U*2,V*(6+t*1.6),n)
  if not volvo:b.ball('Satin',f(119*side,18,-44),[14,105,36],13,8,rot(2,.3),.6)
 b.part='Steering';b.origins[b.part]=ctr
 a=np.linspace(0.,2*pi,97 if b.detail>1 else 65)
 radius=174. if volvo else 170.
 y=np.cos(a)*radius
 if not volvo:y=np.maximum(y,-151.)
 x=np.sin(a)*radius
 stem=(17. if volvo else 19.1)+2.7*np.exp(-((np.abs(y)-55.)/28.)**2)
 b.tube('Leather',f(x,y,0.),stem,12,True,n)
 # The seam follows the flat bottom as well as the rim.
 b.tube('Cobalt' if volvo else 'Suede',f(x*.934,y*.934,stem*.758),1.27,6,True,n)
 for t in [.36,-.36,2.84,-2.84]:
  h=radius*np.cos(t)
  if not volvo:h=max(h,-151.)
  r=f(radius*np.sin(t),h,0.)
  v=(U*np.cos(t)-V*np.sin(t))
  b.rod('Rubber',r-v*1.,r+v*1.,(17.83 if volvo else 19.7),22)
 hub(b,ctr,n)
 b.part='Shell'
def fit(b):
 volvo=b.slot==15
 centre=377.
 ctr=P(1925 if volvo else 2041,845,centre)
 eye=ctr+P(366 if volvo else 372,389 if volvo else 409,0)
 axis=unit(P(1.,.364,0.));n=unit(P(1.,.413,0.))
 deck=ctr-P(222.,-18.,0)
 b.rig['cockpit']=dict(eye=((eye-b.origins['Shell'])[::-1]*.001).round(6).tolist(),
    rightHand=True,needleAxis=n[::-1].tolist(),steeringAxis=axis[::-1].tolist(),
    ratio=15. if volvo else 15.9)
 # A binnacle lip above the paired instruments, then the right-hand air vent.
 U,V,f=frame(deck,n)
 b.box('Dash',f(0,-10,-40),[97,117,404],21.,rot(2,.334))
 roof=np.linspace(-211.,211.,48)
 y=84.6-21.*(np.abs(roof)/211.)**4
 b.tube('Dash',f(roof,y,2.),11.,8,axis=n)
 b.tube('Suede',f(roof,y-6.,11.),1.54,7,axis=n)
 for side in (-1,1):
  dial(b,f(side*(70. if volvo else 89.),7.,7.),n,55. if volvo else 61.,(side<0)==volvo)
  if volvo:mini(b,f(side*153.,0.,8.),n,26.5)
 if not volvo:
  quad(b,'Well',f(0,0,6),U*52,V*96,n)
  for t in range(4):quad(b,'Needle',f(0,24.-t*8.,7),U*(34 if t!=1 else 22),V*1.71,n)
 wheel(b,ctr,axis)
 for z in [-653.,646.,-131.,-27.]:vent(b,deck[0]-7.,823,z,91,86,not volvo)
 # Radio and climate stacks. No baked view or moving screen in the body paint.
 centre=deck+P(-5,-33,-411)
 U,V,f=frame(centre,n)
 b.box('Gunmetal',centre,[45.,288.,236.],16.,rot(2,.362))
 b.box('Gloss',f(0,7,18.),[26.,261.,220.],16.,rot(2,.362))
 quad(b,'Well',f(0,68.,32.),U*178,V*(43. if volvo else 107.),n)
 if volvo:
  for i in range(6):quad(b,'Ivory',f(-58+i*21,65,33),U*(10+2*i),V*2.1,n)
 for i in range(2 if volvo else 1):
  for k in range(6):
   x=-78+k*31.
   b.box('Dash',f(x,-4-i*24.,28.),[14.,19.,28.],4.,rot(2,.362))
   quad(b,'Ivory',f(x,-4-i*24.,35.8),U*6,V*1.68,n)
 for x in [-78.,0.,78.]:
  q=f(x,-86.,24.)
  b.rod('Bright',q,q+n*28.,23.,20);b.rod('Dash',q+n*26.,q+n*32.,21.5,20)
  quad(b,'Ivory',q+n*32.18+V*12.,U*2.,V*7.,n)
 lever=ctr+P(212,-191,-378)
 b.rod('Satin',lever,lever+P(23,113,0),12.,16)
 b.ball('Leather',lever+P(21,113,0),[94,63,58],18,11,pow=.77)
 b.ball('Gunmetal',lever+P(17,132,0),[69,27,53],16,8,pow=.69)
