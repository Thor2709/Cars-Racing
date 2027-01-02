"""European rear hardware, 1988 951. See docs/Type951Tail.md.
All tooling measurements in mm. The two-digit dimensions are interpolated
controls of the fitted surfaces, not factory measurements.
"""
from optics import *
from type930 import prism,screw
from type951 import setup

def tune(b):
 b.tail951=True
 old=b.rock
 b.rock=lambda x:old(x)+(396.-old(x))*soften((x-3477.)/306.)
 b.atlas='8r6'
 from type951_fit import fit
 fit(b)

def bend(x,q):
 from type951_fit import station
 # A monotone convex return in plan. q=1 on the whole outer wall.
 t=clamp(q)
 return (station(x)-x)*(-.045+.131*t*t+.914*t**7)

def shoulder(b,x,a,h):
 # Fold the flange directly out of the deck. The cross-section is
 # continuous from rear glass to the cut above the lamps. Use a
 # near-vertical radius where the crease reaches the sidewall.
 s=soften((x-3470.)/502.)
 f=softrise(b.tail-x)
 t=clamp((a-.743)/.257)
 # Roll down once from the deck to the shoulder. A second smoothstep
 # that flattened at the lip made a trough directly above each lens.
 radius=1.-np.sqrt(np.maximum(0.,1.-t*t))
 # In the rear photo the deck falls decisively outside the glass
 # before levelling across the lamp recess. Keep a small rolled edge.
 curve=819.-1.6*a*a+f*(1.-.33*t*t-.565*(1.-(1.-t*t)**3))
 curve-=(7.+21.*soften((b.tail-x)/216.))*radius
 return lerp(h,curve,s)
def softrise(d):
 return 1.49*np.minimum(d,56.)+22.*np.tanh(np.maximum(0.,d-56.)*.06772727)

def wiper(b):
 # The spindle is on the left as seen from behind. The blade follows
 # the glass toward the left hinge. Two leaf springs capture the rubber.
 def skin(x,z,h=0.):
  # Invert the bowed transverse coordinate at the actual blade station.
  t=z/636.
  for i in range(6):
   p=b.roof_skin(x,t)
   t+=(z-p[...,2])*.00133
  return b.roof_skin(x,t,h)
 def pick(t,h):
  return skin(3192.+t*455.,-515.+t*35.,h)
 grid=np.linspace(0.,1.,45)
 g=pick(grid,1.2)
 b.tube('Rubber',g,3.45,7)
 b.tube('Gloss',pick(grid,6.75),3.88,7)
 for t in (.15,.36,.65,.86):
  span=np.linspace(t-.095,t+.095,7)
  b.tube('Gloss',pick(span,8.86+5.2*np.sin(np.linspace(0.,pi,7))),2.79,6)
 for m in [.25,.75]:
  span=np.linspace(m-.13,m+.13,11)
  b.tube('Gloss',pick(span,13.5+7.1*np.sin(np.linspace(0.,pi,11))),3.34,7)
 span=np.linspace(.213,.787,16)
 a=pick(span,18.+5.*np.sin(np.linspace(0.,pi,16)))
 for s in (-1.,1.):b.tube('Gloss',a+[0,0,s*4.5],2.57,6)
 for r in np.linspace(.236,.765,9):
  p=pick(r,20.+5.*np.sin((r-.213)*pi/.574))
  b.rod('Gloss',p-[0.,0.,5.],p+[0.,0.,5.],2.6,7)
 shaft=skin(3853.,-460.)
 axis=unit(P(.347,.924,-.125))
 b.lathe('Rubber',shaft,axis,[(-11,16),(1.,18.3),(3.,17.4),(4.,13.),(4.5,1.)],27)
 b.lathe('Gloss',shaft,axis,[(2.,11.),(8.4,13.),(9.,12.),(9.77,9.),(31.,9.),(33.,7.),(33.,.01)],22)
 # Tapered pressed arm and pivot pin. Track the curve so the arm never
 # disappears through the side of the glass at a change in angle.
 u=np.linspace(0.,1.,39)
 q=skin(3853.-u*450.,-460.-u*39.,27.+2.4*np.sin(pi*u))
 b.tube('Gloss',q,np.interp(u,[0,.04,.215,.49,1.],[9.4,11.,8.9,4.3,3.91]),8)
 b.rod('Gunmetal',q[8]-[0,0,10.],q[8]+[0,0,10.],2.94,10)

def duck(b):
 wiper(b)
 z=np.linspace(-1,1,129 if b.detail>1 else 85);a=np.abs(z)
 # Extrude the short rubber lip around both shoulders and carry it
 # forward in a continuously diminishing section along the glass.
 rows=[(3974.,931.,641.),(3990.,947.,642.),(4016.,955.,644.),
  (4086.,962.,646.),(4202.,981.,645.),(4221.,981.,643.),
  (4225.,978.,643.),(4226.,960.,642.),(4224.,954.,642.),
  (4203.,950.,641.),(4162.,933.,640.),(4123.,918.,637.),
  (4114.,919.,634.),(4088.,916.,630.),(4006.,911.,630.),(3974.,931.,641.)]
 lip=np.stack([P(x-(20.+74.*soften((x-3950.)/240.))*a**5,
   y+7.1-6.*a*a-5.*a**8,z*(r+2.7)-z*1.7*a**12)for x,y,r in rows])
 b.sheet('Rubber',lip,[0,1,0],loop=(0,))
 b.tube('Gloss',lip[8],1.24,6)
 b.tube('Rubber',lip[12],3.89,7)
 for sg,k in [(-1.,0),(1.,-1)]:
  end=lip[:,k]
  fade=np.linspace(0.,1.,43)[:,None,None]
  target=b.roof_skin(3410.,sg,2.)
  g=lerp(end,target,fade)
  # Roll onto the low outer part of the pane, away from the sweep arm.
  g[:,:,1]+=8.*np.sin(fade[:,:,0]*pi)
  g[:,:,2]+=sg*22.*np.sin(fade[:,:,0]*pi)
  side=end.copy()
  side[:,0]=np.minimum(side[:,0],4008.)
  side[:,2]=sg*(650.+(side[:,1]-944.)*.026)
  side[:,1]=916.+(side[:,1]-904.)*.68
  g=lerp(g,lerp(side,target,fade),np.sin(fade*pi)**.82)
  b.sheet('Rubber',g,[0,0,sg],loop=(1,))
  x=np.linspace(3123.,3998.,98)
  e=b.roof_skin(x,sg*.998,1.84)
  radius=7.6+7.8*soften((x-3220.)/300.)-4.*soften((x-3720.)/220.)
  b.tube('Rubber',e,radius,9)
  b.tube('Gloss',b.roof_skin(x,sg*.974,3.8),4.84,7)
  # Foil heater collector at either side.
  x=np.linspace(3214.,3849.,30)
  b.tube('Heater',b.roof_skin(x,sg*.939,-2.6),1.28,5)
 stamp=Field(b,lambda z,y,d:P(4225.55+d,y,z),[1,0,0])
 stamp.art('mark',0.,974.7,272.,19.,1.42,32)

# Engineering coordinates on the curved rear panel. A small stretch at
# the last corner lets the perimeter be radiused in arc distance.
def arc(z,y,d=0.):
 t=np.abs(z);u=clamp((t-556.)/235.)
 stretch=88.*u**2.34
 radial=(y-712.)/81.
 # Near-horizontal flutes turn onto the side. The outside edge is drawn
 # in at its high point, the inboard mullions remain vertical.
 x=4177.-26.*(t/565.)**2-.6*u-128.*u**2.2
 x=x+radial*(5.2+20.*u*u)
 z1=t-stretch-14.5*radial*u**2
 a=1.412*u**1.49
 return P(x+d*np.cos(a),y-1.0*u**4,np.sign(z)*(z1+d*np.sin(a)))
def wingface(b,z,y,d=0.):
 x=b.tail-(y-819.)/1.49
 return b.top(x,z/b.half(x))+P(d*.838,d*.545,0.)
def upper(b):
 F=Field(b,lambda z,y,d:wingface(b,z,y,d),[1.,.657,0])
 F.art('script',407.,863.,273.,59.,3.25,50)
 for sg in (-1.,1.):
  F.seam('Paint',[(sg*564.,819.),(sg*564.,911.)],1.77,1.,6.)
  F.seam('Shadow',[(sg*564.,819.),(sg*564.,911.)],.74,2.33,7.)
 p=wingface(b,0.,898.,1.3)
 axis=unit(P(1.,.657,0.))
 b.lathe('Gloss',p,axis,[(-3.8,14.3),(.1,15.),(4.3,13.8),(5.6,12.4),(5.8,1.)],27)
 b.lathe('Gunmetal',p,axis,[(4.9,9.4),(6.5,9.24),(7.,7.9),(7.16,.1)],27)
 b.rod('Shadow',p+7.3*axis-[0,0,5.],p+7.3*axis+[0,0,5.],.79,6)


def optical(b,sg):
 # Upper fog, reverse and turn, lower stop, reflex and tail.
 # The brightly reflective central square is not the stop filament.
 face=Field(b,lambda z,y,d:arc(z*sg,y,d),[1.,0.,sg*.29])
 env=cv([(298.,630.),(298.,793.),(772.,793.),(781.,791.),
    (785.,781.),(790.,630.)],5.4)
 face.plaque('Shadow',env,-2.76,1.,2.41,'Gloss',11)
 for j,(lo,hi)in enumerate([(302.,430.4),(435.,559.8),(565.,785.)]):
  for k,(bot,top)in enumerate([(635.,709.6),(714.,786.5)]):
   # Slight taper and shadow border on each individual optical chamber.
   curved=hi-3.5 if j==2 and k else hi
   outline=rect((lo+curved)*.5,(bot+top)*.5,curved-lo,top-bot,3.41)
   mat=[['Brake','Ruby facets','Lens'],['Fog well','Reverse','Amber']][k][j]
   face.plaque(mat,outline,.01,.04,1.29,'Gloss',9)
   size=2 if b.detail==2 else 1
   nx,ny=[(20,13),(25,14),(31,15)][j]
   prism(b,face,mat,lo+1.36,curved-1.36,bot+1.36,top-1.36,
     .51,nx*size,ny*size,.94,1.3 if j==1 and not k else .04)
   cover='Red glass' if not k or j==0 else 'Clear' if j==1 else 'Amber glass'
   # Roll a shallow pillow onto the entire cover, using continuous
   # curvature across both diagonals of each rectangular cell.
   u=np.linspace(0.,1.,15)[:,None]
   v=np.linspace(0.,1.,29 if j==2 else 15)
   cut=3.41-np.sqrt(np.maximum(0.,3.41**2-np.maximum(0.,3.41-np.minimum(u,1.-u)*(top-bot))**2))
   sx=lerp(lo+cut,curved-cut,v)
   sy=lerp(bot,top,u)
   convex=2.32+3.35*(1.-(2.*u-1.)**2)+1.91*(1.-(2.*v-1.)**2)
   b.sheet(cover,face.project(sx,sy,convex),[1.,0.,sg*.25])
   face.seam('Gloss',outline,1.05,2.38,11.)
   if j==0 and k==0:wire(b,False,face.project(364.5,672.,4.),.054*sg)
   if j==2:
    # Integral side facing prisms at the tight bend and end wall.
    for n in np.linspace(bot+6.,top-6.,6):
     face.seam(cover,[(687.,n),(curved-2.,n)],.53,2.18,14.,5)
   if j==1 and not k:
    # Alternating angled facets embossed in the reflex reflector.
    for m in range(1,6):
     x=lo+10.7+m*17.25
     face.seam('Ruby',[(x,bot+1.64),(x-.4,top-1.64)],.37,1.56,16.,4)
 for y in [631.1,712.,791.2]:
  face.seam('Gloss',[(301.,y),(782.3,y)],2.03,2.26,6.)
 for x in [299.9,432.4,561.45,785.]:
  face.seam('Gloss',[(x,632.),(x,790.)],2.07,2.31,8.)

def body_panel(b):
 # The plate bolts to a pressed well between the two lens clusters.
 s=np.linspace(-791.,791.,147)
 y=np.float64([545.,551.,554.,556.,565.,581.,599.,604.,614.,621.,625.,
  630.,636.,648.,672.,699.,734.,768.,783.,789.,793.,796.,801.,810.])[:,None]
 d=np.float64([-13.,-5.,5.,9.,11.,11.,10.,9.,9.,3.,-4.,-6.,-6.,-7.,
   -8.,-8.,-8.,-8.,-8.,-7.,-4.,2.,6.,6.])[:,None]
 # Keep the upper plate lamps out of the path of the number plate.
 recess=soften((307.-abs(s))/31.)*soften((y-627.)/15.)*soften((795.-y)/24.)
 g=arc(s,y,d-28.*recess)
 # The corner of the pressing extends out to the side panel as one
 # smooth strip. Loft the *whole* strip to the rolled crest. Previously
 # the last panel came to a point at the end of the inner loop.
 g[-1,:,1]-=4.*soften((abs(s)-583.)/201.)
 g[-1,:,0]+=.55
 def outside(k,sg):
  edge=g[:,k]
  q=b.wall(b.tail,edge[:,1],sg)
  u=np.linspace(0.,1.,12)[1:,None,None]
  f=lerp(edge,q,u)
  f[:,:,2]+=sg*10.2*np.sin(u[:,:,0]*pi)
  f[:,:,0]+=2.8*np.sin(u[:,:,0]*pi)
  return f.transpose(1,0,2)
 panel=np.concatenate([outside(0,-1.)[:,::-1],g,outside(-1,1.)],axis=1)
 b.sheet('Paint',panel,[1.,0.,0.])
 def dist(points):
  d=np.r_[0.,np.cumsum(mag(np.diff(points,axis=0)))]
  return d/d[-1]
 xp=np.linspace(-1.,1.,1033)
 t=np.interp(dist(panel[-1]),dist(b.top(b.tail,xp)),xp)
 lip=b.top(b.tail,t)
 h=np.linspace(0.,1.,8)[:,None,None]
 # Match a nearly vertical lower flange to the top radius. Parameter
 # spacing follows the two actual arc lengths and stays monotone.
 fold=lerp(panel[-1],lip,h)
 fold[:,:,0]+=np.sin(h[:,:,0]*pi)*1.08
 fold[:,:,2]+=np.sin(h[:,:,0]*pi)*2.5*t**7
 b.sheet('Paint',fold,[1.,0.,0.])
 b.tube('Shadow',panel[1]+[1.,0.,0.],1.38,6)
 for k,sg in [(0,-1.),(-1,1.)]:
  optical(b,sg)
  # Paired recessed plate lights, lenses face down.
  b.box('Gloss',[4166.,791.,183.*sg],[25.,8.,61.],3.)
  b.box('Plate lamp',[4166.,785.8,183.*sg],[18.,3.7,49.],1.39)
  b.tube('Shadow',np.stack([wingface(b,564.*sg,819.,2.),arc(564.*sg,793.,2.8)]),.77,6)
 # The rear plate retains the project registration rather than copying
 # the plate of a photographed car. Fasten with slotted screw heads.
 plate=Field(b,lambda z,y,d:P(4154.+(y-699.)*.103+d,y,z),[1.,0.,0.])
 for sg in [-1.,1.]:b.box('Rubber',[4141.,696.,176.*sg],[18.,95.,37.],6.)
 plate.plaque('Plate yellow',rect(0.,699.,519.,112.,7.),1.,0.,.96,'Plate yellow',8)
 plate.art('back',0.,699.,518.,110.,2.21,36)
 for sg in (-1.,1.):screw(b,plate,sg*231.,699.,3.,3.96)
 # The seven outlined characters are individually triangulated, with a
 # separate rounded rectangle keyline on each of the outer returns.
 F=Field(b,lambda z,y,d:arc(z,y,d+10.9),[1,0,0])
 F.art('lettering',0.,578.,911.,41.,.63,100)
 for sg in (-1.,1.):
  pad=rect(sg*610.,578.,328.,22.84,4.78)
  F.seam('Bead',pad,.79,.72,4.,7)
 return g[0]

def impact(b,base):
 # A dark impact strip on the metal bumper has its own rolled ends.
 def mount(s,y,d=0.):
  t=clamp((abs(s)-579.)/235.)
  setback=10.*(np.minimum(1.,abs(s)/579.))**2+176.*t**2.05
  return P(4204.+d*(1.-.919*t**2)-setback,y+4.*t**4,
   np.sign(s)*(abs(s)-103.*t**2.09+d*t**1.53))
 u=np.linspace(-814.,814.,147)
 controls=[(545.,-39.),(544.,-19.),(543.,-5.),(540.,-.84),(535.,.89),
   (519.,1.2),(486.,2.),(457.,1.6),(449.,.76),(443.,-1.),(436.,-9.),
   (425.,-36.),(418.,-64.),(416.,-107.)]
 g=np.stack([mount(u,y,d) for y,d in controls])
 b.sheet('Shadow',np.stack([base,g[0]]),[1.,0.,0.])
 b.sheet('Paint',g,[1.,0.,0.])
 b.tube('Shadow',base+[1.,2.,0.],2.,6)
 u=np.linspace(-801.,801.,143)
 parts=[]
 for y,d in [(526.,.51),(525.,10.),(519.,22.),(516.,24.),(488.,25.5),
   (471.,25.),(467.,23.),(461.,11.),(460.,.42)]:
  parts.append(mount(u,y,d-np.minimum(6.,d)*soften((abs(u)-776.)/24.)))
 strip=np.stack(parts)
 b.sheet('Rubber',strip,[1.,0.,0.])
 for k,sg in [(0,-1.),(-1,1.)]:
  b.sheet('Rubber',np.stack([strip[:,k],strip[:,k]-[19,0,12*sg]]),[0.,0.,sg])
  edge=g[:,k]
  q=b.wall(b.tail,edge[:,1],sg,-.2)
  h=np.linspace(0.,1.,8)[:,None,None]
  fill=lerp(edge,q,h)
  fill[:,:,0]+=7.*np.sin(pi*h[:,:,0])
  b.sheet('Paint',fill,[0.,0.,sg])
  b.tube('Shadow',fill[0]+[0.,1.,sg*.82],1.97,7)
  b.tube('Shadow',edge+[.7,0.,sg*.74],1.6,7)
  b.sheet('Paint',np.stack([fill[0],fill[0]+[-1.,11.,-sg*1.]]),[1.,0.,sg])
  # Recessed bolts under the impact face.
  p=mount(sg*472.,434.,-11.)
  b.lathe('Gloss',p,[0,-1,0],[(-4.,14.),(3.,15.),(4.3,12.),(-1.,9.)],16)
  b.rod('Gunmetal',p,p+[0,-4,0],9.,7)
 socket=Field(b,mount,[1.,0.,0.])
 socket.plaque('Rubber',rect(498.,481.,42.,36.,4.3),26.4,.61,1.27,'Gloss')
 return g[-1]

def lower_return(b,sg):
 # One continuous moulding sweeps around the corner. The earlier loft
 # reversed its section at a common endpoint, leaving a folded tip.
 start=-436. if sg<0. else -263.
 z=np.linspace(start,sg*586.,39 if sg<0. else 126)
 x=4162.-10.*(z/595.)**2
 notch=soften(1.-abs(z-start)/52.)
 bot=343.+59.*notch
 top=388.+22.*notch
 centre=P(x,z*sg,bot,top)
 # Use the measured sidewall for the upper reveal. Every section has
 # the same winding all the way from the pipe to the wheel opening.
 turn=[[4146.,630.,342.,391.],[4133.,667.,340.,404.],
   [4111.,699.,339.,423.],[4078.,721.,336.,436.],[4032.,740.,333.,440.]]
 from type951_fit import station
 for u,v in [(4176.,328.),(4118.,322.),(4030.,314.),(3910.,305.),
    (3835.,298.),(3740.,292.),(3687.,291.),(3648.,296.),(3636.,306.)]:
  turn.append([station(u),b.flank(u,433.)+7.5,v,441.-8.*soften((3770.-u)/125.)])
 path=np.vstack([centre,turn])
 arc=np.r_[0.,np.cumsum(mag(np.diff(path[:,:2],axis=0)))]
 spline=CubicSpline(arc,path,bc_type='natural')
 t=np.linspace(0.,arc[-1],int(arc[-1]/(5. if b.detail==2 else 8.)))
 x,z,lo,hi=spline(t).T
 tangent=spline(t,1)[:,:2]
 normal=unit(P(tangent[:,1],-tangent[:,0]))
 def at(depth,alpha):
  return P(x-depth*normal[:,0],lerp(lo,hi,alpha),sg*(z-depth*normal[:,1]))
 # Roll the front and back radii into the undertray. Leave the upper
 # joint flush with the quarter pressing and a thin, dark part line.
 roll=soften((t-arc[len(centre)+2])/176.)
 rows=[(57.,-.04),(28.,0.),(11.,.018),(5.1,.061),(2.,.123),(.57,.214),
  (0.,.401),(.15,.702),(.8,.833),(2.,.911),(4.,.962),(7.,.988),
  (12.,1.),(28.,1.),(55.,.963)]
 face=np.stack([at(d+roll*19.*max(0.,1.-a)**2,a) for d,a in rows])
 b.sheet('Paint',face,[1.,0.,sg*.56])
 seam=face[11,t>=arc[len(centre)+3]]
 b.tube('Shadow',seam+[0.,.32,sg*.69],1.52,7)
 for k,side in [(0,[0.,0.,-sg]),(-1,[-1.,0.,0.])]:
  end=face[:,k]
  b.sheet('Paint',np.stack([end,np.tile(end.mean(0),(len(end),1))]),side)
 from tubs import tray
 under=tray(b,at(151.,.083),1)
 b.sheet('Well',np.stack([face[0],under]),[0.,-1.,0.])
 back=at(108.,.8)
 back[:,1]=np.maximum(438.,hi+3.)
 b.sheet('Well',np.stack([face[-1],back]),[1.,0.,sg])
 b.sheet('Well',np.stack([back,under]),[1.,0.,sg])
 return face[:,0]

def valance(b,top):
 ends=[lower_return(b,sg) for sg in (-1.,1.)]
 # Run a radiused return over the exhaust, using the same moulding at
 # both ends. The small reveal continues around the whole opening.
 t=np.linspace(0.,1.,41)
 arch=lerp(ends[0][:,None,:],ends[1][:,None,:],t[None,:,None])
 arch[:,:,1]+=5.*np.sin(pi*t)**2
 b.sheet('Paint',arch,[1.,0.,0.])
 b.sheet('Well',np.stack([arch[0],arch[0]+[-103.,0.,0.]]),[0.,-1.,0.])
 b.sheet('Well',np.stack([top,top+[-155.,32.,0.]]),[0.,-1.,0.])
 p=[4081.,397.,206.]
 b.box('Shadow',p,[92.,70.,8.3],3.)
 b.box('Well',[3799.,397.,115.],[358.,103.,463.],37.,cuts=3)
 # Only a dark curved shield is visible through the scallop. The
 # throat stays open to the actual pipe and the pressed silencer.
 b.ball('Gunmetal',[3774.,355.,51.],[249.,82.,215.],21,8,pow=.791)
 # A single pressed silencer behind the elliptical brightwork. Each rim
 # and the internal soot layer share one continuous section.
 a=np.linspace(0.,2*pi,57 if b.detail==2 else 35)
 def tube(m,z,y,rows,inward=False):
  g=np.stack([P(x,y+dy+h*np.sin(a),z+w*np.cos(a)) for x,dy,h,w in rows])
  # Viewed from the end, the row tangent runs from +z to +y.
  # The outer wall points radially away from the axis of the can.
  b.sheet(m,g,flip=not inward,loop=(1,))
  return g
 # The pressed silencer is suspended inboard of the cutout and the
 # terminal has a rolled, double-sided rim and a soot-lined throat.
 can=tube('Gunmetal',-358.,366.,[(3564.,0.,47.,80.),(3588.,0.,64.,98.),
  (3865.,0.,65.,102.),(3892.,0.,62.,99.),(3897.,0.,55.,95.),(3900.,0.,.5,.5)])
 b.tube('Steel',can[3,:-1],2.4,7,True)
 tube('Well',-350.,349.,[(3943.,12.,59.,94.),(3982.,8.,64.,94.),
  (4025.,5.,57.,85.),(4031.,3.,36.,48.)])
 tube('Gunmetal',-350.,349.,[(3890.,16.,30.,38.),(4038.,1.,34.,46.),(4122.,0.,35.,49.)])
 ring=tube('Satin',-350.,349.,[(4096.,1.,34.,49.),(4143.,.2,36.,52.),
  (4184.,0.,36.,52.),(4188.,0.,35.,51.),(4189.,0.,33.,49.),(4187.,0.,31.,47.),(4182.,0.,31.,47.)])
 b.tube('Bright',ring[3,:-1],1.14,7,True)
 tube('Well',-350.,349.,[(4184.,0.,31.1,47.1),(4165.,0.,30.8,46.8),
  (4070.,1.,29.,42.),(4056.,1.,.1,.1)],True)
 b.rig['jets'].append([-.35,.349,(4189.-b.axis)*.001,0.,-.021,.9998,.041])

def rear(b):
 duck(b)
 upper(b)
 base=body_panel(b)
 shelf=impact(b,base)
 valance(b,shelf)
def build(path,detail=2):
 from body import Body
 from finish import dress
 from glb import export
 b=Body(8,detail,revision=6)
 setup(b);tune(b)
 b.panels();b.cabin();dress(b)
 export(b,path)
if __name__=='__main__':
 import sys
 build(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 2)
