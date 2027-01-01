"""SOW 021 front end of the upright late 930. Body coordinates in mm.
LE styling with a body-colour front skirt, two narrow cooler intakes, body
colour Fuchs and silver lips. This is not the slant-nose conversion.
"""
from type930 import prism,screw,rear
from optics import *
from scipy.interpolate import PchipInterpolator
from transfer import crest
from upper import region
import shapely

def setup(b):
 # The front cut follows the bonnet shut line. Moving that line forward
 # from 263 mm also removes the short apron on which the crest used to sit.
 b.nose06=True
 b.nose=151.
 b.centres[0]=b.nose
 # Keep the rear curve identical to the rear-only build. In particular
 # do not run a new global smoothing operation after moving a front knot.
 def local(source,st,meet):
  knots,y=np.float64(st).T
  join=CubicSpline(np.r_[knots,meet],np.r_[y,source(meet)],bc_type=('natural',(1,float(source(meet,1)))))
  return lambda x,nu=0:np.where(x<meet,join(np.minimum(x,meet),nu),source(x,nu))
 b.bon=local(b.bon,[(151,520),(181,546),(231,583),(338,628),(487,667),
     (713,722),(954,777),(1160,810),(1335,830),(1474,846)],1710.)
 b.sash=local(b.sash,[(151,517),(189,525),(219,543),(253,578),(293,663),
     (328,746),(344,771),(374,784),(487,795),(707,817),(932,833),(1224,846)],1610.)
 b.half=local(b.half,[(151,740),(225,746),(362,757),(473,772),(720,812),
     (932,822),(1203,805)],1506.)
 b.rock=local(b.rock,[(151,256),(294,241),(430,215),(533,187),(602,202)],820.)
 # Move the visible base of the glass down and widen the curved lower
 # corners. Keep the lip for the pressed gasket on the painted pillars.
 b.screens=((1540.,1979.,.958,.938,17.,-6.,47.),b.screens[1])
 b.wind[0],b.wind[1]=b.screens[0][:2]
 # Limit the correction to the base of the front screen. The original
 # rail width is still needed at the B pillars and around the backlight.
 b.windows[0][:2,0]+=np.array([29.,20.])
 b.windows[1][2:6,0]-=np.array([8.,28.,53.,26.])

def front_set(x,t):
 # Curved in plan. Once the lights are passed, return tangentially to
 # straight longitudinal sections well before the tyre opening.
 return soften((529.-x)/378.)*(2.7*t*t+146.*t**9)
def seam(x):
 return 395.+185.*(x-151.)/1390.+29.*np.sin(pi*(x-151.)/1390.)
def crown(b,x,t,y):
 # Change one continuous skin, rather than burying a separate cylinder
 # in a wing. Flat centre, shallow pressed trough, pronounced lamp crown
 # and tangentially rounded outer shoulder. Avoid an extra ridge where
 # the bonnet runs behind the lights.
 z=t*b.half(x)
 edge=seam(x)
 u=clamp(z/edge)
 centre=b.bon(x)-9.4*u*u
 channel=clamp((x-610.)/701.)
 width=240.+.016*(x-660.)
 centre+=channel**2*(18.3*soften((z-width+13.)/28.)-1.2)*(1.-soften((z-width-22.)/147.))
 centre-=1.1*np.exp(-((z-edge)/8.)**2)
 zc=lerp(610.,625.,soften((x-220.)/780.))
 zc=lerp(zc,b.half(x)*.766,soften((x-959.)/381.))
 # Soften the root progressively as the valley merges into the scuttle.
 w=np.maximum(zc-edge,118.)
 k=clamp((z-zc)/w+1.)
 ease=soften(k)
 radius=.681+.3*soften((x-240.)/615.)
 arc=np.sqrt(np.maximum(.0,1.-((k-1.)/radius)**2))
 weight=soften((k-1.+radius)/.315)*.669*(1.-soften((x-732.)/399.))
 f=lerp(ease,arc,weight*.88)
 shoulder=b.sash(x)
 local=lerp(centre,shoulder,f)
 a=clamp((z-zc)/np.maximum(103.,b.half(x)-zc))
 drop=12.5+147.5*soften((x-162.)/241.)-50.*soften((x-533.)/381.)
 roll=shoulder-drop*(1.-np.sqrt(np.maximum(0.,1.-a*a)))
 local=np.where(z>=zc,roll,local)
 return lerp(local,y,soften((x-1132.)/366.))

def bonnet(b):
 crest(b,235.,82.)
 f=hood(b)
 for s in (-1.,1.):
  x=np.linspace(b.nose,1527.,122)
  z=s*seam(x)
  f.seam('Shadow',np.c_[x,z],1.64,1.8,6.7)
  f.seam('Paint',np.c_[x,z+s*3.05],.71,.46,8.5,5)
 # The ventilation inlet is behind the recessed centre, with a thin
 # rolled leading edge and a row of blackened, nearly upright blades.
 z=np.linspace(-1.,1.,93)
 x=np.linspace(1300.,1434.,21)[:,None]
 rise=20.*(1-z**16)*soften((1434-x)/121.)+1.
 roof=b.top(x,z*261./b.half(x),rise)
 b.sheet('Paint',roof,[0,1,0])
 mouth=roof[0]
 floor=b.top(1302.,z*256./b.half(1302.),1.6)
 b.sheet('Well',np.stack([floor,mouth]),[-1,0,0])
 b.tube('Gloss',mouth+[-.65,-1.,0],1.46,6)
 for u in (.17,.34,.51,.68,.85):
  b.tube('Steel',lerp(floor,mouth,u)-[1.1,0.,0.],.43,4)
 for i in (29,63):
  b.rod('Rubber',floor[i]-[2.,0.,0.],mouth[i]-[2.,0.,0.],3.6,7)
 b.tube('Paint',mouth+[0,.2,0],1.6,6)
 for i in range(2,len(z)-2):
  b.rod('Charcoal',floor[i]-[1.,0.,0.],mouth[i]-[1.,1.,0.],.63,4)
 for s in (-1.,1.):
  f.seam('Shadow',[(1465.,s*580.),(1440.,s*281.)],.89,1.12,9.)
  p=b.top(1451.,s*313./b.half(1451.),1.)
  b.ball('Gloss',p,[15.,4.,7.5],12,6)
  for dz in [-3.5,3.5]:b.ball('Steel',p+[4.1,3.,dz],[2.,2.,1.8],7,4)

def main_light(b,sg):
 # From nine views. The retaining lip is an ellipse in the inclined
 # lamp plane, with its own depth and a single attachment at six o'clock.
 tilt,toe=np.deg2rad([25.43,1.02*sg])
 h=P(np.sin(tilt)*np.cos(toe),np.cos(tilt),-np.sin(tilt)*np.sin(toe))
 w=P(np.sin(toe),0.,np.cos(toe))
 n=unit(np.cross(w,h))
 p=P(300.7,663.5,sg*610.6)
 count=94 if b.detail>1 else 66
 def loc(x,y,d):
  return p+np.asarray(x)[...,None]*w+np.asarray(y)[...,None]*h+np.asarray(d)[...,None]*n
 def lathe(m,profiles):
  a=np.linspace(0.,2*pi,count+1)
  d,r=np.float64(profiles).T[:,:,None]
  g=loc(np.cos(a)*r,np.sin(a)*r*1.104,d)
  b.sheet(m,g,loop=(1,))
 # Compound rolled edges on the wing, black mounting gasket, retaining
 # ring and bead around the lens. The lower screw goes through the ring.
 lathe('Paint',[(-208.,83.),(-116.,116.),(-57.,118.4),(-25.,118.7),(-15.,118.5),
               (-12.,118.2),(-10.,117.2),(-9.4,114.8),(-10.,106.),(-15.,98.)])
 lathe('Rubber',[(-23.,113.),(-12.,117.1),(-7.6,116.6),(-4.6,115.7),(-4.,107.),(-9.,101.)])
 lathe('Paint',[(-8.,110.),(-6.3,115.2),(-4.5,116.7),(1.,116.8),(8.,115.0),
    (12.,112.4),(14.4,110.2),(15.9,107.4),(15.91,104.3),(15.2,102.1),(11.3,101.4),(3.1,101.4)])
 lathe('Charcoal',[(4.,102.),(12.,102.9),(15.8,102.2),(16.1,100.5),(13.7,99.9)])
 lathe('Bright',[(12.8,100.8),(15.9,100.5),(16.7,99.7),(15.3,98.5)])
 screw(b,Field(b,loc,n),0.,-122.4,13.9,3.63,'Steel')
 # Metal reflector and shield behind the moulded prism face.
 lathe('Silvered',[(-50.,.003),(-46.,25.),(-28.,64.),(-3.,91.),(10.6,97.6),(14.4,100.)][::-1])
 lathe('Bead',[(13.9,100.4),(15.2,99.7),(15.6,95.),(14.3,93.),(11.,90.4)])
 lathe('Bright',[(14.2,97.5),(16.3,95.3),(16.7,93.6),(15.8,91.6)])
 lathe('Light',[(14.4,93.6),(16.9,91.6),(12.,88.3)])
 # Fresnel groups. Narrow prisms over the high beam, stepped lower
 # beam, denser flutes near either edge. Vary the normals of the
 # reflective surface so the light and environment move with the camera.
 R=92.1;A=101.2
 def depth(x,y):return 13.55+19.8*(1.-(x/R)**2-(y/A)**2)
 segments=39 if b.detail==2 else 31
 u,v=uvgrid(segments*4,25 if b.detail==2 else 17)
 xn=np.sin((u-.5)*pi*.995)
 x=xn*R;y=(2.*v-1.)*A*np.sqrt(1.-xn*xn)
 zone=soften((y+17.)/9.)
 pitch=np.sin(2.*pi*u*segments)
 d=depth(x,y)+(.12+.12*zone)*pitch
 verts=loc(x,y,d)
 nx=.28*xn+.175*pitch*(.61+.72*zone)
 ny=y*.0041+np.where(y<-49.,.038,np.where(y<-5.,-.11,.083))+.142*np.cos(3.1*pi*v+.026*x)+.072*pitch
 # The central diffuser breaks the full-width reflected highlight.
 center=np.exp(-(x/29.)**4-(y/24.)**4)
 ny+=center*(.25*np.sin(.24*x)+.24*np.sin(.23*y))
 nx+=center*(.21*np.cos(.34*y)+.14*pitch)
 norms=unit(n+w*nx[...,None]+h*ny[...,None])
 b.sheet('Lamp',verts,n,norm=norms)
 # Retaining band and glass dome. The outside profile is continuous,
 # including the part above the silver reflector.
 gamma=np.linspace(0.,2*pi,count+1)
 r=np.linspace(1.,.00001,14)[:,None]
 x=100.3*r*np.cos(gamma)
 y=110.3*r*np.sin(gamma)
 b.sheet('Clear',loc(x,y,16.48+19.1*(1.-r*r)),n,loop=(1,))
 # Short stepped breaks rather than an unbroken screen of wires.
 for x0 in np.linspace(-88.,88.,29 if b.detail==2 else 15):
  limit=A*np.sqrt(1.-(x0/R)**2)-1.1
  for low,high in ((-limit,min(-39.,limit)),(max(-limit,-5.),limit)):
   if high-low<5.:continue
   y=np.linspace(low,high,max(3,round((high-low)/14.)))
   b.tube('Bead' if abs(x0)<68. else 'Light',loc(x0,y,depth(x0,y)+.65),.29 if b.detail==2 else .35,4)
 for y,left,right in [(-45.,-55.,69.),(-15.,-86.,-37.),(-8.,11.,87.),(5.,-87.,-25.)]:
  x=np.linspace(left,right,16)
  b.tube('Light',loc(x,y,depth(x,y)+.55),.43,4)
 # Moulded registration panel and small homologation stamp.
 def stamp(x,y,d):return loc(x,y,depth(x,y)+d)
 F=Field(b,stamp,n)
 F.seam('Bead',rect(0.,-5.,34.,8.,1.),.34,.61,6.,4)
 a=np.linspace(0.,2*pi,19)
 F.seam('Steel',np.c_[sg*44.+np.cos(a)*4.,-45.+4.*np.sin(a)],.32,.61,1.5,4)
 for j,L in enumerate([13.,21.,25.,18.]):
  F.seam('Bead',[(sg*49.-L*.5,-51.-j*2.),(sg*49.+L*.5,-51.-j*2.)],.31,.64,5.,4)
 wire(b,True,p+n*35.7,.029*sg)


# Curvature of the aluminium impact bar. The large change of tangent is
# at the end of the repeater, followed by six full folds in the bellows.
turn=PchipInterpolator([0.,275.,444.,530.,575.,618.,663.,687.,714.,737.,747.,752.,757.],
 [0.,6.,19.2,40.,61.,88.,124.,151.,185.,233.,270.,299.,322.])
def bar(s,y,d=0.):
 k=abs(s)/753.
 return P(turn(np.abs(s))-d,y+2.43*k**4,s)
def blade(b,mat,xs,shape):
 g=np.stack([bar(xs,y,d)for y,d in shape])
 b.sheet(mat,g,[-1,0,0])
 for k,side in ((0,-1.),(-1,1.)):
  edge=g[:,k]
  shift=np.mean(edge,axis=0);shift[0]+=4.2
  b.sheet(mat,np.stack([edge,edge*0+shift]),[0,0,side])
 return g
def bumper(b):
 s=np.linspace(-1.,1.,179)
 opts=[
  (366.,-94.),(367.,-55.),(371.,-36.),(378.,-23.),(391.,-21.5),(395.,-22.),
  (397.,-26.),(400.,-39.),(455.,-41.),(457.,-32.),(461.,-20.),
  (467.,-19.),(472.,-20.),(479.,-24.),(486.,-34.),(491.,-52.),
  (494.,-75.),(497.,-103.)]
 # Taper the rearward step at either end to avoid crossing the wing.
 end=np.array([bar(s*752.,y,d*(1.-.57*abs(s)**8))for y,d in opts])
 b.sheet('Paint',end,[-1,0,0])
 # Wedge-shaped matte strip filling the gap between painted panels.
 crown=b.top(b.nose,s)
 e=end[-1]
 cap=np.stack([e+[0.,-3.,0.],e+[-3.,.93,0.],e+[.33,3.12,0.],
    lerp(e,crown,.42)+[1.,-3.4,0.],crown+[-5.,-4.,0.],crown+[-2.6,-1.2,0.],
    crown+[.6,-1.3,0.],crown+[3.,-9.,0.]])
 b.sheet('Rubber',cap,[-1,.55,0])
 b.tube('Shadow',crown+[.52,-.73,0.],1.67,6)
 # Paint rolls underneath the edge of the shut line.
 b.sheet('Paint',np.stack([crown,crown+[.57,-2.25,0.],crown+[5.,-3.,0.]]),[-1,0,0])
 blade(b,'Rubber',s*534.,[(396.,-37.),(397.,-13.),(401.,-3.),(404.,-.67),(408.,0.),
     (439.,0.),(444.,-1.),(447.,-5.),(449.,-10.),(454.,-12.),(457.,-16.),(458.,-38.)])
 blade(b,'Gloss',s*532.,[(445.,-4.),(447.,-2.3),(449.,-3.56),(450.,-9.2)])
 b.lathe('Gloss',bar(357.,424.,-1.1),[-1,0,0],[(0.,14.1),(2.,14.2),(4.3,11.8),(4.5,.007)],26)
 for sg,k in [(-1.,0),(1.,-1)]:
  # Body-coloured undercut behind the end of the bar.
  edge=end[:,k]
  q=b.wall(419.3,edge[:,1],sg,-3.5)
  b.sheet('Paint',np.stack([edge,q]),[0,0,sg])
  # Lamp lens in a separate chamber. Work along the curve of the
  # bumper so it can still be read in a corner view.
  f=Field(b,lambda z,h,d:bar(z*sg,h,d),[-1.,0.,.57*sg])
  f.plaque('Shadow',rect(609.,426.,158.,61.8,4.),-13.,.1,1.73,'Rubber')
  f.plaque('Amber',rect(610.,430.9,152.,53.8,5.),-10.2,.38,1.31,'Amber')
  prism(b,f,'Amber',537.,682.,408.,454.,-8.88,58 if b.detail==2 else 32,12,1.24,.68)
  f.fill('Amber glass',rect(610.,430.8,151.,53.1,5.),-7.9,2.15,7)
  for edge0 in np.r_[542.,551.,np.linspace(582.,641.,17),669.,675.]:
   f.seam('Amber',[(edge0,408.),(edge0,453.)],.68,-7.6,11.,5)
  for pos in (539.,678.):screw(b,f,pos,431.,-6.74,2.88,'Gunmetal')
  for y in [406.,455.]:
   f.seam('Amber',[(540.,y),(682.,y)],1.13,-8.05,7.,5)
  f.strip('Shadow',[(528,400),(528,456)],[(534,400),(534,456)],-13.,-5.)
  # Rubber return. Six deep, closely spaced folds and a heavier
  # moulding at either end of the joint.
  blade(b,'Rubber',np.linspace(687.,752.,37)*sg,
   [(401.,-20.),(403.,-9.),(405.,-2.),(409.,-.97),(442.,-.97),(448.,-2.3),(453.,-7.7),(457.,-21.)])
  u=np.linspace(0.,1.,73)[:,None];v=np.linspace(-1.,1.,19)[None,:]
  r=.5-.5*np.cos(2.*pi*7.*u)
  x=295.+160.*u-15.3*v-3.7*v**6
  z=757.+14.7*r+15.*soften(u)+4.6*np.sin(u*pi)-14.*v**8
  spec=P(x,432.+78.*v-3.*u,sg*z)
  b.sheet('Rubber',spec,[0,0,sg])
  for j in [0,-1]:
   edge=spec[:,j]
   shift=edge+[0,4.5 if j else -4.,sg*-22.]
   q=b.wall(np.maximum(160.,edge[:,0]-106.),edge[:,1],sg,-53.)
   b.sheet('Rubber',np.stack([edge,shift,q]),[0,1 if j else -1,0])
   edge=spec[j]
   b.sheet('Rubber',np.stack([edge,edge+[7. if not j else -7.,0.,-59.*sg]]),[1 if j else -1,0,sg*.33])
  # Small washer buttons on top of the painted impact bar.
  jet=bar(617.*sg,489.,-38.)
  axis=unit(P(-.308,1.,sg*.169))
  b.lathe('Gloss',jet,axis,[(-9.,13.),(.7,14.),(3.3,13.),(4.1,12.),(4.8,6.),(5.4,4.),(6.3,.01)],22)
  b.ball('Gunmetal',jet+axis*4.5,[4.4,3.,4.5],11,7)
  b.rod('Well',jet+axis*5.,jet+axis*7.9+[1.,0.,0.],1.6,9)

def chin(z,y,d=0.):
 s=np.abs(z)/737.
 bend=30.*s**2+68.*s**4+143.*s**10
 x=47.2+bend+11.*((y-242.)/116.)**2+.053*(247.-y)
 return P(x-d,y+5.5*s**6,z)
def fog(b,side):
 # The fog-lamp housing is a black tray with an off-centre lens and
 # two fasteners at the inboard edge. The lower edge slopes gently.
 F=Field(b,lambda u,v,d:chin(side*u,v,d),[-1.,0.,side*.2])
 F.fill('Rubber',rect(475.,269.,186.,87.,10.),-17.,.83,6)
 F.plaque('Gunmetal',rect(469.,269.,148.,69.,7.),-12.9,.49,2.2,'Gloss')
 F.plaque('Bead',rect(469.,269.,141.,61.,6.),-10.,.25,1.32,'Gunmetal')
 # Deep rectangular reflector, one upper aperture, and raised grooves
 # at either end. Side walls remain dark in the unlit proof.
 for name,p,q,d in [
  ('Fog lamp',[(402,244),(535,244)],[(436,263),(504,263)],-6.8),
  ('Fog lamp',[(436,263),(504,263)],[(437,289),(504,289)],-6.61),
  ('Steel',[(402,244),(402,296)],[(436,263),(437,289)],-6.8),
  ('Steel',[(535,244),(535,296)],[(504,263),(504,289)],-6.8),
  ('Bright',[(402,296),(535,296)],[(437,289),(504,289)],-6.8)]:
  F.strip(name,p,q,d,-9.,3)
 prism(b,F,'Fog lamp',439.,503.,264.,287.,-6.5,12,4,.96,.46)
 for u in [404.,410.,414.,421.,518.,524.,529.,534.]:
  F.seam('Bead',[(u,245.),(u,294.)],.67,-4.6,11.,5)
 F.seam('Silvered',rect(469.,269.,136.,56.,6.),1.25,-5.4,17.,6)
 F.fill('Clear',rect(469.,269.,137.,57.,6.),-4.9,3.21,6)
 for y in [246.,289.]:screw(b,F,392.5,y,-15.1,2.9)
 screw(b,F,546.,269.,-15.1,2.7)
def valance(b):
 F=Field(b,chin,[-1,0,0])
 q=737.
 # Model the apertures by subtracting them from the skin. The returns
 # below close against a separate wire mesh and a blackened radiator.
 profile=shapely.box(-q,211.,q,368.)
 slots=[rect(0.,276.,737.,24.,11.7,7),rect(0.,241.,730.,25.,12.1,7)]
 holes=[cv([(381.,228.),(559.,228.),(572.,313.),(387.,311.)],12.)*[s,1.]for s in (-1.,1.)]
 for j,line in enumerate(slots+holes):
  poly=shapely.Polygon(line)
  profile=profile.difference(poly)
  line=refine(line,9.3 if b.detail>1 else 15.4)
  raw=np.array(poly.centroid.coords[0])
  direction=unit(np.gradient(line,axis=0))
  inward=np.c_[-direction[:,1],direction[:,0]]
  if dot(inward,raw-line).sum()<0:inward=-inward
  t1=2.84 if j<2 else 3.6
  wall=np.stack([F.pts(line+inward*r,d)for r,d in
    [(0.,0.),(t1*.57,-.43),(t1*.89,-1.43),(t1,-3.),(t1,-12.),(t1+1.1,-25.)]])
  b.sheet('Paint',wall[:5],[-1,0,0],loop=(1,))
  b.sheet('Shadow',wall[-2:],P(0.,inward[:,1],inward[:,0]),loop=(1,))
 region(b,'Paint',profile,chin,[-1.,0.,0.],step=13. if b.detail>1 else 20.)
 F.fill('Well',rect(0.,258.,786.,112.,14.),-32.,0.,4,0.,21.)
 # Diamond wire across both slots. Cut each end back to behind the
 # valance so a camera looking through at grazing incidence sees metal.
 for sign in (-1.,1.):
  off=-18.87+sign*.69
  for z in np.arange(-366.,372.,10.):
   F.seam('Charcoal' if sign<0 else 'Gunmetal',[(z-43.*sign,218.),(z+43.*sign,298.)],.641,off,43.,4)
 for i in range(6):
  F.seam('Shadow',[(-364.,222.+15.*i),(364.,222.+15.*i)],1.35,-25.,22.,4)
 for side in (-1.,1.):fog(b,side)
 # Lower rolled lip. Cross section turns forward and back under the
 # cooler, then curls up into the return behind the wheel opening.
 s=np.linspace(-1.,1.,133)
 lip=np.stack([chin(s*q,h,ofs*(1.-.48*s**8)) for h,ofs in [
   (161.,-89.),(148.,-36.),(147.,-17.),(149.,16.),(153.,30.),
   (158.,35.),(166.,35.),(171.,31.),(181.,14.),(189.,4.3),(196.,1.),(207.,.07),(211.,0.)]])
 b.sheet('Paint',lip,[-1.,-.18,0.])
 b.sheet('Well',np.stack([lip[0],lip[0]+[203.,-1.,0.]]),[0,-1,0])
 b.tube('Shadow',chin(q*s,367.3,1.8),1.48,6)
 # Tie the grille skin into the painted corners and up to the bellows.
 for side,k in ((-1.,0),(1.,-1)):
  y=np.linspace(211.,368.,16)[1:]
  edge=np.vstack([lip[:,k],chin(q*side,y)])
  t=np.linspace(0.,1.,26)[:,None,None]
  xfinal=side*0.+505.+47.*soften((edge[:,1]-191.)/171.)
  carry=P(xfinal,edge[:,1]+np.maximum(0.,191.-edge[:,1])*.93,side*(b.flank(xfinal,np.maximum(203.,edge[:,1]))-1.3))
  mid=P(405.,edge[:,1],side*775.)
  g=lerp(lerp(edge,mid,t),lerp(mid,carry,t),t)
  b.sheet('Paint',g,[0.,0.,side])
  stop=g[:,-1]
  upper=stop+[13.,148.,0.]
  upper[:,2]+=side*4.6
  base=stop+[12.,-14.,-side*2.8]
  b.sheet('Paint',np.stack([base,upper]),[0.,0.,side])
  seal=upper+(P(9.,-4.,4.1*side))
  anchor=seal[-1]
  tip=b.wall(606.,504.,side,1.)
  line=lerp(anchor,tip,np.linspace(0.,1.,9)[1:,None])
  b.tube('Rubber',np.vstack([seal,line]),3.48,7)
 # External artwork has the model name, never the donor registration.
 T=Field(b,lambda z,y,d:P(18.+(z/278.)**2*3.-d,y,z),[-1,0,0])
 T.plaque('Shadow',rect(0.,346.,521.,109.8,6.),10.,1.12,1.33,'Rubber')
 T.art('front',0.,346.,516.,106.5,12.5,26)
 for s in (-1.,1.):
  b.box('Rubber',[32.,345.,s*188.],[48.,104.,51.],8.)
  b.box('Steel',[53.,342.,s*188.],[41.,95.,26.],5.)


def side_inlet(b,s):
 # Low red return, thin black wings, three rolled leading edges.
 from gills import cut
 corners=[[2552.,357.],[2633.,642.],[2827.,648.],[2850.,634.],
    [2840.,598.],[2791.,489.],[2761.,361.]]
 shape=cv(corners,10.6)
 cut(b,s,shape,94.,'rear brake duct','Paint',.821)
 for j in range(3):
  u=np.linspace(-1.,1.,41)
  x=2661.+25.3*j+u*(119.+j*6.1)
  y=411.+j*77.3+1.*u+5.3*(1.-u**2)
  rise=3.25+26.5*(1.-u**8)
  # Sweep into the intake, leaving a shallow blade visible in profile.
  edge=b.wall(x,y,s,rise)
  lead=b.wall(x-1.1,y+2.,s,-9.5)
  tail=b.wall(x,y-1.4,s,-79.)
  plate=np.stack([tail-[0,3.6,0.],lead-[0,5.5,0.],edge-[0,3.9,0.],
     edge+[0,3.4,0.],lead+[0,3.6,0.],tail+[0,4.3,0.]])
  b.sheet('Charcoal',plate,[0,0,s])
  b.tube('Gloss',edge,5.85,9)
  for k in (0,-1):b.ball('Gloss',edge[k],[11.,10.,11.],9,6)
 F=flank(b,s)
 a=np.linspace(.12,pi-.12,28)
 F.seam('Shadow',np.c_[2695.+60.*np.cos(a),281.+51.*np.sin(a)],1.37,1.,7.,6)
 for x,y in [(2587.,368.),(2661.,635.)]:screw(b,F,x,y,-3.,2.43)

def forging(q):
 from alloys import casting,spoke,rotate,cup
 z=q.lip;C=q.c;R=q.R
 # Rounded triangular apertures in a continuous red wheel web. The
 # turned silver rim begins outside the red barrel at the wheel face.
 profile=cv([(-8.,92.),(8.,92.),(21.,104.),(38.,134.),(37.,149.),
       (19.,155.),(0.,156.),(-19.,155.),(-37.,149.),(-38.,134.),(-21.,104.)],12.)
 holes=[rotate(profile,j*2*pi/5.+pi/5.)for j in range(5)]
 casting(q,'Paint',[0.,41.,50.,66.,85.,103.,116.,134.,147.,166.,175.],
    [C+6.,C+5.,C+2.,C+.2,C+.1,C+.6,C+1.7,C+2.,C+2.,C+3.2,C+4.1],
    pi/5.,holes,19.8,lip=14.5)
 for a in np.arange(5)*2.*pi/5.:
  spoke(q,a,[40.,52.,69.,98.,131.,146.,155.,160.,165.,169.],
   [14.,21.,24.,30.,38.,42.,43.,43.,40.,30.],
   [C+5.3,C+6.7,C+7.9,C+10.5,C+13.6,C+13.8,C+13.,C+11.8,C+9.2,C+4.1],thick=20.,metal='Paint',channel=-1.6)
  for y,r in [(5.,19.5),(9.1,17.8)]:
   q.pin('Gloss',a+pi/5.,q.pcd,C+y-8.,9.1,r,6)
  arc=rotate(profile,a+pi/5.)
  q.b.tube('Paint',q.cart(arc,np.interp(mag(arc),[92.,122.,156.],[C+.24,C+1.75,C+2.23])),1.97,6,True,q.axle)
 q.ring('Paint',[(C-21.,163.),(C+2.,175.),(C+6.,173.),(C+6.7,168.),(C+5.7,165.),(C+3.8,164.)])
 q.ring('Alloy',[(C+3.4,172.),(C+7.3,172.),(C+10.,174.),(C+15.6,177.),(z-12.,R-13.),(z-7.,R-10.),(z-5.,R-6.)],inside=True)
 q.ring('Silvered',[(z-7.7,R-11.5),(z-7.,R-10.6),(z-6.,R-8.)],inside=True)
 cup(q,C+7.3,'Paint',68.)
 q.ring('Gold',[(C+11.,27.6),(C+12.1,27.45),(C+12.6,26.8),(C+11.,26.4)],48)

def rocker(b,side):
 # Painted sill and a narrow black strip with two rolled edges. Red
 # under the band is visible on both side photographs, even in shade.
 x=np.linspace(b.fa+b.arch[0]+14.,b.ra-b.arch[1]-15.,139)
 h=8.*soften((x-2480.)/293.)-4.*np.sin(pi*(x-x[0])/np.ptp(x))
 wrap=8.1*soften((x-2540.)/150.)
 z=b.flank(x,252.)+wrap
 def band(mat,curve):
  g=np.stack([P(x,y+h,side*(z+d))for y,d in curve])
  b.sheet(mat,g,[0,0,side])
  for j in (0,-1):
   q=g[:,j]
   b.sheet(mat,np.stack([q,q-[0.,0.,31.*side]]),[1 if j else -1,0,0])
  return g
 band('Paint',[(178.,-32.),(181.,-7.),(186.,7.),(196.,13.),(226.,19.),(252.,23.),(287.,29.),(298.,27.),(304.,6.),(307.,-3.)])
 band('Rubber',[(244.,14.),(246.,21.),(249.,27.),(254.,33.),(260.,35.),(275.,36.),(284.,35.),(288.,31.),(290.,24.),(291.,14.)])
 band('Gloss',[(282.,35.3),(285.,36.6),(287.,34.)])
 band('Gloss',[(247.,23.2),(249.,28.1),(251.,30.1)])

def pedestal(b,foot,sg,c):
 # Flag mirror. A tapered upright merges into the inside of the cup.
 # The diagonal base joint is visible from the front.
 def sections(rows):
  a=np.linspace(0.,2.*pi,29)
  ix=np.cos(a);iz=np.sin(a)
  power=lambda t:np.sign(t)*abs(t)**.58
  return np.stack([P(x+power(ix)*w,y+lean*power(iz)+pitch*power(ix),sg*(z+rz*power(iz)))
    for x,y,z,w,rz,lean,pitch in rows])
 x=foot[0]
 g=sections([(x+3.,789.,734.,44.,24.,-13.,0.),(x,804.,745.,49.,23.,-16.5,1.),
  (x,817.,752.,49.,22.,-17.5,2.),(x,819.,754.,48.,22.,-17.5,2.),
  (x,832.,759.,46.,22.,-11.,1.),(x,851.,763.,43.,21.,-.6,0.),
  (x+1.,855.,763.,42.,21.,0.,0.),(x+1.,867.,765.,42.,21.,0.,0.),
  (x+4.,921.,769.,41.,20.5,0.,5.),(x+8.,947.,770.,37.,17.,0.,5.),
  (x+14.,966.,776.,21.,12.,0.,0.),(x+14.,967.,778.,2.,1.,0.,0.)])
 b.sheet('Paint',g,g-g[:,:-1].mean(1)[:,None,:],loop=(1,))
 b.tube('Rubber',g[2],3.22,7,True,[0,1,0])
 b.tube('Shadow',g[5],1.73,7,True,[0,1,0])
 b.ball('Paint',foot+[0.,-7.,sg*2.],[103.,48.,32.],17,10,pow=.59)

def wipers(b):
 # The blades park to one side and sit on two double-jointed arms.
 for pivot in [.257,-.279]:
  y=np.linspace(0.,1.,38)
  coord=pivot+.594-.748*y
  station=b.front_lt+42.-12.*y+6.*np.sin(pi*y)
  line=b.roof_skin(station,coord,7.)
  b.tube('Rubber',line,3.31,6)
  bridge=line+P(0.,5.+4.*np.sin(pi*y),0.)
  b.tube('Gloss',bridge,2.9,6)
  for k in (3,16,22,34):
   b.rod('Gloss',line[k],bridge[k],3.3,6)
  stem=b.top(1454.,pivot,1.4)
  norm=unit(P(-.16,1.,0.))
  b.lathe('Rubber',stem,norm,[(0.,12.),(5.,13.5),(7.,11.2),(7.4,.03)],19)
  b.lathe('Gloss',stem,norm,[(6.,8.2),(17.,8.7),(19.,6.3),(24.,6.1),(24.,.1)],16)
  b.rod('Steel',stem+norm*23.,stem+norm*25.,5.2,6)
  c=bridge[19]
  p0=stem+norm*21.
  p1=p0+[44.,5.,22.]
  p2=lerp(p1,c,.51)+[-2.,13.,7.]
  b.tube('Gloss',np.stack([p0,p1,p2,c]),5.7,8)
  for p in (c,p1):b.ball('Gloss',p,[15.,14.,21.],12,7)

def panels(b):
 bonnet(b)
 for side in [-1.,1.]:main_light(b,side)
 bumper(b)
 valance(b)
 rear(b)
def build(path,detail=2):
 from body import Body
 from finish import dress
 from glb import export
 b=Body(9,detail,revision=6)
 setup(b)
 b.panels();b.cabin();dress(b)
 export(b,path)
if __name__=='__main__':
 import sys
 build(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 2)
