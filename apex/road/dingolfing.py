"""The short-wheelbase, pre-facelift G11 with M Sport bumper openings."""
from panels import *
from gaydon import tail_wrap
from optics import *
from transfer import crest,plate
def kidneys(b,fg,sg):
 # Two separate surrounds, narrowed strongly at the bottom. The grille
 # sits in front of the radiator. Each vertical bar has an exposed edge.
 outline=[(9,704),(29,763),(142,784),(313,781),(373,755),(383,682),(337,572),(297,541),(81,541),(43,579),(24,658)]
 outline=smooth_loop(outline,7,True,31.)
 fg.plaque('Well',outline*P(sg,1),28.,0,14,'Gloss')
 fg.seam('Steel',outline*P(sg,1),6.,38,17.,7)
 x,y=outline.T
 for ix in np.linspace(53,345,10):
  at=(np.minimum(x[1:],x[:-1])<=ix)&(np.maximum(x[1:],x[:-1])>ix)
  height=y[:-1][at]+np.diff(y)[at]*(ix-x[:-1][at])/np.diff(x)[at]
  s=np.linspace(0,1,8)
  path=P((ix+(ix-187)*(.07*s-.033))*sg,lerp(height.min()+7,height.max()-7,s))
  fg.seam('Gunmetal',path,7.4,35.,21)
  fg.seam('Bright',path+P(-3*sg,0),2.4,42.,21)
def barlamp(b,side):
 # Model space reverses the curvature at the seam between bumper and
 # front fender. Use the actual upper corner to aim the side extension.
 def position(z,y,d):
  n=np.abs(z)/881.
  X=62.+109*n**2+102*n**8+41*((y-506.)/285.)**2-.018*(y-704)
  return P(X-d,y,z*side)
 L=Field(b,position,[-1,0.,.719*side])
 p=cv([(341,613),(371,747),(544,761),(691,812),(833,846),(843,799),(755,675),(679,645),(476,635)],27)
 L.plaque('Gloss',p,16.,2.,5,'Steel',8)
 # Projectors and paired angular daytime light guides.
 for i in range(2):
  x=491+156*i;y=688+17*i
  L.fill('Steel',squircle(x,y,114,83,25,.66,.14),36.,5.)
  L.fill('Shadow',squircle(x,y,108,72,25,.76,.14),41.,3.)
  L.fill('Lamp',squircle(x,y,54,50,21),44.,13.)
  L.fill('Gloss',squircle(x-6,y+7,33,29,19),59.,6.)
  L.seam('Light',[(x-49,y+31),(x+47,y+35)],6.6,54.)
  arc=open_cv([(x-56,y+18),(x-39,y-27),(x+18,y-33),(x+57,y+31)],11)
  L.seam('Lamp',arc,9.1,59.,12.,6)
  if i==0:wire(b,True,L.pts(P(x,y),58),side*.06)
 L.seam('Light',open_cv([(371,726),(541,747),(698,792),(814,821)],28),9.,44.,14)
 L.seam('Light',[(710,715),(802,813)],4.3,39.)
 L.fill('Clear',p,31.,33.,8)
def seven(b):
 def skin(z,y,d):
  n=np.abs(z)/881.
  x=62.+109*n**2+102*n**8+41.*((y-506.)/285.)**2
  return P(x-d,y,z)
 fg=Field(b,skin,[-1,0,0])
 u=np.linspace(-1,1,99)[None,:]
 v=np.linspace(0,1,19)[:,None]
 y=lerp(183+45*u**4,788.+14*u*u,v)
 z=u*lerp(884.,804.,v*v)
 g=skin(z,y,0)
 b.sheet('Paint',g,[-1,0,0])
 hoodU=b.top(352+67*u**4,u*.927)
 q=lerp(g[-1:],hoodU,.374)
 q[...,1]+=np.maximum(0.,13.*(1.-u**4))
 b.sheet('Paint',np.concatenate([g[-1:],q,hoodU]),[0,1,0])
 b.sheet('Well',np.stack([g[0],g[0]+P(304,6,0)]),[0,-1,0])
 for k,sg in [(0,-1),(-1,1)]:
  side=b.wall(427,np.maximum(b.rock(427),y[:,k]),sg)
  b.sheet('Paint',np.stack([g[:,k],.5*(g[:,k]+side)+P(0,0,sg*17),side]),[0,0,sg])
  kidneys(b,fg,sg)
  barlamp(b,sg)
  ring=cv([(432,428),(549,478),(782,483),(828,451),(845,302),(803,267),(573,255),(512,286)],24)*[sg,1]
  fg.plaque('Well',ring,16.,1.3,6.3,'Gloss')
  for j in range(3):
   height=291+38*j
   q=np.linspace(562-14*j,810,31)
   fg.seam('Shadow',P(q*sg,height+7*np.sin((q-490)/13.)),5.9,22.,13)
  led=rect(664*sg,427,198,27,10)
  fg.plaque('Gloss',led,21.,0.,4.,'Steel')
  for x in range(5):fg.fill('Lamp',rect((589+x*32)*sg,426,23,16,4),25.,2.)
  fg.seam('Gunmetal',open_cv([(392,447),(650,493),(747,496),(842,468)],35)*[sg,1],14.,21.)
  # L-shaped surround below the front wing and the fender emblem.
  A=flank(b,sg)
  A.art('mark',b.fa+521,753,83,29,11.)
  A.seam('Gloss',[(b.fa+426,347),(b.fa+448,441),(b.fa+482,588)],9.4,21.)
  x0=b.fa+501
  for t,colour in [(0,'Paint'),(1,'Steel'),(2,'Flag')]:
   A.seam(colour,[(x0+t*9,734),(x0+t*9+9,755)],3.,13.)
 # Central inlet with the repeated M Sport honeycomb profile.
 fg.plaque('Well',cv([(-497,433),(-414,267),(0,232),(414,267),(497,433)],28),29.,0.,5.,'Gloss')
 for j in range(4):
  z=np.linspace(-390.-21*j,390.+21*j,91)
  h=274+j*37+6*np.sin(z*pi/21)
  fg.seam('Shadow',P(z,h),4.1,37.,12,5)
 fg.plaque('Gloss',rect(0,451,512,113,7),60.,0.,4.8,'Gloss')
 fg.art('front',0,451,491,102,64.)
 fg.seam('Bright',[(-631,238),(0,202),(631,238)],5,22)
 # Enamel roundel on the leading edge.
 u,v=uvgrid(9,9)
 xx=153.+(v-.5)*91.
 z=(.5-u)*141.
 yy=np.interp(xx,[g[-1,49,0],191,352],[789.,835.,850.])
 b.art('crest',P(xx,yy+7.,z),[0.,1.,0.])
 for side in [-1.,1.]:
  # Early L-shaped lamps. A bright bar crosses both the lid and inner lamp.
  R=tail_wrap(b,side)
  z=cv([(399,844),(530,888),(766,914),(976,913),(1109,901),(1111,840),(932,713),(745,710),(546,731),(452,765)],49)
  R.plaque('Lens',z,11.,4.,3.9,'Shadow')
  R.seam('Shadow',open_cv([(415,834),(738,823),(868,827),(1029,886)],57),29.,22.,15,8)
  R.seam('Steel',open_cv([(412,843),(719,842),(874,847),(993,893)],51),10.,46.,16)
  R.seam('Lens',open_cv([(456,774),(706,745),(894,749),(1086,861)],52),11.5,31.,17,8)
  R.seam('Lens',open_cv([(489,808),(745,786),(891,789),(1037,879)],50),5.1,29.)
  wire(b,False,R.pts(P(677,767),25),.153*side)
  R.seam('Shadow',open_cv([(532,919),(548,635),(446,578)],42),2.6,22.,21)
  t=cap(b,False,side)
  lensband(b,t,667,580,157,25,21.,'Lens','Gloss',0,9)
  # Twin trapezoidal outlets recessed in the black diffuser.
  chrome=cv([(482,284),(506,366),(738,366),(781,283),(753,276)],27)
  t.plaque('Gloss',chrome,54.,4.,8.1,'Steel')
  t.seam('Well',[(529,313),(699,313)],19,66.)
 tail=cap(b,False)
 tail.seam('Shadow',[(-452,577),(452,577)],2.8,9.1)
 tail.seam('Gloss',[(-540,827),(540,827)],22.,23.)
 tail.seam('Steel',[(-553,842),(553,842)],8.,42.)
 tail.art('crest',0,924,164,106,28)
 tail.art('script',402,922,270,62,28)
 tail.art('lettering',-413,915,284,51,28.)
 plate(b,False,701,32,505)
 blade(b,False,'Gloss',[(192,185,.87),(71,229),(43,269),(52,364),(157,376)],1644,137,13)
 blade(b,False,'Paint',[(207,997,.92),(86,1019),(73,1023),(59,1009),(101,982)],1483,97,-27)
 # The short black antenna is moulded into the aft edge of the roof.
 b.part='Aerial';b.origins[b.part]=b.origins['Shell']
 f=b.wind[2]-124
 p=b.roof(f)
 b.ball('Gloss',[f,p-7,0],[191,52,78],16,8,rot(2,-.126),.76)
 b.ball('Paint',[f+12,p+12,0],[142,57,51],16,8,rot(2,-.224),.83)
 b.part='Shell'

