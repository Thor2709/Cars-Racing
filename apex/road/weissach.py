"""The transaxle coupe and European raised-lamp 930.
The engine-cover top, lifting headlamps and rubber lips are discrete parts.
"""
from optics import *
from transfer import plate,crest
def popups(b):
 # An entire moving optical assembly pivots around each hinge. Its
 # contact outline is also drawn on the closed front deck.
 for sg in (-1,1):
  A=hood(b,sg)
  cut=cv([(88,379),(95,620),(386,667),(414,415)],18)
  A.seam('Shadow',cut,2.7,1.2)
  pivot=b.top(399,sg*.678)
  b.part='PodL' if sg<0 else 'PodR'
  b.origins[b.part]=pivot
  p=P(135,716,sg*529)
  # Refer the top of the swept housing to the two hinge points.
  border=P(151,707,sg*529)
  R=rot(2,-.112)
  b.box('Gloss',border-P(0,14,0),[70,249,232],21,R,2)
  side=np.linspace(-1,1,13)
  X=np.array([105,113,159,236,318,410.])[:,None]
  y=np.array([826.,833.,831.,816.,781.,731.])[:,None]-8.*side**2
  z=sg*529+side*122
  g=P(X,y,z)
  base=P(X,b.hood(X,z/b.half(X))-19,z)
  b.sheet('Paint',g,[0,1,0])
  b.sheet('Shadow',g+[0,-7,0],[0,-1,0])
  for i,h in [(0,-1),(-1,1)]:
   b.sheet('Gloss',np.stack([g[:,i],base[:,i]]),[0,0,h])
   b.tube('Paint',g[:,i],3.1,6)
  b.tube('Paint',g[0],3,6)
  roundlamp(b,P(97,717,sg*528),[-1,.053,sg*.02],98,True,'Bright',depth=.43)
  b.part='Shell'
def transaxle(b):
 popups(b)
 # A full-depth body-colour nose with a smooth continuous chin and
 # the two narrow lower cooling slots of the Turbo, not the NA wedge.
 def skin(z,y,d):
  z,y,d=np.broadcast_arrays(z,y,d)
  n=z/754.;q=abs(n)
  shift=20+43*q**2+57*q**6+28*q**12+43*(1.-soften((y-189)/239))
  return P(shift-d,y,z)
 area=Field(b,skin,[-1,0,0])
 q=np.linspace(-1,1,72)[None,:]
 y=np.array([172.,183,196,215,264,339,415,501,523])[:,None]
 w=np.array([696,719,738,753,766,772,766,734,722])[:,None]
 g=skin(w*q,y,0)
 b.sheet('Paint',g,[-1,0,0])
 for k,s in [(0,-1),(-1,1)]:
  rim=g[:,k];next=b.wall(np.full(len(y),296.),y[:,0],s)
  next[:,1]=np.maximum(next[:,1],b.rock(272))
  p=lerp(rim,next,.405);p[:,2]+=s*12
  b.sheet('Paint',np.stack([rim,p,next]),[0,0,s])
  b.sheet('Paint',np.stack([next,b.wall(362,np.maximum(b.rock(362),next[:,1]),s)]),[0,0,s])
 upper=b.top(96,np.linspace(-.954,.954,g.shape[1]))
 b.sheet('Paint',np.stack([g[-1],upper]),[-1,1,0])
 b.tube('Shadow',g[-2],2.3,6)
 b.tube('Gloss',g[0],4.8,7)
 bottom=g[0]+[244,20,0]
 b.sheet('Well',np.stack([g[0],bottom]),[0,-1,0])
 area.plaque('Well',rect(0,392,564,171,31),7.7,1.4,4.7,'Steel')
 for yy in (235,277):
  ring=rect(0,yy,1196,31,14)
  area.fill('Well',ring,5.1,1.,4,1)
  area.seam('Gunmetal',ring,2.5,7.4,20)
  for pos in [-406,-188,188,406]:area.bar('Steel',pos,yy,5,33,2,9)
 for sg in [-1,1]:
  pos=sg*492.
  lensband(b,area,pos,454,327,45,13,'Amber','Gunmetal',11,13,6)
  lensband(b,area,pos,362,344,96,14,'Light','Gunmetal',17,12,8)
  area.fill('Lamp',rect(pos-sg*55,366,172,71,9),23.,2.)
  area.seam('Steel',[(pos+sg*41,322),(pos+sg*41,409)],3.,28)
  for i in np.linspace(-.445,.445,18):
   area.seam('Bright',[(pos+i*328,333),(pos+i*328,398)],1.22,26.,22,5)
  for h in [343,361,378,395]:area.seam('Bead',[(pos-147,h),(pos+147,h)],1.,26.4,23,4)
  p=skin(sg*507,508,3);b.ball('Gloss',p,[23,18,38],12,6)
 # A nameplate similar to the studio reference.
 area.plaque('Ink',rect(0,391,455,104,8),17.,0.,2.4,'Gunmetal')
 area.art('front',0,392,450,94,19.6)
 A=hood(b)
 x=np.linspace(-1,1,44)
 b.tube('Shadow',b.top(339+36*x*x,x*.59,1.),2,7)
 crest(b,235,86)
 # Hinge line, rear wiper and black upper spoiler surrounding the glass.
 c=b.wind[2];d=b.back_lt
 b.tube('Gloss',b.roof_skin(d-27,np.linspace(-.73,.47,20),27),6,7)
 b.rod('Gloss',b.roof_skin(d-5,.39),b.roof_skin(d-15,.39,35),13,9)
 rim=b.roof_skin(d,np.linspace(-.97,.97,37))
 for sg in [-1,1]:
  x=np.linspace(c+94,d,34)
  a=b.roof_skin(x,sg)
  b.tube('Gloss',a,14.,8)
  b.tube("Rubber",b.roof_skin(x,sg*.932,4.),8.3,7)
  p=b.roof_skin(np.linspace(c+39,d-25,23),sg*.92,-7.)
  b.sheet('Gloss',np.stack([p,p+[0,-26,14*sg]]),[0,0,sg])
 # Ducktail of the 1988 car. Only the very last edge is visible end-on.
 W=np.linspace(-1,1,53)
 cross=[(b.L-315,941,611),(b.L-242,929,651),(b.L-176,959,686),(b.L-19,947,682),(b.L-3,940,686),(b.L-24,906,676),(b.L-151,886,670),(b.L-254,875,651),(b.L-315,941,611)]
 blade0=np.stack([P(x-104*W**6,y-W**2*22,W*w) for x,y,w in cross])
 b.sheet('Gloss',blade0,[0,1,0],loop=[0])
 for k,sg in [(0,-1),(-1,1)]:
  end=blade0[:,k]
  b.sheet('Gloss',np.stack([end,np.tile(end.mean(0),(len(end),1))]),[0,0,sg])
  b.tube('Gloss',[b.roof_skin(d-87,sg,8),end[0],end[2]],26,9)
 tail=cap(b,False)
 # Impact strip, reverse lamps, reflector band and underbody.
 tail.seam('Shadow',[(-686,741),(686,741)],3.,2.)
 tail.fill('Gloss',rect(0,514,1380,183,15),12.)
 impact(b,False,1476,430,[('Paint',[(136,-50),(62,-47),(27,-38),(14,31),(37,62),(151,63)]),('Gloss',[(26,-8),(9,-14),(6,13),(24,17)])],105)
 plate(b,False,633,38,479)
 for sg in [-1,1]:
  x=491*sg;f=cap(b,False,sg)
  lensband(b,f,486,658,411,142,28.,'Lens','Gloss',15,9)
  f.fill('Amber',rect(604,688,152,55),35.,2.)
  f.fill('Light',rect(348,684,111,57),35.,2.)
  f.seam("Gloss",[(279,650),(693,650)],3.,38)
  for x0 in [411,519]:f.seam('Shadow',[(x0,592),(x0,722)],2.4,39)
  wire(b,False,f.pts(P(493,656),41))
 tail.art('lettering',0,536,1069,72,18)
 tail.art('script',392,790,261,56,23)
 # Three low slats beneath the rear apron.
 blade(b,False,'Paint',[(299,324,.94),(155,250,.87),(110,249,.91),(97,262,.94),(71,389,1.),(153,403)],1392,102)
 valance=Field(b,lambda z,y,d:P(b.L-90.-.23*(339-y)-94.*(z/696.)**4+d,y,z),[1,0,0])
 valance.bar('Well',58,310,947,71,10,29)
 for y in [283,310,337]:valance.bar('Paint',58,y,958,10,4,33)
 silencer(b,[-515],267,49.,b.L-29)
 b.box('Shadow',[b.L-241,302,-436],[321,145,262],38)


def flat_six(b):
 # Conventional Type 930 with the WLS engine option. The Turbo SE
 # slantnose uses very different wings and is not this reconstruction.
 nose=b.nose
 for sg in (-1,1):
  # Upright bucket fades into the swollen front wing.
  t=np.linspace(0,2*pi,54);s=np.linspace(0,1,23)[:,None]
  ctr=P(283,681,sg*604)
  ang=.341
  inn=P(0,0,1)
  h=P(np.sin(ang),np.cos(ang),0.)
  w=P(-np.cos(ang),np.sin(ang),0)
  arc=ctr+(np.sin(t)[:,None]*h+np.cos(t)[:,None]*inn)*135.
  x=lerp(arc[:,0],921.,s)
  zz=sg*(606.+31.*s)+(1.+.08*s)*np.cos(t)*143.
  z=lerp(arc[:,2],zz,soften(s*2.))
  y0=b.hood(x,clamp(z/b.half(x),-.991,.991))
  raw=lerp(arc[:,1],y0,s)
  y=raw+np.sin(t)*35.*np.sin(pi*s)-soften((s-.486)/.514)*13.
  p=P(x,y,z)
  b.sheet('Paint',p,p-P(x,652,sg*605),loop=[1])
  inner=ctr+(arc-ctr)*.812-w*7.
  b.sheet('Paint',np.stack([arc,inner]),[-1,0,0])
  b.tube('Paint',arc,8.,8,True,w)
  roundlamp(b,ctr+w*6,w,121.,True,'Bright')
 crest(b,427,85.)
 # The narrow black smile over the aluminium impact bar.
 r=np.linspace(-1,1,48)
 x=nose+7+24*r*r
 b.tube('Shadow',b.top(x,r*.717,6.),6.6,6)
 hood0=b.top(nose,np.linspace(-.986,.986,59))
 n=P(89+130*r**4,512-np.abs(r)*5,733*r)
 bridge=P(84+146*np.abs(hood0[:,2]/685)**3,518,hood0[:,2]*1.051)
 b.sheet('Paint',np.stack([bridge,hood0]),[0,1,0])
 b.tube('Gloss',bridge,11.,8)
 impact(b,True,1524.,405,[
 ('Paint',[(277,-96,.946),(110,-92,.979),(39,-80),(26,-62),(27,52),(30,69),(57,81),(251,92,.963)]),
 ('Gloss',[(43,-37),(8,-31),(2,-19),(2,22),(7,30),(43,33)]),
 ('Paint',[(273,-231,.884),(114,-228,.916),(90,-217,.93),(115,-103,.951),(125,-74,.956),(269,-64,.927)]),
 ('Gloss',[(337,-232,.943),(178,-229,.964),(78,-228,.96),(76,-205,.965),(112,-181,.951),(331,-174,.951)])],186.)
 # The positions are on the curved bumper arc, separate from the bonnet.
 def projected(z,y,offset=0):
  q=abs(z)/762.
  return P(135+186*(.24*q*q+.39*q**6+.37*q**14)-offset,y,z)
 f=Field(b,projected,[-1,0,0])
 for sg in (-1,1):
  f.plaque('Amber',rect(576*sg,402,164,45,7),132,4,3,'Gloss')
  f.plaque('Gloss',rect(472*sg,263,184,87,6),38.,1,3.4,'Gloss')
  # Optional hidden oil cooler. Leave the standard valance in place
  # and turn both fog lamp positions into air intakes.
  f.plaque('Well',rect(472*sg,263,160,71,5),44.,1.,3.,'Shadow')
  for k in range(5):
   f.seam('Gunmetal',[(389*sg,236+13.5*k),(551*sg,236+13.5*k)],2.1,49.,11,5)
  for k in range(7):
   f.seam('Steel',[((411+20*k)*sg,234),((411+20*k)*sg,289)],1.1,47.,18,4)
  b.box('Steel',P(353.,264.,sg*473.),[81,104,219],7)
  # Flexible bumper bellows and end caps.
  for isfront in [True,False]:
   X=171 if isfront else b.L-178
   for i in range(8):
    x=X+(1 if isfront else -1)*i*19.
    z=(722+i*7 if isfront else 756+i*6)*sg
    b.box('Gloss',P(x,408 if isfront else 476,z),[25,161,48],7,rot(1,-sg*(.27 if isfront else -.31)))
 platebody=rect(0,269,522,119,7)
 f.plaque('Gloss',platebody,62.,1,4.1,'Gloss')
 f.art('front',0,269,515,107,65.)
 impact(b,False,1636.,442.,[
 ('Paint',[(284,-99,.932),(88,-94,.97),(44,-75),(40,73),(80,91),(257,85,.937)]),
 ('Gloss',[(109,-27),(34,-27),(19,-15),(19,25),(26,32),(63,32)]),
 ('Paint',[(281,-146,.884),(122,-142,.904),(88,-87,.946),(202,-67,.942)])],152.)
 T=cap(b,False)
 T.plaque('Lens',rect(0,614,1491,119,7),17.,4.1,6.5,'Gloss')
 T.art('lettering',0,613,833,78,26)
 for sg in (-1,1):
  q=cap(b,False,sg)
  x=lensband(b,q,584,620,318,105,28,'Lens','Gloss',13)
  lensband(b,q,684,620,115,97,36,'Amber','Gunmetal',7)
  lensband(b,q,473,620,69,91,36,'Light','Gloss',5)
  wire(b,False,x,.109*sg)
  z=388*sg
  b.box('Gloss',P(b.L-74,444,z),[147,208,128],26,cuts=2)
  b.box('Shadow',P(b.L-12,433,z),[22,148,104],9,cuts=2)
  b.box('Light',P(b.L-51,482,z-sg*63),[66,63,9],2)
 plate(b,False,452,112.,498)
 b.box('Shadow',[b.L-207,303,0],[291,125,1110],34)
 # 330 PS WLS equipment routes two staggered metal tips to each side.
 for sg in (-1.,1.):
  b.box('Well',P(b.L-148,283,sg*589.),[128,119,206],36,cuts=2)
  for x,z in [(35.,535.),(52.,627.)]:
   silencer(b,[sg*z],263.,39.1,b.L-x,-.043,'Bright')
 tea_tray(b)

def tea_tray(b):
 # Engine lid, intercooler screen and moulded black rim with upturned
 # tips. The late Turbo wing is deliberately not the earlier whale tail.
 start=b.L-868;end=b.L-8
 for y,z in [(889,601)]:
  q=np.linspace(-1.,1.,53)
  front=P(start+62*q*q,887-33*q*q,q*z)
  back=P(end-97*q**4,y-33*q*q,q*z)
  bottom=P(b.L-266-24*q*q,649-13*q*q,q*494)
  low=P(start-19+68*q*q,816-30*q*q,q*572)
  if y>860:
   b.sheet('Paint',np.stack([front,back]),[0,1,0])
   b.sheet('Paint',np.stack([low,bottom,back]),[1,0,0])
   b.sheet('Paint',np.stack([front,low]),[-1,0,0])
   for k,sg in [(0,-1),(-1,1)]:
    b.sheet('Paint',np.array([[front[k],back[k]],[low[k],bottom[k]]]),[0,0,sg])
   break
 # Vent slots align to the rear screen in plan.
 b.box('Gloss',[(start+end)*.5-79,884,0],[548,46,1031],21,cuts=2)
 for i in range(16):
  x=start+97+i*32.5
  b.box('Steel',[x,916,0],[16.,27,989],5,rot(2,-.27))
  b.box('Gloss',[x+4,929,0],[17.,8.,989],2.7)
 for z in [-342,0,342]:b.box('Gloss',[start+337,921,z],[538,28,14],6)
 # Raised rubber outer wall. The flat sides terminate in radiused tips.
 path=open_cv([(start+60,-539),(start+146,-617),(end-168,-660),(end-25,-574),(end-7,-308),(end-7,297),(end-25,574),(end-168,660),(start+146,617),(start+60,539)],76.)
 path=refine(path,22.)
 x,w=path.T
 v=unit(np.gradient(path,axis=0))
 norm=P(v[:,1],0,-v[:,0])
 t=soften((x-start)/579.)
 y=859.+92.*t+31.*np.sin(np.pi*t)+18*(w/655.)**4
 crown=P(x,y,w)
 base=P(x-41,853.-22.*(w/655.)**2,w*(.947+.043*t))
 curve=[base-18.*norm,base+23.*norm,crown+27.*norm-P(0,18,0),crown+19*norm,crown-17*norm,crown-28*norm-P(0,14,0),base-18.*norm]
 b.sheet('Rubber',np.stack(curve),[0,1,0],loop=[0])
 cap(b,False).art('script',0,731,278,69,21)

