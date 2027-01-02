"""Exterior details sampled on the body and on the glass belt.
Use trimcheck.py for the projected centres. All measurements here are mm.
"""
from panels import *
def note(b,tag,point):
 if not hasattr(b,'fittings'):b.fittings={}
 p=np.array(point);p[2]=abs(p[2]);b.fittings[tag]=p
def plinth(b,mat,u,v,shape,profile,detail=14):
 # Sweep an oval mounting arm along a series of cast sections. Make
 # sections in a common plane to keep the seam on the underside.
 t=np.linspace(0.,2.*pi,detail+1)
 c=np.cos(t);s=np.sin(t)
 parts=[]
 for x,w,h in profile:
  p=shape(x)
  parts.append(p+u[None,:]*(w*c[:,None])+v[None,:]*(h*s[:,None]))
 g=np.stack(parts)
 b.sheet(mat,g,g-g.mean(1)[:,None,:],loop=[1])
def wingmirror(b,sg):
 # The Silver Birch press DB5 has a bullet unit on each wing.
 c=P(1184.,963.,sg*687.)
 note(b,'mirror',c)
 a=unit(P(1,.075,-sg*.298))
 foot=b.top(1213.,sg*672./b.half(1213.))
 p=foot+P(-7.,7.,0.)
 b.ball('Rubber',foot,[101,8.,49],19,7)
 b.ball('Bright',p,[93.,16.,45.],21,8)
 b.tube('Bright',[p+[24.,0,0],p+[16.,9.,0],c+P(13.,-49.,0),c+P(1.,-35.,1.)],8.7,10)
 for j in [-1.,1.]:
  h=p+P(j*32.,7.,0)
  b.rod('Gunmetal',h,h+[0,2.4,0],3.36,9)
 b.ball('Bright',c+[4.,-42.,0],[29.,25.,31.],13,7)
 b.lathe('Bright',c,a,[(-61.,.04),(-59.,17.),(-52.,29.),(-41.,37.),(-27.,42.),(-4.,49.9),
    (12.,52.),(17.,53.),(19.,51.),(19.,48.),(11.,47.),(10.,.1)],43)
 b.lathe('Gloss',c,a,[(15.,49.),(17.,48.),(17.,46.),(14.,45.)],44)
 b.lathe('Silvered',c,a,[(16.,46.5),(16.9,34.),(17.5,19.),(17.83,.1)],44)
def mirror(b,sg):
 i=b.slot
 if i==10:return wingmirror(b,sg)
 # Width, height, depth and inboard toe angle of the silvered panel.
 x,y,z,w,h,depth,tuck,expo,baseX={
  8:(1932.,906.,896.,188.,114.,109.,.153,.369,1879.),
  9:(1847.,920.,830.,188.,116.,101.,.066,.433,1783.),
  11:(2041.,977.,867.,149.,88.,119.,.246,.612,1990.),
  12:(1983.,979.,930.,207.,108.,145.,.259,.677,1766.),
  13:(2076.,1001.,988.,210.,112.,157.,.221,.724,1861.),
  14:(1896.,1064.,984.,196.,133.,159.,.265,.486,1718.)
 }[i]
 if getattr(b,'nose06',False):
  x,y,z,w,h,depth,tuck,expo,baseX=1808.,923.,836.,175.,111.,106.,.129,.339,1778.
 c=P(x,y,z*sg)
 note(b,'mirror',c)
 d=unit(P(1.,.064 if i>=12 else .027,-sg*tuck))
 across=unit(P(tuck,0.,sg));up=unit(P(-d[1],1.,0.))
 yy=b.sash(baseX)
 norm=P(0.,0.,sg)
 foot=b.wall(baseX,yy-28.,sg,-6.)
 mat='Bright' if i==11 else 'Paint' if i<10 else 'Gloss'
 if getattr(b,'nose06',False):
  from type930_nose import pedestal
  pedestal(b,foot,sg,c)
 elif i<12:
  # Cast flag support or the separate polished hinge on the V8.
  base=foot+P(0.,0.,sg*7.)
  b.ball('Gloss',foot,[77.,51.,17.],14,9,pow=.519)
  b.ball(mat,base,[73.,47.,23.],15,7,pow=.548)
  lift=c-across*(.417*w if i<10 else .27*w)+P(-5.,-.246*h,0.)
  mid=lerp(base,lift,.491)+P(14.,-13.,sg*8.)
  def path(t):return (1.-t)**2*base+2.*t*(1-t)*mid+t*t*lift
  if i!=11:
   plinth(b,mat,unit(P(1.,-.7,.0)),norm,path,[(0.,32.,14.),(.24,31.,13.),(.6,28.,13.),(.8,30.,18.),(1.,34.,21.)])
   b.tube('Gloss',[path(j)+P(-19.,14.,sg*7.)for j in np.linspace(0.,1.,10)],1.5,5)
  else:
   b.tube('Bright',[path(j)for j in np.linspace(0.,1.,10)],8.3,10)
   b.ball('Bright',lift,[29.,35.,26.],13,6)
   for k in [-1.,1.]:b.rod('Steel',base+P(24*k,0,sg*6),base+P(24*k,0,sg*12),3.,8)
 else:
  # Triangular foot at the quarterlight. The outer stalk travels under
  # the housing before curving into the lower moulding.
  anchor=b.pane_side(baseX,yy+28.,sg,2.)
  foot=lerp(foot,anchor,.536)
  base=foot+P(24.,1.,sg*44.)
  b.ball('Gloss',foot,[177.,82.,76.],19,8,pow=.594)
  neck=c+P(-18.,-h*.41,-w*.22*sg)
  def path(t):return lerp(foot,neck,t)+P(3.,-33.,sg*43.)*4*t*(1.-t)
  plinth(b,'Gloss',unit(P(1.,-.261,0.)),unit(P(.19,1.,-.13*sg)),path,
     [(0.,69.,27.),(.2,65.,20.),(.44,53.,13.),(.73,46.,16.),(1.,54.,21.)],15)
  if i==14:
   b.rod('Well',neck-P(0,10,0),neck-P(0,21,0),13.,13)
   b.rod('Steel',neck-P(0,21,0),neck-P(0,22,0),8.,13)
 # The shell, surround and glass share a mould edge. The glass has a
 # slightly convex face to catch the sky above the door.
 def outline(theta):
  p=np.cos(theta);q=np.sin(theta)
  a=np.sign(p)*abs(p)**expo;r=np.sign(q)*abs(q)**expo
  if i<10:r+=.038*a
  if i==11:r=(r-.035*a)*(1.-.081*a)
  if i in (12,13):r=r*(1.-.061*a)+.126*a-.064*a**2
  if i==14:r=r*(1.+.056*a)+.016*a;a-=r*.124
  return P(a*.5*w,r*.5*h)
 t=np.linspace(0.,2*pi,51 if b.detail>1 else 33)
 def point(u,k=1.,height=0.,ts=t):
  xy=outline(ts)
  return c+d*(depth*u)+across*xy[:,0:1]*k+up*(xy[:,1:]*k+height)
 def shell(material,states,front=False):
  g=np.stack([point(*r) for r in states])
  b.sheet(material,g,d if front else -d,loop=[1])
 if i==11:
  shell('Bright',[(-.68,.019),(-.61,.24),(-.49,.47),(-.292,.673),(.071,.905),(.32,.998),(.36,1.)])
 else:
  shell('Paint' if i!=13 else 'Gloss',[(-.56,.003),(-.55,.39),(-.49,.67),(-.391,.845),(-.28,.936),
    (-.113,.993),(.023,1.),(.198,1.),(.332,.982)])
 # Separate rolled rim on both early and later housings.
 shell('Bright' if i==11 else 'Gloss',[(.31,.984),(.351,1.),(.379,1.01),(.412,.978),(.418,.95),(.387,.894),(.376,.868)],True)
 shell('Silvered',[(.376,.897),(.387,.731),(.393,.521),(.397,.302),(.399,.001)],True)
 if i>=12:
  strip=np.linspace(-2.76,-.082,38)
  b.tube('Gloss',point(-.066,1.001,-1.,strip),3.85,7)
  if i>=13:
   # Wraparound repeater follows the lower shoulder of the mirror.
   loop=[point(x,k,0.,np.array([a]))[0]for x,k,a in [
    (-.465,.716,-.07),(-.394,.842,-.077),(-.28,.944,-.107),(-.121,1.,-.136),
    (.06,1.014,-.152),(.18,1.011,-.17),(.262,.991,-.19)]]
   b.tube('Light',loop,3.4,7)
   b.tube('Clear',np.array(loop)+across*1.83,3.1,7)

def handle(b,s,sg,j):
 i=b.slot
 x,y={8:(2547.,747.),9:(2488.,754.),10:(2750.,819.),11:(2876.,814.),
      12:((2558.,778.) if getattr(b,'vh43',False) else (2642.,817.)),13:((2824.,809.) if getattr(b,'am6',False) else (2796.,833.)),14:((2515.,948.) if not j else (3561.,975.))}[i]
 w={8:151.,9:162.,10:134.,11:157.,12:154.,13:157.,14:183.}[i]
 note(b,'door' if not j else 'second',b.wall(x,y,sg,14. if i not in (12,13) else 3.))
 def at(x,y,h=0.):return b.wall(x,y,sg,h)
 def lock(x,y,h=3.6):
  n=P(0.,0.,sg)
  c=at(x,y,h)
  b.rod('Gloss',c-n*3.,c+n*1.76,11.8,16)
  b.rod('Bright',c+n*1.65,c+n*2.45,9.6,16)
  b.rod('Steel',c+n*2.33,c+n*3.52,8.14,17)
  b.tube('Well',[c+n*3.6+[0,-5.1,0],c+n*3.6+[0,5.1,0]],1.46,4)
 if i in (12,13):
  # Flush handle with an inset push end and a narrow painted return.
  cover=rect(x,y,w,32. if i==13 else 28.,13.)
  s.plaque('Paint',cover,3.5,1.,1.53,'Gloss',4)
  s.seam('Bright' if i==12 else 'Gunmetal',[(x-62.,y-12.),(x+59.,y-12.)],.81,3.67,18.)
  if i==12 and sg==1:lock(x+103.,y+2.)
  return
 if i in (8,9,11,14):
  shade='Shadow' if i<10 else 'Steel' if i==11 else 'Gunmetal'
  pocket=squircle(x-7.,y-2.,.826*w,56. if i!=9 else 79.,32,.811)
  s.fill('Paint' if getattr(b,'nose06',False) else shade,pocket,2.,-.4,6)
  s.seam('Paint',pocket,1.51,2.11,8.)
  if i==8:
   s.plaque('Gloss',rect(x,y-1.,48.,78.,13.),3.,.81,1.12,'Gunmetal',3)
 mat='Gloss' if i in (8,9)else 'Bright'if i in (10,11)else 'Paint'
 t=np.linspace(-1.,1.,22)
 d=(1-t**4.)**.571
 lift=19. if i==10 else 24. if i==11 else 14.8 if i==14 else 16.
 length=.5*w
 h={8:9.,9:10.1,10:6.8,11:7.,14:14.}[i]
 # Form the underside of the pull, its finger clearance and leading pad.
 theta=np.linspace(0,2*pi,13)
 r=9.7 if i==9 else 6.98 if i==14 else 6.8
 g=at(x+length*t[:,None],y+np.cos(theta)*h+1.86*t[:,None],r*np.sin(theta)+(.42*lift+lift*d)[:,None])
 b.sheet(mat,g,g-g[:,:-1].mean(1)[:,None,:],loop=[1])
 for n in (-1,1):
  pad=at(x+n*(length-9.),y+2.*n,7.3)
  b.ball(mat,pad,[29. if n==1 else 38.,2*h+5.,lift+4.],13,7,pow=.584)
 if i<10:
  lock(x+length-18.,y,17.32)
  if i==8:s.bar('Gunmetal',x-16.,y+2.,81.,3.,1.,30.)
  if i==9:b.tube('Steel',[at(x-40,y-8,16),at(x+37,y-8,16)],3.1,6)
 elif i==11:lock(x+42.,y-57.,3.)
 elif i==10:lock(x+length-8.,y+2.,15.)
 elif i==14:
  s.seam('Bright',[(x-66.,y+4.),(x,y+6.),(x+65.,y+6.)],2.36,lift*1.603,8.)
  if not j and sg==-1:s.seam('Gloss',[(x+65.,y-12.),(x+65.,y+16.)],1.1,26.7,8.)
def marker(b,sg):
 from optics import chamber
 i=b.slot;F=flank(b,sg)
 if getattr(b,'nose540',False):
  from v540 import side_light
  side_light(b,sg)
  return
 if i not in (8,9,11,12):return
 x,y={8:(1366.,565.),9:(1357.,707.),11:(242.,653.),12:(1417.,531.)}[i]
 if getattr(b,'lift06',False):x,y=1334.,546.
 if getattr(b,'vh43',False):x,y=1364.,520.
 if i in (8,9,11):
  chamber(b,F,'Amber',x,y,64. if i!=11 else 73.,32. if i==8 else 27.,6.,8.,6,'Gloss' if i!=11 else 'Bright')
 else:
  F.plaque('Bright',squircle(x,y,41.,36.,27),5.,1.3,1.7,'Gloss')
  F.plaque('Clear',squircle(x,y,37.,31.,24),7.,5.,1.1,'Bright')
 note(b,'repeater',b.wall(x,y,sg,9.))
def fuel(b,sg):
 i=b.slot
 if getattr(b,'vh43',False):return  # Flush filler on the visible wing in vh43.py.
 if (sg==1 and i not in (8,10,11,12,13,14)) or (sg==-1 and i not in (9,10)):return
 if i==9:
  H=hood(b,sg)
  if getattr(b,'nose06',False):
   H.seam('Shadow',squircle(b.fa+75.,660.,166.,132.,58,.78),1.5,1.32,7.)
  else:H.seam('Shadow',squircle(b.fa-105.,578.,181.,151.,36,.79),2.3,1.26,9.)
  return
 if i==10:
  # DB5 fuel flaps sit in the painted taper beside the backlight.
  F=Field(b,lambda x,y,h:b.pane_side(x,y,sg,h),[0,0,sg])
  if hasattr(b,'rear5'):
   from db5_tail import filler
   return filler(b,sg)
  F.seam('Shadow',cv([(3350.,912.),(3422.,1011.),(3517.,1003.),(3456.,909.)],14),1.36,.593,7.)
  return
 if i==8:
  # The flap is in the base of the C pillar between the rear quarterlight
  # and the wraparound hatch. Its lower edge nearly meets the wing.
  panel=Field(b,lambda x,y,h:b.pane_side(x,y,sg,h),[0,.31,sg])
  outline=squircle(3232.,916.,133.,100.,52,.933,-.028)
  panel.seam('Shadow',outline,2.07,1.38,7.)
  panel.seam('Paint',squircle(3232.,916.,124.,92.,52,.933,-.028),1.3,1.36,8.)
  note(b,'fuel',b.pane_side(3232.,916.,sg,1.38))
  return
 if i in (11,13):
  if i==11:
   c=b.top(3714.,.835*sg)
   b.lathe('Bright',c,unit(P(.1,1.,.27*sg)),[(-10.,39.),(1.,42.),(10.,37.),(13.,31.),(14.,.14)],27)
   b.box('Bright',c+[0,15,0],[53.,8.,14.],3.)
  else:
   f=Field(b,lambda x,y,h:b.pane_side(x,y,sg,h),[0,0,sg])
   if getattr(b,'am6',False):
    contour=squircle(3737.,994.,151.,76.,58,.92,-.143)
    f.seam('Shadow',contour,1.77,1.25,6.)
    f.seam('Paint',squircle(3737.,994.,143.,68.,58,.92,-.143),1.32,1.43,6.)
    note(b,'fuel',b.pane_side(3737.,994.,sg,1.38))
   else:f.seam('Shadow',squircle(3509.,1003.,142.,90.,33,.51,.23),1.84,1.,8.)
  return
 x={12:3612. if getattr(b,'vh43',False) else 3517.,14:4095.}[i]
 # Lay the flap over the shoulder in arc length. Keep it out of the
 # quarter glass when the curvature near the haunch changes.
 w={12:145. if getattr(b,'vh43',False) else 134.,14:210.}[i]
 size={12:144.,14:154.}[i]
 fall={12:138. if getattr(b,'vh43',False) else 118.,14:102.}[i]
 def project(x,y,d):
  q=fall-y
  h=b.shoulder_drop
  width=b.half(x)*(1.-b.spinewidth)
  arc=.5*pi*(h+width)*.5
  ang=(1.-clamp(q/arc))*.5*pi
  t=b.spinewidth+(1-b.spinewidth)*np.sin(ang)
  # Forward lobe of the quarter panel slopes inboard.
  corner=b.top(x,sg*t)
  normal=P(0,np.cos(ang),sg*np.sin(ang))
  corner+=normal*np.asarray(d)[...,None]
  low=b.wall(x,b.crown(x)-(q-arc),sg,d)
  return np.where((q<=arc)[...,None],corner,low)
 f=Field(b,project,[0,.51,sg])
 loop=rect(x,0.,w,size,28.,6) if i==14 else squircle(x,0.,w,size,41,.93)
 f.seam('Shadow',loop,1.92,1.17,6.)
 note(b,'fuel',project(np.float64(x),np.float64(0),1.17))
def mirrors(b):
 for side in (-1.,1.):mirror(b,side)
