"""The short-wheelbase G11 before the grille revision.
M Sport body openings, separate aluminium surrounds and black inserts.
"""
from housings import *
import shapely
from upper import region
def kidneys(b,p,sg):
 m=p.side(sg)
 # Short upper bar, side walls inclined towards the lower corners. This
 # is the original grille before the 2019 enlargement.
 outline=cv([(13.,681.),(18.,717.),(46.,737.),(122.,748.),(262.,749.),
             (347.,744.),(401.,736.),(427.,716.),(432.,684.),(413.,622.),
             (381.,571.),(352.,548.),(307.,529.),(228.,521.),(104.,519.),
             (67.,523.),(37.,548.),(22.,598.)],26.)
 p.pocket(outline,86.,sg,'Gloss','Well',.91,axis=[-1,0,0],label='kidney grille')
 # Polished chamfer and inward-turned black edge.
 centre=np.float64([221.,638.])
 border=refine(outline,12.)
 layers=[(1.008,-1.),(1.006,8.),(1.0,16.),(.976,21.),(.955,22.),(.935,19.),(.906,6.),(.9,-24.)]
 cage=np.stack([m.pts(centre+(border-centre)*r,d)for r,d in layers])
 # A continuous chrome frame rolls over the black air shutter.
 b.sheet('Bright',cage[:6],[-1,0,0],loop=[1])
 b.sheet('Gloss',cage[5:],[-1,0,0],loop=[1])
 b.tube('Steel',cage[1],2.,7,True,m.normal)
 b.tube('Bright',cage[4],2.85,7,True,m.normal)
 # In the quarter view the top fifth of each blade leans back into
 # the frame. The longer lower leg stands nearly upright in space,
 # so it must come forward relative to the raked bumper as it rises.
 t=np.array([0.,.7/3.,1.4/3.,.7,.735,.76,.785,.82,.88,.94,1.])
 depth=np.array([-9.,0.,9.,17.,18.,18.3,18.,16.,11.,6.,1.])
 section=[(-6.,-36.),(-6.,-3.),(-3.,0.),(-2.,1.4),(0.,1.8),(2.,1.4),(3.,0.),(6.,-3.),(6.,-36.)]
 for z in np.linspace(53.,391.,10):
  s=intersections(outline,z,True)
  X=z+(z-219.)*(.056*t-.029)
  Y=lerp(s.min()+4.,s.max()-5.,t)
  # A narrow rolled metal face terminates at the two black flanks.
  # Share their edges without drawing a second face under the chrome.
  rib=np.stack([m.pts(P(X+w,Y),depth+d) for w,d in section])
  # Straighten the lower leg in physical space after surface projection.
  rib[:,1:3]=lerp(rib[:,:1],rib[:,3:4],np.array([1./3.,2./3.])[:,None])
  b.sheet('Gloss',rib[:3],[-1,0,0])
  b.sheet('Bright',rib[2:7],[-1,0,0])
  b.sheet('Gloss',rib[6:],[-1,0,0])
 # Shutter vanes, set back well behind the bright vertical bars.
 for k in np.linspace(558.,724.,8):
  lo,hi=intersections(outline,k)[[0,-1]]
  z=np.linspace(lo+16.,hi-16.,21)
  q=m.pts(P(z,k),-49.)
  b.sheet('Shadow',np.stack([q+P(7,-11,0),q+P(0,7,0)]),[-1,0,0])
def lightbar(b,p,sg):
 # Narrow light unit touching the kidney, with a swept upper strip
 # and one pair of projector modules for each side of the car.
 m=p.side(sg)
 ring=cv([(437,724),(511,732),(618,756),(746,792),(836,813),
          (920,821),(984,826),(1011,813),(992,776),(959,739),
          (882,664),(819,644),(734,632),(549,634),(419,631),(444,688)],14.)
 p.pocket(ring,86.,sg,'Steel','Gloss',.908,[-.823,.0,.52*sg],'adaptive light cluster')
 m.seam('Gloss',ring,3.51,1.4,11.)
 m.fill('Well',ring,-22.,-9.,11,0.,11.)
 # Bottom reflector, light-pipe rail, twin cropped halos and projector
 # masks with neutral-blue coated inner glass.
 m.seam('Steel',open_cv([(424.,637.),(622.,639.),(746.,640.),(837.,654.),(941.,711.),(991.,771.)],32.),5.,-.6,11.)
 for j,(s,y,w) in enumerate([(614.,694.,140.),(787.,708.,149.)]):
  band=squircle(s,y,w,96.,44,.751,.053)
  m.fill('Steel',band,-14.,3.,7)
  m.seam('Gunmetal',band,2.8,-10.)
  eye=squircle(s,y,w*.84,80.,44,.844,.053)
  m.fill('Shadow',eye,-8.,4.3,7)
  m.seam('Bright',eye,1.53,-7.,10.)
  iris=squircle(s,y,w*.589,60.,40,.945,.024)
  m.fill('Full beam' if j else 'Lamp',iris,-5.,4.,5)
  m.fill('Gloss',squircle(s-3.,y+1.,w*.295,33.,31,.943,.024),-1.,5.,7)
  m.fill('Projector glass',iris,.62,9.,7)
  m.seam('Alloy',iris,1.89,.57,8.,5)
  m.seam('Bead',open_cv([(s-.52*w,y+34.),(s-.48*w,y-8.),(s-.27*w,y-37.),(s+.25*w,y-34.),
                         (s+.485*w,y-3.),(s+.55*w,y+32.)],14.),7.7,-.3,9.)
  lead=open_cv([(s-.518*w,y+19.),(s-.43*w,y-14.),(s-.247*w,y-39.),(s+.241*w,y-36.),(s+.48*w,y-5.),(s+.531*w,y+25.)],9.)
  m.seam('Daylight',lead,4.45,3.0,8.,7)
  if not j:wire(b,True,m.pts(P(s,y),1.),sg*.062)
 # Recess the brow under the cover where it wraps around the wing.
 edge=open_cv([(451.,715.),(533.,729.),(659.,754.),(808.,790.),(914.,806.),(981.,809.)],32.)
 m.seam('Steel',edge,8.6,-6.7,11.)
 m.seam('Alloy',edge-[0,7.],5.9,-2.8,11.)
 m.seam('Daylight',edge-[0,14.],2.92,1.1,9.)
 m.seam('Bright',open_cv([(866,678),(944,726),(990,789)],12.),2.83,1.1,11.)
 # Individual outer faceted turning-light reflectors.
 for k in range(11):
  t=k/10.;x=887.+96.*t;y=700.+.671*(x-892.)
  m.seam('Bright',[(x-4.,y),(x,y+19.),(x+5.,y+26.)],1.5,-6.,9.,4)
 if getattr(b,'g11_optics',False):
  from g11_lighting import inner_guides
  inner_guides(m)
 m.fill('Clear',ring,5.41,9.,12,0.,12.)
def honeycomb(p,sg,trim,y0,y1,w=46.,h=24.):
 # The two rounds of tooling work from opposite faces. Offset every
 # second hexagon row, trim the ends and bridge adjacent horizontal
 # wires, retaining a clear opening in each cell.
 m=p.side(sg);b=p.b
 for j,y in enumerate(np.arange(y0,y1,h)):
  lim=intersections(trim,y)
  if len(lim)<2:continue
  lo,hi=lim[0]+6,lim[-1]-6
  z0=lo-(j%2)*w*.5
  coords=[]
  for x in np.arange(z0,hi+w,w):
   coords.extend([(x,y),(x+w*.22,y+6.5),(x+w*.702,y+6.5),(x+w*.874,y)])
  a=np.float64([(x,y)for x,y in coords if lo<=x<=hi])
  if len(a)<2:continue
  m.seam('Gloss',a,2.61,-17.,12.,5)
  m.seam('Steel',a+[0,2.],.82,-14.,14.,4)
  if y+.98*h<y1:
   for s in np.arange(z0+w*.821,hi,w):
    if s<lo or s+5.>hi:continue
    m.seam('Rubber',[(s,y+.5),(s+3.,y+h)],1.91,-18.,14.,4)
def seven(b):
 modern=getattr(b,'g11_optics',False)
 p=b.press[0];f=p.field
 centre=cv([(-493.,409.),(-444.,313.),(-414.,281.),(-295.,268.),(0.,258.),(295.,268.),(414.,281.),(444.,313.),(493.,409.),(283.,414.),(-283.,414.)],27.)
 p.pocket(centre,99.,wall='Gloss',base='Well',taper=.912,label='central lower intake')
 f.seam('Rubber',centre,4.8,1.,11.)
 honeycomb(p,1,centre,281.,409.,51.,29.)
 f.seam('Paint',open_cv([(-489,403),(-451,318),(-430,289),(-388,267),(0,247),(393,268),(439,292),(495,403)],19.),7.11,1.71,12.)
 f.fill('Gloss',rect(0.,462.,460.,106.,5.),23.,0.,8,23.,16.)
 numberplate(p,0.,462.,448.,99.,26.,True)
 f.art('crest',0.,849.,147.,118.,4.,19)
 for sg in [-1.,1.]:
  kidneys(b,p,sg);lightbar(b,p,sg)
  m=p.side(sg)
  slot=cv([(509.,430.),(614.,455.),(760.,457.),(899.,451.),(939.,424.),(960.,376.),(956.,312.),(934.,283.),(861.,274.),(632.,280.),(573.,293.)],19.)
  p.pocket(slot,91.,sg,'Gloss','Well',.83,[-.84,.04,sg*.44],'outboard air inlet')
  m.seam('Gloss',slot,5.8,1.,10.)
  honeycomb(p,sg,slot,291.,391.,64.,31.)
  # M bumper accent tapers as it meets the centre mouth and forms
  # the roof of the outer opening at the separate three-cell fog lamp.
  r=open_cv([(274.,417.),(395.,462.),(515.,485.),(863.,487.),(922.,474.),(952.,445.),(971.,401.)],31)
  m.seam('Gloss',r-[0,6],6.7,4.5,13.)
  m.seam('Paint',r,5.4,9.7,12.)
  if modern:
   from g11_lighting import lower_lamp
   lower_lamp(m)
   # Satin L-shaped fin above the fog lamps, rolled over the outer lip.
   top=open_cv([(396.,411.),(458.,451.),(509.,463.),(762.,470.),(839.,465.),(869.,445.),(874.,411.),(874.,280.)],13.)
   inner=open_cv([(396.,411.),(471.,425.),(522.,433.),(749.,440.),(809.,432.),(828.,414.),(832.,384.),(839.,288.)],13.)
   def even(path):
    u=np.r_[0.,np.cumsum(mag(np.diff(path,axis=0)))]
    return np.stack([np.interp(np.linspace(0.,u[-1],59),u,a) for a in path.T],axis=1)
   top,inner=even(top),even(inner)
   m.strip('Bright',top,inner,17.,19.,5)
   m.seam('Alloy',top,2.81,16.,7.)
   m.seam('Steel',inner,2.12,18.,7.)
  else:
   m.fill('Gloss',rect(731.,415.,222.,48.,12.),-4.,2.,6,4.,9.)
   m.seam('Rubber',rect(731.,415.,222.,48.,12.),3.,-2.,9.)
   for i in range(3):
    q=651.+67.*i
    m.fill('Bright',rect(q,415.,46.,22.,7.),-.7,1.,6)
    m.fill('Fog lamp',rect(q+3.,415.,27.,15.,4.),1.8,3.,4)
   m.fill('Clear',rect(731.,415.,204.,38.,10.),2.8,6.,7)
  # Parking sensors and washer cover, not a painted image.
  for s,h in [(363.,480.),(907.,527.)]:
   m.seam('Rubber',squircle(s,h,24.,23.,19),1.21,1.7,8.)
  m.seam('Shadow',rect(614.,512.,75.,46.,8.),.94,1.39,10.)
  m.seam('Shadow',open_cv([(866,669),(947,640),(1009,630),(1163.,641.)],29),1.2,1.,11.)
  seamtop(b,0,995.,825.,sg,b.wind[0]+6.,.86)
  # Inner crease above the bulge in the bonnet.
  m.seam('Shadow',open_cv([(0.,799.),(293.,804.),(457.,778.),(655.,775.),(793.,804.),(966.,867.)],33.),1.64,1.3,11.)
 g11_rear(b)
def g11_rear(b):
 modern=getattr(b,'g11_optics',False)
 p=b.press[1];f=p.field
 # Separate plate recess with sloped ends below the latch and camera.
 plate=cv([(-394.,906.),(-358.,768.),(-321.,746.),(321.,746.),(358.,768.),(394.,906.)],26.)
 if modern:plate=cv([(-303.,906.),(-306.,766.),(-281.,746.),(281.,746.),(306.,766.),(303.,906.)],18.)
 p.pocket(plate,33.,wall='Paint',base='Paint',axis=[1,0,0],taper=.837,label='rear licence panel')
 numberplate(p,0.,831.,508.,114.,-17.,False,'Gloss')
 f.art('crest',0.,997.,146.,94.,4.5,20)
 f.art('script',427.,999.,291.,54.,4.3,22)
 f.art('lettering',-426.,994.,466.,48.,4.8,29)
 f.seam('Paint',[(-646.,1055.),(0.,1052.),(646.,1055.)],4.31,3.66,11.)
 f.seam('Shadow',[(-492.,705.),(0.,702.),(492.,705.)],2.29,2.1,13.)
 # Bright bar continues across both rear-light units.
 f.seam('Gloss',[(-623.,937.),(0.,940.),(623.,937.)],19.,5.5,12.,9)
 f.seam('Steel',[(-626.,938.),(0.,941.),(626.,938.)],10.,19.,10.,7)
 f.seam('Bright',[(-629.,942.),(0.,945.),(629.,942.)],4.2,27.,10.,6)
 camera=p.offset(0.,921.,11.)
 b.ball('Gloss',camera,[25.,23.,46.],16,9,pow=.561)
 b.rod('Privacy',camera,camera+P(17.,-2.,0),8.,16)
 # Rear undertray with moulded apertures for the trapezoidal trims.
 bottom=cv([(-967.,268.),(-950.,356.),(-915.,397.),(-862.,414.),(-625.,417.),(-511.,414.),(-442.,396.),
            (-420.,381.),(420.,381.),(442.,396.),(511.,414.),(625.,417.),(862.,414.),(915.,397.),(950.,356.),(967.,268.),
            (942.,213.),(853.,198.),(0.,184.),(-853.,198.),(-942.,213.)],22.)
 skirt=shapely.Polygon(bottom)
 for sg in (-1.,1.):
  m=p.side(sg)
  if modern:
   from g11_lighting import rear_lamp
   rear_lamp(b,p,m,sg)
  else:
   outline=cv([(442.,919.),(465.,961.),(551.,989.),(617.,1000.),(754.,997.),(923.,991.),(1034.,988.),(1097.,971.),(1118.,948.),
               (1093.,911.),(1016.,850.),(956.,830.),(851.,823.),(651.,824.),(523.,843.),(484.,862.)],25.)
   p.pocket(outline,52.,sg,'Shadow','Lens',.871,[1,0,.17*sg],label='L-shaped rear lamp')
   m.fill('Lens',outline,-2.,1.3,9,0.,15.)
   m.seam('Gloss',outline,3.43,.9,13.)
   under=open_cv([(493.,899.),(569.,890.),(660.,885.),(821.,881.),(919.,884.),(973.,907.),(1023.,958.)],36.)
   lower=open_cv([(526.,860.),(626.,850.),(802.,845.),(904.,845.),(980.,858.),(1068.,925.),(1091.,963.)],33.)
   m.seam('Shadow',under-[0,12.],13.,1.9,13.,7)
   m.seam('Rear guides',under,11.,7.4,11.,9)
   m.seam('Red glass',under,9.4,12.,12.,8)
   m.seam('Rear guides',lower,7.9,5.,9.)
   m.seam('Red glass',lower,7.1,8.1,9.)
   m.fill('Red glass',outline,6.,5.9,11,0.,11.)
   # The brushed bar tapers into the red surround around the corner.
   inlay=open_cv([(621.,938.),(722.,937.),(884.,944.),(929.,955.)],19.)
   m.seam('Gloss',inlay,18.6,7.,11.,9)
   m.seam('Steel',inlay,9.76,19.,11.,7)
   m.seam('Bright',inlay+[0.,4.],4.1,27.,11.,6)
   # The L-shaped fibres are position lamps. The separate row of cells
   # between them and the reverse bank are powered independently.
   for x in np.linspace(642.,922.,18):
    y=np.interp(x,under[:,0],under[:,1])-20.
    m.seam('Brake',[(x,y-6.5),(x,y+6.5)],4.7,10.8,6.,6)
   m.seam('Reverse',open_cv([(504.,923.),(550.,918.),(612.,913.)],9.),5.77,17.6,9.,7)
   for x in np.linspace(637.,885.,14):
    m.seam('Red glass',[(x,855.),(x,866.)],1.64,11.,12.)
  wire(b,False,m.pts(P(613.,888.),18.),.117*sg)
  edge=open_cv([(485.,705.),(526.,714.),(547.,765.),(589.,948.),(596.,1058.),(594.,1124.),(605.,1327.),(619.,1477.)],37.)
  if modern:edge=open_cv([(485.,705.),(544.,714.),(577.,765.),(625.,938.),(643.,1058.),(641.,1124.),(633.,1327.),(629.,1477.)],37.)
  m.seam('Shadow',edge,2.21,2.78,12.)
  if not modern:
   m.seam('Gloss',[(561.,831.),(583.,920.),(594.,991.)],2.42,22.,13.)
  if modern:m.seam('Shadow',open_cv([(904.,874.),(1012.,835.),(1150.,818.),(1205.,807.),(1420.,807.)],22.),1.59,1.54,12.)
  if not modern:m.seam('Shadow',open_cv([(1046.,869.),(1150.,818.),(1205.,807.),(1420.,807.)],42.),1.58,1.44,12.)
  if not modern:
   # Red rear reflector and discrete bumper sensors.
   part=cv([(551.,692.),(566.,723.),(803.,716.),(815.,708.),(797.,684.)],7.)
   m.fill('Reflector',part,3.,2.,7,3.,13.)
   m.fill('Red glass',part,5.1,4.,8,0.,12.)
   m.seam('Gloss',part,1.12,3.,12.)
  for x,y in [(328.,560.),(842.,542.)]:
   m.seam('Steel',squircle(x,y,27.,26.,22),1.51,1.83,10.)
  eye=cv([(488.,319.),(534.,365.),(781.,368.),(834.,349.),(847.,314.),(830.,277.),(751.,262.),(579.,266.),(518.,282.)],19.)
  p.pocket(eye,117.,sg,'Well','Well',.816,[1.,0.,0.],label='exhaust finisher')
  skirt=skirt-shapely.Polygon(eye*[sg,1.])
  # Black-chrome surround, a satin rolled edge and the pipe within it.
  c=np.array([671.,317.])
  edge=refine(eye,12.)
  lip=np.stack([m.pts(c+(edge-c)*w,d) for w,d in [(1.04,7.),(1.01,16.),(.979,20.),(.912,22.),(.855,15.),(.821,-11.),(.781,-46.)]])
  b.sheet('Gunmetal',lip,[1,0,0],loop=[1])
  b.tube('Gloss',lip[1],3.51,7,True,m.normal)
  o=m.pts(c,-37.)
  b.lathe('Steel',o,[1,0,sg*.092],[(-148,41.),(-33,39.),(-9.,38.),(-8.,34.),(-23.,32.)],33)
  b.lathe('Well',o,[1,0,sg*.092],[(-16.,32.),(-62.,31.),(-70.,0.)],31)
  if sg==1:m.seam('Shadow',rect(550.,466.,84.,62.,7.),1.1,2.,9.)
 region(b,'Gloss',skirt,lambda s,h:p.offset(s,h,6.6),p.normal,step=23)
 f.seam('Rubber',bottom,3.61,5.1,12.)
 # Short shark fin on the aft portion of the roof.
 b.part='Aerial';b.origins[b.part]=b.origins['Shell']
 f=b.wind[2]-124
 h=b.roof(f)
 b.ball('Gloss',[f,h-7,0],[191,52,78],16,8,rot(2,-.126),.76)
 b.ball('Paint',[f+12,h+12,0],[142,57,51],16,8,rot(2,-.224),.83)
 b.part='Shell'
