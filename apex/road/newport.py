"""Superleggera DB5 and the first series 5.3 Vantage."""
from optics import *
from transfer import plate,crest
def grille_from_template(front,points,depth,edge,bars,vertical,colour='Bright',fill='Well',weight=3.,rounding=23.):
 # Intersect the fin grid with the smooth outline. The gate curves out
 # and back in elevation, so cut each bar against the returns.
 outline=cv(points,rounding)
 front.plaque(fill,outline,depth,1.,6.,edge,9)
 x,y=outline.T
 for j,count in enumerate([bars,vertical]):
  if not count:continue
  s,v=[(y,x),(x,y)][j]
  for k in np.linspace(np.min(s)+13,np.max(s)-13,count):
   hit=(np.minimum(s[1:],s[:-1])<=k)&(np.maximum(s[:-1],s[1:])>k)
   heights=v[:-1][hit]+(k-s[:-1][hit])*np.diff(v)[hit]/np.diff(s)[hit]
   q=np.array([[np.min(heights)+3,k],[np.max(heights)-3,k]])
   if j:q=q[:,::-1]
   front.seam(colour,q,weight*(.72 if j else 1.),depth+(4.3 if j else 8.),36.,6)
def bumper(b,front,width,y,overriders=0):
 wrap=(389 if front else 444) if b.slot==10 else 176
 z=np.linspace(-1.,1.,91)
 x=wrap*(.117*z*z+.253*z**6+.631*z**18)
 sign=-1 if front else 1
 v=49+x if front else b.L-49-x
 v=v+(-sign*17 if not overriders else -sign*11)
 q=P(v,y+(15 if b.slot==10 else 2)*z**4,z*width*.5)
 # Oval chrome blade. Add the thin highlight along the radius.
 axis=unit(np.gradient(q,axis=0))
 out=unit(np.cross(axis,P(0.,-1.,0.)))
 a=np.linspace(0,2*pi,15)[:,None,None]
 sweep=out*(47.*np.cos(a))+P(0.,1.,0.)*(33.*np.sin(a))
 b.sheet('Bright',q+sweep,sweep,loop=(0,))
 b.tube("Bright",q+sign*out*43,6.7,6)
 for k in (0,-1):b.ball('Bright',q[k],[94,66,72],12,7)
 for s in [-1,1]:
  if overriders:
   a=q[np.argmin(abs(q[:,2]-overriders*s))]
   pos=a+[sign*13,7,0]
   b.ball('Bright',pos,[93,197,57],18,11,pow=.76)
   a1=pos+P(40*sign,-24,0)
   b.tube('Gloss',[a1+P(-17*sign,-39,0),a1,a1+P(3*sign,71,0)],9,7)
   b.rod('Gunmetal',pos,pos-P(sign*167,0,0),24,11)
  elif not front:
   patch=q[np.argmin(abs(q[:,2]-s*(width*.5-109)))]+P(38*sign,0,0)
   b.rod('Bright',patch,patch+[sign*19,0,0],34,18)
   b.rod('Lens',patch+[sign*19,0,0],patch+P(sign*23,0,0),28,16)
def classic(b):
 # Curved radiator panel rolls down from the aluminium bonnet.
 def muzzle(z,y,d):
  zz=z/730.
  x=99+48*zz**2+141*zz**6+((y-551.)/208.)**2*51-d
  return P(x,y,z)
 front=Field(b,muzzle,[-1.,0.,0.]);rear=cap(b,False)
 q=np.linspace(-1,1,65)
 x=np.linspace(0,1,21)[:,None]
 z=q*(619+82*soften((x+.04)*1.42)-237*soften((x-.375)/.289))
 h=lerp(256+32*q*q,726+9*q*q,x)
 g=muzzle(z,h,0)
 hoodx=457.+116*q*q
 v=b.top(hoodx,.645*q)
 a=g[-1];m=lerp(a,v,.37);m[:,1]+=28
 top=np.stack([a,m,v])
 b.sheet('Paint',g,[-1,0,0]);b.sheet('Paint',top,[0,1,0])
 for sg,k in [(-1,0),(1,-1)]:
  rim=g[:,k]
  inside=rim.copy();inside[:,0]=375;inside[:,2]=sg*b.half(375);inside[:,1]=np.minimum(504,np.maximum(inside[:,1],b.rock(375)))
  b.sheet('Paint',np.stack([rim[:11],.5*(rim[:11]+inside[:11])+[0,0,sg*16],inside[:11]]),[0,0,sg])
  # The long covered headlamp blends up into the fender crown. The inset
  # reflector faces the road, while the glass is angled with the wing.
  centre=P(163.,688.,sg*637.)
  angle=.493
  direction=P(-np.cos(angle),np.sin(angle),.078*sg)
  up=P(np.sin(angle),np.cos(angle),0.)
  t=np.linspace(0.,2*pi,50)
  ring=centre+up*154*np.sin(t[:,None])+P(0,0,1)*125*np.cos(t[:,None])
  u=np.linspace(0.,1.,19)[:,None]
  xx=lerp(ring[:,0],1027,u)
  zz=lerp(ring[:,2],sg*653.+155.*np.cos(t),u)
  fender=b.hood(xx,zz/b.half(xx))
  y=lerp(ring[:,1],fender-21.,u)+np.sin(pi*u)*(19.+21.*np.sin(t))
  mesh=P(xx,y,zz)
  b.sheet('Paint',mesh,mesh-P(xx,665,sg*598),loop=[1])
  b.ball('Paint',P(318,560,sg*640),[360,229,242],24,11)
  b.tube('Paint',ring,14.,8,True,direction)
  b.tube('Bright',ring+10*direction,10.2,10,True,direction)
  b.tube('Shadow',centre+(ring-centre)*.92+direction*12,5.,7,True,direction)
  u=np.linspace(.05,1,11)[:,None,None]
  b.sheet('Steel',centre+(ring-centre)*u+direction*(7.-67*(1-u*u)),direction,loop=(1,))
  roundlamp(b,centre+direction*24,direction,111.,True,'Bright',False)
  b.sheet('Clear',centre+(ring-centre)*u+direction*(18.+65*(1-u*u)),direction,loop=(1,))
  p=front.pts(P(631*sg,506),32)
  b.rod('Bright',p+P(71,0,0),p,47,28)
  b.ball('Light',p+[0,0,0],[53,77,77],14,8)
  b.ball('Clear',p+[-6,0,0],[57,83,83],14,8)
 # A row of fine chrome vanes spanning the grille.
 outline=[(-489,434),(-487,557),(-391,587),(-309,666),(0,682),(309,666),(391,587),(487,557),(489,434),(209,424),(-209,424)]
 grille_from_template(front,outline,41.,'Bright',12,7,'Bright','Well',3.75,41)
 front.fill('Gold',squircle(0,548,87,44,22),57.)
 front.fill('Flag',squircle(0,564,60,59,22),62.,7.)
 lower=rect(0,277,448,78,26)
 front.plaque('Well',lower,26.,0.,4.,'Bright')
 bumper(b,True,1601,393,468)
 mount=Field(b,lambda z,y,d:P(6+.000042*z*z-d,y,z),[-1,0,0])
 mount.plaque('Gloss',rect(0,394,491,108,8),2.,0,4,'Bright')
 mount.art('front',0,394,485,101,5.6)
 u,v=uvgrid(15,11)
 z=(.5-u)*267
 x0=(.5-v)*172+262
 bh=np.interp(x0,[a[32,0],m[32,0],457],[a[32,1],m[32,1],top[-1,32,1]])
 b.art('crest',P(x0,bh+6,z),[0,1,0])
 # Bonnet scoop with rolled top and a continuous centre bulge.
 q=np.linspace(-1,1,38)
 xx=np.linspace(524.,1275.,18)[:,None]
 zz=(193.-19.*(xx-524.)/751.)*q
 base=b.top(xx,zz/b.half(xx),4.)
 hoodtop=base.copy()
 hoodtop[:,:,1]+=np.maximum(0,1.-q**4)*(42-(xx-524.)*42/751.)
 b.sheet('Paint',hoodtop,[0,1,0])
 b.sheet('Shadow',np.stack([base[0],hoodtop[0]]),[-1,0,0])
 b.tube('Paint',hoodtop[0],5,7)
 # Amber above red, with a clear reversing lens below the stop light.
 for sg in (-1,1):
  C=P(b.L-139,607,sg*666)
  b.ball('Paint',C-[199,-39,0],[592,427,218],24,11,pow=.79)
  b.ball('Bright',C+P(62,0,0),[79,301,119],18,10,pow=.85)
  for k,m in enumerate(['Amber','Lens','Light']):
   centre=C+P(99,94*(1-k),0)
   b.rod('Steel',centre-P(28,0,0),centre+P(4,0,0),46,27)
   b.ball(m,centre,[64,87,87],20,9)
   b.lathe('Bright',centre,[1,0,0],[(3,46),(9,46),(13,43),(11,41)],24)
   if k==1:wire(b,False,centre+P(23,0,0))
   for d in [-1,1]:b.ball('Steel',centre+P(19,0,35*d),[6,6,6],6,4)
  cut=[(b.L-673,739),(b.L-389,825),(b.L-226,811),(b.L-116,729)]
  flank(b,sg).seam('Shadow',open_cv(cut,38),2.1,.81)
 bumper(b,False,1613,365,467)
 rear.seam("Shadow",open_cv([(-556,733),(-534,437),(498,437),(537,733)],37),2.2,2.7)
 plate(b,False,554,26,492)
 rear.art('script',407,582,160,76,39)
 rear.art('crest',0,724,284,147,41)
 b.ball('Bright',[b.L-87,653,0],[96,37,286],19,8)
 b.ball('Steel',[b.L-73,635,0],[54,24,18],9,7)
 silencer(b,[-492,492],248,30,b.L-6)


def v540(b):
 # The first 1977 cars have separate add-on parts, including the cover
 # on the bonnet bulge. The additional driving lamps flank the closed grille.
 f=cap(b,True);t=cap(b,False)
 q=np.linspace(-1.,1.,64)
 h=np.array([158,166,224,331,396,463,575,681,714,729])[:,None]
 W=np.array([817,867,869,854,827,841,830,821,807,739])[:,None]
 n=np.array([102,82,99,127,111,92,71,51,71,109])[:,None]
 X=n+(.49*q*q+.51*q**8)*72.
 g=P(X,h,W*q)
 b.sheet('Paint',g,[-1,0,0])
 for sg,k in [(-1,0),(1,-1)]:
  rim=g[:,k]
  side=b.wall(394,np.maximum(h[:,0],b.rock(394)),sg)
  m=lerp(rim,side,.45);m[:,2]+=9*sg
  b.sheet('Paint',np.stack([rim,m,side]),[0,0,sg])
 b.sheet('Paint',np.stack([g[-1],b.top(270,q*.951)]),[0,1,0])
 b.tube('Paint',g[1]+[-6,-7,0],9.,7)
 b.tube('Shadow',g[0],7,6)
 b.sheet('Well',np.stack([g[0],g[0]+[134,7,0]]),[0,-1,0])
 # Depths of the bright surround, driving lights and main bowls are
 # independent. The closed grille has no air passage.
 front=Field(b,lambda z,y,d:P(52.+.000074*z*z-d,y,z),[-1,0,0])
 form=[(-536,466),(-556,594),(-523,639),(-376,659),(-353,689),(337,689),(378,661),(519,642),(556,601),(535,468),(474,451),(-448,451)]
 grille_from_template(front,form,10,'Bright',0,0,'Bright','Shadow',4.,40.)
 front.fill('Gold',squircle(0,578,103,41,20),18.,3.)
 front.fill('Flag',squircle(0,589,57,61,20),21.,6.)
 bumper(b,True,1746,406,0)
 for sg in (-1.,1.):
  # Recessed main beam rings and the large additional pair.
  p=P(62,574,sg*685)
  a=unit(P(-1,.093,.104*sg))
  b.lathe('Paint',p,a,[(-107,135),(-27,131),(24,124),(27,111),(6,99)],39)
  b.lathe('Gloss',p,a,[(7,105),(13,101),(5,92),(-37,90)],36)
  roundlamp(b,p+17*a,a,94,True,'Bright',True)
  roundlamp(b,P(33,575,sg*335),P(-1,.033,.058*sg),102,True,'Bright',True)
  # Tracking of individual lamps and side repeater.
  F=flank(b,sg)
  lensband(b,F,338,565,105,23,7,'Amber','Bright',8,6,4)
  lensband(b,F,309,474,137,39,8,'Amber','Gunmetal',8,6,3)
  r=rect(sg*428,295,184,89,17)
  f.plaque('Well',r,49.,0.,5.,'Gloss')
  lensband(b,f,sg*668,297,154,78,51,'Amber','Gloss',9,7,7)
  lensband(b,f,sg*428,295,148,68,62,'Light','Bright',11,7,6)
  f.plaque('Light',rect(sg*627,297,59,58,6),50.,4.,2.5,'Gloss',3)
 f.plaque('Well',rect(0,286,580,129,13),47.,2.,4.1,'Gloss')
 plate(b,True,307,66.,546)
 # Sealed scoop and individual button-head fasteners.
 u,v=uvgrid(29,14)
 x=533.+603.*v;z=(2*u-1)*(277.-8.*v)
 q=b.top(x,z/b.half(x),2.)
 raised=q.copy();raised[:,:,1]+=(1-(2*u-1)**8)*(.5+.5*np.cos(pi*v))*48.
 b.sheet('Paint',raised,[0,1,0])
 b.sheet('Paint',np.stack([q[0],raised[0]]),[-1,0,0])
 b.tube('Shadow',raised[0]+P(-1.3,0,0),2.,6)
 b.tube('Shadow',q[0]+P(-1.3,0,0),2.,6)
 for k in [3,9,20,26]:
  b.ball('Bright',.5*(q[0,k]+raised[0,k])+P(-2,0,0),[8,8,8],7,4)
 crest(b,286,181)
 # Separate deck spoiler tapers over the rear wings.
 z=np.linspace(-1,1,57);width=838.
 path=[(327,841,.945),(219,869,.98),(161,904),(91,937),(73,935),(68,913),(85,871),(98,821,.993),(172,821,.976)]
 blade(b,False,'Paint',path,width*2,36,-29)
 t.seam('Shadow',[(-778,811),(778,811)],2.8,5)
 t.plaque('Steel',rect(0,683,1594,184,25),40.,2.,6.3,'Bright')
 t.plaque('Paint',rect(0,673,937,140,17),47.,2.,3.6,'Bright')
 for sg in [-1,1]:
  q=cap(b,False,sg)
  x=lensband(b,q,643,681,282,143,61.,'Lens','Bright',18,14,9)
  lensband(b,q,558,681,96,128,72.,'Amber','Steel',8)
  wire(b,False,x,.16*sg)
  q.seam('Bright',[(672,616),(672,748)],3.,73)
  q.plaque('Gloss',rect(383,356,156,83,6),51.,0.,6.,'Gloss')
  lensband(b,q,383,356,126,61,62.,'Lens','Bright',9,7)
  silencer(b,[sg*719],309,43.,b.L-12.,-.125)
  b.ball('Shadow',[b.L-237,338,sg*677],[347,113,173],14,6,pow=.47)
 b.box('Well',[b.L-143,369,0],[126,151,993],33,cuts=2)
 bumper(b,False,1735,530,0)
 plate(b,False,371,85.,471)
 t.art('script',0,697,444,95,58.)
 t.art('lettering',0,858,818,56,44)

