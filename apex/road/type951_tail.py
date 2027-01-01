"""European rear hardware, 1988 951. See docs/Type951Tail.md.
All tooling measurements in mm. The two-digit dimensions are interpolated
controls of the fitted surfaces, not factory measurements.
"""
from optics import *
from type930 import prism,screw
from type951 import setup
from scipy.interpolate import PchipInterpolator

def tune(b):
 b.tail951=True
 old=b.rock
 b.rock=lambda x:old(x)+(396.-old(x))*soften((x-3477.)/306.)
 b.atlas='8r6'
 b.screens=(b.screens[0],(2981.,3951.,.985,.976,123.,-11.,83.))
 b.wind[2:]=b.screens[1][:2]
 b.aft=44.
 # Flatten the upper hinge edge, then a single smooth section under the spoiler.
 x,y=np.float64([(2820.,b.roof(2820.)),(3032.,1222.),(3180.,1198.),
  (3390.,1154.),(3610.,1093.),(3850.,1012.),(3980.,956.),(4058.,891.)]).T
 source=b.roof
 r=CubicSpline(x,y,bc_type=((1,float(source(x[0],1))),'natural'))
 b.roof=lambda x,nu=0:np.where(x>=2820.,r(np.maximum(2820.,x),nu),source(x,nu))
 # The quarter light and hatch have a common rear post.
 b.windows[1]=np.float64([(2849.,1195.),(2972.,1178.),(3050.,1150.),
  (3156.,998.),(3130.,964.),(3058.,937.),(2920.,912.),(2727.,892.)])
def edge_drop(b,x,a):
 extra=np.maximum(0.,b.roof(x)-b.crown_drop-(942.+13.*soften((x-3200.)/500.)))
 return extra*soften((x-3083.)/229.)*(.068*a**3+.932*clamp((a-.791)/.209)**2.33)
def bend(b,x,z):
 # Use transverse distance in mm rather than a fraction of the varying
 # width. This keeps dx/dstation positive throughout the tight corner.
 q=np.abs(z)/b.half(b.tail)
 p=np.minimum(1.,q)
 setback=-9.+28.*p*p+88.*p**9+123.*p**17
 beyond=np.maximum(0.,q-1.)
 setback+=106.*np.tanh(24.*beyond)
 distance=np.maximum(0.,x-3592.)
 length=distance-np.minimum(distance,132.)+np.minimum(distance,132.)**2/264.
 return -setback*length/(b.tail-3658.)
def shoulder(b,x,a,h):
 # Fold the flange directly out of the deck. The cross-section is
 # continuous from rear glass to the cut above the lamps. Use a
 # near-vertical radius where the crease reaches the sidewall.
 s=soften((x-3470.)/502.)
 f=softrise(b.tail-x)
 t=clamp((a-.86)/.14)
 u=soften((a-.754)/.201)
 deck=819.-1.6*a*a+f
 edge=822.+39.*soften((b.tail-x)/284.)+18.*soften((b.tail-x)/106.)
 curve=lerp(deck,edge,u)-lerp(7.,46.,soften((b.tail-x)/280.))*(1.-np.sqrt(np.maximum(0.,1.-t*t)))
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
  return skin(3158.+t*489.,-515.+t*35.,h)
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
 rows=[(3942.,947.,646.),(3968.,965.,646.),(3995.,974.,646.),
  (4086.,981.,647.),(4202.,1004.,646.),(4221.,1004.,643.),
  (4225.,1001.,643.),(4226.,979.,642.),(4224.,976.,642.),
  (4203.,971.,641.),(4162.,951.,640.),(4123.,925.,637.),
  (4114.,919.,634.),(4088.,916.,630.),(4006.,911.,630.),(3942.,947.,646.)]
 lip=np.stack([P(x-(20.+74.*soften((x-3950.)/240.))*a**5,
   y+7.1-6.*a*a-5.*a**8,z*(r+2.7)-z*1.7*a**12)for x,y,r in rows])
 b.sheet('Rubber',lip,[0,1,0],loop=(0,))
 b.tube('Gloss',lip[8],1.24,6)
 b.tube('Rubber',lip[12],3.89,7)
 for sg,k in [(-1.,0),(1.,-1)]:
  end=lip[:,k]
  fade=np.linspace(0.,1.,43)[:,None,None]
  target=b.roof_skin(3242.,sg,2.)
  g=lerp(end,target,fade)
  # Roll onto the low outer part of the pane, away from the sweep arm.
  g[:,:,1]+=18.*np.sin(fade[:,:,0]*pi)-7.*np.sin(fade[:,:,0]*2*pi)
  g[:,:,2]+=sg*30.*np.sin(fade[:,:,0]*pi)
  side=end.copy()
  side[:,0]=np.minimum(side[:,0],4008.)
  side[:,2]=sg*(667.+(side[:,1]-944.)*.026)
  side[:,1]=938.+(side[:,1]-904.)*.51
  g=lerp(g,lerp(side,target,fade),np.sin(fade*pi)**.82)
  b.sheet('Rubber',g,[0,0,sg],loop=(1,))
  x=np.linspace(3098.,3959.,98)
  e=b.roof_skin(x,sg*.998,1.84)
  radius=7.6+7.8*soften((x-3220.)/300.)-4.*soften((x-3720.)/220.)
  b.tube('Rubber',e,radius,9)
  b.tube('Gloss',b.roof_skin(x,sg*.974,3.8),4.84,7)
  # Foil heater collector at either side.
  x=np.linspace(3214.,3849.,30)
  b.tube('Heater',b.roof_skin(x,sg*.939,-2.6),1.28,5)
 stamp=Field(b,lambda z,y,d:P(4225.55+d,y,z),[1,0,0])
 stamp.art('mark',0.,997.7,272.,21.,1.42,32)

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
   face.fill(cover,outline,2.25,1.51,steps=14,samples=12)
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
 for y,d in [(518.,.51),(517.,10.),(511.,22.),(508.,24.),(481.,25.5),
   (464.,25.),(460.,23.),(454.,11.),(453.,.42)]:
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

def valance(b,top):
 # Two open sections either side of the plume. The cutout walls turn up
 # to the underside of the bumper. A separate thin stay runs mid-way
 # along the longer inlet.
 for out,sg in [(True,-1.),(False,1.)]:
  x0=-473. if out else -249.
  n=81 if out else 177
  z=np.linspace(x0,732.*sg,n)
  shoulder=soften((np.abs(z)-607.)/144.)
  tip=clamp((np.abs(z)-686.)/46.)
  exit=soften(1.-abs(z-x0)/57.)
  x=4168.-9.*(z/605.)**2-90.*shoulder-53.*tip**2.04
  y=363.+10.*shoulder+30.*shoulder-3.*tip+51.*exit
  fold=[]
  for k,(d,h)in enumerate([(-89.,-23.),(-36.,-10.),(-16.,-6.),(-3.,-1.),
    (.0,4.),(-2.,8.),(-17.,10.),(-51.,9.),(-89.,8.)]):
   # Deeper fillet over the last part of the side return.
   v=k/8.
   side=tip**.67
   height=y+h+(61.*v-34.)*side
   width=z*(1.-(.008*(1.-v)+.002*v)*side)
   fold.append(P(x+d*(1.-.72*tip)+19.*tip*(v-.5),height,width))
  lip=np.stack(fold)
  b.sheet('Paint',lip,[1,-.12,sg*.182])
  tipwall=lip[:,0]
  b.sheet('Paint',np.stack([tipwall,np.tile(tipwall.mean(0),(len(tipwall),1))]),[0.,0.,-sg])
  # Radius the outer end into a separate quarter extension with a
  # taper toward the front and a small black joint around its perimeter.
  # Fair in plan and elevation independently so the top of the fairing
  # reaches the sidewall before the lower flange curls underneath.
  t=np.linspace(0.,1.,43)
  t0=[0.,.22,.43,.61,.86,1.]
  g=[]
  for j,(off,r) in enumerate([(56.,-6.),(16.,-3.),(5.,-.74),(.41,0.),(0.,7.),
     (0.,60.),(1.8,108.),(6.,117.),(27.,123.)]):
   rel=clamp(r/123.)
   p=lip[8-j,-1]
   far=np.float64([[p[0],p[1],p[2]*sg],
    [4001.-off*.74-23.*rel,431.-r*.61,767.-off*.59-rel*7.],
    [3958.-off*.56-15.*rel,433.-r*.68,799.-off*.86-rel*11.],
    [3888.-off*.33,430.-r*.842,819.-off-rel*14.],
    [3740.,419.-r,844.-off-rel*15.],
    [3669.+18.*rel,413.-r*1.074,849.-off-rel*19.]])
   a=PchipInterpolator(t0,far)(t)
   a[:,2]*=sg
   g.append(a)
  skirt=np.stack(g)
  b.sheet('Paint',skirt,[0,0,sg])
  b.tube('Shadow',skirt[1,3:],1.42,7)
  b.tube('Paint',skirt[3,1:],1.62,7)
  # Fold the leading corner back around the lower sill.
  cap=skirt[:,-1]
  b.sheet('Paint',np.stack([cap,np.tile(cap.mean(0),(len(cap),1))]),[-1,0,0])
  away=skirt[-1]-[37.,-31.,sg*97.]
  b.sheet('Paint',np.stack([skirt[-1],away]),[0,-1,0])
  # Close the forward edge of the mouth where it meets the side
  # extension, keeping the well behind the curved painted edge.
  ramp=skirt[1].copy()
  ramp[:,1]-=6.;ramp[:,2]-=sg*3.5
  b.sheet('Paint',np.stack([ramp,skirt[2]]),[0.,1.,sg])
  b.sheet('Well',np.stack([skirt[0]+[-81.,0.,-67.*sg],away]),[0.,0.,-sg])
  # Undertray closes behind the edge. Leave the port unobstructed.
  from tubs import tray
  underside=tray(b,lip[0]+[-205.,5.,0.],1)
  b.sheet('Well',np.stack([lip[0],underside]),[0.,-1.,0.])
  m=abs(z)<740.
  high=P(x[m]-157.,np.maximum(424.,y[m]+35.),z[m]*.96)
  b.sheet('Well',np.stack([lip[-1,m],high]),[1.,.3,0.])
  b.sheet('Well',np.stack([high,P(x[m]-90.,np.maximum(443.,y[m]+48.),z[m]*.966)]),[0.,-1.,0.])
 b.sheet('Well',np.stack([top,top+[-155.,32.,0.]]),[0.,-1.,0.])
 p=[4081.,397.,206.]
 b.box('Shadow',p,[92.,70.,8.3],3.)
 b.box('Well',[3848.,359.,115.],[437.,104.,463.],46.,cuts=3)
 b.ball('Anodized',[3835.,326.,51.],[249.,82.,215.],21,8,pow=.791)
 # A single pressed silencer behind the elliptical brightwork. Each rim
 # and the internal soot layer share one continuous section.
 a=np.linspace(0.,2*pi,57 if b.detail==2 else 35)
 def tube(m,z,y,rows,inward=False):
  g=np.stack([P(x,y+dy+h*np.sin(a),z+w*np.cos(a)) for x,dy,h,w in rows])
  # Viewed from the end, the row tangent runs from +z to +y.
  # The outer wall points radially away from the axis of the can.
  b.sheet(m,g,flip=not inward,loop=(1,))
  return g
 can=tube('Steel',-352.,338.,[(3630.,0.,56.,92.),(3649.,0.,73.,112.),
   (3904.,0.,74.,114.),(3950.,0.,71.,112.),(3955.,0.,63.,105.),
   (3959.,0.,32.,47.),(3959.,0.,.1,.1)])
 b.tube('Satin',can[3,:-1],3.7,8,True)
 for s in [-1.,1.]:
  z=-352.+s*73.
  b.rod('Satin',[3953.,338.,z],[3964.,338.,z],12.6,16)
  b.rod('Gunmetal',[3964.,338.,z],[3968.,338.,z],7.4,6)
  b.tube('Gunmetal',[[3954.,338.,z],[3953.,339.,-352.+s*47.],
   [3954.,369.,-352.+s*29.],[3957.,376.,-352.]],5.56,7)
 tube('Gunmetal',-368.,326.,[(3947.,14.,29.,38.),(4051.,7.,33.,46.),(4168.,.6,34.,47.)])
 ring=tube('Satin',-368.,326.,[(4141.,2.,34.6,47.),(4164.,.7,34.9,48.),(4169.,0.,33.,46.),(4168.,0.,30.6,43.),(4163.,.4,30.2,42.7)])
 b.tube('Bright',ring[2,:-1],1.37,7,True)
 tube('Well',-368.,326.,[(4166.,0.,30.4,43.),(4147.,1.,30.,42.),(4096.,3.,25.6,36.),(4080.,3.,.1,.1)],True)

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
