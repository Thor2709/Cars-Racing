"""Piston Cup race trim. No powered lights on this version of number 95."""
import numpy as np
from form import *
from labels import svg
from PIL import Image

def tyre_print(img,centre):
 # Two simple banks of nine block glyphs. Widths follow the sharp stopped tyre
 # in promo06-070. There is plain rubber between them on that shot and 050.
 shapes=[
 (85,'M0 0 H37 V67 H85 V100 H0Z'),
 (42,'M0 0 H39 V100 H0Z'),
 (99,'M98 9 V34 Q73 27 51 29 Q37 29 37 49 Q37 78 65 71 V49 H96 V96 Q-3 118 0 50 Q1 -17 98 9Z'),
 (98,'M0 0H36V34H61V0H98V100H61V66H36V100H0Z'),
 (95,'M0 0H95V32H67V100H29V32H0Z'),
 (104,'M0 0H40L54 31L69 0H108L72 62V100H35V62Z'),
 (88,'M0 0H88V26H36V37H83V62H36V74H88V100H0Z'),
 (108,'M0 100L29 0H79L108 100H69L66 84H41L38 100Z M46 59H61L54 31Z'),
 (101,'M0 0H65Q97 0 97 32Q97 53 77 59L105 100H63L41 66H36V100H0Z M36 42H51Q65 42 64 32Q64 24 51 24H36Z')]
 p='';x=28
 for width,s in shapes:
  p+=f'<path transform="translate({x} 3) skewX(-10)" fill-rule="evenodd" d="{s}"/>'
  x+=width+7
 art=svg(x+6,108,'<g fill="#f7ebdb">'+p+'</g>',2)
 art=art.resize((1321,171),Image.Resampling.LANCZOS)
 img.paste(art,(centre-art.width//2,64),art.getchannel('A'))

def steel(b,c,a,r):
 # Deep dish and a turned gold line just inside the rolled red bead.
 x,y,a=frame(a)
 red=b.spec('Pressed scarlet','ba170e',.238,.397)
 dark=b.spec('Hub phosphate','272534',.322,.646)
 yellow=b.spec('Rim pinstripe','ffbc67',.291,.33)
 def shell(mat,rings,n=112):
  b.lathe(mat,c,a,r*np.array(rings),n)
 shell(red,[(1.013,-.503),(1.015,-.048),(1.011,-.007),(.999,.012),(.979,.016),(.963,.005),(.955,-.026),(.954,-.074),(.922,-.211),(.907,-.236),(.836,-.337),(.818,-.34),(.808,-.34)])
 shell(yellow,[(.972,.013),(.965,.008),(.957,-.006),(.956,-.019)])
 b.ring(red,c-.101*r*a,a,.949*r,.008*r,90,sides=6)
 # Shoulder and centre pan have different press depths. Each vent has its
 # actual opening, an inward roll and a return flange, without black decals.
 shell(red,[(.371,-.181),(.346,-.161),(.336,-.143),(.302,-.138),(.212,-.14),(.184,-.129),(0,-.129)])
 shell(dark,[(.921,-.357),(.913,-.408),(.832,-.417),(.363,-.416),(.348,-.357)])
 def inset(s):
  return -.163-.177*(1.-np.clip((.82-s)/.477,0,1)**1.45)
 n=11 if b.hi else 7
 t=np.linspace(-1,1,n,endpoint=False)
 w=t*0+1.
 u,v=np.vstack([np.c_[w,t],np.c_[-t,w],np.c_[-w,-t],np.c_[t,-w],[[1.,-1.]]]).T
 # A superellipse in polar coordinates rounds the corners of every slot.
 f=(np.abs(u)**4.2+np.abs(v)**4.2)**(-1/4.2)
 for j in range(8):
  phi=tau*j/8+.105
  def layer(g,lip=0,z=0):
   radius=.596+.225*u*(1-g)+(.108+lip)*f*u*g
   t=phi+pi/8*v*(1-g)+(.208+lip*1.44)*v*f*g
   vec=np.outer(np.cos(t),x)+np.outer(np.sin(t),y)
   return c+r*(radius[:,None]*vec+np.outer(inset(radius)+z,a))
  rings=[layer(0.),layer(.33,.029),layer(.85,.024),layer(1.,.019,.003),layer(1.,.007,.001),layer(1.,0,-.011),layer(1.,.002,-.038),layer(1.,.009,-.052)]
  b.sheet(red,np.array(rings),closed=True)
 # Five recessed lug seats, split black anodised nuts and projecting hub.
 for j in range(5):
  t=tau*j/5+pi*.27
  p=c+r*((cos(t)*x+sin(t)*y)*.277-.136*a)
  b.lathe(red,p,a,np.array([(.113,-.011),(.108,.008),(.095,.019),(.082,.014),(.077,.001)])*r,28)
  b.disc('Seal',p+a*r*.009,a,.083*r,.016*r,28)
  b.lathe(dark,p,a,np.array([(.076,0),(.076,.028),(.068,.039),(.063,.062),(.053,.067),(.026,.067),(.026,.023)])*r,18)
  b.disc('Gunmetal',p+a*r*.078,a,.059*r,.035*r,6)
  b.ring('Platinum',p+a*r*.076,a,.041*r,.004*r,16,sides=5)
  b.disc('Steel',p+a*r*.082,a,.032*r,.017*r,18)
  if b.hi:b.disc('Carbon',p+a*r*.0826,a,.011*r,.002*r,6)
 shell(dark,[(.163,-.146),(.159,-.105),(.131,-.097),(.121,-.037),(.115,-.014),(.093,.02),(.044,.037),(0,.037)],56)
 b.ring('Gunmetal',c-.024*r*a,a,.122*r,.007*r,41,sides=5)
 # Valve stem emerges on the barrel outboard of the stamped dish.
 t=.337
 p=c+r*((x*cos(t)+y*sin(t))*.912-a*.21)
 b.lathe('Carbon',p,a,r*np.array([(.029,-.045),(.031,.007),(.017,.028),(.014,.103),(.021,.107),(.018,.143),(0,.143)]),14)
 if b.hi:
  for t in [.11,.119,.127,.135]:b.ring('Gunmetal',p+r*a*t,a,.018*r,.0018*r,14,sides=4)
