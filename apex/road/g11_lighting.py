"""G11 M Sport optical assemblies. Surface coordinates are on the two
curved pressings, never world X distances or literal pixel differences.
See BMWOptics.json for the six frozen end cameras and mesh checks.
"""
from panels import cv,open_cv,rect,squircle,np,P
def lower_lamp(m):
 # Keeping the entire outer seal inside the bumper opening matters more
 # than matching a horizontal line through a projected island of glare.
 x=677.
 lens=rect(x,414.,254.,41.,9.)
 surround=rect(x,414.,267.,53.,11.)
 m.fill('Gloss',surround,-3.,3.,7,5.,8.)
 m.seam('Rubber',surround,3.4,-.3,10.)
 m.seam('Gunmetal',lens,2.25,1.45,9.)
 for j in range(3):
  s=x+(j-1)*78.
  bowl=squircle(s,414.,72.,34.,36,.65)
  m.fill('Gunmetal',bowl,-2.,2.,6)
  m.seam('Steel',bowl,1.9,-.5,8.,6)
  # A central light source, fluted sides and a small flat hot spot.
  m.fill('Steel',squircle(s,414.,60.,31.,36,.674),.3,2.2,6)
  for d in (-1.,1.):
   for z in (15.,21.,27.):
    m.seam('Gunmetal',[(s+d*z,401.),(s+d*(z+2),414.),(s+d*z,427.)],1.5,3.,8.,5)
  optic=squircle(s,414.,21.,21.,31,.759)
  m.fill('Fog lamp',optic,2.7,2.7,5)
  m.fill('Clear',optic,5.6,3.8,6)
  m.seam('Bright',[(s-6.,424.),(s+5.,424.)],1.02,6.8,6.,6)
 m.fill('Clear',lens,7.1,4.,7,0.,9.)
 # Curved brake cooling throat at the outer edge, plus the raised
 # diagonal strut at the painted inner division between the two grilles.
 for s in (824.,841.):
  rail=open_cv([(s-45,450.),(s-21,439.),(s+7,428.),(s+9,400.),(s+9,284.),(s+12,272.)],13.)
  m.seam('Gloss',rail,6.1,1.,11.)
  m.seam('Gunmetal',rail,1.65,6.,9.)
 brace=open_cv([(477.,423.),(499.,417.),(557.,332.),(579.,301.),(600.,286.),(635.,274.),(714.,269.)],17.)
 m.seam('Paint',brace,13.,1.1,11.,9)
 trim=brace.copy()
 trim[:,0]+=4.
 m.seam('Paint',trim,5.,9.6,12.,7)
 m.seam('Gloss',[(560.,393.),(700.,391.),(814.,393.)],3.4,3.,11.)
def rear_lamp(b,p,m,sg):
 # The red area reaches the registration recess just below the bright
 # crossbar. The upper red section stops well short of the deck badge.
 perimeter=cv([(326,924),(345,938),(460,948),(542,983),(641,1001),
       (748,998),(836,992),(882,977),(905,953),(913,914),
       (905,876),(884,842),(858,821),(793,810),(655,810),
       (511,817),(437,825),(389,842),(355,876)],22.)
 p.pocket(perimeter,52.,sg,'Shadow','Lens',.887,[1,0,.17*sg],label='L-shaped rear lamp')
 m.fill('Lens',perimeter,-2.,1.8,10,0.,10.)
 m.seam('Gloss',perimeter,4.08,.9,11.,8)
 # Dark rim inside the smoked polycarbonate, with a heavier return
 # below the lower guide. The bar and the lid split overlay this cover.
 mask=open_cv([(338,909),(383,864),(415,844),(505,832),(713,825),(816,827),(865,842),(896,891)],17.)
 m.seam('Gloss',mask,10.2,.7,11.,7)
 cap=open_cv([(461.,942.),(503.,958.),(563.,976.),(644.,991.),(759.,984.),(843.,978.)],18.)
 m.seam('Shadow',cap,4.7,2.4,10.)
 m.seam('Red glass',cap-[0.,7.],4.2,4.6,9.)
 # Separate low and high fibres turn around the wing. Both lower legs
 # meet at a short inclined inner connection. The travelling rear guides
 # and the high intensity brake array remain separate circuits.
 upper=open_cv([(370.,906.),(457.,897.),(579.,894.),(759.,894.),(806.,897.),(841.,909.),(851.,922.)],21.)
 lower=open_cv([(371.,906.),(398.,879.),(425.,863.),(477.,858.),(615.,853.),
                (768.,851.),(825.,856.),(855.,876.),(875.,913.),(873.,947.)],19.)
 for i,path in enumerate((upper,lower)):
  m.seam('Shadow',path,12.+i*2.,1.2,11.,7)
  m.seam('Rear guides',path,7.85+i*1.8,7.4,10.,9)
  m.seam('Red glass',path,6.3+i,11.6,10.,8)
  m.seam('Red glass',path+[0.,4.],1.68,17.8,10.)
 for x in np.linspace(451.,825.,28):
  if 594.<x<649.:continue
  y=np.interp(x,upper[:,0],upper[:,1])-17.1
  m.seam('Brake',[(x,y-4.),(x,y+4.)],3.47,4.,6.,6)
 # Clear reversing cells sit under the lip of the painted housing.
 m.seam('Reverse',[(388.,919.),(489.,915.),(586.,913.)],3.2,6.4,7.,7)
 m.fill('Red glass',perimeter,8.6,5.7,12,0.,10.)
 # Follow the original chrome bar from s=623. Drop the outer point
 # behind the rim, with a wider satin face and a bright bevel.
 inlay=open_cv([(620.,938.),(717.,938.),(786.,944.),(835.,951.)],16.)
 m.seam('Gloss',inlay,18.8,7.,11.,9)
 m.seam('Steel',inlay,9.76,19.,11.,7)
 m.seam('Bright',inlay+[0.,4.],4.1,27.,11.,6)
 # Two half-lenses separated by the physical closure line. It remains
 # visible across the bright bar, ending on the actual lower seal.
 split=open_cv([(597.,812.),(612.,882.),(625.,935.),(635.,1002.)],10.)
 m.seam('Shadow',split,5.1,21.3,9.,7)
 m.seam('Gloss',[(617.,916.),(629.,953.)],4.85,28.,7.,7)
 # The small bumper retroreflector is a different assembly. Additional
 # facets alternate inside its dark rolled edge.
 part=cv([(560.,683.),(581.,718.),(795.,715.),(783.,684.),(765.,681.)],7.)
 m.fill('Reflector',part,3.,2.,7,3.,11.)
 for x in np.linspace(599.,770.,22):
  m.seam('Red glass',[(x-2.,693.),(x+3.,709.)],1.1,6.,7.,4)
 m.fill('Red glass',part,6.,3.7,8,0.,11.)
 m.seam('Gloss',part,2.56,3.,10.)

def inner_guides(m):
 # Inboard kink under each eyebrow. Two lens stacks are visible
 # through the cover. The main light cutline is kept from 05.
 rail=open_cv([(434,648),(454,680),(502,682),(544,659),(573,654)],10.)
 m.seam('Steel',rail,8.4,-4.5,8.,7)
 m.seam('Daylight',rail,4.45,-.3,9.,7)
 m.seam('Gloss',[(451.,644.),(531.,647.),(560.,653.)],4.2,1.,9.)
 for s,y,w in ((614.,694.,140.),(787.,708.,149.)):
  # A horizontal shade and a narrow strip of bright metal on the
  # upper edge of each projector. Keep clear of the halo below.
  shape=cv([(s-.46*w,y+24.),(s+.42*w,y+28.),(s+.35*w,y+15.),(s-.35*w,y+13.)],5.)
  m.fill('Gloss',shape,3.7,2.,5)
  m.seam('Bright',[(s-.34*w,y+12.),(s+.32*w,y+15.)],1.84,9.,8.,5)
  m.seam('Steel',[(s-.21*w,y-13.),(s+.21*w,y-13.)],1.3,8.,9.,6)
