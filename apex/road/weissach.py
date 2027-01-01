"""Transaxle Turbo S and the 330 PS Type 930 WLS.
Dimensions are millimetres. Movable lamp housings pivot as a unit.
"""
from optics import *
from transfer import plate,crest
def popups(b):
 for sg in (-1,1):
  A=hood(b,sg)
  cut=cv([(91,407),(90,621),(164,660),(376,684),(406,406)],15)
  A.seam('Shadow',cut,2.03,1.32)
  A.seam('Shadow',[(119,412),(117,634)],1.6,1.21)
  pivot=b.top(405,sg*.668)
  b.part='PodL' if sg<0 else 'PodR'
  b.origins[b.part]=pivot
  # The near-square buckets have clipped feet, a rolled brow, a sloping
  # return at the rear and a black seal under each painted cover.
  slope=.031
  def mount(z,y,h):
   return P(111.+(y-709)*slope-h,y,sg*(528.+z))
  M=Field(b,mount,[-1,0,0])
  border=cv([(-112,582),(-107,823),(-79,835),(87,833),(114,815),(111,612),(91,587),(74,580)],19)
  # Cut through the sloping face behind each lamp. The bowl reaches
  # 31 mm behind the bezel. A solid panel here obscures the filament.
  outer=refine(border,9.)
  center=P(-2.,705.)
  opening=center+unit(outer-center)*87.1
  M.strip('Well',outer,opening,1.,4.1,4)
  M.strip('Well',opening,opening,4.1,-37.,2)
  M.seam('Gloss',border,2.4,1.3,23)
  M.seam('Rubber',opening,2.29,4.2,9.,6)
  Q=mount(*border.T,0)
  A0=np.array([.0,.28,.67,1.])[:,None,None]
  rear=Q+[111,0,0]
  rear[:,1]=np.minimum(rear[:,1],798.)
  b.sheet('Gloss',lerp(Q,rear,A0),Q[None,:,:]-[111,705,sg*528],loop=[1])
  X=np.asarray([101,105,116,149,206,265,322,376,404,409.])[:,None]
  U=np.linspace(-1,1,18)[None,:]
  w=111.+17.*soften((X-114.)/255.)
  z=sg*(528+11*soften((X-156)/210)+w*U)
  y=np.asarray([834,839,841,840,833,811,780,744,721,709.])[:,None]-9.*U**2-5*U
  g=P(X+6.*U**2,y,z)
  b.sheet('Paint',g,[0,1,0])
  b.sheet('Gloss',g+[0,-5.8,0],[0,-1,0])
  b.sheet('Paint',np.stack([g[0],g[0]-[0,5.8,0]]),[-1,0,0])
  for j,h in [(0,-1),(-1,1)]:
   xx=X[:,0]
   zz=z[:,j]
   foot=P(xx+16.,b.hood(xx,zz/b.half(xx))-15.,zz-5*h*sg)
   lip=g[:,j]
   b.sheet('Gloss',np.stack([lip-[0,2.,0],lip+[2,-11,-sg*h*1.7],foot]),[0,0,sg*h])
   b.tube('Paint',lip,3.15,7)
   b.tube('Shadow',lip+[1,-5,0],2.9,6)
  b.tube('Paint',g[0],3.22,7)
  for x,y in [(-89,628),(88,632),(90,803),(-87,811)]:
   c=mount(x,y,4.6)
   b.rod('Steel',c-P(2,0,0),c-P(5,0,0),3.3,9)
  roundlamp(b,P(98,705,sg*526),[-1,.034,sg*.012],94.,True,'Bright',depth=.39)
  b.part='Shell'
def transaxle(b):
 popups(b)
 # The one-piece Turbo nose has two high narrow slots and an almost
 # flush plate. The outer corners of both lamps follow the rounded shell.
 def skin(z,y,d):
  z,y,d=np.broadcast_arrays(z,y,d)
  q=abs(z)/776.
  bow=26.+38.*q**2+56.*q**6+49*q**12
  curve=34*(1.-soften((y-207.)/156.))+13*soften((y-462.)/94.)
  return P(bow+curve-d,y+5.7*q**3,z)
 area=Field(b,skin,[-1,0,0])
 q=np.linspace(-1,1,77)[None,:]
 y=np.array([208,215,228,254,306,361,431,481,509,535,551])[:,None]
 w=np.array([708,738,751,766,775,782,784,779,770,755,738])[:,None]
 g=skin(w*q,y,0)
 b.sheet('Paint',g,[-1,0,0])
 for k,s in [(0,-1),(-1,1)]:
  rim=g[:,k];wall=b.wall(345,y[:,0],s)
  v=np.linspace(0.,1.,11)[:,None,None]
  bridge=lerp(rim,wall,v)
  bridge[:,:,2]+=s*(v*(1-v))[:,:,0]*31.
  bridge[:,:,0]-=29.*np.sin(v[:,:,0]*pi)
  b.sheet('Paint',bridge,[0,0,s])
  tag=b.wall(404,np.maximum(y[:,0],b.rock(404)),s)
  b.sheet('Paint',np.stack([wall,tag]),[0,0,s])
  b.tube('Shadow',[rim[-2],*bridge[1:,-2],tag[-2]],1.48,5)
 upper=b.top(191+47*q[0]**4,q[0]*.965)
 below=g[-1]
 grid=lerp(below,upper,np.linspace(0.,1.,10)[:,None,None])
 grid[:,:,1]+=10.*np.sin(np.linspace(0.,pi,10))[:,None]
 b.sheet('Paint',grid,[0,1,0])
 b.tube('Shadow',g[-2]+[-1,0,0],1.92,6)
 b.tube('Gloss',g[0],3.,7)
 b.sheet('Well',np.stack([g[0],g[0]+[247,15,0]]),[0,-1,0])
 area.plaque('Well',rect(0,420,557,162,28),8.,.7,4.,'Steel')
 for x in [-231,-133,-38,38,133,231]:
  area.bar('Gunmetal',x,421,6,144,2,10)
 for yy in (252,290):
  ring=rect(0,yy,1158,26,11)
  area.fill('Well',ring,6.5,.91,4,1)
  area.seam('Gunmetal',ring,1.25,8.,15)
  for pos in [-437,-230,0,230,437]:area.bar('Steel',pos,yy,6.,28,2,9)
 for sg in [-1,1]:
  pos=sg*492.
  chamber(b,area,'Amber',pos,484,322,42,9.,11,13,'Shadow')
  for dx in [-127,128]:
   center=skin(pos+dx,484,19.4)
   b.rod('Gloss',center,center+P(-2,0,0),4.4,8)
   b.rod('Steel',center+P(-2,0,0),center+P(-3,0,0),2.6,8)
  area.plaque('Shadow',rect(pos,394,331,104,11),7.,1.,3.,'Steel')
  chamber(b,area,'Full beam',pos-sg*72,394,177,95,11.,7,11,'Bright')
  chamber(b,area,'Fog lamp',pos+sg*88,394,146,95,11.,7,16,'Steel')
  area.seam('Gloss',[(pos+sg*17,347),(pos+sg*17,441)],2.,21.)
  p=skin(sg*532,534,3.)
  b.ball('Gloss',p,[26,17,34],14,7,pow=.678)
  b.rod('Gunmetal',p+[-10,2,0],p+[-15,1,0],4,8)
 area.plaque('Ink',rect(0,412,468,112,7),26.,.0,1.9,'Gunmetal')
 area.art('front',0,412,464,104,28.62)
 x=np.linspace(-1,1,55)
 b.tube('Shadow',b.top(370+34*x*x,x*.524,1.),1.68,6)
 crest(b,254,89)
 hatch(b)
 transaxle_rear(b)
def hatch(b):
 c=b.wind[2];d=b.back_lt
 # Parked wiper, spindle, carrier and a rubber lip following the rear glass.
 t=np.linspace(-.74,.159,37)
 x=lerp(d-137,d-63,(t+.74)/.899)
 guide=b.roof_skin(x,t,13.)
 b.tube('Rubber',guide,4.1,7)
 b.tube('Steel',guide[2:-2]+[0,4,0],2.9,5)
 pivot=b.roof_skin(d-6,.203,43.)
 b.tube('Gloss',[pivot,lerp(pivot,guide[19],.43)+[0,13.,0],guide[19]+[0,10,0]],7.4,7)
 b.rod('Gloss',b.roof_skin(d-26,.203),pivot,14.6,14)
 for sg in (-1,1):
  xx=np.linspace(c+103,d-16,48)
  q=b.roof_skin(xx,sg)
  b.tube('Rubber',q+[0,4,0],13.5,9)
  b.tube('Gloss',b.roof_skin(xx,sg*.935,5.),8.9,7)
  bottom=q.copy();bottom[:,1]=np.maximum(b.sash(q[:,0]),q[:,1]-43.)
  b.sheet('Gloss',np.stack([q,bottom]),[0,0,sg])
 # Low sloping one-piece rubber wing with turned ends. The innermost
 # strip under the overhang is also visible from low rear views.
 z=np.linspace(-1,1,81);a=abs(z)
 ramp=[(3918,960,664),(3948,987,697),(4062,970,726),(4191,988,752),(4207,982,756),(4201,963,754),(4160,941,754),(4123,896,718),(4127,861,696),(4006,855,678),(3918,960,664)]
 finish=np.stack([P(x-115*a**5,y-23*a**4,z*w)for x,y,w in ramp])
 b.sheet('Rubber',finish,[0,1,0],loop=[0])
 b.tube('Gloss',finish[2],3.5,6)
 for k,sg in [(0,-1),(-1,1)]:
  end=finish[:,k]
  b.sheet('Rubber',np.stack([end,np.tile(end.mean(0),(len(end),1))]),[0,0,sg])
  b.tube('Rubber',[b.roof_skin(d-146,sg,6),end[1],end[3]],[15.,25.,14.],10)
 b.rod('Gloss',[4156,898,0],[4173,898,0],14.,12)
 b.rod('Steel',[4173,898,0],[4176,898,0],7.,9)
def transaxle_rear(b):
 # The 1988 Turbo S uses a red recess, a body-coloured bumper and
 # a separate, open lower apron in the rear photographs of the red car.
 # Recess the clusters under the lip instead of stacking them on the boot.
 def lens(z,y,d):
  a=abs(z)/753.
  return P(4117.+d-73*a*a-51.*a**8-.121*(y-641),y+12.-9*a**4,z)
 face=Field(b,lens,[1,0,0])
 z=np.linspace(-1,1,87)[None,:]
 y=np.array([468,523,551,565,607,668,716,738,747,758,773,792,818,851])[:,None]
 plate0=lens(z*756,y,-1.)
 plate0[9:,:,0]+=np.array([8.,13.,15.,11.,-5.])[:,None]
 b.sheet('Paint',plate0,[1,0,0])
 for sign,k in [(-1,0),(1,-1)]:
  rim=plate0[:,k]
  side=b.wall(3921.,y[:,0],sign)
  v=np.linspace(0,1,9)[:,None,None]
  g=lerp(rim,side,v)
  g[:,:,0]+=33*np.sin(v[:,:,0]*np.pi)
  g[:,:,2]+=sign*18*np.sin(v[:,:,0]*np.pi)
  b.sheet('Paint',g,[0,0,sign])
  b.tube('Paint',g[:,3],1.41,6)
 b.sheet('Paint',np.stack([plate0[-1],b.top(4020,z[0]*.931)]),[0,1,0])
 b.tube('Gloss',plate0[8]+[1.2,0,0],2.33,6)
 # Six individual cells with the long amber outer lens above the red array.
 for sg in [-1,1]:
  surround=cv([(312,570),(315,745),(728,745),(762,573)],14.)*P(sg,1.)
  face.plaque('Shadow',surround,2.5,.44,3.,'Gloss')
  for strip,yy in enumerate([621,702]):
   for j,(o,width) in enumerate([(382,122),(523,145),(677,155)]):
    if j==2 and strip==1:o=663;width=128
    m=['Reflector','Reverse','Amber'][j] if strip else ['Reflector','Brake','Lens'][j]
    q=chamber(b,face,m,sg*o,yy,width,79.,5.,7,8,'Gloss')
    if not strip and j==1:wire(b,False,q,.126*sg)
  face.seam('Gloss',[(314*sg,659),(750*sg,659)],2.5,16.1)
 # Bumper impact face and chamfer. The valance is open above the lower bar.
 # Treat the outer return as the last part of the same pressing. Sweep
 # the whole row from the centre line until it is tangent to the quarter
 # panel. Each distinct radius turns through the same plan arc.
 def sweep(x,y,w,shoulder=0.):
  dist=[0,315,619,740,797,851,949,1091,1191]
  height=y+shoulder
  point=b.wall(3846,height,1.)
  stop=b.wall(3712,height,1.,-2.)
  controls=np.array([[x,y,0],[x-9.,y,314],[x-36.,y+2.,612],[x-71.,y+4.,727.],
   [x-112.,y+5.,w-14.],[x-163.,y+shoulder*.57+4.,w],
   [x-251.,height,w+3.],point,stop])
  u=np.linspace(-1191.,1191.,131)
  right=CubicSpline(dist,controls,bc_type=((1,[0,0,1]),'natural'))(abs(u))
  right[:,2]*=np.sign(u)
  return right
 rows=[(4114,353,775,-7),(4175,357,792,-17),(4201,373,802,-23),
       (4216,402,806,-25),(4223,476,811,-21),(4219,497,813,-21),
       (4211,505,814,-17),(4209,513,813,-18),(4214,522,815,-16),
       (4212,538,815,-11),(4204,548,814,-8),(4157,553,806,-5),
       (4113,561,790,-3)]
 stamped=np.stack([sweep(*r) for r in rows])
 b.sheet('Paint',stamped,[1,0,0])
 b.tube('Shadow',stamped[7]+[.7,0,0],1.63,6)
 b.tube('Paint',stamped[6],2.43,6)
 face.plaque('Paint',rect(0,655,579,179,9),6.7,4.1,3.4,'Shadow')
 face.plaque('Gloss',rect(0,657,511,124,8),12.5,.86,2.4,'Paint')
 face.art('back',0,657,505,110,16)
 face.art('script',365,811,404,67,29)
 for sg in [-1,1]:
  p=lens(233*sg,654,18)
  b.rod('Steel',p,p+[2,0,0],4.,9)
 # Metal rear end, undertray, supports and central vane.
 # The slot is deepest inboard of the rounded corners and follows the
 # single outlet. Curve the closing panels into the lower side seam.
 bottom=[(4072.,268.,777.,-13.),(4142.,266.,789.,-15.),(4162.,274.,794.,-17.),
         (4167.,289.,801.,-17.),(4165.,297.,801.,-15.),(4150.,302.,794.,-10.)]
 lip=np.stack([sweep(*r) for r in bottom])
 pocket=np.exp(-((lip[:,:,2]+455.)/106.)**6)
 lip[:,:,1]+=57.*pocket+32.*soften((abs(lip[:,:,2])-613.)/185.)
 b.sheet('Paint',lip,[1,-.5,0])
 from tubs import tray
 b.sheet('Well',np.stack([lip[0],tray(b,lip[0]+[-149,15,0],1)]),[0,-1,0])
 a=lip[-1];r=stamped[0]
 A=np.linspace(0.,1.,13)[:,None,None]
 cross=lerp(a,r,A)
 # Dark mesh recess above the exhaust valance, with a painted continuation
 # over each return. Two stays rather than a black cap at either end.
 l=(len(a)-1)//2
 for k,sg in [(slice(None,l-40),-1),(slice(l+41,None),1)]:
  out=cross[:,k,:].copy()
  out[:,:,0]+=np.sin(pi*A[:,:,0])*6.
  out[:,:,2]+=np.sin(pi*A[:,:,0])*sg*9.
  b.sheet('Paint',out,[0,0,sg])
 cover=cross.copy()
 cover[:,:,0]-=59*np.sin(pi*A[:,:,0])*np.minimum(1.,1.1-soften((abs(a[:,2])-698.)/73.))
 b.sheet('Well',cover,[1,0,0])
 for k in (0,-1):
  b.sheet('Paint',np.stack([stamped[:,k],stamped[:,k]+[-5,1,-14*np.sign(k+.5)*-1]]),[0,0,1 if k else -1])
 b.box('Paint',[4078.,292.,93],[85,99,13],5)
 silencer(b,[-455],247.,51.,4204.,-.047,'Gunmetal')
 b.box('Steel',[3927,286,-476],[379,131,256],47,cuts=3)

def bellows(b,sg,front):
 # Bellows fit between the body and the impact bar. Each is one pleated
 # rubber casting with rolled ends instead of independent vertical blocks.
 n=7 if front else 9
 u=np.linspace(0.,1.,n*8+1)[:,None]
 v=np.linspace(-1.,1.,17)[None,:]
 x0,x1=(196.,335.) if front else (4045.,3838.)
 z0,z1=(763.,768.) if front else (808.,822.)
 centre=418 if front else 426
 width=79. if front else 93.
 r=.5-.5*np.cos(u*np.pi*n*2)
 g=P(lerp(x0,x1,u)+v*v*(-8 if front else 9),centre+width*v,sg*(lerp(z0,z1,u)+12.*r+12.*np.sin(u*pi)-12*v**8))
 b.sheet('Rubber',g,[0,0,sg])
 for k in [0,-1]:
  turn=g[:,k]
  b.sheet('Gloss',np.stack([turn,turn+[0,6. if k else -6.,-48.*sg]]),[0,1 if k else -1,0])
  b.sheet('Rubber',np.stack([g[k],g[k]+[14 if front else -14,0,sg*-69.]]),[-1 if front else 1,0,sg])
def flat_six(b):
 # Standard high headlamps plus the SOW 021 centre oil cooler and
 # supplementary fog lamps seen on the red LC25. Keep the WLS outlets.
 nose=b.nose
 for sg in (-1,1):
  t=np.linspace(0,2*pi,67 if b.detail>1 else 47)
  h=unit(P(.368,.931,0.))
  axis=unit(P(-h[1],h[0],.012*sg))
  w=unit(np.cross(h,axis));centre=P(283.,674.,sg*614.)
  # A deep elliptical pod with a rolled transition into the haunch.
  ring=centre+(np.sin(t)[:,None]*h*138.+np.cos(t)[:,None]*w*133.)
  c=np.linspace(0.,1.,34 if b.detail>1 else 25)[:,None]
  end=944.-90.*np.sin(t)
  X=lerp(ring[:,0],end,c)
  sz=sg*(618.+24.*c)
  Z=lerp(ring[:,2],sz+153.*np.cos(t),soften(c*1.42))
  Y0=b.hood(X,clamp(Z/b.half(X),-.99,.99))
  lift=np.maximum(0.,np.sin(t))
  target=lerp(ring[:,1],Y0-9.,soften(c))
  Y=target+(12.+15.*lift)*np.sin(c*pi)*np.sin(t)
  b.sheet('Paint',P(X,Y,Z),P(0.,np.sin(t),np.cos(t)),loop=[1])
  inner=centre+(ring-centre)*.794-axis*6.
  b.sheet('Paint',np.stack([ring,inner]),[-1,0,0])
  b.tube('Paint',ring,6.4,8,True,axis)
  # Body-coloured headlight fenders surround a black retaining ring
  # with a single lower fixing, as on the Turbo S photograph.
  b.tube('Rubber',centre+(ring-centre)*.952+axis*6.,8.2,8,True,axis)
  roundlamp(b,centre+axis*3.4,axis,118.,True,'Gloss')
  c=centre-h*129.+axis*12.
  b.rod('Bright',c,c+axis*5,4.3,9)
  b.tube('Shadow',[c+axis*5.3-w*2,c+axis*5.3+w*2],.91,4)
 crest(b,434,83.)
 # Bonnet grille and the shallow trough under the windscreen.
 grille0=hood(b)
 box=cv([(1338,-241),(1427,-235),(1427,235),(1338,241)],11)
 grille0.plaque('Well',box,5.,0,3.5,'Shadow')
 for x in [1371.,1386.,1401.,1416.]:
  grille0.seam('Gloss',[(x,-244),(x,244)],2.29,8.,25.)
 grille0.seam('Paint',[(1431,-247),(1431,247)],4.,11.)
 # Forward edge of the fresh-air inlet curves out from the bonnet.
 uu=np.linspace(-1,1,39)
 X=np.linspace(1348,1420,11)[:,None]
 scoop=b.top(X,uu*249./b.half(X),5.)
 scoop[:,:,1]+=21.*(1-uu**10)*soften((1420.-X)/72.)
 b.sheet('Paint',scoop,[0,1,0])
 b.sheet('Well',np.stack([scoop[0],b.top(1348,uu*249/b.half(1348))]),[-1,0,0])
 b.tube('Paint',scoop[0],3.1,6)
 for sg in [-1.,1.]:
  # The outer edge stops just short of the light bowl on either side.
  x=np.linspace(264.,1356.,63)
  b.tube('Shadow',b.top(x,sg*(.599-.079*soften((x-304.)/597.)),1.21),1.61,6)
 u=np.linspace(-1.,1.,97)
 rim=P(83+142*u**4,506.-7.*u**4,745*u)
 top=b.top(b.nose+65*u**4,.977*u)
 yy=np.linspace(0.,1.,12)[:,None,None]
 spline=lerp(rim,top,yy)
 spline[:,:,1]+=11*(1-yy[:,:,0])*yy[:,:,0]
 b.sheet('Paint',spline,[0,1,0])
 b.tube('Rubber',rim+[-3.,4.,0],12.,9)
 b.tube('Gloss',rim+[-5.,8.,0],5.3,8)
 # Fold the front bumper into the corner bellows.
 impact(b,True,1538.,414.,[
 ('Paint',[(257,-82,.94),(115,-83,.983),(51,-75),(30,-61),(26,-39),(23,36),(29,58),(49,69),(65,77),(137,87,.949),(263,87,.896)]),
 ('Rubber',[(41,-36),(14,-34),(1,-22),(2,18),(7,26),(16,29),(48,31)]),
 ('Gloss',[(11,20),(4,19),(4,25),(12,26)])],198.)
 def skin(z,y,d):
  n=abs(z)/765.
  bow=74.+194.*(.369*n*n+.631*n**8)
  return P(bow+16.*np.cos((y-212.)*.013)-d,y,z)
 f=Field(b,skin,[-1,0,0])
 # Deep central cooler. The opening, screen, vanes and its two external
 # fog lights are separate surfaces on the glass-fibre apron.
 z=np.linspace(-1,1,91)[None,:]
 ys=np.array([167.,174.,182.,190.,206.,257.,320.,343.,354.])[:,None]
 widths=np.array([722.,743.,751.,753.,750.,746.,747.,757.,752.])[:,None]
 offsets=np.array([-8,16,34,41,21,0,4,13,-30])[:,None]
 g=skin(z*widths,ys,offsets)
 b.sheet('Paint',g,[-1,0,0])
 for k,sg in [(0,-1),(-1,1)]:
  # Sweep the lip back down the side of the valance to its mounting
  # points at the arch. The first five rows control the turned section.
  xx=np.linspace(421.,509.,len(ys))
  side=b.wall(xx,np.maximum(ys[:,0],b.rock(xx)+8.),sg,-4)
  corner=P(329.+.087*(ys[:,0]-263.),ys[:,0]+7.,sg*(749.+7*(ys[:,0]-176.)/172.))
  U=np.linspace(0.,1.,21)[:,None,None]
  R=lerp(lerp(g[:,k],corner,U),lerp(corner,side,U),U)
  R[:,:,2]+=13*sg*np.sin(pi*U[:,:,0])
  b.sheet('Paint',R,[0,0,sg])
  rail=R[:,-2]
  middle=rail+(np.float64([22.,83.,0])+(U[:,0]*[8.,-19.,0.]))
  middle[:,2]+=7.*sg
  over=rail+[25.,154.,0.]
  over[:,2]-=1.*sg
  b.sheet('Paint',np.stack([rail,middle,over]),[0,0,sg])
  b.tube('Paint',R[:,3],4.1,6)
 b.sheet('Rubber',np.stack([g[0],g[0]+[156,8,0]]),[0,-1,0])
 opening=cv([(-362,195),(-339,331),(339,331),(362,195)],13)
 f.plaque('Well',opening,21,.9,4.5,'Rubber',9)
 for y in np.linspace(204,321,10):
  W=351.-.167*(y-204.)
  f.seam('Gunmetal',[(-W,y),(W,y)],1.17,24.,28.,4)
 for i in np.linspace(-327.,327.,38):
  f.seam('Steel',[(i,204),(i*.969,321)],.94,23.7,33.,4)
 for sg in (-1,1):
  # Front indicators inset flush with the rubber bumper strip.
  def along(z,y,d):
   q=abs(z)/769.
   return P(3.+198.*(.24*q*q+.39*q**6+.37*q**14)-d,y,z*sg)
  wrap=Field(b,along,[-1,0,sg*.23])
  chamber(b,wrap,'Amber',592,413,184,62.,3.4,6,12)
  p=along(591.,488.,-43.)
  b.ball('Gloss',p,[24,14,33],12,7)
  f.plaque('Shadow',rect(514*sg,278,196,85,12),10.5,2.,5.,'Paint')
  chamber(b,f,'Fog lamp',512*sg,279,157,64,14.,8,14,'Steel')
  bellows(b,sg,True)
  if b.revision<6:bellows(b,sg,False)
  # Curved metal returns behind the strip.
  b.box('Paint',[375,424,sg*693],[202,145,92],31.,cuts=3)
  b.box('Rubber',[349,413,sg*692],[63,31,113],8.)
 # External plate on its black steel plinth.
 face=Field(b,lambda z,y,d:P(17.+(z/298.)**2*6.-d,y,z),[-1,0,0])
 face.plaque('Shadow',rect(0,339,524,121,7),11.,2.7,3.,'Gloss')
 face.art('front',0,339,514,107,15.)
 face.plaque('Gloss',rect(0,333,518,98,9),-3.,.0,2.,'Rubber')
 for sg in [-1,1]:
  b.box('Rubber',P(32.,337.,sg*187.),[52.,113.,93.],6.)
  b.box('Steel',P(57.,337.,sg*187.),[52.,71.,19.],6.)
 if b.revision>=6:
  from type930 import rear
  rear(b)
 else:
  turbo_rear(b)
  tea_tray(b)
def turbo_rear(b):
 # Upper and lower faces of the light cassettes wrap round to the
 # rear quarter seam. The outer lens is visible in a strict side view.
 # Coordinates are station along the wrap, longitudinal X and half span.
 s,x,z=np.float64([(0,4179,0),(265,4173,265),(460,4160,456),(570,4146,565),(665,4128,654),(750,4085,728),(841,4023,782),(945,3926,808),(1065,3816,829)]).T
 cx=CubicSpline(s,x,bc_type='natural');cz=CubicSpline(s,z,bc_type='natural')
 def wrap(st,y,d):
  a=abs(st);dx=cx(a,1);dz=cz(a,1);f=d/np.hypot(dx,dz)
  Y=y+17.*soften((a-504)/549.)
  return P(cx(a)-.094*(y-583)+f*dz,Y,np.sign(st)*(cz(a)-f*dx))
 tail=Field(b,wrap,[1,0,0])
 u=np.linspace(-1062,1062,141)[None,:]
 y=np.array([462.,522.,530.,562.,601.,645.,652.,672.])[:,None]
 rim=wrap(u,y,0.)
 b.sheet('Paint',rim,[1,0,0])
 # The top flange returns into the body and lower engine cover.
 q=abs(u)/1062.
 x=4081.-490.*q**5
 base=b.top(x[0],np.sign(u[0])*np.minimum(.995,abs(rim[-1,:,2])/b.half(x[0])))
 deck=lerp(rim[-1],base,np.linspace(0.,1.,10)[:,None,None])
 deck[:,:,1]+=np.sin(np.linspace(0.,np.pi,10))[:,None]*8.
 b.sheet('Paint',deck,[0,1,0])
 for k,sg in [(0,-1),(-1,1)]:
  wall=b.wall(3655,y[:,0]+19.,sg)
  b.sheet('Paint',np.stack([rim[:,k],(rim[:,k]+wall)*.5+[0,0,sg*11],wall]),[0,0,sg])
 tail.plaque('Well',rect(0,586,998,121,6),3.,.5,2.6,'Gloss')
 tail.plaque('Lens',rect(0,586,907,108,4),8.,2.5,2.4,'Shadow')
 tail.art('lettering',0,587,752,69,12.,34)
 for y0 in [541.,629.]:
  tail.seam('Red glass',[(-426,y0),(426,y0)],1.1,13.,29.,4)
 for sg in (-1,1):
  F=Field(b,lambda s,y,d:wrap(s*sg,y,d),[1,0,sg*.49])
  F.plaque('Well',cv([(451,530),(455,645),(976,646),(1013,529)],13),3.,1.8,3.,'Shadow')
  # ECE optics. A thin colourless reverse strip between red and amber.
  p=chamber(b,F,'Dual',517,587,124,105.,8.,6.,8)
  wire(b,False,p,sg*.115)
  chamber(b,F,'Reverse',611,587,58,105.,8.,5.,5)
  chamber(b,F,'Amber',806,587,323,105.,8.,9.,19)
  for st in [470.,660.,945.]:
   o=wrap(sg*st,586.,17.1)
   d=unit(wrap(sg*st,586.,18.)-o)
   b.rod('Gloss',o,o+d*4.,4.3,9)
   b.rod('Steel',o+d*4.,o+d*6.,2.1,7)
  line=b.wall(np.linspace(3591,3861,26),np.linspace(538,551,26),sg,2.)
  b.tube('Shadow',line,1.73,6)
  # A full-width folded return down to the level of the undertray.
  wall=b.wall(np.linspace(3710,4070,31),385.,sg)
  floor=wall.copy();floor[:,1]-=93;floor[:,2]-=23.*sg
  b.sheet('Paint',np.stack([floor,wall,wall+[0,81,0]]),[0,0,sg])
  b.tube('Gloss',wall,1.81,6)
 impact(b,False,1644.,424.,[
  ('Paint',[(294,-129,.869),(123,-119,.897),(64,-89,.934),(54,-72,.969),(49,-47),(46,40),(51,65),(69,83),(184,99,.94)]),
  ('Rubber',[(89,-43),(40,-38),(29,-25),(27,23),(38,32),(63,35)]),
  ('Paint',[(319,-183,.893),(179,-173,.888),(104,-154,.948),(85,-95,.945),(184,-81,.93)])],238.)
 for sg in (-1,1):
  y=415.;z=sg*371.
  # Individually moulded rounded over-riders, cut-outs and plate lamps.
  b.box('Rubber',P(4203.,y,z),[174,211,142],46,cuts=4)
  b.box('Well',P(4245.,y,z-sg*66),[67,93,28],13,cuts=2)
  b.box('Plate lamp',P(4238.,y+8.,z-sg*79),[48,56,7],3.)
  for yy in [369.,452.]:
   b.rod('Gloss',P(4277.,yy,z),P(4290.,yy,z),7.,12)
  # Flush end reflectors return around a small rubber mounting button.
  # Keep the trim on the existing impact bar at the corners.
  def cuff(z,y,d):
   q=z/822.
   return P(b.L-27.-238.*(.24*q*q+.39*q**6+.37*q**14)+d,y,sg*z)
  F=Field(b,cuff,[1,0,sg*.68])
  chamber(b,F,'Reflector',515.,418.,55.,39.,2.6,4.,5)
  dot=cuff(471.,421.,6.)
  b.rod('Rubber',dot-[9,0,0],dot+[9,0,0],24,18)
  b.rod('Gloss',dot+[9,0,0],dot+[10,0,0],14,18)
 # A recessed central plate distinct from the black impact strip.
 plane=Field(b,lambda z,y,d:P(4267.-9.*(z/282.)**2+d,y,z),[1,0,0])
 plane.plaque('Paint',rect(0,415,604,173,19),4.,1.4,2.4,'Gloss')
 plane.plaque('Well',rect(0,416,525,129,9),8.,2.4,3.,'Rubber')
 plane.art('back',0,416,516,112,11.8)
 b.box('Shadow',[4016,294,0],[355,112,1189],38,cuts=3)
 for sg in (-1.,1.):
  b.box('Well',P(b.L-198,270,sg*541.),[139,102,173],31,cuts=3)
  for inset,z0 in [(64.,492.),(89.,577.)]:
   silencer(b,[sg*z0],248.,36.9,b.L-inset,-.053,'Bright')

def tea_tray(b):
 # Engine cover gasket, tapered intercooler plinth and the turned outer
 # rubber wall with curved corners of the late 3.3-litre Turbo.
 z=np.linspace(-1,1,81);q=z*z
 sections=[(3499,922,495),(3587,897,523),(3809,825,524),(3979,804,516),(4030,829,511),(4065,883,521),(4026,904,563),(3626,922,561),(3535,924,508),(3499,922,495)]
 base=np.stack([P(x-38.*q,yy-23.*q,z*w) for x,yy,w in sections])
 b.sheet('Paint',base,[1,.7,0],loop=[0])
 for k,sg in [(0,-1),(-1,1)]:
  rim=base[:,k]
  b.sheet('Paint',np.stack([rim,np.tile(rim.mean(0),(len(rim),1))]),[0,0,sg])
  X=np.linspace(3544.,4161.,45)
  b.tube('Shadow',b.top(X,sg*(.639-.053*soften((X-3831.)/309.)),2.),2.18,6)
 b.tube('Shadow',base[3]+[0,-2,0],3.23,7)
 # Form the broad lip with a soft bead and a distinct lower fold.
 U=np.linspace(0.,1.,44)[:,None]
 V=np.linspace(-1.,1.,73)[None,:]
 t=abs(V)
 length=640.-141*t**4
 x=3521.+65*t**2+length*U+13.*U**4
 w=572.+154.*soften(U/.427)-49*soften((U-.823)/.177)
 z=w*V
 y=951.-25.*U+36.*soften((U-.79)/.21)-12*t**2
 y+=19.*np.sin(pi*U)*t**7
 deck=P(x,y-18.,z)
 b.sheet('Gloss',deck,[0,1,0])
 b.sheet('Rubber',deck-[0,31.,0],[0,-1,0])
 # Wrap the edge of the raised rubber outer lip past both corners.
 path=np.vstack([deck[:-1,0],deck[-1],deck[-2::-1,-1]])
 vel=unit(np.gradient(path,axis=0));normal=unit(P(vel[:,2],0,-vel[:,0]))
 z=abs(path[:,2]);a=soften((path[:,0]-3548)/213.)
 h=a*(22.+21.*soften((z-571)/139))
 cross=[(-33,-18,0),(-7,-37,0),(13,-33,0),(23,-21,0),(29,-3,.7),(27,1,.95),(20,3,1.),(9,2,1.),(-7,0,.9),(-22,-2,.2),(-31,-5,0),(-33,-18,0)]
 surface=np.stack([path+normal*s+P(0,k+mix*h,0) for s,k,mix in cross])
 b.sheet('Rubber',surface,[0,1,0],loop=[0])
 for k,sg in [(0,-1),(-1,1)]:
  side=surface[:,k]
  b.sheet('Rubber',np.stack([side,np.tile(side.mean(0),(len(side),1))]),[-1,0,sg])
 # Each louvre follows the intercooler lid. A centre strut and two
 # narrow braces connect the blades at the same depth.
 for i in range(15):
  X=3619.+31.1*i
  zz=np.linspace(-515,515,35)
  yy=933.-25*(X-3521)/640+4.-12.*(zz/709.)**2
  g=P(X,yy,zz)
  shell=np.stack([g+np.float64(p)for p in [(-9,-8,0),(-9,4,0),(0,9,0),(11,8,0),(10,3,0),(-4,-7,0)]])
  b.sheet('Gunmetal',shell,[0,1,0])
  b.tube('Gloss',g+[3,8,0],2.1,5)
 for st in [-345.,0.,345.]:
  x=np.linspace(3604.,4084.,25)
  b.tube('Gloss',P(x,948.-25*(x-3521)/640,st),6.45,7)
 u,v=uvgrid(14,6)
 X=4080.+(.5-v)*65.
 b.art('script',b.top(X,326.*(u-.5)/b.half(X),3.5),[0,1,0])
