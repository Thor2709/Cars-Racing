"""Superleggera DB5 and the first series 5.3 Vantage."""
from optics import *
from transfer import plate,crest
def grille_from_template(front,points,depth,edge,bars,vertical,colour='Bright',fill='Well',weight=3.,rounding=23.):
 # Intersect the fin grid with the smooth outline. The gate curves out
 # and back in elevation, so cut each bar against the returns.
 outline=cv(points,rounding)
 front.plaque(fill,outline,depth,1.,6.,edge,9)
 x,y=outline.T
 for j,count in enumerate([bars,vertical]):
  if not count:continue
  s,v=[(y,x),(x,y)][j]
  for k in np.linspace(np.min(s)+13,np.max(s)-13,count):
   hit=(np.minimum(s[1:],s[:-1])<=k)&(np.maximum(s[:-1],s[1:])>k)
   heights=v[:-1][hit]+(k-s[:-1][hit])*np.diff(v)[hit]/np.diff(s)[hit]
   q=np.array([[np.min(heights)+3,k],[np.max(heights)-3,k]])
   if j:q=q[:,::-1]
   front.seam(colour,q,weight*(.72 if j else 1.),depth+(4.3 if j else 8.),36.,6)
def chrome_bar(b,front):
 # DB5. Spun blade with a deep rolled section. The bumper sweeps back
 # past the body. Its thickness tapers behind the torpedo-shaped corner.
 direction=-1. if front else 1.
 centre=67 if front else b.L-69
 level=410. if front else 392. if hasattr(b,"rear5") else 421.
 v=np.linspace(-1.,1.,181);q=abs(v)
 W=795. if front else 802.
 r=327. if front else 484.
 z=W*(1-(1-q)**1.62)*np.sign(v)
 x=centre-direction*(48.*q**2+r*q**6)
 y=level+10*q*q
 path=P(x,y,z)
 v1=unit(np.gradient(path,axis=0))
 out=unit(P(direction*v1[:,2],0.,-direction*v1[:,0]))
 corner=np.exp(-((abs(z)-681.)/116.)**2)
 k=1.-.98*soften((q-.957)/.043)
 # Enlarged corner rolls transition into the thinner middle span.
 a=np.linspace(0.,2*pi,21)[:,None]
 depth=(46.+12*corner)*k
 height=(33.+25*corner)*k
 offsets=out*(np.cos(a)*depth)[:,:,None]+P(0,np.sin(a)*height,0)
 b.sheet('Bright',path+offsets,offsets,loop=[0])
 b.tube('Bright',path+out*depth[:,None]+[0,1.,0],np.minimum(4.3,depth*.41),7)
 def at(z0):
  k=np.argmin(abs(z-z0))
  return path[k],out[k]
 for sg in [-1,1]:
  center,n=at(sg*(468 if front else 500 if hasattr(b,"rear5") else 463))
  p=center+P(6*direction,19.,0.)
  b.rod('Steel',p,p-P(direction*163.,0,0),19,12)
  # Tapered vertical bumper protection pieces, each with a chrome bead.
  shape=[(-110,3,11,-8),(-105,21,32,-13),(-86,35,46,-14),(-48,37,58,-5),(-23,39,64,0),
         (0,37,67,0),(22,32,58,-3),(43,28,51,-6),(84,22,43,-4),(107,16,32,0),(115,1,2,0)]
  t=np.linspace(-pi,pi,23)
  points=np.stack([p+P(direction*(depth*np.cos(t)+offset),h,width*np.sin(t))for h,width,depth,offset in shape])
  b.sheet('Bright',points,points-p,loop=[1])
  for i in [-1,1]:
   b.tube('Bright',points[:,11+i],3.,6)
  if not front:
   position,n=at(655*sg)
   # A small rear reflector in a turned chrome housing.
   # The rolled corner has already turned outboard here. Keep the
   # socket, spindle and reflector coaxial on the revised DB5 bumper.
   revised=hasattr(b,'rear5')
   socket=position+P(0.,-7.,0.) if revised else position
   p=socket+89.*n if revised else position+P(93,-3,0.)
   b.lathe('Bright',p,n,[(-105,14),(-51,33),(-14,28),(-2,25),(0,24),(-3,21)],36)
   b.lathe('Reflector',p,n,[(-12,18),(-4,21),(-1,21),(3,15),(4,.001)],32)
   b.lathe('Red glass',p,n,[(0,21),(5,14),(6,.001)],35)
   b.rod('Steel',p-(27.*n if revised else P(27,0,0)),socket,17,12)
def classic(b):
 # Continuous front pressing all the way from the lower air inlet up
 # to the leading edge of the bonnet. The lower corners are round in
 # vertical and horizontal section, leaving room for the chrome blade.
 def muzzle(z,y,d):
  t=z/750.
  k=soften((y-504.)/209.)
  x=103.+35*t*t+116*t**8+28.*k+97.*(1.-soften((y-249.)/186.))
  return P(x-d,y,z)
 front=Field(b,muzzle,[-1,0,0])
 w=np.linspace(-1,1,103)
 q=abs(w)
 h=np.array([244.,257.,273.,308.,357.,393.,422.,443.,472.,519.,559.,606.,660.,713.])[:,None]
 W=np.array([367.,468.,541.,613.,665.,705.,722.,745.,754.,747.,694.,579.,546.,511.])[:,None]
 y=h+(1.-soften((h-277)/180.))*51.*q*q
 # Roll the panel edge around the headlamp aperture, keeping the
 # bottom part below the indicator. Add rows where curvature changes.
 def recess(g):
  X,Y,Z=g.transpose(2,0,1)
  q=soften((abs(Z)-473.)/99.)*soften((Y-510.)/110.)
  return P(X+np.maximum(358.-X,0.)*q,Y,Z)
 y=CubicSpline(np.arange(len(y)),y)(np.linspace(0.,len(y)-1.,53))
 W=CubicSpline(np.arange(len(W)),W)(np.linspace(0.,len(W)-1.,53))
 g=recess(muzzle(w*W,y,0))
 b.sheet('Paint',g,[-1,-.4,0])
 b.sheet('Well',np.stack([g[0],g[0]+[279.,0,0]]),[0,-1,0])
 for sg,k in [(-1,0),(1,-1)]:
  yy=g[:,k,1]
  fade=soften((yy-301.)/261.)
  edge=g[:,k]
  middle=b.wall(299.,yy,sg)
  middle[:,0]=273.+59*fade
  middle[:,2]=sg*np.interp(np.linspace(0,13,len(yy)),np.arange(14),[520,590,620,669,711,742,759,765,776,778,772,766,752,731])
  goal=b.wall(394.,yy,sg,-4.)
  a=np.linspace(0.,1.,17)[:,None,None]
  sweep=lerp(lerp(edge,middle,a),lerp(middle,goal,a),a)
  sweep=recess(sweep);sweep[0]=edge
  b.sheet('Paint',sweep,[0,0,sg])
 # Seed the bonnet from the top edge of the gate and blend into the
 # upper body with a cubic. Match slope at the leading edge of the hood.
 a=np.linspace(0.,1.,35)[:,None]
 x=501.+57.*q**2
 start=g[-1];goal=b.top(x,.715*w,-1.8)
 C1=start+[49,83,0];C1[:,1]+=q**6*26.
 C2=b.top(x-126.,goal[:,2]/b.half(x-126.),4.7)
 A=a[:,:,None]
 surf=lerp(lerp(lerp(start,C1,A),lerp(C1,C2,A),A),lerp(lerp(C1,C2,A),lerp(C2,goal,A),A),A)
 surf=recess(surf)
 b.sheet('Paint',surf,[0,1,0])
 # A small winged enamel badge sits on the convex surface at the front.
 def lookup(z):
  return np.stack([CubicSpline(w,g,axis=0)(z) for g in surf])
 u,v=uvgrid(20,13)
 xx=321.+(v-.5)*125.;zz=(.5-u)*202.
 pos=lookup(zz[0]/536.)
 rise=np.stack([np.interp(xx[:,j],pos[:,j,0],pos[:,j,1]) for j in range(xx.shape[1])],axis=1)
 b.art('crest',P(xx,np.maximum(rise,b.hood(xx,zz/b.half(xx)))+3.5,zz),[0,1,0])
 for sg in [-1.,1.]:
  # Slanted Perspex shield stands proud of a separate sealed-beam
  # lamp. The upper quarter has a softer radius than the lower edge.
  center=P(198.,690.,sg*646.)
  d=unit(P(-.823,.563,.061*sg));up=unit(P(.563,.823,0.))
  width=unit(np.cross(up,d))
  t=np.linspace(0,2*pi,73 if b.detail>1 else 55)
  ring=center+up*(np.sin(t)[:,None]*154.)+width*(np.cos(t)[:,None]*(114.+6*np.sin(t)[:,None]))
  u=np.linspace(0.,1.,35)[:,None]
  end=847.-75*np.sin(t)
  xx=lerp(ring[:,0],end,u)
  zz=lerp(ring[:,2],sg*633.+170.*np.cos(t),soften(u*1.45))
  fender=b.hood(xx,clamp(zz/b.half(xx),-.993,.993))
  h=lerp(ring[:,1],fender-9.,soften(u*1.17))
  h+=np.sin(pi*u)*(18.+15*np.sin(t))
  zz+=np.sin(u*pi)*np.cos(t)*8.1
  mesh=P(xx,h,zz)
  b.sheet('Paint',mesh,P(0,np.sin(t),np.cos(t)),loop=[1])
  b.tube('Paint',ring,11.,9,True,d)
  b.tube('Bright',ring+8*d,7.69,10,True,d)
  b.tube('Rubber',center+(ring-center)*.938+10*d,3.5,7,True,d)
  r=np.linspace(.001,1.,14)[:,None,None]
  interior=center+(ring-center)*r+d*(7.-129.*(1.-r**2))
  b.sheet('Steel',interior,d,loop=[1])
  beam=unit(P(-1,.121,.072*sg))
  p=P(256.,681.,sg*655.)
  roundlamp(b,p,beam,103.,True,'Bright',True)
  cover=center+(ring-center)*r+d*(15.+67.*(1.-r*r))
  b.sheet('Clear',cover,d,loop=[1])
  for k in (0,18,36,54):
   pt=ring[round(k*(len(t)-1)/72)]+d*14.
   b.rod('Bright',pt,pt+d*3.14,3.1,8)
   b.tube('Shadow',[pt+d*3.27-width*1.78,pt+d*3.27+width*1.78],.54,4)
  # Lower round side lamps on spun-chrome cups.
  p=P(144.,519.,sg*654.)
  n=unit(P(-1,-.04,sg*.078))
  b.lathe('Bright',p,n,[(-141,13),(-64,49),(-6,46),(0,44),(1,41),(-7,35)],33)
  b.lathe('Position',p,n,[(-6,35),(1,36),(13,29),(21,18),(24,.01)],31)
  b.lathe('Clear',p,n,[(0,37),(9,34),(18,26),(26,12),(27,.01)],31)
  for a in np.linspace(0,2*pi,13)[:-1]:
   vec=P(0,np.sin(a),np.cos(a))
   b.tube('Bright',[p+n*1+vec*36,p+n*16+vec*26,p+n*22+vec*13],.86,4)
 # The grille rim follows the S-shaped returns. Twelve horizontal vanes
 # are supported behind their edges by eight narrow uprights.
 half=[(0.,696.),(192.,693.),(276.,686.),(316.,673.),(353.,633.),(381.,606.),(444.,590.),(494.,571.),(506.,543.),(504.,486.),(492.,465.),(456.,459.),(0.,453.)]
 points=half+[(-x,y)for x,y in half[-2:0:-1]]
 grille_from_template(front,points,18.,'Bright',12,9,'Bright','Well',3.48,23)
 loop=cv(points,23.)
 front.seam('Shadow',loop,4.1,12.,19.)
 front.seam('Bright',loop,6.7,20.,15.,10)
 front.seam('Steel',loop,2.4,27.,15.)
 lower=rect(0,305,458,93,44)
 front.plaque('Well',lower,14.,.0,3.9,'Bright')
 for side in [-1,1]:
  low=front.pts(P(436.*side,333.),10.)
  b.ball('Well',low,[22,42,102],16,8)
 chrome_bar(b,True)
 mount=Field(b,lambda z,y,d:P(9+.000052*z*z-d,y,z),[-1,0,0])
 mount.plaque('Gloss',rect(0,406,509,110,7),4.,1.,3.5,'Bright')
 mount.art('front',0,406,504,104,7.6)
 # Shallow scoop with a perfectly straight lower edge and a hidden inlet.
 a=np.linspace(0.,1.,37)[:,None];q=np.linspace(-1,1,53)
 X=572.+26.*q**2+a*742.;Z=(204.-8.*a)*q
 base=b.top(X,Z/b.half(X),1.)
 top=base.copy();flange=(1.-q**6)**.67*(1.-soften(a))
 top[:,:,1]+=28.*flange
 b.sheet('Paint',top,[0,1,0]);b.sheet('Shadow',np.stack([base[0],top[0]]),[-1,0,0])
 b.tube('Paint',top[0],4.,7)
 for sg in [-1.,1.]:
  q=np.linspace(0.,1.,51)
  X=377.+216*q+566.*q**2
  Z=sg*(363.+91.*soften(q*.99))
  line=b.top(X,Z/b.half(X),1.43)
  b.tube('Shadow',line,1.23,5)
  b.tube('Shadow',b.top(377.+14.*q*q,sg*.47*q,1.32),1.33,6)
 classic_tail(b)

def classic_tail(b):
 # Rounded DB5 luggage lid. Carry the outer edge into the quarters
 # and turn down the lower panel gently under the bumper.
 def tail(z,y,d):
  t=abs(z)/749.
  c=soften((y-491.)/242.)
  x=4491.-27.*t*t-90.*t**9
  x+=4.*c-34.*soften((y-714.)/114.)
  x-=103.*(1.-soften((y-265.)/200.))
  return P(x+d,y,z)
 F=Field(b,tail,[1,0,0])
 t=np.linspace(-1.,1.,93)
 h=np.array([265.,277.,307.,343.,393.,430.,468.,493.,506.,516.,539.,579.,639.,703.,738.,766.])[:,None]
 width=np.array([427.,544.,624.,682.,710.,727.,737.,741.,742.,744.,745.,748.,748.,746.,743.,739.])[:,None]
 z=t*width
 y=h+soften(abs(z)/704.)**4*(18.+26.*(1.-soften((h-311.)/127.)))
 g=tail(z,y,0.)
 g[8:11,:,0]+=[[-1],[-5],[-3]]
 b.sheet('Paint',g,[1,0.,0])
 b.sheet('Paint',np.stack([g[0],g[0]-[362.,0,0]]),[0,-1,0])
 # Curvature of the deck around the backlight.
 v=np.linspace(0.,1.,27)[:,None,None]
 p0=g[-1];X=4166.-36*t*t
 p1=b.top(X,p0[:,2]/b.half(X),-5.)
 c=p0+P(-82.-t*t*45,48.+32*t*t,8*t)
 slab=lerp(lerp(p0,c,v),lerp(c,p1,v),v)
 b.sheet('Paint',slab,[0,1,0])
 for k,sg in [(0,-1),(-1,1)]:
  edge=g[:,k]
  height=np.maximum(edge[:,1],b.rock(4040.)-4.)
  wing=b.wall(4061.,height,sg,-3.6)
  join=lerp(edge,wing,.44)
  join[:,2]+=sg*np.array([119.,89.,49.,41.,28.,18.,15.,14.,14.,15.,15.,14.,17.,22.,22.,21.])
  join[:,0]+=32.
  wrap=lerp(lerp(edge,join,v),lerp(join,wing,v),v)
  b.sheet('Paint',wrap,[0,0,sg])
  # Individual faired fins taper from the buttress to the upper amber
  # unit. The red centre is wired as the brake light.
  middle=P(4442.,714.,sg*636.)
  phase=np.linspace(0.,2*pi,53)
  ring=middle+P(0.,145*np.sin(phase),57*np.cos(phase))
  X=lerp(ring[:,0],3809.,v[:,:,0])
  Z=lerp(ring[:,2],sg*651.+132.*np.cos(phase),soften(v[:,:,0]))
  Y=b.hood(X,Z/b.half(X))
  body=P(X,lerp(ring[:,1],Y-12.,soften(v[:,:,0]*1.46)),Z)
  b.sheet('Paint',body,P(0,np.sin(phase),np.cos(phase)),loop=[1])
  rim=squircle(sg*636.,714.,111.,282.,44,.58)
  F.plaque('Shadow',rim,12.,.0,3.4,'Gloss')
  F.fill('Bright',rim,16.,3.1,8,8.)
  F.seam('Bright',rim,3.,15.,13.)
  for j,m in enumerate(['Amber','Lens','Reverse']):
   p=P(4467.-11.*abs(j-1),714.+91.*(1-j),636.*sg)
   n=unit(P(1.,.056*(1-j),.092*sg))
   b.lathe('Bright',p,n,[(-62.,45),(-22.,48),(-4,48),(4,46),(5,42),(3,40)],37)
   b.lathe('Rubber',p,n,[(2.,42),(6.,40),(1.,38)],35)
   b.lathe(m,p,n,[(-2,38),(7,39),(15,36),(22,30),(27,22),(29,.001)],38)
   b.lathe({'Amber':'Amber glass','Lens':'Red glass','Reverse':'Clear'}[m],p,n,[(5,40),(15,39),(21,35),(29,24),(32,.01)],39)
   if j==1:wire(b,False,p+28.*n,.12*sg)
   for z0 in [-33,33]:
    r=p+P(19.,0.,z0)
    b.rod('Steel',r,r+n*5.,3.9,9)
    b.tube('Bright',[r+n*5.-P(0,2,0),r+n*5.+P(0,2,0)],.49,4)
   for ang in np.linspace(0.,pi*2.,13)[:-1]:
    vec=P(0,np.sin(ang),np.cos(ang))
    b.tube(m,[p+n*1+vec*34,p+n*19+vec*28,p+n*26+vec*12],1.37,4)
  F.seam('Shadow',open_cv([(sg*586,813),(sg*552,774),(sg*531,562),(sg*521,527),(sg*496,516),(0,516)],23),2.05,4.,18.)
  # Small longitudinal seam on the boot lid.
  q=sg*(.78-.102*soften((np.linspace(0.,1.,23))))
  b.tube('Shadow',b.top(np.linspace(4302.,3689.,23),q,1.67),1.55,6)
 F.plaque('Bright',rect(0,642.,552.,142.,16.),8.,1.,4.3,'Bright')
 F.plaque('Gloss',rect(0,642.,524.,116.,9.),11.,.1,2.,'Steel')
 F.art('back',0.,642.,517.,108.,14.)
 # Chrome number-plate lamp, boot handle and vertical 5 badge.
 o=P(4495.,752.,0.)
 b.ball('Bright',o,[116.,53.,331.],32,11,pow=.79)
 b.ball('Gloss',o+[6.,-17,0],[91.,29.,284.],22,9,pow=.73)
 for s in [-1.,1.]:
  b.box('Plate lamp',o+[18.,-23.,s*93.],[51.,11.,49.],4.)
 p=P(4495.,491.,0)
 b.rod('Bright',p,p+[14.,0.,0.],14.,23)
 b.rod('Steel',p+[14.,0,0],p+[16.,0,0],9.,16)
 b.tube('Shadow',[p+[17,-4,0],p+[17,4,0]],1.61,5)
 b.ball('Bright',p+[5,0,0],[18,14,69],21,6)
 F.art('script',372,649,136,67,8)
 # The upright pressing ends at 766 mm. Project the badge onto the
 # actual turning boot lid above the handle, following both directions.
 from scipy.interpolate import RectBivariateSpline
 across,lift=uvgrid(18,10)
 vv=.214+(lift-.5)*.257
 tt=(across-.5)*.214
 grid=P(*[RectBivariateSpline(v[:,0,0],t,slab[:,:,j]).ev(vv,tt)for j in range(3)])
 b.art('crest',grid+P(1.25,3.,0.),[.45,1.,0.])
 chrome_bar(b,False)
 # Original dual pipes, together on the left below the bumper guard.
 silencer(b,[-523.,-414.],308.,44.,4513.,-.056,'Steel')
 for z in [-523.,-414.]:
  b.lathe('Bright',[4510.,308.,z],[1,-.056,0],[(-73.,42),(-11.,45),(-4.,44),(0.,43.),(1.,39.),(-5.,37.)],34)
  b.rod('Steel',P(4019.,295.,z),P(4149.,306.,z),59.,25)


def polished_blade(b,front):
 # Thin chromed blade follows the lower line of the radiator. The end
 # turns through a right angle before it tapers back into the body.
 sign=-1 if front else 1
 width=879 if front else 873
 station=np.linspace(-1.,1.,151)
 h=abs(station)
 y=438. if front else 522.
 offset=38.+47.*h*h+(296. if front else 365.)*h**7
 path=P(offset if front else b.L-offset,y+5.*h**6,width*(1-(1-h)**1.69)*np.sign(station))
 axis=np.gradient(path,axis=0)
 toward=unit(P(axis[:,2]*sign,0.,-axis[:,0]*sign))
 # Triangular section with soft returns and a fine black edge underneath.
 k=1.-.963*soften((h-.916)/.084)
 shape=[(-47,-13),(-13,-22),(19,-19),(33,-12),(38,0),(33,12),(19,18),(-17,19),(-61,14)]
 surf=np.stack([path+toward*(d*k)[:,None]+P(0,yy*k,0) for d,yy in shape])
 b.sheet('Bright',surf,toward)
 b.tube('Gloss',surf[1],2.41*k,5)
 b.tube('Bright',surf[5],2.9*k,6)
 b.sheet('Steel',np.stack([surf[0],surf[-1]]),-toward)
 for sg in (-1.,1.):
  pivot=path[np.argmin(abs(path[:,2]-sg*456))]
  b.rod('Steel',pivot,pivot-P(sign*151.,0.,0.),15.,12)
def v540(b):
 # Early 1977 bolt-on model with the full body-coloured radiator blank
 # and two additional driving lights. Use the smaller painted front
 # valance and the high, very thin, polished bumper seen on the blue car.
 def face(z,y,d):
  t=abs(z)/819.
  height=soften((y-427.)/101.)
  sides=(43+14*height)*t*t+(105-27*height)*t**9
  taper=36.*(1.-height)+19.*soften((y-648.)/70.)
  lip=39.*(1.-soften((y-177.)/48.))
  socket=np.sqrt(((abs(z)-689.)/123.)**2+((y-588.)/111.)**2)
  # Roll the painted blank back around the pair of deep inner buckets.
  centre=np.sqrt((abs(z)-324.)**2+(y-585.)**2)
  relief=32.*(1.-soften((centre-56.)/25.))
  return P(37.+taper+sides-lip+relief+67.*(1-soften((socket-.82)/.235))-d,y,z)
 u=np.linspace(-1.,1.,139)
 curve=CubicSpline([168,173,185,205,248,343,412,434,480,544,630,673,692,706,723],
 [844,865,870,854,843,832,837,829,813,816,815,805,769,724,647],bc_type='natural')
 y=np.r_[[168.,173.,177.,184.,191.,198.,211.,228.],np.linspace(247.,723.,49)][:,None]
 g=face(u*curve(y),y,0)
 b.sheet('Paint',g,[-1,0,0])
 for sg,k in [(-1,0),(1,-1)]:
  Y=y[:,0];edge=g[:,k]
  h=np.maximum(Y,b.rock(414.))
  land=b.wall(414.,h,sg,-4.)
  p0=lerp(edge,land,.25)
  p0[:,2]+=sg*(13.+14.*soften((Y-294.)/118.))
  p1=lerp(p0,land,.75);p1[:,2]+=sg*11.
  a=np.linspace(0.,1.,23)[:,None,None]
  arc=lerp(lerp(lerp(edge,p0,a),lerp(p0,p1,a),a),lerp(lerp(p0,p1,a),lerp(p1,land,a),a),a)
  b.sheet('Paint',arc,[0,0,sg])
  b.tube('Paint',arc[:,2],4.7,7)
 # Radiused transition into the high front wing shoulders.
 w=abs(u);join=b.top(324.+53.*w**2,.864*u,-5.)
 k1=g[-1]+P(48.,42.+w*9.,23.*u)
 v=np.linspace(0.,1.,22)[:,None,None]
 bridge=lerp(lerp(g[-1],k1,v),lerp(k1,join,v),v)
 b.sheet('Paint',bridge,[0,1,0])
 b.tube('Paint',g[2],4.7,7)
 b.tube('Shadow',g[0],5.8,6)
 from tubs import tray
 b.sheet('Well',np.stack([g[0],tray(b,g[0]+[269,7,0],0)]),[0,-1,0])
 cam=Field(b,face,[-1,0,0])
 blank=[(-523.,494.),(-530.,569.),(-517.,620.),(-497.,629.),(-408.,636.),(-373.,650.),(-362.,669.),(-336.,674.),
        (336.,674.),(362.,669.),(373.,650.),(408.,636.),(497.,629.),(517.,620.),(530.,569.),(523.,494.),(499.,481.),(0.,478.),(-499.,481.)]
 bezel=cv(blank,19.)
 cam.fill('Shadow',bezel,3.,.3,10,4.,21)
 cam.seam('Shadow',bezel,6.7,4.4,17.)
 cam.fill('Paint',bezel*[.986,.934]+P(0,37.8),9.,1.,11,8.,19)
 cam.seam('Bright',bezel,3.43,10.,15.)
 cam.art('crest',0.,588.,167.,78.,13.42,22)
 polished_blade(b,True)
 for sg in (-1.,1.):
  # The outer pair are recessed within the wings. The auxiliary pair
  # stand proud of the blank on deep chromed cups.
  p=P(117.,591.,sg*687.)
  n=unit(P(-1,.074,.069*sg))
  b.lathe('Paint',p,n,[(-108.,123.),(-42.,121.),(21.,114.),(29.,109.),(29.,106.),(19.,103.),(4.,100.),(-12.,97.)],49)
  b.lathe('Well',p,n,[(-21.,99.),(7.,101.),(14.,98.),(9.,89.),(-39.,85.)],47)
  roundlamp(b,p-n*7.,n,89.6,True,'Steel',True)
  axis=unit(P(-1.,.037,sg*.036))
  C=P(19.,585.,sg*324.)
  b.lathe('Gloss',C,axis,[(-67.,27.),(-49.,79.),(-23.,99.),(-14.,101.),(3.,100.),(5.,89.)],41)
  roundlamp(b,C,axis,91.,'Full beam','Bright',True)
  lower=Field(b,lambda z,y,d:face(z*sg,y,d),[-1,0,sg*.33])
  # Full-width yellow indicator with a clear outer lens.
  lower.plaque('Gloss',rect(671.,336.,152.,60.,9),9.,1.,4.,'Bright')
  chamber(b,lower,'Amber',646.,336.,85.,52.,14.,6,9,'Gloss')
  chamber(b,lower,'Position',716.,336.,54.,52.,14.,6,6,'Steel')
  lower.plaque('Well',rect(431.,316.,229.,111.,16.),7.2,1.1,4.6,'Rubber')
  for yy in np.linspace(277,350,7):
   lower.seam('Steel',[(329.,yy),(532.,yy)],1.,10.7,38.,4)
  chamber(b,lower,'Fog lamp',428.,319.,159.,79.,14.,11,14,'Bright')
 # Thick black plate backing, no chrome surround on the central inlet.
 cam.plaque('Well',rect(0.,324.,629.,183.,16.),10.,.64,5.5,'Gloss')
 cam.plaque('Gloss',rect(0.,343.,538.,125.,6.),17.,.5,1.5,'Gloss')
 cam.art('front',0.,343.,526.,114.,21.5)
 for sg in [-1.,1.]:
  p=face(sg*241.,342.,25.)
  b.rod('Steel',p,p-P(3,0,0),3.6,9)
 # Sealed scoop and the small fasteners on the front of the blank.
 q=np.linspace(-1,1,55);v=np.linspace(0,1,29)[:,None]
 x=432.+11.*q**2+810.*v;z=q*(267.-19.*v)
 floor=b.top(x,z/b.half(x),2.)
 hump=floor.copy();hump[:,:,1]+=(1-q**8)**.623*(1.-soften(v))*53.
 b.sheet('Paint',hump,[0,1,0])
 b.sheet('Paint',np.stack([floor[0],hump[0]]),[-1,0,0])
 b.tube('Paint',hump[0],4.7,7);b.tube('Shadow',floor[0]-[.9,0,0],1.58,6)
 for j in [4,15,39,50]:
  p=.5*(floor[0,j]+hump[0,j])+P(-2.,0,0)
  b.rod('Bright',p,p-P(3,0,0),2.97,8)
  b.tube('Shadow',[p-P(3.15,0,1.8),p-P(3.15,0,-1.8)],.49,4)
 for sg in (-1.,1.):
  q=np.linspace(0.,1.,51)
  p=b.top(356.+1167.*q,sg*(.617-.035*q**4),1.4)
  b.tube('Shadow',p,1.61,5)
  b.tube('Shadow',b.top(356.+q*.1,sg*q*.617,1.7),1.48,5)
 bolt_on_tail(b)
def bolt_on_tail(b):
 # Early cars use a separate add-on lip over the rear panel.
 # The three outer lenses share a rear-facing gasket. The raised
 # quarter caps of a later flip-tail are deliberately omitted.
 def screen(z,y,d):
  t=abs(z)/826.
  return P(4602.-17.*t*t-106.*t**10-25.*(1.-soften((y-437.)/192.))+d,y+10.*t*t,z)
 a=np.linspace(-1.,1.,117)
 y=np.array([424,434,448,489,545,578,603,621,646,699,752,773,792,805])[:,None]
 w=np.array([737.,776.,795.,807.,814.,821.,825.,825.,829.,831.,835.,834.,832.,817.])[:,None]
 g=screen(w*a,y,0.)
 b.sheet('Paint',g,[1,0,0])
 f=Field(b,screen,[1,0,0])
 u=np.linspace(0.,1.,16)[:,None,None]
 top=b.top(4360.,.931*a,1.3)
 b.sheet('Paint',lerp(g[-1],top,u),[0,1,0])
 for sg,k in [(-1.,0),(1.,-1)]:
  edge=g[:,k];base=b.wall(4242.,y[:,0]+11,sg,-4.)
  ctrl=lerp(edge,base,.39)+[23,0,13*sg]
  b.sheet('Paint',lerp(lerp(edge,ctrl,u),lerp(ctrl,base,u),u),[0,0,sg])
 f.plaque('Paint',cv([(-795,615),(-783,772),(-362,783),(362,783),(783,772),(795,615)],25),12.,-.13,4.4,'Bright',11)
 f.seam('Steel',[(-783,612),(783,612)],2.8,13.)
 f.seam('Bright',[(-782,622),(782,622)],4.3,18.)
 for sg in [-1,1]:
  corner=Field(b,lambda z,y,d:screen(sg*z,y,d),[1,0,sg*.28])
  box=rect(602.,696.,386.,140.,17.)
  corner.plaque('Shadow',box,24.,1.,3.2,'Bright')
  for x,dx,m in [(451.,72.,'Reverse'),(537.,90.,'Amber'),(628.,84.,'Brake'),(726.,108.,'Lens')]:
   p=chamber(b,corner,m,x,695.,dx,124.,28.,9.,9,'Steel')
   if x==628.:wire(b,False,p,sg*.11)
  corner.seam('Bright',box,3.7,33.)
  for x in (424.,779.):
   p=screen(sg*x,696.,40.)
   b.rod('Steel',p,p+P(3,0,0),4.2,8)
 # Recessed lock and raised Aston Martin wings in the centre of the
 # painted valance between the clusters.
 p=screen(0.,686.,17.)
 b.rod('Bright',p,p+[18.,0,0],21.,21)
 b.rod('Steel',p+[17.,0,0],p+[21.,0,0],11.,18)
 b.tube('Gloss',[p+[22.,5.,0.],p+[22.,-5.,0.]],1.63,5)
 # Distinct add-on spoiler with a painted return. Keep the base
 # continuous, with a fine black gasket on the mounting face.
 z=np.linspace(-1.,1.,103);a=abs(z)
 profile=[(4256.,832.,817.),(4302.,852.,833.),(4446.,889.,839.),(4556.,931.,831.),(4618.,942.,817.),
          (4631.,939.,816.),(4636.,925.,817.),(4622.,835.,824.),(4605.,812.,827.),(4591.,806.,829.),(4442.,795.,821.)]
 lip=np.stack([P(x-111*a**8-18*a*a,h+12.*a**2,z*w) for x,h,w in profile])
 b.sheet('Paint',lip,[.7,1,0])
 b.tube('Shadow',lip[-2],2.38,7)
 for sg,k in ((-1,0),(1,-1)):
  rim=lip[:,k];fill=np.tile(rim.mean(0),(len(rim),1))
  fill[:,2]+=sg*6.
  b.sheet('Paint',np.stack([rim,fill]),[0,0,sg])
  b.tube('Shadow',lip[5:10,17 if sg<0 else -18],1.77,6)
 plane=Field(b,lambda z,y,d:P(4622.+(y-835.)*.153-111.*(z/824.)**8+d,y,z),[1,.17,0])
 plane.art('crest',0,885,168,83,5.2)
 polished_blade(b,False)
 # Folded matte-black skirt and a pair of curved downturned outlets.
 Z=np.linspace(-1.,1.,85)
 positions=np.float64([(4184,244,627),(4406,232,656),(4489,230,677),(4534,245,705),(4565,343,752),(4580,460,779),(4558,491,771),(4345,474,756)])
 skirt=np.stack([P(x-156.*Z**6,y+24.*Z**8,Z*w) for x,y,w in positions])
 b.sheet('Rubber',skirt,[1,0,0])
 for sg,k in [(-1.,0),(1.,-1)]:
  rim=skirt[:,k]
  b.sheet('Rubber',np.stack([rim,np.tile(rim.mean(0),(len(rim),1))]),[0,0,sg])
  shield=P(4478.,267.,sg*621.)
  b.ball('Well',shield,[216.,113.,143.],23,8,pow=.63)
  t=np.linspace(0.,1.,23)
  path=P(4203.+369.*t,281.-52.*t**3,sg*(573.+48.*t))
  b.tube('Steel',path,41.,19)
  axis=unit(P(1.,-.442,sg*.214))
  b.lathe('Bright',path[-1],axis,[(-21,43),(3,44),(32,43),(36,41),(36,37),(30,35)],32)
  b.lathe('Well',path[-1],axis,[(35.,36.),(8.,34.),(6.,0)],29,inside=True)
  b.box('Gloss',P(4548.,348.,sg*379.),[81.,107.,164.],21.,cuts=3)
  lamp=Field(b,lambda z,y,d:P(4586.+d,y,z*sg),[1,0,0])
  chamber(b,lamp,'Reflector',379.,348.,126.,77.,8.,8.,9)
  b.box('Bright',P(4588.,355.,sg*277.),[43.,58.,46.],11.,cuts=3)
  b.box('Plate lamp',P(4596.,355.,sg*259.),[28.,41.,17.],4.)
 tag=Field(b,lambda z,y,d:P(4605.+(y-354.)*.067+d,y,z),[1.,0.,0.])
 tag.plaque('Gloss',rect(0.,356.,496.,154.,8),8.,1.,3.7,'Gloss')
 tag.art('back',0,356.,482.,121.,11.8)

