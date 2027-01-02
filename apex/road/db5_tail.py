"""DB5 rear coachwork. Millimetres from the same three datums as db5.py."""
from optics import *
from scipy.interpolate import CubicSpline

# Across the boot, the physical lamp carrier, the rolled end and back
# around the wing. The vertical parameter continues onto the boot lid.
# Centre offset, rise, extra sweep at the stack, inclination across the
# lid, outer half width, quarter station and height at the body joint.
JOIN=3962.
STATIONS=[
 (245,242,267,60,12,695,4109,277),
 (282,190,284,56,14,717,4141,292),
 (329,123,322,52,15,737,4177,327),
 (385, 88,381,50,11,754,4201,379),
 (431, 76,429,47, 8,761,4212,421),
 (481, 69,481,44, 5,767,4223,467),
 (544, 62,543,35, 2,771,4229,522),
 (617, 57,617,32, 1,774,4234,578),
 (687, 58,686,31, 0,774,4235,622),
 (739, 64,736,27, 0,773,4236,652),
 (778, 77,772,21, 4,771,4237,675),
 (810, 97,795, 7,12,768,4236,692),
 (841,122,809,-6,19,765,4233,703),
 (876,155,817,-9,23,763,4230,710),
 (942,222,827,-9,25,762,4211,722),
 (1012,292,836,-6,22,764,4180,730),
 (1100,380,844,-3,18,769,4125,739),
 (1197,477,851, 0,14,781,4053,747)]
UPPER=1305.
def pressing(b):
 steps=[0.,164.,334.,478.,565.,628.,686.,728.,796.,953.,1136.]
 rows=[]
 # The two flanks of the boot share the same centre tangent. Turn the
 # lamp station gradually onto the quarter instead of laying a second
 # fairing on top of the deck. Keep space for the lower blade and pipes.
 for h,c,y,sweep,rise,w,q,level in STATIONS:
  row=[h,c,y]
  side=1.-.083*soften((391.-h)/146.)
  wide=soften((h-848.)/457.)
  for z in steps[1:-3]:
   t=z/686.
   x=c+sweep*(.64*t*t+.36*t**6)
   height=y+rise*soften((t-.59)/.41)
   dx=(z-662.)/66.
   x+=16.*max(dx,0.)**2
   row.extend([x,height-5.*max(dx,0.)**2,z*side*(1.-.124*wide)])
  # Arc around the corner to the material joint on the original wing.
  end=clamp((h-778.)/470.)
  drop=soften((h-702.)/320.)
  row.extend([c+sweep+59.-31*end,y+rise-13.*drop,w-10.-48.*end,
              b.L-q,lerp(y+rise,level,.44)-19.*drop,w+17.*end,level])
  rows.append(row)
 return steps,UPPER,rows

def setup(b):
 b.rear5=pressing(b)
 b.rearFair=lambda mesh,s,h:envelope(b,mesh,s,h)
 b.turn=(b.turn[0],0.)
 # Avoid a second longitudinal trough in the returning shoulder.
 x=b.bon.x
 y=b.bon(x)
 y[7:]=[932.,933.,922.,903.,892.,883.,876.,868.,863.,850.,831.,804.]
 b.bon=CubicSpline(x,y,bc_type='natural')
 # Lower edge of the side glass and the far end of the cove.
 b.rail1=548.
 b.tuck=44.
 b.aft=121.
 b.windows=[np.float64([(1970,882),(2108,1153),(2162,1194),(2249,1203),
                (2485,1204),(2702,1197),(2892,1181),(2819,879),(2195,880)]),
            np.float64([(2937,1174),(3070,1153),(3212,1111),(3373,1038),
                (3500,959),(3540,912),(3498,880),(2867,880)])]
 b.screens=(b.screens[0],(3177.,3685.,.869,.790,65.,8.,125.))
 b.wind[2:]=b.screens[1][:2]
 b.sides[0]=np.float64([(1910,887),(1736,855),(1674,773),(1671,286),(2745,296),(2850,761),(2854,888)])

def post(x,y,parent):
 # Pull the lower pillar round in plan. Preserve the datum of the
 # forward quarterlight and roll in through the waist progressively.
 v=soften((x-3130.)/530.)
 return parent-.634*v*(29.+57.*soften((1031.-y)/186.))

def wrap(b,x,a,X):
 # Let the glass retain its measured sweep. The outboard band carries
 # the tighter return to the pillar at the edge of the canopy.
 f=soften((x-b.wind[2])/(b.wind[3]-b.wind[2]))
 return X+f*(b.aft-43.)*a**2.25*(1.-soften((a-.70)/.30))

def fastback(x,z):
 dx=x-3718.
 u=z/534.
 # Let the crown start rolling beside the lower window, well before
 # the return to the pillar. Ease that extra curvature out as the
 # footprint narrows. The transverse fall at u=1 stays fixed.
 roll=24.*soften((4075.-x)/335.)
 return 1012.-.249*dx-.000106*dx**2-(20.+roll)*u**2-(78.-roll)*u**8

def lid(x,z,base):
 # Continuation of the fastback under the boot opening. In the oblique
 # photo its footprint sweeps inward across the broad rear deck. Meet
 # the second stamping over a small radius, with no intersecting shells.
 rise=fastback(x,z)
 # A shallow crown continues aft of the dome. Raise the shoulders
 # only outside the centre panel so the handle sits on a convex skin.
 band=soften((555.-np.abs(z))/280.)
 outer=base-10.*band*soften((x-3820.)/409.)
 rise=rise-25.*(z/500.)**2*soften((x-3985.)/310.)
 r=21.
 d=clamp(1.-np.abs(rise-outer)/r)
 crown=np.maximum(rise,outer)+r*d**3*(4.-d)/16.
 return lerp(base,crown,soften((x-3518.)/163.))

def deck(b,x,t,parent):
 # Smooth rise towards the small fins. The shallow central pressing is
 # crowned in both directions, without paired depressions above the plate.
 u=clamp(t/b.spinewidth)
 ridge=soften((u-.51)/.49)
 centre=b.bon(x)
 wing=b.sash(x)
 h=lid(x,b.half(x)*t,centre-13.*u*u+(wing-centre+13.)*ridge)
 edge=clamp((t-b.spinewidth)/(1.-b.spinewidth))
 h-=b.shoulder_drop*(1.-np.sqrt(np.maximum(0.,1.-edge**2)))
 return lerp(parent,h,soften((x-1610.)/711.))

def cluster(b,p,sg):
 # Red above amber above clear. A recessed housing follows the end of
 # the fin. The optical axes remain close to horizontal at all heights.
 field=p.side(sg)
 # The base of the recess is the mounting panel. Turn the body paint
 # around the lip and across the entire floor behind the three lenses.
 rim=rect(679.,717.,112.,308.,53.,10)
 p.pocket(rim,7.5,sg,'Paint','Paint',.975,[1.,0,0],'Lucas tail stack')
 field.seam('Rubber',rim,4.,1.,8.)
 field.seam('Bright',rim,3.35,4.3,7.)
 for i,(mat,cover) in enumerate([('Lens','Red glass'),('Amber','Amber glass'),('Reverse','Clear')]):
  y=[797.,705.,613.][i]
  center=P([4476.,4493.,4489.][i],y,sg*679.)
  n=unit(P(1.,.045*(1-i),.065*sg))
  N=48 if b.detail>1 else 32
  def spin(material,profile):
   b.lathe(material,center,n,profile,N)
  spin('Bright',[(-66,37),(-22,43),(-3,45.5),(3,45.5),(6,44),(5,40),(-5,37)])
  spin('Rubber',[(2,43),(7,42),(6,40),(2,38)])
  spin(mat,[(-9,34),(5,40),(11,39),(16,36),(20,32),(23,23),(25,.02)])
  spin(cover,[(5,41),(12,40),(18,37),(24,31),(28,24),(31,14),(32,.02)])
  # A smaller bulb, annular flutes and bright fixing screws remain
  # visible through the smooth outer lens in the unlit state.
  spin('Light',[(20,12),(24,10),(26,.02)])
  for j,(depth,radius) in enumerate([(24,17),(21,25),(15,34)]):
   spin(mat,[(depth-1,radius+1),(depth+1.8,radius),(depth,radius-1)])
  if i==0:wire(b,False,center+32.*n,.09*sg)
  lateral=unit(np.cross(n,[0.,1.,0.]))
  up=np.cross(lateral,n)
  for sign in (-1.,1.):
   a=center+17.*n+sign*34.*lateral
   b.rod('Steel',a,a+5.5*n,2.9,10)
   b.tube('Bright',[a+5.7*n-1.9*up,a+5.7*n+1.9*up],.48,5)

def filler(b,sg):
 # The flap is on the curved pillar all the way round to the edge
 # of the rear screen. A flat side projection buries half of it.
 def seat(x,t,d):
  a=t*sg/600.
  x1=b.roof_skin(x+1.,a)-b.roof_skin(x-1.,a)
  t1=b.roof_skin(x,a+.0002)-b.roof_skin(x,a-.0002)
  return b.roof_skin(x,a)+unit(np.cross(t1,x1))*np.asarray(d)[...,None]
 P5=Field(b,seat,[.6,.8,.4*sg])
 path=cv([(3711.,500.),(3642.,528.),(3698.,560.),(3775.,586.),(3801.,546.)],12.)
 P5.seam('Shadow',path,1.39,1.83,6.,7)
 P5.fill('Paint',path,2.,.78,9,1.6,7.)

def stack_badge(F,pos,depth,scale=1.):
 # DB above the numeral, shared by the small sill plaque and the
 # larger raised lettering beside the number plate.
 def letter(points,r=1.3):
  F.seam('Bright',pos(points),r*scale,depth,4.1,7)
 letter([(-14,-6),(-14,29),(-9,29),(-5,28),(-3,25),(-3,-2),(-6,-6),(-14,-6)],1.62)
 letter([(4,-6),(4,29),(10,29),(14,27),(14,15),(11,12),(14,10),(14,-3),(11,-6),(4,-6)],1.57)
 letter([(5,12),(12,12)])
 letter([(13,-11),(-12,-11),(-12,-17),(-4,-16),(6,-16),(11,-18),(13,-21),
  (11,-24),(6,-26),(-3,-26),(-9,-25),(-13,-22)],1.6)

def lid_seam(b,p):
 from upper import skin
 # The shut line follows a nearly constant physical width even as
 # the surface stations turn around the tail and converge at the roof.
 line=open_cv([(0,483),(358,484),(506,489),(543,495),(551,515),(552,635)],21.)
 lower=p.offset(*refine(line,8.).T,1.45)
 lower[0,2]=0.
 h=np.linspace(635.,UPPER,105)
 width=552.-2.*soften((h-635.)/(UPPER-635.))
 s=width+78.*soften((h-850.)/(UPPER-850.))
 for _ in range(4):
  s+=(width-p.sample(s,h)[:,2])/p.gradients(s,h)[0][:,2]
 turn=p.offset(s,h,1.45)
 # The leading edge of the lid meets the tapered roof. Solve for the
 # intersection instead of dropping the seam underneath the C pillars.
 u=.842*np.sin(np.linspace(-pi/2.,pi/2.,181))
 lo,hi=np.full_like(u,b.wind[3]),np.full_like(u,b.roofEnd)
 for _ in range(20):
  mid=.5*(lo+hi)
  x,y,z=skin(b,mid,u).T
  above=y>b.hood(x,z/b.half(x))
  lo,hi=np.where(above,mid,lo),np.where(above,hi,mid)
 edge=skin(b,mid,u)
 # Return from the pillar with its measured tangent and run straight
 # into the rear pressing. Sweep the whole joint as one closed loop.
 x0,_,z0=edge[-1]
 dx,_,dz=edge[-1]-edge[-2]
 t=np.linspace(0.,1.,36)
 x=x0+(JOIN-x0)*(.532*t+.468*t*t)
 span=width[-1]-z0
 z=width[-1]-span*np.maximum(0.,1.-(x-x0)*dz/(3.*dx*span))**3
 side=b.top(x,z/b.half(x))
 lift=P(.65,1.86,0.)
 side+=lerp(lift,turn[-1]-side[-1],t[:,None])
 half=np.vstack([lower[:-1],turn[:-1],side[:0:-1]])
 joint=np.vstack([half,edge[::-1]+lift,half[::-1]*[1.,1.,-1.]])
 # Keep the tube axis clear of the tangent on both corner returns.
 b.tube('Shadow',joint,1.95,7,True,[1.,.3,.9])

def finish(b):
 from newport import chrome_bar
 p=b.press[1]
 F=p.field
 for sg in [-1.,1.]:cluster(b,p,sg)
 lid_seam(b,p)
 F.plaque('Bright',rect(0,632.,571.,150.,22.),8.,1.,4.5,'Bright')
 F.plaque('Gloss',rect(0,632.,551.,132.,15.),11.,.5,2.,'Steel')
 F.art('back',0.,632.,536.,112.,14.)
 # Seat the handle in the boot. Even with its raised crest installed,
 # the bumper must set the length measured for the collision envelope.
 o=P(4504.,750.,0.)
 b.ball('Gloss',o+P(2.,-16.,0.),[85.,27.,285.],26,9,pow=.73)
 b.ball('Silvered',o,[96.,65.,345.],36,15,pow=.88)
 for sg in (-1.,1.):
  b.box('Plate lamp',o+P(17.,-23.,sg*99.),[51.,11.,49.],4.)
 # A shallow enamel badge is on the chrome handle in this reference.
 u,v=uvgrid(14,7)
 z=(u-.5)*164.;y=8.+(v-.5)*21.
 x=48.*np.maximum(.02,1.-(z/165.)**2-(y/30.)**2)**.46
 b.art('crest',o+P(x+2.,y,z),[1,0,0])
 stack_badge(F,lambda uv:np.array(uv)*[1.21,1.51]+[378.,642.],1.85,1.34)
 lock=p.sample(0.,461.)
 b.rod('Bright',lock,lock+P(14.,0,0),14.,23)
 b.rod('Steel',lock+P(14.,0,0),lock+P(16.,0,0),9.,16)
 b.tube('Shadow',[lock+P(17,-4,0),lock+P(17,4,0)],1.61,5)
 b.ball('Bright',lock+P(5,0,0),[18,14,69],21,6)
 chrome_bar(b,False)
 for z in (-567.,567.):
  center=P(4502.,282.,z)
  b.lathe('Bright',center,[1.,-.066,0.],[(-72.,29),(-11.,30),(-4.,30),(0.,29.),(1.,26.),(-6.,24.)],36)
  axis=unit(P(1.,-.066,0.))
  b.lathe('Shadow',center,axis,[(-5.,24.),(-14.,23.),(-102.,22.),(-103.,.02)],32,inside=True)
  b.lathe('Steel',center,axis,[(-663.,29.),(-582.,29.),(-565.,48.),(-293.,48.),(-271.,26.),(-50.,26.)],28)
  b.rig['jets'].append([z*.001,.282,(4503.-b.axis)*.001,0.,-.066,.998,.026])

def envelope(b,mesh,s,h):
 # Use the loft only as a parameterisation around the three-way return.
 # Project it onto a crowned top and rolled flank with a common tangent.
 # The radius tightens at the fin and opens again around the bumper.
 from scipy.ndimage import gaussian_filter
 def distance(x,y,z):
  span=x-JOIN
  half=b.half(JOIN)+b.half(JOIN,1)*span-.000043*span**2
  height=b.sash(JOIN)+b.sash(JOIN,1)*span-.000021*span**2
  lower=b.rock(JOIN)+.071*span
  drop=b.shoulder_drop
  # The bottom rim turns just below the nominal sill. Continue the
  # flank through the roll, avoiding a clamped vertical strip there.
  t=clamp((height-drop-y)/(height-drop-lower),0.,1.1)
  side=z-half+70.*t**2.13+18.*t**6+4.5*np.sin(t*pi)**2*soften(t/.11)
  crown=b.bon(JOIN)+b.bon(JOIN,1)*span-.000049*span**2
  w=half*(b.spinewidth+.068*soften(span/403.))
  u=clamp(z/w)
  top=y-lid(x,z,crown-13*u*u+(height-crown+13.)*soften((u-.51)/.49))
  rz=half-w
  fillet=np.hypot(np.maximum(z-w,0.)/rz,np.maximum(y-height+drop,0.)/drop)-1.
  # Inside the shoulder radius, keep the deck distance in the blend
  # below the tangent line too. A switch to side alone here produced
  # a horizontal ledge at the height of the boot handle.
  inside=np.maximum(side,top)+.25*np.maximum(0.,61.-np.abs(side-top))**2/61.
  shell=np.where(y<height-drop,np.where(z<w,inside,side),
                 np.where(z<w,top,fillet*drop))
  aft=x-(4516.-.000060*z*z-.00086*(y-633.)**2-109.*soften((466.-y)/235.))
  k=126.-68.*soften((z-425.)/240.)*soften((y-489.)/218.)
  # Compact C2 blend. Its first two derivatives match each parent
  # at the ends of the blend, avoiding a horizontal reflection seam.
  k*=1.31
  t=clamp(1.-np.abs(aft-shell)/k)
  return np.maximum(shell,aft)+k*t**3*(4.-t)/16.
 # Smooth only the sampling coordinates before walking along the gradient.
 # Keep exact outer boundaries for pressing.skin's stitch.
 from scipy.interpolate import RectBivariateSpline
 S=np.linspace(0.,s[-1],160);H=np.linspace(h[0],h[-1],160)
 def resample(arr,a,c,d,e):
  return np.stack([RectBivariateSpline(c,a,m)(e,d) for m in arr.transpose(2,0,1)],axis=-1)
 grid=resample(mesh,s,h,S,H)
 padded=np.concatenate([grid[:,:0:-1]*[1,1,-1],grid],axis=1)
 f=gaussian_filter(padded,[4.5,5.3,0.],mode='nearest')[:,len(S)-1:]
 q=lerp(mesh,resample(f,S,H,s,h),(soften((h[:,None]-280.)/177.)*
       soften((UPPER-h[:,None])/153.)*soften((s[-1]-s)/134.))[...,None])
 for _ in range(7):
  v=q.transpose(2,0,1)
  r=distance(*v)
  g=np.stack([(distance(*(v+d[:,None,None]))-distance(*(v-d[:,None,None])))/.2
       for d in .1*np.eye(3)],axis=-1)
  q-=g*(r/np.maximum(.09,dot(g,g)))[...,None]
 # The turned-under lip must still advance in height as it joins
 # the vertical wing. Ease back to the actual sill samples here.
 a=soften((s[None,:]-766.)/112.)*soften((347.-h[:,None])/76.)
 q[:,:,1]=lerp(q[:,:,1],mesh[:,:,1],a)
 return q
