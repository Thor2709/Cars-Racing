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
 outline=cv([(17.,721.),(26.,742.),(61.,768.),(157.,782.),(332.,784.),(408.,772.),(442.,743.),(451.,704.),
             (441.,662.),(410.,591.),(380.,559.),(338.,543.),(237.,530.),(106.,530.),(71.,541.),(52.,569.),(34.,618.)],29.)
 p.pocket(outline,86.,sg,'Gloss','Well',.91,axis=[-1,0,0],label='kidney grille')
 # Polished chamfer and inward-turned black edge.
 centre=np.float64([236.,660.])
 border=refine(outline,12.)
 layers=[(1.008,-1.),(1.006,8.),(1.0,16.),(.976,21.),(.955,22.),(.935,19.),(.906,6.),(.9,-24.)]
 cage=np.stack([m.pts(centre+(border-centre)*r,d)for r,d in layers])
 b.sheet('Gloss',cage,[-1,0,0],loop=[1])
 b.tube('Steel',cage[2],2.,7,True,m.normal)
 b.tube('Gunmetal',cage[4],2.6,7,True,m.normal)
 x,y=outline.T
 for i,z in enumerate(np.linspace(62.,411.,11)):
  s=intersections(outline,z,True)
  if len(s)<2:continue
  t=np.linspace(0.,1.,21)
  X=z+(z-236.)*(.119*t-.066)
  Y=lerp(s.min()+9.,s.max()-10.,t)
  # Each grille support has a painted flank, front face and a bright
  # strip. Twist each strip to follow the upper and lower surround.
  v=8.+2.1*np.sin(pi*t)
  rib=np.stack([m.pts(P(X+w,Y),d+v)for w,d in [(-6,-42),(-6,-2),(-4,2.3),(3,2.7),(6,0),(6,-45)]])
  b.sheet('Gloss',rib,[-1,0,0])
  b.tube('Bright',rib[2],2.51,7)
  b.tube('Steel',rib[3],2.,6)
 # Shutter vanes, set back well behind the bright vertical bars.
 for k in np.linspace(566.,746.,8):
  lo,hi=intersections(outline,k)[[0,-1]]
  z=np.linspace(lo+16.,hi-16.,21)
  q=m.pts(P(z,k),-49.)
  b.sheet('Shadow',np.stack([q+P(7,-11,0),q+P(0,7,0)]),[-1,0,0])
def lightbar(b,p,sg):
 # Narrow light unit touching the kidney, with a swept upper strip
 # and one pair of projector modules for each side of the car.
 m=p.side(sg)
 ring=cv([(457,731),(526,733),(665,757),(789,795),(939,848),(1048,868),(1077,854),(1062,797),
          (978,740),(854,663),(732,634),(624,637),(456,646)],18.)
 p.pocket(ring,86.,sg,'Steel','Gloss',.908,[-.823,.0,.52*sg],'adaptive light cluster')
 m.seam('Gloss',ring,3.51,1.4,11.)
 m.fill('Gloss',ring,-22.,-9.,11,0.,11.)
 # Bottom reflector, light-pipe rail, twin cropped halos and projector
 # masks with neutral-blue coated inner glass.
 m.seam('Steel',open_cv([(460.,653.),(633.,641.),(743.,642.),(846.,673.),(967.,743.),(1055.,805.)],32.),5.,-.6,11.)
 for j,(s,y,w) in enumerate([(650.,705.,121.),(813.,717.,132.)]):
  band=squircle(s,y,w,90.,33,.623,.096)
  m.fill('Steel',band,-14.,3.,7)
  m.seam('Gunmetal',band,2.8,-10.)
  eye=squircle(s,y,w*.81,75.,37,.741,.077)
  m.fill('Shadow',eye,-8.,4.3,7)
  m.seam('Bright',eye,1.53,-7.,10.)
  iris=squircle(s,y,w*.514,51.,36,.885,.041)
  m.fill('Full beam' if j else 'Lamp',iris,-5.,4.,5)
  m.fill('Gloss',squircle(s-4.,y+3.,w*.234,24.,31,.896,.065),-1.,5.,7)
  m.fill('Clear',iris,1.,11.,7)
  m.seam('Bead',open_cv([(s-.52*w,y+34.),(s-.48*w,y-8.),(s-.27*w,y-37.),(s+.25*w,y-34.),
                         (s+.485*w,y-3.),(s+.55*w,y+32.)],14.),7.7,-.3,9.)
  lead=open_cv([(s-.518*w,y+19.),(s-.43*w,y-14.),(s-.247*w,y-35.),(s+.241*w,y-32.),(s+.48*w,y-5.),(s+.531*w,y+25.)],9.)
  m.seam('Daylight',lead,5.24,3.2,8.,7)
  if not j:wire(b,True,m.pts(P(s,y),1.),sg*.062)
 edge=open_cv([(464.,727.),(553.,728.),(693.,754.),(808.,794.),(942.,840.),(1053.,851.)],32.)
 m.seam('Steel',edge,9.8,-1.,11.)
 m.seam('Light',edge-[0,7.],6.6,3.,11.)
 m.seam('Daylight',edge-[0,14.],3.6,4.9,9.)
 m.seam('Bright',open_cv([(872,698),(967,768),(1034,814)],12.),2.83,3.,11.)
 # Individual outer faceted turning-light reflectors.
 for k in range(11):
  t=k/10.;x=896.+135.*t;y=725.+.668*(x-895.)
  m.seam('Bright',[(x-4.,y),(x,y+19.),(x+5.,y+26.)],1.5,-6.,9.,4)
 if getattr(b,'g11_optics',False):
  from g11_lighting import inner_guides
  inner_guides(m)
 m.fill('Clear',ring,4.65,18.,12,0.,12.)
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
 f.fill('Gloss',rect(0.,474.,545.,124.,5.),23.,0.,8,23.,16.)
 numberplate(p,0.,474.,533.,116.,26.,True)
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
  m.seam('Gloss',r-[0,6],11.,6.7,13.)
  m.seam('Gunmetal',r,7.2,9.7,12.)
  if modern:
   from g11_lighting import lower_lamp
   lower_lamp(m)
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
  seamtop(b,0,1045.,868.,sg,b.wind[0]+6.,.86)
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
