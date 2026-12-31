"""VH-era and current front mid-engine Vantage coupes."""
from newport import grille_from_template
from optics import *
from transfer import plate,crest
def tail_wrap(b,sg):
 # Unwrap a light round the rear quarter. The inboard portion follows
 # the modelled rear face and the outer return lies on the wing.
 def project(z,y,d):
  z,y,d=np.broadcast_arrays(z,y,d)
  a=b.half(b.tail)*.90
  t=soften((z-a+24.)/147.)
  p=b.end(False,np.minimum(z,a+53)*sg,y,d)
  x=np.minimum(b.tail-9.,b.tail-61.-(np.maximum(a,z)-a)*1.22)
  q=b.wall(x,y,sg,d*.306)
  return lerp(p,q,t[...,None])+P(t*(1-t)*44.,0,sg*t*(1-t)*33.)
 return Field(b,project,[1,0,.45*sg])
def roundprojector(m,x,z,W,H,light=True,r=22):
 outer=squircle(x,z,W,H,33)
 m.plaque('Steel',outer,r,2.,4.1,'Bright')
 m.fill("Gloss",squircle(x,z,W*.86,H*.86),r+4.,2.)
 inner=squircle(x,z,W*.668,H*.675)
 m.plaque('Lamp' if light else 'Light',inner,r+7.,8.,3.1,'Bright')
 m.fill('Clear',outer,r+9.,17.)
def lamps(b,modern=False):
 for side in (-1,1):
  m=hood(b,side)
  if modern:
   outer=[(89,556),(135,533),(359,573),(551,741),(513,806),(356,828),(133,779),(92,729)]
   outer=smooth_loop(outer,7,True,54)
   m.plaque('Gloss',outer,7.,3.,4.,'Gunmetal')
   m.seam('Light',[(102,586),(105,659),(129,728),(170,761)],5.7,15)
   for k in range(3):
    x=313+31.*k;z=628+55*k
    shape=rect(x,z,70,43,8)
    m.plaque('Steel',shape,17.,5.,4.,'Light')
    m.plaque('Lamp',rect(x,z,51,32,5),24.,3.,3.5,'Bright')
    m.fill('Gloss',rect(x-9,z,27,19,5),27.,2.)
   q=open_cv([(156,566),(191,643),(244,712),(296,784)],63.)
   m.seam('Lamp',q,10.,24,11,7)
   m.seam('Lamp',q+[13,-2],6.,24,14,6)
   m.fill('Clear',outer,16.,27.,7)
   wire(b,True,m.pts(P(288.,683.),39.),.12*side)
  else:
   outer=smooth_loop([(72,476),(113,445),(248,520),(429,733),(412,791),(302,802),(123,725),(76,585)],8,True)
   # Limit each shoulder to the measured section width.
   outer[:,1]=np.minimum(outer[:,1],.965*b.half(outer[:,0]))
   m.plaque('Shadow',outer,5.,4.,3.1,'Bright',9)
   roundprojector(m,157,572,118,141,True,19)
   roundprojector(m,223,703,118,123,False,19)
   m.seam('Bead',open_cv([(89,512),(122,632),(214,732),(291,773)],34),6.3,24,12,6)
   for t in np.linspace(.08,.92,10):m.fill('Light',squircle(76+28*t,511+t*79,9,7,8),21.)
   m.fill('Clear',outer,16.,29.,8)
   wire(b,True,m.pts(P(159.,572.),51.),.14*side)
def vh(b):
 lamps(b)
 # Recessed grille has twelve vertical dividers behind seven bright bars.
 # Give it a gently curved surface continuous with the front wings.
 def project(z,y,d):
  n=np.abs(z)/645
  return P(54+52*n**2+32*n**6+np.square((y-368.)/183.)*11.-d,y,z)
 front=Field(b,project,[-1,0,0])
 p=[(-555,360),(-549,473),(-429,502),(-357,571),(0,583),(357,571),(429,502),(549,473),(555,360),(452,348),(-452,348)]
 # Blend the lower part of the grille into a projecting body-coloured chin.
 z=np.linspace(-1,1,71)
 ytop=620.-118*soften((abs(z)-.50)/.38)
 rim=project(z*673,ytop,0)
 p1=project(z*683,189.+36*z**4,-9.)
 bonnet=b.top(207+51*z**6,z*.848)
 bottom=b.end(True,z*653,b.rock(b.nose),-60)
 fac=np.stack([p1,project(z*673,324,0),rim])
 b.sheet('Paint',fac,[-1,0,0])
 b.sheet('Paint',np.stack([rim,lerp(rim,bonnet,.5)+[0,8.,0],bonnet]),[0,1,0])
 b.sheet('Paint',np.stack([p1,bottom]),[0,-1,0])
 grille_from_template(front,p,38.,'Gunmetal',7,12,'Alloy','Well',3.3,32)
 lower=[(-475,294),(-427,213),(-174,205),(349,205),(421,218),(463,294)]
 front.plaque('Well',cv(lower,19.),19,0,4.1,'Shadow')
 for i in np.linspace(-380,380,11):
  front.seam('Shadow',[(i,211),(i,291)],2.9,24.,17,4)
 front.plaque('Gloss',rect(0,378,518,111,8),57.,0.,4.,'Gloss')
 front.art('front',0,378,506,105,61)
 crest(b,299,192)
 blade(b,True,'Shadow',[(221,169,.94),(86,171),(65,186),(117,209),(224,213)],1576,175)
 for sg in [-1,1]:
  side=flank(b,sg);s=np.linspace(152,b.fa-b.arch[0]-15,18)
  side.seam('Shadow',np.c_[s,np.full(len(s),486)],2.,1.)
  # Tiny running light at the side of the nose.
  side.fill('Amber',rect(318,501,94,19,8),3,4)
  # The factory lamp is U-shaped round a silver reverse strip.
  R=tail_wrap(b,sg)
  upper=728
  edge=smooth_loop([(374,611),(551,619),(849,653),(994,677),(1051,724),(998,781),(809,774),(433,746)],6,True,37.)
  R.plaque('Lens',edge,12.,5.,3.7,'Gloss',8)
  line=smooth_loop([(408,664),(539,671),(769,688),(958,713),(937,739),(733,735),(425,712)],5,True,17.)
  R.plaque('Light',line,19.,4.,2.6,'Steel')
  R.seam('Lens',[(389,638),(646,649),(863,685),(963,704)],6.,22.,23,6)
  for k in np.linspace(463,914,15):
   R.seam('Red glass',[(k,630+(k-463)*.096),(k,644+(k-463)*.095)],2.2,25.,21,4)
  wire(b,False,R.pts(P(678,727),36.),.12*sg)
  R.seam('Shadow',[(374,599),(640,609),(941,623),(1243,633)],2.1,2.)
  r=cap(b,False,sg)
  lensband(b,r,639,454,188,37,11.,'Lens','Shadow',0,12)
  r.plaque('Shadow',squircle(682,321,174,143,33,.72),11,0,5,'Gloss')
  silencer(b,[sg*680],317,54,b.L-74)
 tail=cap(b,False)
 # Small integrated lip and the trapezoidal undertray.
 blade(b,False,'Paint',[(173,843,.91),(84,881,.947),(67,902),(48,900),(43,884),(87,849)],1390,107,-32)
 blade(b,False,'Gloss',[(231,184,.78),(111,209,.8),(59,283,.866),(61,319,.992),(105,349)],1641,121,16)
 for d in (-1,1):
  for x in [369.,497.]:b.box('Gloss',[b.L-159,237,x*d],[257,64,11],3)
 b.box('Well',[b.L-232,312,0],[267,83,1431],26,cuts=2)
 plate(b,False,473,29,472)
 tail.art('crest',0,741,238,155,15)
 tail.art('script',286,622,229,44,26)


def am6(b):
 # Larger 2024-on standard grille and the widened side intakes.
 # The Vantage S's bonnet stack and high wing are omitted.
 lamps(b,True)
 def map0(z,y,d):
  n=abs(z)/874.
  x=34.+88*n**2+133*n**8+18*((y-303.)/244.)**2
  return P(x-d,y,z)
 f=Field(b,map0,[-1,0,0])
 u=np.linspace(-1,1,89)[None,:];v=np.linspace(0.,1.,16)[:,None]
 y=lerp(171+39*u**6,618.-84*u**4,v)
 z=u*(889.-84.*v**4)
 g=map0(z,y,0)
 b.sheet('Paint',g,[-1,0,0])
 rear=b.top(124+212*u**4,.899*u)
 b.sheet('Paint',np.concatenate([g[-1:],rear]),[0,1,0])
 for k,sg in [(0,-1),(-1,1)]:
  side=b.wall(394,np.maximum(b.rock(394),y[:,k]),sg)
  b.sheet('Paint',np.stack([g[:,k],(g[:,k]+side)*.5+[0,0,sg*21],side]),[0,0,sg])
 form=[(-728,264),(-698,365),(-602,404),(-503,444),(-403,528),(-359,539),(0.,553),(359,539),(403,528),(503,444),(602,404),(698,365),(728,264),(524,222),(161,199),(148,179),(-148,179),(-161,199),(-524,222)]
 grille_from_template(f,form,19,'Gloss',6,13,'Gunmetal','Well',4.,42)
 f.seam('Lime',open_cv([(-727,261),(-464,217),(-158,202),(-142,178),(142,178),(158,202),(464,217),(727,261)],14),3.8,27,23)
 blade(b,True,'Gloss',[(248,143,.966),(17,143),(2,149),(2,158),(63,181),(174,192)],1793,332,32)
 u=np.linspace(-1,1,64)
 b.tube('Lime',P(4+332*(.24*u**2+.39*u**6+.37*u**14),157.+32*u**4,u*894),3.5,7)
 crest(b,239,187)
 for sg in [-1,1]:
  curve=cv([(594,483),(801,516),(856,485),(814,273),(787,245),(723,379),(677,431)],26)
  curve[:,0]*=sg
  f.plaque('Gloss',curve,11,2,4.,'Shadow')
  f.seam('Gunmetal',[(769*sg,305),(785*sg,454),(725*sg,492)],6.,15)
  c=hood(b,sg)
  slot=cv([(841,283),(1102,239),(1372,191),(1285,252),(945,319)],19)
  c.plaque('Shadow',slot,4.,1.,2.,'Gloss')
  for j in range(7):
   x=927.+j*48.;z=293.-j*6.4
   c.seam('Gunmetal',[(x,z-37),(x+15,z+3)],4,8.)
  # A narrow return behind the front arch wraps into the side blade.
  s=flank(b,sg)
  s.seam('Gloss',open_cv([(b.fa+454,684),(b.fa+486,599),(b.fa+584,560),(b.fa+748,558)],27),8.8,11.,17)
  s.art('mark',b.fa+608,737,61,26,22)
 # Rear bumper and the black scalloped diffuser.
 t=cap(b,False)
 def map1(z,y,d):
  u=abs(z)/879.
  x=b.L-87.-155*u**4-43*(1.-soften((y-197.)/177.))+d
  return P(x,y,z)
 apron=Field(b,map1,[1,0,0])
 u=np.linspace(-1.,1.,74)[None,:];v=np.linspace(0,1,13)[:,None]
 y=lerp(169+57*u*u,542-63*abs(u)**5,v)
 z=u*(837+73*v)
 g=map1(z,y,55.)
 b.sheet('Gloss',g,[1,0,0])
 tr=cap(b,False)
 tr.art('lettering',0,741,546,53,23.)
 tr.art('crest',0,863,194,110,40.)
 # A continuous light pipe with stepped returns toward the quarters.
 yy=np.linspace(-1,1,49)
 xhead=b.end(False,yy*533,878-27*yy**4,14)
 b.tube('Shadow',xhead,24,9)
 b.tube('Lens',xhead+P(15,5,0),11,9)
 for sg in [-1.,1.]:
  tail=tail_wrap(b,sg)
  shape=cv([(363,893),(543,861),(679,779),(934,778),(1091,804),(961,723),(732,710),(650,728),(529,823),(354,847)],23.)
  edge=open_cv([(418,873),(546,841),(665,762),(901,761),(1037,777)],59)
  tail.plaque('Gloss',shape,17.,0.,3.,'Gloss')
  tail.seam('Lens',edge,11.6,32.,14,9)
  tail.seam('Lens',[(681,736),(835,736),(919,746)],4.7,31.)
  wire(b,False,tail.pts(P(684,762),31.),sg*.192)
  tail.seam('Shadow',[(631,595),(910,587),(1209,606)],2.,2.)
  # Deep metal rims surround four dark tailpipes. There is no cosmetic flame.
  tail.plaque('Gloss',cv([(686,559),(759,636),(978,674),(1104,706),(1023,658),(805,585),(698,456)],25),12.,1.,3.,'Gloss')
  base=cv([(390,346),(452,427),(791,463),(827,349),(706,272),(484,259)],34)
  base[:,0]*=sg
  apron.plaque('Well',base,75.,0.,12.,'Gunmetal')
  aperture=open_cv([(427,348),(545,300),(717,304),(814,341)],18)
  aperture[:,0]*=sg;apron.seam('Lime',aperture,4.1,88.,18)
  ref=rect(sg*690,466,186,39,16)
  apron.plaque('Lens',ref,83.,2.4,3.8,'Gloss')
  for offset in [532,653]:
   at=map1(sg*offset,351,91)
   silencer(b,[sg*offset],351,53.4,at[0],0.,'Gunmetal')
  # Small aero fences run fore and aft under the valance.
  for w in (171,356,456):
   b.box('Gloss',P(b.L-258,224,sg*w),[409,137,18],6,rot(2,.096))
 blade(b,False,'Shadow',[(433,141,.79),(127,163),(67,201),(178,246)],1272,156,32)
 apron.plaque('Gloss',rect(0,445,491,117,8),85,1,2,'Steel')
 apron.art('back',0,445,468,98,89)
 t.art('script',0,574,282,41,28.)
 # Low moulded deck lip.
 blade(b,False,'Paint',[(151,918,.922),(66,946,.963),(46,943),(46,914),(137,887)],1462,123,-39)

