"""VH-era and current front mid-engine Vantage coupes."""
from optics import *
from transfer import plate,crest
def vh(b):
 from housings import cooler,seamtop,numberplate,eyebrow
 p=b.press[0];f=p.field
 half=[(0.,592.),(172.,591.),(289.,589.),(329.,579.),(355.,553.),(381.,523.),(415.,503.),(465.,486.),(529.,473.),(545.,456.),
       (545.,426.),(532.,392.),(515.,376.),(484.,367.),(379.,361.),(0.,361.)]
 loop=cv(half+[(-x,y)for x,y in half[-2:0:-1]],24.)
 # Seven horizontal steel louvres in the original 4.3 grille profile.
 cooler(p,loop,69.,np.linspace(382.,565.,7),13,'Steel','Shadow',8.,'Gunmetal',3.1,3.)
 # Lower opening curves up at the corners. The vertical dividers
 # recede behind the fine horizontal screen.
 cut=cv([(-476.,289.),(-448.,225.),(-402.,211.),(-249.,208.),(214.,208.),(402.,211.),(448.,225.),(476.,289.),(431.,306.),(-435.,306.)],22.)
 cooler(p,cut,82.,8,15,'Shadow','Paint',17.,'Gloss',1.53,4.7,'lower intake')
 # The plate mount spans the bottom edge of the grille.
 f.fill('Gloss',rect(0.,386.,540.,131.,11),29.,0.,6,36.,21.)
 numberplate(p,0.,389.,526.,124.,34.,True)
 f.art('crest',0.,707.,187.,119.,3.1,21)
 # Chin edge seen from below.
 f.seam('Rubber',[(-821.,148.),(0.,150.),(821.,148.)],3.1,1.,12.,6)
 for sg in [-1,1]:
  m=p.side(sg)
  perimeter=[(426.,605.),(449.,588.),(507.,582.),(641.,595.),(747.,619.),(803.,668.),(840.,733.),(848.,786.),
             (839.,827.),(806.,847.),(745.,840.),(649.,803.),(553.,742.),(487.,684.),(441.,639.)]
  cap=cv(perimeter,30)
  p.pocket(cap,131.,sg,'Steel','Well',.89,[-1,.11,0.],'sealed headlamp housing')
  eyebrow(b,m,cap,2.49,2.7,'Bright')
  # Aluminium inner shroud, a clear magnifying lens for dip and
  # a bright secondary high beam inside the swept cover.
  inside=(cap-[665,701])*.909+[665,701]
  m.fill('Gunmetal',inside,-61.,-22.,9,0.,10.)
  for idx,(s,h,r,d,active) in enumerate([(657.,698.,58.,22.,True),(764.,760.,52.,24.,False)]):
   n=unit(P(-1.,.277,.16*sg));center=m.pts(P(s,h))
   origin=center+n*(-d)+[0,-11.,0]
   b.lathe('Bright',origin,n,[(-81,r*.62),(-57,r*1.06),(-31,r*1.125),(-8,r*1.12),(4.,r*1.05)],36)
   roundlamp(b,origin,n,r,True if active else 'Full beam','Bright',True,not active,mount=active)
   if active:
    b.lathe('Clear',origin,n,[(8.,r*.81),(14.,r*.73),(19.,r*.55),(23.,r*.31),(24.,.003)],33)
  # Running lights tucked against the lower chromatized rail.
  path=open_cv([(452,611),(499,598),(619,611),(700,626),(759,655),(807,708)],46)
  m.seam('Bright',path,7.,-5.,9.,7)
  m.seam('Position',path+[0.,6.4],3.32,-.15,8.,7)
  for x in np.linspace(479.,574.,9):
   y=601.+.092*(x-485.)
   u=m.pts(P(x,y),.5)
   b.ball('Position',u,[7.,6.,7.],7,4)
  m.fill('Clear',cap,3.1,16.,12,0.,10.)
  seamtop(b,0,327.,577.,sg,b.wind[0]+5.,.64)
  m.seam('Shadow',[(541.,466.),(774.,471.),(974.,481.),(p.max,492.)],1.45,1.15)
  end=p.offset(sg*p.max,492.)
  x=np.linspace(p.join,b.fa-b.arch[0]+24.,15)
  b.tube('Shadow',b.wall(x,end[1],sg,1.3),1.43,5)
  # Flush tow eye cover on the right. The 4.3 has no chrome splitter.
  if sg==1:m.seam('Shadow',squircle(684,383,68,64,22,.88),1.09,1.64)
 vh_rear(b)
def vh_rear(b):
 from housings import cooler,outlet,numberplate
 p=b.press[1];f=p.field
 # Narrow high brake light under the turned lip of the hatch.
 chamber(b,f,'Brake',0.,909.,226.,18.,3.,8.,11,'Gloss')
 f.art('crest',0.,794.,145.,88.,3.8,18)
 f.art('script',240.,735.,139.,45.,5.2,19)
 p0=p.offset(0.,873.,2.4)
 b.rod('Bright',p0,p0+P(5,0,0),7.3,13)
 b.rod('Steel',p0+P(5,0,0),p0+P(7,0,0),4.1,9)
 # A body-coloured centre tongue comes almost to the outer return,
 # with upper brake cells and lower indicator and reverse chambers.
 for sg in (-1.,1.):
  m=p.side(sg)
  outline=cv([(334,711),(440,709),(596,710),(734,719),(852,734),(921,746),(958,767),(974,811),(968,840),(934,859),
              (742,869),(414,884),(379,885)],20.)
  p.pocket(outline,37.,sg,'Gloss','Oxblood',.946,label='tail lamp')
  m.fill('Oxblood',outline,-4.,-.69,10,0.,12.)
  m.seam('Gloss',outline,2.31,1.,11.)
  # Closely spaced upper cells run at a small angle to the lower row.
  # Keep the white reversing optics behind a clear central pane.
  for upper in (0,1):
   for j,x in enumerate(np.linspace(387.,844.,32)):
    y=(858.-(x-378.)*.083 if upper else 731.+(x-387.)*.026)
    h=13.1 if j<27 else 10.8
    material='Brake' if upper else 'Reverse' if j<9 else 'Rear guides'
    m.seam(material,[(x-1.6,y-h),(x,y),(x+1.6,y+h)],3.95 if upper else 3.27,.47,7.,6)
    if j in [8,16,23,28]:m.seam('Oxblood',[(x-6,y-h),(x-6,y+h)],1.43,1.2)
  # Two narrow bands of reflector plates on the turned corner.
  for j in range(6):
   x=854.+13.8*j
   y=758.+3.4*j
   # Individually scalloped reflector cells below the fluted upper return.
   for k in range(5):
    u=x+2.45*k
    v=y+13.8*k
    m.seam('Rear guides' if j in (1,3,4) else 'Oxblood',[(u-3.63,v-1.54),(u,v+2.),(u+3.63,v+1.54)],2.72,.42,5.,5)
  m.seam('Rear guides',open_cv([(389.,843.),(655.,819.),(813.,807.),(852.,797.),(859.,773.),(828.,757.),(604.,747.),(524.,747.)],21.),
         3.42,.16,13.,7)
  m.fill('Garnet cover',outline,2.,4.7,9,0.,12.)
  m.fill('Garnet cover',squircle(448.,726.,133.,31.,39,.5,.024),6.6,.9,4)
  stripe=cv([(345,756),(365,831),(640,812),(779,801),(820,793),(824,782),(815,767),(788,761),(636,756)],10.)
  m.fill('Paint',stripe,10.,1.,11,10.,11.)
  m.seam('Shadow',stripe,1.33,11.,11.)
  wire(b,False,m.pts(P(584.,842.),9.),.083*sg)
  # Hatch cut, rear-wing cap and the bumper break below the light.
  m.seam('Shadow',open_cv([(0,705),(246,704),(334,709),(379,885),(556,871),(563,917),(552,980),(518,1077),(492,1159)],21.),1.73,1.7,11.)
  m.seam('Shadow',open_cv([(925.,745.),(960.,708.),(1014.,690.),(1122.,690.)],16),1.57,1.51,11.)
  height=p.offset(sg*p.max,690.)[1]
  x=np.linspace(p.join,b.ra+b.arch[1]-45.,19)
  b.tube('Shadow',b.wall(x,height,sg,1.4),1.45,5)
  # Reflector tapers to a narrow rounded tip at the outside.
  refl=cv([(477.,537.),(567.,534.),(594.,528.),(621.,513.),(627.,497.),(495.,494.)],7.)
  m.fill('Reflector',refl,1.31,2.,5)
  m.fill('Garnet cover',refl,3.5,2.,6)
  m.seam('Gloss',refl,1.35,2.1,9.)
  circle=squircle(671.,549.,26.,24.,16)
  m.seam('Shadow',circle,.71,1.)
  # Polished oval cut, no fin or exposed cylindrical tip.
  outlet(p,616.,309.,145.,111.,sg,'Bright',111.,-.033)
 # Central lower opening has a rolled silver surround and two stays.
 aperture=cv([(-541.,222.),(-481.,309.),(-431.,323.),(-302.,326.),(302.,326.),(431.,323.),(481.,309.),(541.,222.),(366.,224.),(0.,226.),(-366.,224.)],26.)
 cooler(p,aperture,84.,6,33,'Well','Rubber',24.,'Well',.98,2.65,'valance grille')
 f.seam('Bright',open_cv([(-537.,219.),(-446.,219.),(0.,220.),(446.,219.),(537.,219.)],24),3.08,4.,13.)
 for x in [-333.,333.]:f.bar('Gloss',x,274.,15.,88.,4.,.5)
 # Recess the plate between the two small red reflectors.
 outline=cv([(-334.,521.),(334.,521.),(314.,389.),(250.,355.),(-250.,355.),(-314.,389.)],18.)
 p.pocket(outline,27.,1,'Paint','Paint',.91,label='rear plate')
 numberplate(p,0.,438.,519.,114.,-9.,False,'Steel')

def led_module(p,sg):
 # The upper signature is a shallow bar below three separate angular LED
 # chips. A pair of projector lenses sits in shadow on the row beneath.
 from housings import eyebrow
 b=p.b;m=p.side(sg)
 shell=cv([(561.,618.),(579.,604.),(658.,602.),(742.,607.),(821.,640.),(872.,681.),(896.,748.),(889.,825.),(855.,884.),
            (824.,924.),(801.,941.),(770.,937.),(695.,881.),(627.,814.),(583.,756.),(561.,700.)],25.)
 p.pocket(shell,78.,sg,'Gloss','Well',.912,[-1,.33,sg*.155],'three LED headlight')
 eyebrow(b,m,shell,1.8,1.76,'Gloss')
 # The inner charcoal surface carries fine vertical flutes at the top.
 inside=(shell-[737.,774.])*.962+[737.,774.]
 m.fill('Gloss',inside,-8.,-11.,9,0.,16.)
 for s in np.linspace(660,852,27):
  stop=min(907.,838.+(s-664.)*.742,870.-.82*(s-829.))
  m.seam('Gunmetal',[(s,796.+.128*(s-659.)),(s-7.,stop)],1.64,-6.,12.,5)
 for j,(s,h) in enumerate([(650.,684.),(778.,699.)]):
  c=squircle(s,h,85.,64.,33,.78,.115)
  m.fill('Well',c,-3.,.2,5,3.,8.)
  m.seam('Gunmetal',c,2.1,-.4,11.)
  t=squircle(s+2.,h,63.,48.,34,.54,.116)
  m.fill('Gunmetal',t,-1.,.7,5,1.,7.)
  iris=squircle(s+2.,h,55.,40.,32,.53,.112)
  m.fill('Lamp' if j else 'Full beam',iris,.38,1.23,5,.25,5.4)
  m.fill('Projector glass',t,2.,11.2,7,.0,6.)
  m.seam('Gloss',t,2.1,.6,9.)
  m.seam('Steel',[(s-13.,h+2.),(s-5.,h+6.),(s+8.,h+3.)],1.14,11.,6.)
 # Three double-row reflector chips, including alternating dark gaps.
 for j in range(3):
  x=660.+78.*j
  y=798.+16.*j
  v=cv([(x-38.,y-31.),(x-31.,y+26.),(x+28.,y+37.),(x+33.,y-21.)],6.3)
  m.fill('Steel',v,.7,1.,6,4.,11.)
  m.seam('Bright',v,2.1,2.8,7.)
  # All three upper signatures are illuminated together on Aston Martin's
  # photographic close-up. The lower optics carry the two beam modes.
  for h in [-21.,1.,24.]:
   m.seam('Daylight',[(x-25.,y+h-4.),(x+21.,y+h+4.)],5.7,3.9,9.,6)
  for w in (-1,1):
   m.seam('Daylight',[(x+w*23.,y-23.+w*5.),(x+w*28.,y+24.+w*4.)],3.91,3.6,9.)
 # Continuous light rail with a curved return at its outer end.
 rail=open_cv([(577.,741.),(599.,740.),(829.,779.),(857.,793.),(863.,802.)],13.)
 m.seam('Light',rail,13.,-.74,8.,9)
 m.seam('Daylight',rail,9.11,5.1,8.,9)
 # Diamond prisms below the dark projectors. Build a staggered set of
 # four-sided facets and clip the rolled ends with a narrow metal rim.
 from scipy.interpolate import PchipInterpolator
 xs=[581.,607.,682.,761.,814.,849.,862.]
 mid=PchipInterpolator(xs,[657.,633.,633.,644.,665.,687.,702.])
 t=np.linspace(581.,862.,75)
 width=12.1-3.*np.abs((t-720.)/142.)**4
 shade=np.c_[t,mid(t)]
 m.seam('Bead',shade,11.35,1.46,6.,9)
 for sign in (-1.,1.):
  m.seam('Steel',np.c_[t,mid(t)+width*sign],1.54,11.9,7.,6)
 m.seam('Gloss',np.c_[t,mid(t)-width-4.],2.81,8.5,8.,5)
 row,col=np.indices((4,41))
 x=588.+col.ravel()*6.53+3.21*(row.ravel()%2)
 z=(row.ravel()-1.5)*5.02
 xx=x[:,None]+np.array([-3.16,0,3.16,0,0])
 hh=mid(xx)+z[:,None]+np.array([0,4.69,0,-4.69,.55])
 grid=m.pts(np.stack([xx,hh],axis=-1),np.broadcast_to([12.91,12.91,12.91,12.91,15.47],xx.shape))
 # Duplicate ridge vertices so reflected light changes sharply at each facet.
 sides=grid[:,np.array([[0,1,4],[1,2,4],[2,3,4],[3,0,4]])].reshape(-1,3,3)
 normal=unit(np.cross(sides[:,1]-sides[:,0],sides[:,2]-sides[:,0]))
 if np.mean(normal[:,0])>0:normal=-normal;sides=sides[:,::-1]
 b.add('Steel',sides,np.repeat(normal,3,axis=0),np.arange(len(sides)*3).reshape(-1,3))
 m.fill('Projector glass',shell,2.9,23.,12,0.,12.)
 wire(b,True,m.pts(P(815.,829.),10.),.127*sg)
def am6(b):
 from housings import cooler,seamtop
 p=b.press[0];f=p.field
 half=[(0.,541.),(272.,539.),(349.,532.),(383.,514.),(413.,483.),(467.,463.),(605.,433.),(692.,409.),(727.,382.),
       (743.,336.),(751.,278.),(743.,262.),(688.,242.),(492.,218.),(244.,204.),(137.,201.),(109.,184.),(0.,182.)]
 outline=cv(half+[(-x,y)for x,y in half[-2:0:-1]],22.)
 # Dark grille and satin front lip. Every vane is clipped to the local
 # outline and follows the slight crown across the grille surface.
 cooler(p,outline,104.,[229.,284.,341.,397.,451.,506.],13,'Gunmetal','Gloss',9.,'Steel',3.47,3.7)
 f.seam('Paint',outline,5.1,-4.92,15.,7)
 # Central radar plinth and paired sensors in the transverse slats.
 f.fill('Gloss',rect(0.,235.,211.,93.,6.),2.,.7,7,6.,13.)
 f.seam('Shadow',rect(0.,235.,209.,92.,5.),4.,1.,11.)
 f.art('crest',0.,624.,220.,148.,8.,24)
 # Separated lower splitter with turned-up outer corners. The standard
 # green specification uses exposed carbon around the edge.
 t=np.linspace(-1.,1.,129);q=abs(t)
 outer=P(4.+93.*q*q+117.*q**5+146.*q**15,141.+24.*q**5,899.*t)
 mid=p.sample(t*p.max,157.)
 lip=np.stack([mid+[7,-1,0],outer+[12.,6.,0],outer+[2.,4.,0],outer,outer+[4.,-7.,0],outer+[18.,-11.,0],mid+[59,-17,0]])
 b.sheet('Gloss',lip,[-.7,1,0])
 b.tube('Gunmetal',outer+[2.,1.,0],2.3,6)
 for sg in [-1.,1.]:
  m=p.side(sg)
  led_module(p,sg)
  # Recess shaped like a narrow inverted blade on the shoulder.
  intake=cv([(776.,489.),(821.,483.),(845.,452.),(913.,299.),(973.,237.),(1013.,246.),(1027.,305.),
             (1019.,462.),(1002.,488.),(974.,507.),(927.,519.),(789.,515.),(687.,511.)],21.)
  p.pocket(intake,95.,sg,'Gloss','Well',.81,[-.653,.014,.75*sg],'front brake duct')
  m.seam('Paint',intake,3.34,2.1,13.)
  # Raised carbon wing separates the upper aperture from the grille.
  m.seam('Paint',open_cv([(717,503),(768,490),(820,475),(848,434)],18),3.5,.15,12.)
  m.seam('Rubber',squircle(775.,406.,25.,23.,18),1.28,1.6)
  m.seam('Shadow',open_cv([(0.,666.),(406.,670.),(492.,651.),(562.,658.)],23.),1.84,1.26,12.)
  m.seam('Shadow',[(885.,698.),(1014.,698.),(p.max,712.)],1.63,1.21,12.)
  seamtop(b,0,799.,942.,sg,b.wind[0]+2.,.841)
  # Upper bonnet ducts sit behind the leading power bulge, one per side.
  hoodfield=hood(b,sg)
  vent=cv([(761.,306.),(855.,270.),(1265.,237.),(1308.,269.),(1172.,312.),(824.,359.)],29.)
  hoodfield.plaque('Gloss',vent,3.4,1.,3.3,'Shadow',8)
  for k in np.linspace(866.,1208.,10):
   z=324.-.137*(k-866.)
   hoodfield.seam('Gunmetal',[(k+3.,z-33.),(k-12.,z+18.)],2.83,7.,18.)
  side=flank(b,sg)
  side.seam('Gloss',open_cv([(b.fa+454,684),(b.fa+486,599),(b.fa+584,560),(b.fa+748,558)],27),8.8,11.,17)
 am6_rear(b)
def am6_rear(b):
 import shapely
 from upper import region
 from housings import outlet,numberplate,marker
 p=b.press[1];f=p.field
 # The centre section is a smoked strip under the integrated lip, with
 # the coloured rear guides starting a little outside the emblem.
 f.seam('Gloss',[(-316.,907.),(316.,907.)],16.1,2.,10.,11)
 f.seam('Steel',[(-312.,905.),(312.,905.)],3.48,15.,11.,6)
 f.art('crest',0.,842.,163.,97.,3.21,21)
 f.art('lettering',0.,738.,516.,43.,4.,28)
 # Recessed centre face with licence plate, lamps and reversing camera.
 hole=cv([(-411.,536.),(-292.,342.),(-184.,336.),(167.,336.),(292.,342.),(411.,536.)],29.)
 p.pocket(hole,31.,wall='Paint',base='Paint',taper=.895,axis=[1.,0.,0.],label='registration panel')
 numberplate(p,0.,437.,522.,122.,-12.,False,'Gloss')
 b.ball('Gloss',p.offset(0.,522.,-8.),[41.,24.,53.],16,9)
 for x in [-175.,175.]:
  b.box('Plate lamp',p.offset(x,521.,-9.),[23.,11.,45.],4.)
 # A lower carbon-fibre span with turned edges around the body colour.
 # The straight centre starts below the plate, then rises over each
 # pair of outlets and sweeps down past the wheelhouse.
 outline=[(0.,321.),(257.,322.),(302.,331.),(348.,364.),(407.,432.),(495.,482.),(702.,527.),
          (791.,530.),(854.,510.),(910.,459.),(1026.,310.),(1077.,232.),(1129.,195.),(1190.,179.)]
 curve=open_cv([(-s,h)for s,h in outline[:0:-1]]+outline,28.)
 shape=shapely.Polygon(np.vstack([curve,[1190,143],[-1190,143]]))
 cut=shape
 for sg in [-1.,1.]:
  for s,h in [(553.,366.),(702.,368.)]:
   cut=cut-shapely.Polygon(squircle(s,h,137.,105.,49,.96,-.013)*[sg,1.])
 region(b,'Gloss',cut,lambda s,h:p.offset(s,h,8.),p.normal,step=22 if b.detail==1 else 15)
 # A second surface follows the upper edge of the diffuser in relief.
 band=refine(curve,11.)
 width=13.+35.*soften((abs(band[:,0])-332.)/331.)
 v=np.linspace(0.,1.,10)[:,None]
 q=band[:,1]-v*width
 d=8.7+np.sin(v*pi)*14.+11.*v
 blade=p.offset(band[:,0],q,d)
 b.sheet('Gloss',blade,[1,0,0])
 b.tube('Gunmetal',blade[0],2.8,6)
 b.tube('Rubber',blade[-1],3.3,6)
 # Diffuser floor tapers in plan and turns under the valance.
 z=np.linspace(-1.,1.,99)
 q=np.array([[112.,260.,872.],[82.,223.,886.],[74.,210.,905.],[85.,185.,907.],[117.,166.,898.],
             [353.,145.,767.],[483.,153.,699.]])
 floor=np.stack([P(b.L-x-156.*z*z-99*z**10,y+21.*z**8,z*w)for x,y,w in q])
 from tubs import tray
 floor=tray(b,floor,1)
 b.sheet('Gloss',floor,[1,-.22,0])
 for k,sg in [(0,-1.),(-1,1.)]:
  end=floor[:,k];inner=end-P(0.,0.,sg*121.)
  b.sheet('Rubber',np.stack([end,inner]),[0,-1,0])
  m=p.side(sg)
  # Recessed lamp pocket, broad smoked tail and narrow luminous return.
  s=np.float64([273.,312.,351.,389.,439.,500.,572.,661.,790.,927.,1021.,1103.])
  h=np.float64([907.,907.,905.,901.,886.,850.,818.,814.,820.,830.,843.,855.])
  widths=np.float64([16.,16.,17.,18.,20.,26.,29.,29.,29.,26.,22.,1.])
  n=np.linspace(273.,1103.,95)
  y=CubicSpline(s,h)(n);w=CubicSpline(s,widths)(n)
  tube=np.vstack([P(n,y+w),P(n[::-1],(y-w)[::-1]),P(n[:1],(y+w)[:1])])
  p.pocket(tube,27.,sg,'Gloss','Shadow',.988,label='tail light surround')
  v=np.linspace(-1.,1.,12)[:,None]
  q=m.pts(P(n,y+w*v),3.+5.3*(1.-v*v))
  b.sheet('Gloss',q,[1,0,.52*sg])
  m.seam('Shadow',tube,2.,2.33,13.)
  i=(n>307.)&(n<1001.)
  rail=np.c_[n[i],y[i]];pnt=m.pts(rail,9.2)
  rad=7.7-4.8*soften((rail[:,0]-764.)/244.)
  b.tube('Lens',pnt,rad,9,axis=[0,1,0])
  b.tube('Red glass',m.pts(rail,11.),rad+.9,9,axis=[0,1,0])
  # Additional stop and reversing apertures share the smoked outer housing.
  k=(n>580.)&(n<917.)
  m.seam('Brake',np.c_[n[k],y[k]+13.8],4.21,10.,7.3,7)
  k=(n>604.)&(n<745.)
  m.seam('Reverse',np.c_[n[k],y[k]-15.6],3.07,9.7,8.,6)
  wire(b,False,m.pts(P(593.,816.),16.),.132*sg)
  m.seam('Shadow',open_cv([(0.,770.),(472.,771.),(542.,769.),(611.,779.),(614.,848.),(614.,930.),(605.,993.),(589.,1068.),(597.,1136.)],17.),1.73,1.43,10.)
  m.seam('Shadow',[(1101.,855.),(1234.,870.)],1.44,1.44,11.)
  # Triangular outer opening separated from the exhaust plinth.
  air=cv([(904.,567.),(995.,581.),(1057.,558.),(1091.,499.),(1126.,362.),(1097.,353.),(1061.,382.),(939.,507.)],23.)
  p.pocket(air,75.,sg,'Gloss','Well',.893,axis=[.68,0,sg*.724],label='rear quarter outlet')
  m.seam('Paint',air,3.3,2.,11.)
  for s0 in np.linspace(1010.,1077.,5):
   m.seam('Shadow',[(s0,502.),(s0+5.,528.)],2.1,-16.)
  m.seam('Paint',open_cv([(817.,551.),(940.,574.),(1007.,587.),(973.,619.),(891.,650.)],34),3.9,1.3,15.)
  for s0 in (427.,874.):
   m.seam('Shadow',squircle(s0,569.,26.,25.,18,.896),1.22,2.)
  # The red marker sits just above the twin black exhaust ports.
  patch=cv([(559.,449.),(695.,446.),(712.,451.),(678.,476.),(568.,477.)],8.)
  m.fill('Reflector',patch,15.,3.7,8,4.,11)
  m.fill('Red glass',patch,19.1,4.3,8,0.,12.)
  m.seam('Gloss',patch,1.98,17.,11.)
  for station,level in [(553.,366.),(702.,368.)]:
   outlet(p,station,level,137.,105.,sg,'Gunmetal',118.,-.013,.96)
   frame=squircle(station,level,136.,104.,41,.96,-.013)
   m.seam('Gloss',frame,7.1,6.1,9.)
  m.seam('Gloss',open_cv([(352,301),(419,266),(759,278),(881,293)],33.),9.1,17.,15.)
  for x0 in (266.,384.):
   # Join the hidden braces to the underside of the carbon floor.
   b.box('Gloss',P(b.L-265,176.,x0*sg),[323.,76.,11.],4.,rot(2,.061))


