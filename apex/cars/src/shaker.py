"""Recessed grille, badges, rear lamp flutes and print for the orange drag car."""
from form import *
from labels import svg,flat
from PIL import Image
from fairing import cap,blend
def crest(b,c,a,r):
 x,y,a=frame(a)
 b.disc('Carbon',c,a,r*1.021,.008,53)
 b.lathe('Gunmetal',c,a,[(r,.001),(r*.964,.004),(.91*r,.007),(.83*r,.007),(.827*r,.005),(0,.005)],57)
 b.ring('Platinum',c+a*.006,a,.927*r,.037*r,58,sides=6)
 b.ring('Alloy',c+a*.006,a,.848*r,.017*r,58,sides=5)
 # A bright slash between chrome uprights, the S and R stand off the dark roundel.
 points=[[(.675,.034),(.701,.192),(.582,.302),(.38,.303),(.257,.226),(.283,.089),(.535,-.063),(.537,-.197),(.379,-.339),(.194,-.299),(.125,-.195)],
 [(-.647,-.328),(-.524,.303),(-.31,.302),(-.237,.253),(-.266,.096),(-.359,-.023),(-.559,-.023)],
 [(-.42,-.031),(-.311,-.298)]]
 for path in points:
  b.tube('Platinum',[c+x*(-p*r)+y*q*r+a*.0086 for p,q in path],r*.045,steps=len(path)*2,sides=6)
 b.bar('Platinum',c-.386*r*x-.759*r*y+.009*a,c+.376*r*x+.767*r*y+.009*a,.052*r,a)
def grille(b):
 m,w,v,n,t,f=b.prime
 x,y,z=v.T
 # Restore softer highlights to the shoulders of the rear fenders.
 shoulder=blend(abs(x),.767,1.064)*blend(y,.34,.724)*blend(y,1.547,1.353)*blend(z,-.227,-1.067)
 front=blend(abs(x),.741,.926)*blend(z,1.11,1.8)*blend(y,.345,.952)
 strength=np.maximum(.356*shoulder,front*.265)
 cap(v,n,f,strength,strength*1.329,passes=3,reach=.055,maxoff=.004)
 b.panels.clear()
 def height(x,y):return 2.293+.311*(y-.667)-.129*x**2-.0235*x**6
 x,y=np.meshgrid(np.linspace(-.91,.91,131 if b.hi else 81),np.linspace(.58,.727,7))
 z=height(x,y)
 b.sheet('Void',np.stack([x,y,z-.117],2))
 # Five individually profiled blades, full-width with upright spacers.
 for k,t0 in enumerate(np.linspace(.586,.713,5)):
  t=np.array([[-.0059,-.036],[-.0053,-.003],[-.0041,0],[0.,.0018],[.0044,.0008],[.006,-.0016],[.0055,-.035]])
  a=x[0][None,:]
  yy=t[:,0:1]+t0-.009*a*a
  zz=t[:,1:]+height(a,yy)
  b.sheet('Platinum',np.stack([a+yy*0,yy,zz],2))
 for u in [-.897,-.537,-.246,0,.246,.537,.897]:
  y=np.array([.573,.717])
  z=height(u,y)-.014
  b.tube("Gunmetal",np.c_[y*0+u,y,z],.005,sides=6)
 for s in [-1,1]:
  p=np.array([.901*s,.642,height(.9,.638)])
  b.tube("Chrome",[p-.068*U-.012*F,p+.005*U,p+.064*U+.016*F],.0049,14,sides=6)
  # Rectangular rear lens and horizontal diffuser flutes.
  p=np.array([.994*s,1.233,-2.151])
  a=unit(B+.258*U+s*.14*R);x,y,_=frame(a)
  b.lathe('Gunmetal',p,a,[(.128,-.051),(.128,.013),(.122,.026),(.111,.028),(.102,.018)],43,aspect=.431,shape=.471)
  b.lathe('Red acrylic',p,a,[(.115,.004),(.112,.027),(.104,.032),(.082,.035),(0,.037)],48,aspect=.414,shape=.443)
  for i in range(12):
   q=p+y*((i-5.5)*.0158)+a*.038
   b.bar('Brake' if i in [4,5,6] else 'Stop',q-x*.038,q+x*.038,.004,a)
  b.stop(p+.044*a,a,.072)
  for u in [-1,1]:b.bolt(p+.105*y*u+.034*a,a,.0041)
 # Badge slightly proud of the bars, second one at the tail panel.
 crest(b,np.array([.412,.646,height(.412,.646)+.005]),unit(F+R*.131-.315*U),.042)
 crest(b,np.array([0.,1.272,-2.171]),unit(B+.23*U),.089)

