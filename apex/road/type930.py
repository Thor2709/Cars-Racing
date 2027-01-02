"""Late, upright Type 930 WLS. Body coordinates in mm. See Type930.md.
The centre panel is a reflector. Reverse, tail/stop and indicator cells are
separate chambers. The centre fog inserts have no automatic brake action.
"""
from optics import *
from scipy.interpolate import PchipInterpolator
def setback(t):
 # Long end of the rear quarters curls sharply in plan near the bellows.
 return 28.+48.*t*t+28.*t**5+115.*t**10
def turn(b,x):
 # Ease into a constant longitudinal rate. A high power at the very end
 # previously folded the upper quarter sheet in plan, making a trough.
 u=np.maximum(0.,x-3530.)
 return (u-np.minimum(u,80.)+.00625*np.minimum(u,80.)**2)/(b.tail-3570.)

class Corners:
 def __init__(self,b):
  z=np.linspace(0.,1.,1201)
  x=b.tail-setback(z)
  width=b.half(b.tail)
  run=np.r_[0.,np.cumsum(np.hypot(np.diff(x),np.diff(width*z)))]
  self.end=run[-1]
  self.X=PchipInterpolator(run,x);self.Z=PchipInterpolator(run,z*width)
  self.base=b.top(b.tail,0.)[1]
  self.width=width
 def __call__(self,s,y,d=0.):
  a=np.abs(s)
  z=self.Z(a);x=self.X(a)
  t=z/self.width
  dx=self.X(a,1);dz=self.Z(a,1)
  # The lower corner extends forward of the top. The small cant away
  # from vertical on the centre panel is visible from the side views.
  rake=soften((a-650.)/(self.end-650.))
  p=(513.-y)*(.047-.09*rake)+d
  return P(x+dz*p,y+self.base-559.5-1.74*t**2+9.4*t**8-1.5*t**24,
   np.sign(s)*(z-dx*p))
def prism(b,F,mat,left,right,bot,top,d,nx,ny,raise_mm,diagonal=0.):
 # Half-round optical flutes stop inside the flange. Staggering the
 # rows changes the return from the centre panel without a bitmap.
 i,j=uvgrid(nx,ny)
 u=i*nx;v=j*ny
 osc=np.cos(pi*u)*np.cos(pi*v)
 offset=raise_mm*(.49+.29*np.cos(pi*u)+.125*np.cos(pi*v)+.055*osc)
 st=lerp(left,right,i)+diagonal*np.sin(i*pi)*np.cos(pi*v)
 y=lerp(bot,top,j)
 g=F.project(st,y,d+offset)
 # Half a prism face per sample. Smooth normals across opposing
 # slopes would turn the array into a completely flat mirror.
 u1=unit(F.project(st+.1,y,0)-F.project(st-.1,y,0))
 u2=unit(F.project(st,y+.1,0)-F.project(st,y-.1,0))
 u3=unit(F.project(st,y,1)-F.project(st,y,0))
 slope=(.235+.051*diagonal)*np.cos(pi*u)+.073*np.sin(1.12*pi*v+.31*u)
 tilt=.109*np.cos(pi*v)+.055*osc
 if getattr(b,'tail951',False) and F.normal[0]>0.:
  # A circular reflector sits behind each service bulb. Preserve the
  # prismatic return in the central unlit reflex tile.
  if mat!='Ruby facets':
   dx=(st-(left+right)*.5)/((right-left)*.43)
   dy=(y-(bot+top)*.5)/((top-bot)*.55)
   dish=np.exp(-.59*(dx*dx+dy*dy))
   slope=slope*.62-.64*dx*dish
   tilt=tilt*.63-.71*dy*dish
 n=unit(u3+slope[...,None]*u1+tilt[...,None]*u2)
 if np.sum(dot(np.cross(np.gradient(g,axis=1),np.gradient(g,axis=0)),u3))<0:g=g[:,::-1];n=n[:,::-1]
 b.sheet(mat,g,F.normal,norm=n)

def screw(b,F,x,y,d,r=3.,mat='Gunmetal'):
 p=F.project(x,y,d)
 n=unit(F.project(x,y,d+1.)-p)
 b.lathe('Shadow',p,n,[(-1.,r*1.43),(.46,r*1.36),(.68,r*1.18),(.21,r)],13)
 b.rod(mat,p-n*.1,p+n*1.28,r,12)
 a=unit(F.project(x+.5,y,d)-p)
 h=unit(np.cross(n,a))
 for v in [.5*a+.866*h,.866*a-.5*h]:
  e=p+n*1.36
  b.rod('Shadow',e-v*r*.66,e+v*r*.66,.41,5)

def fascia(b,C):
 tail=Field(b,C,[1,0,0])
 # Fold the last edge of the engine cover into a shallow register for
 # the gaskets. Bore of the carrier is one continuous support surface.
 S=np.linspace(-C.end,C.end,215)[None,:]
 y=np.array([318.,453.,469.,481.,510.,544.,553.5])[:,None]
 shell=C(S,y,-1.6)
 lip=b.top(b.tail,shell[-1,:,2]/C.width)
 edge=C(S[0],556.5,.3)
 b.sheet('Paint',np.concatenate([shell,np.stack([edge,lip])]),[1,0,0])
 b.tube('Gloss',C(np.linspace(-C.end+32.,C.end-32.,187),557.,.94),1.87,7)
 b.tube('Shadow',C(S[0],464.,.41),3.53,7)
 b.tube('Rubber',C(np.linspace(-673,673,101),457.1,6.2),6.3,8)
 for side,k in [(-1,0),(1,-1)]:
  sidewall=b.wall(b.tail,shell[:,k,1],side)
  b.sheet('Paint',np.stack([sidewall,shell[:,k]]),[0,0,side])
 # Central prismatic reflector and low-contrast moulded legend.
 tail.plaque('Charcoal',rect(0.,512.,858.,90.,3.2),1.43,.21,1.48,'Shadow')
 tail.plaque('Ruby',rect(0.,512.,846.,85.2,2.8),3.4,.32,.88,'Gloss')
 # Match the true carrier depth under every contour of the inscription.
 # A narrow flat in the middle keeps the wordmark free of interference.
 tail.plaque('Lens',rect(0,512.5,463.,83.,1.97),6.6,.0,1.,'Ruby')
 tail.art('lettering',0.,512.5,487.,57.,7.3,61)
 # Fine cut facets above and below the legend. The clear top coat sits
 # above the letters, so the apparent contrast changes with the light.
 d=2 if b.detail>1 else 1
 for y in (482.,542.):
  prism(b,tail,'Lens',-229.,229.,y-10.,y+10.,6.63,84*d,6*d,.27,.78)
 for y in (473.,551.4):
  tail.seam('Ruby',[(-225,y),(225,y)],.72,7.03,18,5)
 for side in [-1.,1.]:
  F=Field(b,lambda s,y,d:C(side*s,y,d),[1.,0.,side*.48])
  F.plaque('Fog well',rect(281.8,512.4,99.,83.7,1.6),4.1,1.,.85,'Fog well')
  # Dark red rear fog lens, with recessed round hot spot and raised
  # annular optics, flanked by an outboard return reflector.
  fg=F.project(282.,512.,5.86)
  n=unit(F.project(282.,512.,6.86)-fg)
  b.lathe('Ruby',fg,n,[(-.8,37.),(.0,34.),(.78,22.),(.52,.5)],31)
  for r in [17.,23.,28.]:
   b.lathe('Ruby facets',fg,n,[(.44,r-.81),(.89,r),(.53,r+.5)],28)
  b.ball('Ruby facets',fg+n*.89,[.96,19.,25.],16,8)
  # The optics above the fog reflector are translucent rather than
  # opaque. Concentric rings and a dark ground remain visible below.
  prism(b,F,'Red glass',234.,330.,472.,552.,7.48,29*d,19*d,.33,1.17)
  F.plaque('Lens',rect(378.5,512.4,91.,83.5,3.2),5.91,.77,1.,'Ruby')
  prism(b,F,'Lens',335.2,422.,473.,552.,6.76,21*d,14*d,.51,1.15)
  for st in [232.,332.]:
   F.seam('Fog well',[(st,471.),(st,554.)],.76,8.3,14.,6)
  # The small moulded approval cartouche. No invented homologation number.
  tag=F.project(304.,483.,8.49)
  b.lathe('Ruby',tag,n,[(0.,4.7),(.29,4.7),(.36,4.25),(.14,4.1)],16)
  F.seam('Ruby',[(295.,476.),(313.,476.)],.47,8.54,6.,4)
  for y in [481.,483.,485.]:F.seam('Ruby',[(302.,y),(305.,y)],.27,8.63,3.,4)
  F.seam('Ruby',[(302.,481.),(302.,485.)],.29,8.63,3.,4)
  # A pair of indexing grooves in the black lower retainer.
  for q in [89.,172.]:
   F.seam('Gloss',[(q,469.),(q+29.,469.)],1.,8.3,19.,5)
  corner(b,C,F,side)
 tail.fill('Red glass',rect(0.,512.3,849.,85.,2.55),9.,.13,8,2.,10.)

def corner(b,C,F,side):
 # Lens ends lean forward down to the accordion. Parameter s is arc
 # distance on the actual fender section, not a transverse coordinate.
 last=C.end
 def tilt(s,y,d):
  station=s+soften((s-635.)/(last-669.))*(513.-y)*.26
  return C(side*station,y,d)
 G=Field(b,tilt,[1,0,.88*side])
 def area(l,r,low=469.,high=555.,fillet=2.):
  return rect((l+r)*.5,(low+high)*.5,r-l,high-low,fillet)
 G.plaque('Charcoal',area(427.,last-16.,464.8,557.7,6.),2.,1.,2.37,'Shadow',9)
 G.plaque('Gloss',area(430.,last-19.,467.,555.4,4.8),5.3,.14,1.6,'Gloss',9)
 for l,r,mat,cover,n in [(436.,505.,'Dual','Red glass',27),(506.,538.5,'Reverse','Clear',14),(539.5,last-24.,'Amber','Amber glass',76)]:
  bounds=area(l,r,471.,551.,1.55)
  G.fill(mat,bounds,7.12,.56,8,1.56,10)
  den=2 if b.detail>1 else 1
  # Narrow reverse lens has denser vertical prisms than the indicator.
  if mat=='Amber':
   for a,t,dv,j in [(l,584,22,1),(584,648,12,2),(648,705,28,1),(705,r,16,2)]:
    if t>a+4:prism(b,G,mat,a+.6,t-.6,473.,549.,7.92,dv*den,17 if j==1 else 10,.95)
  else:prism(b,G,mat,l+.6,r-.6,473.,549.,7.91,n*den,14*den,.87)
  G.fill(cover,bounds,9.8,1.33,9,2.2,10)
 for s in [505.5,539.]:
  G.seam('Gunmetal',[(s,471.),(s,551.)],.81,10.,15.,5)
 for s in [442.5,550.1,last-37.]:
  screw(b,G,s,511.,11.18,3.01)
 wire(b,False,G.project(465.,511.,12.4),.122*side)
 for y in [468.6,553.5]:
  G.seam('Gloss',[(431.,y),(last-21.,y)],1.48,8.4,9.,6)
 # The rising horizontal joint comes from the wheel opening. Its end
 # meets the outside edge of the lens, just above the rubber accordion.
 x=np.linspace(b.ra+b.arch[1]+18.,b.tail,61)
 line=b.wall(x,464.+7.4*soften((x-3795.)/367.),side,1.5)
 b.tube('Shadow',line,1.64,6)
 b.tube('Gloss',line+[0,-1.8,0],1.17,5)

def tray(b):
 # Side seals go from the bottom of the rear screen into the outer
 # joint of the reflector, with the same arc through the pedestal.
 X=np.linspace(3549.,b.tail,75)
 def span(x):return 426.+27.*soften((b.tail-x)/581.)
 for sg in [-1,1]:
  line=b.top(X,sg*span(X)/b.half(X),1.02)
  b.tube('Shadow',line,2.1,7)
  b.tube('Gloss',line+[.9,.4,sg*2.],.69,5)
 # Painted intercooler housing. Roll the corners of the transverse
 # base seal into each upright, then flare beneath the rubber edge.
 z=np.linspace(-1.,1.,65)
 sec=[]
 for x,y,w,d in [(3566,847,431,5.),(3671,791,429,28.),(3899,674,423,17.),
        (3938,681,420,11.),(3946,694,421,9.),(3958,742,431,6.),
        (3980,776,442,3.),(4018,799,459,3.),(4067,817,487,6.),
        (4050,846,489,6.),(3606,858,466,6.),(3566,847,431,5.)]:
  sec.append(P(x-z**2*d,y-3.7*z*z+12.*z**20,w*z))
 side=np.stack(sec)
 b.sheet('Paint',side,[1,.13,0],loop=[0])
 for k,sg in [(0,-1),(-1,1)]:
  face=side[:,k]
  centre=P(3835.,785.,sg*432.)
  b.sheet('Paint',np.stack([face,np.tile(centre,(len(face),1))]),[0,0,sg])
  X=np.linspace(3558.,3930.,40)
  b.tube('Shadow',b.top(X,sg*(424.+2.7*soften((X-3710.)/194.))/b.half(X),2.1),2.17,7)
 # Seal lives on the deck. Keep it parallel to the body, clear of the
 # overhanging tail so that the housing has a visible lower boundary.
 xx=3949.-11.*z*z-7.*z**24
 yy=P(xx,b.top(xx,421.*z/b.half(xx))[...,1]+.83,421.*z)
 b.tube('Shadow',yy,4.37,8)
 b.tube('Rubber',yy+[.4,2.13,0],1.92,6)
 # Rubber perimeter is rolled up at both ends, with a rounded bead that
 # extends around the top face. The top surface has a shallow central dip.
 i,j=uvgrid(68,53)
 U=j;V=2.*i-1.;t=np.abs(V)
 def point(U,V):
  t=np.abs(V)
  x=3553.+53.*t*t+U*(550.-89.*t**5)+15.*U**4
  w=490.+87.*soften(U/.487)-45.*soften((U-.736)/.264)
  y=892.-58.*U+37.*soften((U-.827)/.173)+4.*t**2
  y+=27.*np.sin(U*pi)**1.3*t**9
  return P(x,y,V*w)
 deck=point(U,V)
 b.sheet('Charcoal',deck,[0,1,0])
 b.sheet('Charcoal',deck-[0,27.,0],[0,-1,0])
 path=np.vstack([deck[:-1,0],deck[-1],deck[-2::-1,-1]])
 vel=unit(np.gradient(path,axis=0));normal=unit(P(vel[:,2],0,-vel[:,0]))
 h=20.*soften((path[:,0]-3518.)/373.)+16.*soften((abs(path[:,2])-490.)/92.)
 cross=[(-28,-16,0),(-20,-42,0),(-6,-50,0),(6,-49,0),(19,-41,0),(25,-26,.07),
        (25,-12,.61),(22,-5,.91),(15,3,1.),(8,4,1.),(2,0,.85),(-6,-6,.26),(-17,-9,0),(-28,-16,0)]
 surface=np.stack([path+normal*d+P(0,dy+h*f,0)for d,dy,f in cross])
 b.sheet('Charcoal',surface,[0,1,0],loop=[0])
 for k in (0,-1):
  edge=surface[:,k]
  b.sheet('Charcoal',np.stack([edge,np.tile(edge.mean(0),(len(edge),1))]),[-1,0,0])
 b.tube('Rubber',surface[8],1.73,6)
 # The stepped red insert frames the cooling slots. The blade section
 # rolls over at its rear edge. Narrow struts are recessed beneath them.
 def pad(x,z):return 892.-58.*(x-3553.)/550.+4.*(z/547.)**2
 u=np.linspace(3591.,4029.,34)[:,None]
 v=np.linspace(-447.,447.,53)[None,:]
 for side in [-1.,1.]:
  z=side*np.array([392.,403.,412.,436.,447.,452.])
  y=np.array([2.,10.,12.,11.,8.,-2.])
  g=P(u,pad(u,z)+y,z)
  b.sheet('Paint',g,[0,1,0])
  b.tube('Shadow',g[:,1],3.95,7)
 for x,sg in [(3613.,-1.),(4013.,1.)]:
  zz=v[0]
  g=P(x-12.*(zz/450.)**2,pad(x,zz)+7.,zz)
  b.tube('Paint',g,10.9,9)
  b.tube('Gloss',g+[14.*-sg,1.,0.],3.18,7)
 b.sheet('Well',P(u,pad(u,v)+.73,v),[0,1,0])
 for i in range(14):
  x=3628.+28.45*i
  z=np.linspace(-405.,405.,37)
  blade=P(x-9.5*(z/412.)**2,pad(x,z)+4.2,z)
  prof=[(-10.,-3.),(-10.,4.),(-7.,7.),(0.,9.),(9.,8.),(13.,6.),(12.,1.),(-2.,-1.)]
  vane=np.stack([blade+[s,y,0.]for s,y in prof])
  b.sheet('Charcoal',vane,[0,1,0])
  b.tube('Charcoal',vane[4]-[0.,.95,0.],1.22,5)
 for z in [-280.,0.,280.]:
  x=u[:,0];b.tube('Charcoal',P(x,pad(x,z)+5.,z),5.2,7)
 # Compact slanted script on the lid between the plinth and light bar.
 u,v=uvgrid(19,10)
 x=4058.+65.*(.5-v)
 b.art('script',b.top(x,(u-.5)*190./b.half(x),3.46),[0,1,0])
 # Rear wiper pivot, dogleg arm and soft blade projected to the glass.
 z=np.linspace(-.50,.196,27);x=3464.+27.*z*z-39.*z
 skin=b.roof_skin(x,z)
 normal=unit(P(.56,.81,0.))
 axis=b.roof_skin(3579.,-.282)-normal*2.
 b.lathe('Charcoal',axis,normal,[(0.,17.),(9.,15.),(12.,12.),(18.,10.),(25.,10.),(26.,.01)],17)
 arm=axis+normal*22.
 b.tube('Gloss',[arm,arm+[-23.,16.,3.],skin[12]+normal*15.],6.1,7)
 b.rod('Rubber',arm-normal*3.,arm+normal*8.,11.,15)
 b.tube('Rubber',skin+normal*4.5,4.63,6)
 b.tube('Gloss',skin[3:-3]+normal*9.,4.12,6)


def accordion(b,side):
 # Horizontal leading fold and nine narrow pleats between body and
 # impact cover. Their lateral position follows the swept corner.
 u=np.linspace(0.,1.,73)[:,None]
 x=3996.-149.*u
 z=side*(725.+11.*u+5.*np.sin(pi*u))
 y=373.+3.*u
 r=3.73-3.73*np.cos(18.*pi*u)
 section=[(-35.,-73.),(-4.,-74.),(3.,-72.),(9.,-64.),(10.,-44.),
   (10.,43.),(8.,64.),(3.,70.),(-4.,73.),(-38.,76.),(-79.,71.)]
 g=np.stack([P(x[:,0],(y+dy+(max(-1.,min(1.,dy*.02)))*.61*r)[:,0],(z+side*(dz+r))[:,0])for dz,dy in section])
 b.sheet('Rubber',g,[0,0,side])
 for k in (0,-1):
  wall=g[:,k];centre=np.tile(wall.mean(0),(len(wall),1))
  b.sheet('Well',np.stack([wall,centre]),[-1 if k==-1 else 1,0,0])
def impact_bar(b,C):
 # Body-colour impact strip in the middle, partial black insert under
 # each lampset. Make the tow-access button and end reflectors independent.
 def bar(z,y,d=0.):
  q=abs(z)/729.
  return P(4195.-32.*q**2-39.*q**6-112.*q**25+d,y+4.*q**4,z)
 T=Field(b,bar,[1.,0.,0.])
 z=np.linspace(-729.,729.,173)
 for m,rows in [('Paint',[(-156,294,.956),(-49,298,.986),(-9,303,1.),(-2,309,1.),
   (0,324,1.),(0,414,1.),(-1,433,1.),(-6,442,1.),(-16,448,1.),(-28,451,1.),(-57,452,1.),(-112,453,1.),(-165,444,.952)]),
   ('Rubber',[(-36,299,.981),(-6,298,.995),(1,303,.998),(2,307,.998),(-7,311,.994)])]:
  g=np.stack([bar(z*w,y,d)for d,y,w in rows])
  # The return on the inside of the corner tucks under the pleats.
  edge=soften((abs(g[:,:,2])-681.)/48.)*soften((g[:,:,1]-418.)/38.)
  g[:,:,2]*=1.-.023*edge
  g[:,:,1]-=9.*edge
  b.sheet(m,g,[1,0,0])
  for k,side in [(0,-1),(-1,1)]:
   rim=g[:,k]
   b.sheet(m,np.stack([rim,np.tile(rim.mean(0),(len(rim),1))]),[0,0,side])
 for side in [-1.,1.]:
  accordion(b,side)
  u=side*np.linspace(354.,729.,43)
  profile=[(-11.,341.),(4.,340.),(12.,343.),(18.,348.),(20.,357.),(20.,389.),(19.,395.),(14.,400.),(2.,406.),(-8.,406.)]
  strip=np.stack([bar(u,y,d)for d,y in profile])
  b.sheet('Rubber',strip,[1.,0.,side*.3])
  b.tube('Gloss',strip[-3],1.74,6)
  b.tube('Gloss',strip[2],1.28,5)
  z0=side*535.
  T.plaque('Charcoal',rect(z0,371.,88.,56.,5.4),31.,3.,2.9,'Gloss')
  T.plaque('Fog well',rect(z0,371.,61.,37.,3.2),34.9,.8,1.5,'Shadow')
  prism(b,T,'Reflector',z0-28.,z0+28.,356.,386.,36.3,15,9,.9,.51)
  T.fill('Red glass',rect(z0,371.,57.3,31.,2.7),37.84,.53,5)
  # Narrow European bumperettes with a slanted lower return.
  # The small lamp is inset into the inside face, pointing at the plate.
  q=side*381.
  shell=[]
  for y,xa,xb,w,r in [(259.,4131.,4146.,41.,6.),(263.,4113.,4186.,48.,11.),
   (290.,4107.,4244.,52.,13.),(309.,4107.,4270.,53.,13.),(332.,4107.,4287.,54.,14.),
   (358.,4107.,4291.,54.,14.),(419.,4107.,4291.,54.,14.),(438.,4107.,4287.,52.,13.),
   (446.,4107.,4278.,48.,12.),(450.,4107.,4266.,37.,11.)]:
   x,z=rect((xa+xb)*.5,q,xb-xa,2*w,r,5).T
   shell.append(P(x,y,z))
  g=np.stack(shell)
  b.sheet('Charcoal',g,g-[4194.,370.,q],loop=[1])
  for k in [-1,0]:
   edge=g[k]
   b.sheet('Charcoal',np.stack([edge,np.tile(edge.mean(0),(len(edge),1))]),[0,1 if k==-1 else -1,0])
  p=P(4232.,386.,q-side*54.)
  b.box('Well',p,[59.,77.,9.],4.1,cuts=3)
  b.box('Plate lamp',p+[0,0,-5.1*side],[31.,44.,5.7],2.8,cuts=2)
  for yy in [357.,415.]:
   a=p+[8.,yy-386.,-side*4.2]
   b.rod('Gunmetal',a,a+[0,0,-side*2.4],3.87,10)
  # Licence plate top and bottom remain exposed over the painted bar.
  p=bar(272.*side,386.,0.)
  b.lathe('Rubber',p,[1,0,0],[(0.,16.),(5.2,16.3),(8.,13.),(9.,.04)],21)
 T.plaque('Gloss',rect(0.,383.,523.,113.,6.),3.35,.27,1.26,'Rubber')
 T.art('back',0.,383.,516.,107.2,5.34,41)
 for side in [-1,1]:
  screw(b,T,side*171.,383.,6.2,3.16,'Plate yellow')
 # The pressed lower panel leaves room for both twin outlets. The
 # bottoms turn under instead of the previous full-width box.
 u=np.linspace(-1.,1.,109)
 z=699.*u
 s=abs(u)
 rise=48.*soften((s-.694)/.088)
 profiles=[(-277,203.),(-168,227.),(-121,239.),(-88,259.),(-60,298.),(-67,318.)]
 val=np.stack([bar(z,y+.98*rise*(1.-j/5),d+19.*s**6)for j,(d,y)in enumerate(profiles)])
 b.sheet('Paint',val,[1,0,0])
 b.tube('Shadow',val[-2],2.11,6)
 b.box('Anodized',[3862.,244.,0.],[335.,126.,984.],54.,cuts=3)
 for side in [-1,1]:
  for dz,depth in [(548.,4118.),(604.,4105.)]:
   # Four compact unpolished outlets. Thin rolled edge, dark bore.
   end=P(depth,249.,side*dz)
   n=unit(P(1.,-.067,.083*side))
   b.lathe('Anodized',end,n,[(-338.,30.),(-137.,26.),(-5.,25.8),(-2.,26.),(.1,25.7),(.18,24.4),(-7.,23.6)],26)
   b.lathe('Steel',end,n,[(-1.5,25.92),(.21,25.82),(.25,24.36),(-.04,23.6)],26)
   b.lathe('Well',end,n,[(-.16,23.67),(-7.5,23.15),(-15.,22.3),(-58.,21.2),(-60.,.005)],27,inside=True)
   b.lathe('Anodized',end,n,[(-381.,38.),(-282.,34.),(-173.,28.),(-146.,26.)],18)
def rear(b):
 C=Corners(b)
 fascia(b,C)
 impact_bar(b,C)
 tray(b)

def build(path,detail=2):
 from body import Body
 from finish import dress
 from glb import export
 b=Body(9,detail,revision=6)
 b.panels();b.cabin();dress(b)
 export(b,path)
if __name__=='__main__':
 import sys
 build(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 2)
