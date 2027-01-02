"""Silver Birch DB5 standard coupé, without front registration board.
Working dimensions in mm. Reference set and cross-car differences are
recorded in docs/DB5.md. Rebuild either mesh without changing CP05.
"""
from optics import *
import db5_tail
from scipy.interpolate import PchipInterpolator
# Arc coordinates follow the upper return as it rolls into the bonnet.
# Last entry in each row controls the outside seam on the parent wing.
# Between the lamps the sheet is only slightly crowned. Outside the gate
# it pulls forwards to meet the moulded side lamps, then returns through
# the open bucket. Define the whole surface before making those cuts.
stations=([0,234,359,475,546,654,751,834,945],971,[
#    s=0      234         359         475         546         654         751         834
[188,266,208, 270,210,223, 276,217,339, 278,230,442, 281,245,501, 286,263,577, 294,277,638, 326,280,668,270],
[214,193,224, 199,226,233, 206,233,348, 212,245,454, 219,259,512, 230,276,586, 256,289,647, 308,293,683,289],
[247,156,245, 162,247,234, 168,252,355, 173,265,465, 182,277,530, 207,295,614, 249,307,668, 307,311,699,310],
[286,129,286, 133,288,234, 139,289,359, 144,295,473, 157,306,544, 186,318,627, 235,329,687, 304,332,715,335],
[339,116,339, 120,339,234, 126,339,359, 131,345,475, 145,350,546, 168,359,643, 219,367,705, 298,369,732,371],
[384,116,384, 119,385,234, 123,387,359, 127,389,475, 133,392,546, 151,398,650, 206,406,718, 293,408,743,412],
[420,114,420, 119,420,234, 121,421,359, 122,422,475, 122,423,546, 132,426,650, 193,432,726, 284,443,750,446],
[449,106,449, 111,449,234, 115,449,359, 117,450,475, 116,451,546, 117,453,653, 180,458,734, 278,466,756,471],
[483,100,483, 103,483,234, 107,483,359, 110,483,475, 109,483,546, 104,484,654, 162,485,742, 271,490,764,494],
[526, 95,526,  98,526,234, 101,526,359, 105,526,475, 105,526,546,  96,526,654, 149,526,749, 264,524,770,527],
[582, 92,582,  96,582,234,  99,582,359, 104,582,475, 105,582,546,  98,582,654, 143,582,751, 257,566,767,569],
[634, 91,634,  95,634,234, 101,634,359, 110,634,475, 110,634,546, 106,634,654, 148,634,752, 257,607,769,613],
[685, 96,685, 100,684,234, 111,679,359, 126,677,475, 126,682,546, 125,685,654, 162,685,753, 265,644,769,654],
[714,101,714, 106,711,234, 119,705,359, 143,704,475, 143,709,546, 142,716,654, 179,715,753, 274,668,769,681],
[738,111,736, 117,732,234, 134,726,359, 159,731,475, 162,733,546, 161,741,654, 197,740,753, 286,692,769,700],
[768,137,756, 142,752,234, 156,746,359, 181,754,475, 188,761,546, 191,767,654, 226,762,752, 299,712,769,715],
[807,178,774, 180,770,232, 193,765,354, 215,778,470, 222,788,545, 228,793,654, 260,781,750, 314,730,770,729],
[860,239,797, 241,792,229, 246,787,351, 261,796,460, 268,811,539, 278,819,649, 302,800,746, 336,751,772,743],
[914,316,821, 317,815,233, 319,807,359, 322,812,467, 328,833,548, 338,843,644, 349,820,740, 362,770,771,750]])
def setup(b):
 b.db5press=stations
 b.atlas='10r6'
 b.frontFair=lambda mesh,s,h:fair_sections(b,mesh,s,h)
 # The old front fell away rapidly at the top of the arches. Lift the
 # wings and carry the main highlight aft into the scuttle.
 x=b.sash.x
 high=b.sash(x)
 high[:9]=[670.,764.,840.,881.,904.,911.,919.,919.,911.]
 b.sash=CubicSpline(x,high,bc_type='natural')
 b.shoulder_drop=111.
 width=b.half(x);width[:6]=[695.,731.,766.,806.,834.,838.]
 b.half=CubicSpline(x,width,bc_type='natural')
 b.deck5=CubicSpline([159.,237.,398.,532.,788.,1001.,1298.,1511.,1701.],[768.,797.,843.,872.,901.,912.,921.,929.,938.],bc_type='natural')
 db5_tail.setup(b)
def fair_sections(b,q,s,h):
 # Limit the rate of change of curvature around the exposed wings. Use
 # uniform arc samples for this pass rather than the denser layout at
 # the aperture stations. Keep the derivative at the join to the wing.
 from scipy.ndimage import gaussian_filter
 from scipy.interpolate import RectBivariateSpline
 a=np.linspace(0.,s[-1],190)
 f=np.linspace(h[0],h[-1],163)
 def grid(v,x,y,xx,yy):
  return np.stack([RectBivariateSpline(y,x,m)(yy,xx)for m in v.transpose(2,0,1)],axis=-1)
 g=grid(q,s,h,a,f)
 x,y,z=g.transpose(2,0,1)
 # Sweep the outer end back, but hold the return on the cooler and
 # taper the displacement along the scuttle. All stations are in mm.
 raised=soften((y-412.)/297.)
 d=(8.+15.*raised)*soften((a-391.)/213.)*(1.-soften((a-687.)/202.))
 g[...,0]+=d*(1.-soften((f[:,None]-742.)/226.))
 g[...,2]+=np.exp(-((a-757.)/89.)**2)*4.1*soften((y-373.)/145.)
 # The winged badge sits on the first roll, well ahead of the
 # bonnet edge. Advance just the cap of the grille, blending into
 # the fixed hood joint and both shoulders.
 delta=soften((f[:,None]-620.)/154.)*(1.-soften((f[:,None]-785.)/131.))
 fade=(1.-soften((a-118.)/356.))*delta
 g[...,0]-=31.*fade
 g[...,1]+=5.6*fade
 # Smoothing of the continuous aluminium, with separate strength
 # around the lower return, the grille and the headlamp cheeks.
 u=soften((a-316.)/251.)*(1.-soften((a-847.)/98.))
 alpha=soften((f[:,None]-239.)/134.)*(1.-soften((f[:,None]-860.)/109.))
 t=(u*alpha)[:,:,None]
 smooth=gaussian_filter(g,[6.25,8.68,0.],mode='mirror')
 g=lerp(g,smooth,t*.89)
 # Return the metal between the headlight and the upper corner of the
 # grille. Carry the opposite side of the bowl out onto the wing. The
 # two rolls set the rake of the rim, including in profile.
 U,V=np.meshgrid(a,f)
 band=soften((V-520.)/78.)*soften((969.-V)/144.)
 clear=soften((np.hypot(U-357.,V-494.)-171.)/107.)
 inner=np.exp(-((U-552.)/123.)**2-((V-714.)/97.)**2)*band*clear
 g[...,0]+=24.*inner
 g[...,1]-=15.*inner
 g[...,2]+=6.*np.exp(-((U-754.)/82.)**2-((V-686.)/145.)**2)*band
 # Continue the elliptical shoulder forward from the wheel arch. The
 # old loft reversed its slope just behind the light. Project radially
 # in the YZ plane so the top and the side share one tangent there.
 g=grid(g,a,f,s,h)
 x,y,z=g.transpose(2,0,1)
 join=q[-1,0,0]
 dx=x-join
 width=b.half(join)+b.half(join,1)*dx+.001*dx**2
 radius=(1.-b.spinewidth)*width
 u=np.maximum(0.,(z-b.spinewidth*width)/radius)
 v=np.maximum(0.,1.+(y-b.sash(x))/b.shoulder_drop)
 t=soften((x-274.)/90.)*soften((y-590.)/100.)*soften(u/.44)
 shift=t*(1./np.maximum(.25,np.hypot(u,v))-1.)
 g[...,2]+=u*radius*shift+t*(b.flank(x,y)-b.half(x))
 g[...,1]+=v*b.shoulder_drop*shift
 return g
def bonnet_height(b,x,t,ys):
 # Place the joint of each wing in the hollow outside the bonnet.
 # The shoulder tangent is vertical, including at the front cut line.
 k=clamp(t/b.spinewidth)
 h=b.deck5(clamp(x,220.,1701.))
 a=(h-17.*(k/.62)**1.92)*(1.-soften((k-.54)/.46))+(b.sash(x)-1.)*soften((k-.54)/.46)
 a+=soften((k-.55)/.45)
 u=clamp((t-b.spinewidth)/(1.-b.spinewidth))
 a-=b.shoulder_drop*(1.-np.sqrt(np.maximum(0.,1.-u*u)))
 return db5_tail.deck(b,x,t,lerp(a,ys,soften((x-1284.)/454.)))

# Resolve a nonplanar rim by projecting it into a plane inclined to
# the optical axis. This avoids collinear tubes lying on the glass.
def fairing(P5):
 t=np.linspace(0,2*pi,97 if P5.b.detail==2 else 65)
 c,s=np.cos(t),np.sin(t)
 z=658.+105.*c
 u=140.*s+11.*c
 m=.58;v=np.sqrt(1.-m*m)
 X=z.copy();H=707.+131.*s
 for _ in range(9):
  p=P5.sample(X,H)
  a,d=P5.gradients(X,H)
  du=m*(p[:,0]-203.)+v*(p[:,1]-698.)-u
  dz=p[:,2]-z
  b=m*a[:,0]+v*a[:,1];e=m*d[:,0]+v*d[:,1]
  det=a[:,2]*e-b*d[:,2]
  assert np.min(det)>.1
  X+=(du*d[:,2]-e*dz)/det
  H+=(b*dz-du*a[:,2])/det
 return P(X,H)
def seal(b,p,path,mats,profile,sg=1):
 # Profile measured inboard from the cut, then outwards from paint.
 # Counterpart on opposite wing is mirrored in pressing space.
 curve=np.float64(path)
 tang=np.gradient(curve,axis=0)
 tang[0]=tang[-1]=curve[1]-curve[-2]
 h=unit(P(-tang[:,1],tang[:,0]))
 if dot(curve.mean(0)-curve,h).sum()<0:h=-h
 # Correct scale on inclined parts of the surface.
 a,d=p.gradients(*curve.T)
 mm=mag(a*h[:,:1]+d*h[:,1:])
 h/=np.maximum(.1,mm[:,None])
 def at(dist,height):
  u,v=(curve+h*dist).T
  return p.offset(sg*u,v,height)
 g=np.stack([at(i,j) for i,j in profile])
 if isinstance(mats,str):mats=[mats]*(len(g)-1)
 tang=np.gradient(g,axis=1)
 tang[:,0]=tang[:,-1]=g[:,1]-g[:,-2]
 normal=unit(np.cross(tang,np.gradient(g,axis=0)))
 aim=p.normal_at(curve[:,0]*sg,curve[:,1])
 for j in range(len(g)-1):
  if not mats[j]:continue
  # Use the same winding for the side of a channel as for the face.
  b.sheet(mats[j],g[j:j+2],norm=normal[j:j+2],flip=(dot(normal[len(g)//2],aim).sum()<0),loop=[1])
 return at
def headlamp(b,p,sg,cut):
 from type930 import screw
 p.pocket(cut,214.,sg,'Gunmetal','Shadow',1.155,axis=[-1,0,0],label='Seven inch lamp')
 # Flat stainless ring, thin black rubber packing exposed at each side.
 face=seal(b,p,cut,['Shadow','Shadow','Bright','Bright','Bright','Bright','Bright','Alloy','Shadow','Shadow'],
   [(-5.8,-1.6),(-5.,.6),(-3.4,1.),(-1.9,2.9),(1.5,4.3),(6.3,5.1),
    (10.4,5.1),(12.7,4.6),(13.5,2.51),(13.5,1.08),(13.5,-2.)],sg)
 # A convex cover, independent of the hollow beside the grille. Fit an
 # ellipse to the actual lip and bring back the non-planar part of the
 # rim towards the edge. The outboard radius tightens into the wing.
 lip=p.offset(*cut.T,2.05)
 t=np.linspace(0.,2*pi,len(cut))
 basis=P(1.,np.cos(t),np.sin(t))
 center,across,up=np.linalg.lstsq(basis[:-1],lip[:-1],rcond=None)[0]
 oval=basis[:,1:]@np.stack([across,up])
 normal=unit(np.cross(across,up))
 v=np.linspace(.001,1.,24 if b.detail>1 else 15)[:,None,None]
 sag=30.*(1.-v*v)/(1.-.48*v*np.cos(t[:,None]))
 cover=center+v*oval+v**3*(lip-center-oval)+sag*normal
 b.sheet('Clear',cover*[1.,1.,sg],[-1,.59,sg*.12],loop=[1])
 # Pair of slotted retaining screws and one above, deep clip below.
 for j in [0,len(cut)//2,len(cut)//4]:
  a=face(5.28,5.35)[j]
  normal=p.normal_at(sg*cut[j,0],cut[j,1])
  dx=unit(np.cross(normal,[0.,1.,0.]))
  b.lathe('Gunmetal',a,normal,[(-.28,3.28),(.42,3.1),(.48,1.4)],16)
  b.rod('Bright',a,a+1.11*normal,2.65,16)
  b.rod('Shadow',a+1.15*normal-dx*1.95,a+1.15*normal+dx*1.95,.36,6)
 j=3*(len(cut)-1)//4
 u,h=cut[j]
 latch=Field(b,lambda w,y,d:p.offset(w*sg,y,d),[-1,0,0])
 rim=cv([(u-11.,h+5),(u-10.,h-5),(u-5.,h-21),(u+5.,h-21),(u+10.,h-5),(u+11.,h+5)],4.)
 latch.plaque('Bright',rim,7.3,2.9,1.25,'Alloy',5)
 latch.seam('Gunmetal',[(u,h+3),(u,h-17)],1.37,10.)
 screw(b,latch,u,h-16,8.,2.27,'Bright')
 d=unit(P(-1.,.105,.015*sg));f=P(237.,682.,sg*655.)
 # The cylindrical light sits forward of the recessed backing plate.
 # Different axial depths for the fluted glass and the fairing above.
 b.lathe('Gunmetal',f,d,[(-67,14),(-58,78),(-34,98),(-13,100),(0,98)],52)
 b.lathe('Bright',f,d,[(-32,99),(-24,100),(-17,100),(-11,99),(-11,97)],52)
 roundlamp(b,f,d,96.,True,'Bright',True,False,.76)
 # Staggered moulded ribs in nine zones, with lateral breaks in row
 # pitch above and below the dip line. Actual glass described by the
 # convex profile in roundlamp. The upper centre has the densest ribs.
 z=unit(np.cross([0.,1.,0.],d));up=unit(np.cross(d,z))
 def lens(x,y,w=0.):
  k=19.49-.0017083*(x*x+y*y)+w
  return f+P(x,x,x)*z+P(y,y,y)*up+P(k,k,k)*d
 def clip(y):return np.sqrt(np.maximum(0.,79.**2-y*y))
 N=55 if b.detail>1 else 33
 for j in range(N):
  x=(j-(N-1)*.5)*154./(N-1)
  lim=clip(x)
  low,high=1.2+.27*x,27.-.08*x
  steps=np.clip([-lim,low-26,low,high,lim],-lim,lim)
  for i,(a,c) in enumerate(zip(steps,steps[1:])):
   if c-a<1.5:continue
   if i==1 and abs(x)<16:continue
   dx=([.5,-1.,.6,-.1][i])*(1. if b.detail>1 else 1.32)
   v=np.linspace(a,c,5 if b.detail>1 else 3)
   m=('Bead','Alloy','Bright','Steel','Alloy')[(j+i)%5]
   b.tube(m,lens(x+dx,v,-.86),.43 if b.detail>1 else .61,4,axis=d)
 for k,(y,s) in enumerate([(-41,.06),(-24,.27),(1,.27),(30,-.1),(45,-.1)]):
  x=np.linspace(-77,77,64 if b.detail>1 else 42)
  h=y+x*s;ok=np.hypot(x,h)<79.
  b.tube('Bead',lens(x[ok],h[ok],-.74),.71,5,axis=d)
 b.lathe('Alloy',f,d,[(17.8,13.),(18.3,12.5),(18.33,11.45)],24)
 # White single pilot/position lamp of the silver reference. Grooves
 # are concentric, not radial metal spokes seen in the earlier build.
 side=p.sample(654.5*sg,522.4);axis=unit(P(-1.,-.008,.039*sg))
 b.lathe('Shadow',side,axis,[(-18,22),(-10,35),(-4,37),(2,37.8),(5.2,36),(6.2,29.)],42)
 b.lathe('Bright',side,axis,[(3.3,31.),(5.3,34.7),(8.,35.),(10.2,34.4),(12.2,31.),(12.,28.),(9.,26.9)],44)
 b.lathe('Position',side,axis,[(8,25),(14,27.9),(24,26.),(30,23),(34,18),(37,12),(39,.01)],36)
 x=np.linspace(0.,1.,42 if b.detail==2 else 26)
 r=28.*(1.-x);h=11.+31.*np.sqrt(1.-(r/28.01)**2)
 b.lathe('Clear',side,axis,list(zip(h+.76*np.cos(x*20*pi),r+.01)),44)
 for rad in np.arange(3.,27.9,2.8 if b.detail>1 else 4.3):
  height=11.+31.*np.sqrt(1.-(rad/28.01)**2)
  b.lathe('Bright',side,axis,[(height-.8,rad+.48),(height+.05,rad),(height+.47,rad-.29)],30)

def gate_curve():
 # Starting at the crown and proceeding clockwise. Unlike a rounded
 # trapezoid, the shoulders change curvature twice. The base is arced.
 half=[[0,713],[128,710],[223,704],[279,696],[308,687],[330,672],
   [355,648],[379,631],[410,619],[450,607],[492,594],[510,582],
   [520,567],[523,546],[518,508],[509,486],[494,470],
   [475,464],[420,462],[294,460],[126,458],[0,457]]
 return smooth_loop(half+[[-x,y]for x,y in half[-2:0:-1]],3,True)
def grille(b,p):
 line=gate_curve()
 p.pocket(line,103.,wall='Bead',base='Well',taper=.98,axis=[-1.,0.,0.],label='Grille and condenser')
 # Raised polished channel, a near-black rubber joint outside, and a
 # deeper turned return catching light from the opposite edge.
 seal(b,p,line,['Paint','Shadow','Shadow','Bright','Bright','Bright','Bright','Alloy','Alloy','Steel'],
    [(-4.,-1.),(-3.,.57),(-.7,1.9),(1.6,1.4),(2.,3.8),(4.4,4.9),(11.8,4.98),
     (14.,3.9),(14.5,2.8),(14.86,-6.),(14.,-25.)])
 # Finned aluminium radiator sits behind a grid of 11 rolled blades
 # and seven upright posts. Clip each slat separately. The first slat
 # continues behind the rim for a few mm at the centre of the gate.
 def intersections(z,y,h):
  test=(np.maximum(y[:-1],y[1:])>h)&(np.minimum(y[:-1],y[1:])<=h)
  return z[:-1][test]+(h-y[:-1][test])*np.diff(z)[test]/np.diff(y)[test]
 z,y=line.T
 # Low contrast vertical radiator fins terminate in a recessed cavity.
 for u in np.linspace(-468.,468.,67 if b.detail>1 else 38):
  hits=intersections(y,z,u);v0,v1=min(hits)+14.,max(hits)-14.
  v=np.linspace(v0,v1,13)
  b.tube('Shadow',p.sample(u,v)+[86.,0.,0.],1.62,4,axis=[0,0,1])
 def rib(u,y,depth):
  # The blade edge follows the very shallow bow, independent of the
  # broad radii of the surrounding aperture in side view.
  return P(110.6+17.2*(u/503.)**2+3.3*((y-581.)/114.)**2+depth,y,u)
 for u in np.arange(-3,4)*126.:
  h=intersections(y,z,u)
  v=np.linspace(min(h)+6.,max(h)-6.,21)
  b.tube('Bead',rib(u,v,15.),3.3,10 if b.detail>1 else 7,axis=[1.,0.,0.])
  for point in [v[0]+7.,v[-1]-9.]:
   b.rod('Steel',rib(u,point,14.),rib(u,point,80.),2.6,6)
 for h in np.linspace(478.,689.,11):
  hits=intersections(z,y,h)
  width=max(hits)-6.8
  u=np.linspace(-width,width,61 if b.detail>1 else 35)
  # Rolled bead about 4 mm tall. Bright leading edge and a satin
  # table on the upper face; shadow beneath. Keep depth over the
  # whole arc so that the pitch survives low-quarter viewing angles.
  d=np.array([32.,4.,1.,0.,.05,1.1,3.,31.])[:,None]
  v=np.array([-1.7,-1.84,-2.3,-1.5,.4,1.34,1.45,.26])[:,None]
  height=h+3.3*(u/515.)**2 - .026*d
  g=rib(u,height+1.12*v,d)
  b.sheet('Steel',g[:2],[0,-1,0])
  b.sheet('Bright',g[1:7],[-1,0,0])
  b.sheet('Alloy',g[-2:],[0,1,0])
  for j in [-1,0]:b.sheet('Bead',np.stack([g[:,j],.5*(g[:,j]+g[::-1,j])]),[0,0,j*-2-1])
def apertures(b,p):
 t=np.linspace(0.,np.pi,33)
 right=P(194.+40.*np.sin(t),293.4+39.*np.cos(t))
 cut=np.vstack([right,-right+[0.,586.8],right[0]])
 p.pocket(cut,125.,wall='Shadow',base='Well',taper=.98,axis=[-1,0,0],label='Oil cooler')
 seal(b,p,cut,['Paint','Bright','Bead','Alloy','Steel'],
     [(-3.,-.4),(-1.8,1.4),(-1.,3.),(2.,2.3),(3.,.1),(3.6,-11.)])
 u=np.linspace(-216,216,35);D=43.*np.clip((abs(u)-187)/37.,0.,1.)**2
 for v in np.linspace(-1,1,7):
  b.tube('Shadow',P(219.+.00032*u*u,296.+(28.-D)*v,u),2.48,5)
 for sg in [-1,1]:
  cut=cv([(402,287),(526,295),(566,317),(563,335),(538,344),
    (465,341),(422,326),(401,312)],27)
  p.pocket(cut,61.,sg,'Shadow','Well',.96,[-1.,0.,0.],'Brake air')
  seal(b,p,cut,'Paint',[(-4.,-.72),(-1.2,1.),(1.,-.62),(2.,-3.2)],sg)
def bumper(b):
 # Sweep an asymmetric cross-section along the chrome blade, with
 # pressed domes either side. The outer edge curls up behind the
 # front wings and finishes just ahead of the arch.
 rail=[
 [0,51,376,35,45],[110,52,376,35,45],[260,55,376,36,46],
 [369,60,376,36,47],[451,65,376,36,47],[494,68,376,37,47],
 [534,71,376,39,47],[581,74,375,45,48],[652,81,374,53,51],
 [704,88,374,55,54],[742,99,374,56,54],[766,118,375,55,55],
 [781,148,376,53,54],[790,194,376,51,51],[795,245,374,48,47],
 [796,304,372,45,43],[795,330,371,42,37],[795,346,371,36,31],
 [795,358,370,26,23],[795,364,370,16,14],[795,367,370,.8,.5]]
 raw=np.float64([[-z,*v]for z,*v in rail[:0:-1]]+rail)
 arc=np.r_[0.,np.cumsum(mag(np.diff(raw[:,:3],axis=0)))]
 step=np.interp(np.linspace(0,len(raw)-1,(len(raw)-1)*(5 if b.detail>1 else 3)+1),np.arange(len(raw)),arc)
 z,x,y,h,w=CubicSpline(arc,raw)(step).T
 c=P(x,y,z)
 d=np.gradient(c,axis=0);outer=unit(P(-d[:,2],0,d[:,0]))
 a=np.linspace(-pi,pi,37 if b.detail>1 else 23)[:,None]
 cs=np.cos(a);sn=np.sin(a)
 size=w*cs*(1.-.06*sn)
 # Rolled lower edge and rounder leading face on the undercut tips.
 rise=h*sn*(1.-.15*cs)
 skin=outer*size[...,None]+P(0,rise,0)
 b.sheet('Bright',c+skin,skin,loop=[0])
 for sg in [1.,-1.]:
  pt=P(64.,379.,sg*481.)
  v=unit(P(-1.,0,sg*.064));w=unit(P(.064,0,sg))
  b.rod('Steel',pt+[-5.,0.,0.],pt+[144.,0.,0.],19.,12)
  # Waisted overriders have a narrow chrome bead slanting across
  # them at bumper level. The seam around the blade is rubber.
  profiles=[(-71,1,1,-9),(-69,12,25,-8),(-59,22,39,-6),
    (-38,32,50,-5),(0,40,61,0),(39,41,65,0),(55,39,62,-1),
    (67,32,52,-1),(84,27,44,-1),(111,24,40,2),(137,19,34,4),
    (150,13,27,7),(154,6,16,11),(155,.15,1,13)]
  stations=np.linspace(0,len(profiles)-1,42 if b.detail>1 else 26)
  height,width,depth,delta=PchipInterpolator(np.arange(len(profiles)),profiles)(stations).T
  t=np.linspace(0,2*pi,37 if b.detail>1 else 23)
  X=depth[:,None]*np.cos(t)+delta[:,None]
  Z=width[:,None]*np.sin(t)
  g=pt+P(0,height[:,None],0)+w*Z[...,None]+v*X[...,None]
  b.sheet('Bright',g,g-pt,loop=[1])
  a=pt+P(0,55+4*np.cos(t),0)+w*(39*np.sin(t))[:,None]+v*(62*np.cos(t))[:,None]
  b.tube('Alloy',a,3.52,8,True,[0,1,0])
  b.tube('Bright',a+[0,1.57,0],2.4,7,True,[0,1,0])
  for side in [-1,1]:
   t=np.linspace(0,2*pi,39)
   arch=pt+v*(48*np.cos(t))[:,None]+P(0,36*np.sin(t)-2,0)+w*(30.*side)
   b.tube('Shadow',arch,3.,7,True,w)

def hoodline(b,p,x,z,rise=0.):
 # Invert the wrap at the front of the bonnet so the joint crosses
 # the transverse patch boundary without a discontinuity.
 x,z=np.broadcast_arrays(x,z)
 main=b.top(x,z/b.half(x),rise)
 n=x<p.join
 if not n.any():return main
 s=z[n].copy().astype(float)
 h=clamp(860.+(x[n]-239.)*.81,770.,970.)
 for _ in range(8):
  r=p.sample(s,h)
  u,v=p.gradients(s,h)
  dx=x[n]-r[:,0];dz=z[n]-r[:,2]
  det=v[:,0]*u[:,2]-u[:,0]*v[:,2]
  h=clamp(h+(u[:,2]*dx-u[:,0]*dz)/det,758.,p.hi)
  s+=(v[:,0]*dz-v[:,2]*dx)/det
 main[n]=p.sample(s,h)+[0,rise,0]
 return main
def bonnet(b,p):
 u,v=uvgrid(23,16)
 # Small winged badge, mounted on the rising face of the cowl.
 art=p.offset((.5-u)*193.,788.+(v-.5)*64.,1.5)
 b.art('crest',art,[-.49,1.,0])
 for sg in (-1.,1.):
  u,v=uvgrid(27,8)
  X=510.+sg*(.5-u)*118.
  Z=sg*(382.+.091*(X-510.))+(v-.5)*23.
  badge=hoodline(b,p,X,Z,1.28)
  b.art('mark',badge,[0,1,0])
 # Single perimeter. Both sides taper into the rounded upper corners.
 half=[[0,246],[160,247],[314,247],[343,248],[359,255],[372,270],
       [386,314],[423,812],[442,1351],[442,1448],[438,1483],[422,1507],[397,1516],[0,1524]]
 line=refine(smooth_loop(half+[[-x,y]for x,y in half[-2:0:-1]],8,True),14.)
 xyz=hoodline(b,p,line[:,1],line[:,0],.75)
 b.tube('Shadow',xyz,1.47,6,True,[0,1,0])
 # The original opening has a curved upper extrusion, almost square
 # bottom corners and a rolled metal lip. Roll under the centre and
 # taper that extrusion continuously into the main pressing aft.
 t=np.linspace(0.,1.,47 if b.detail>1 else 30)[:,None]
 w=np.sin(np.linspace(-pi/2,pi/2,79 if b.detail>1 else 55))
 z=(211.-8.*t)*w
 x=377.+13.*w**4+t*923.
 lower=hoodline(b,p,x,z,.53)
 fall=(1.-t)**1.46*(1.+.65*t)
 top=lower+P(0,(32.-4.*w*w)*np.maximum(0.,1.-w**10)**.615*fall,0)
 b.sheet('Paint',top,[0,1,0])
 Lip=top[0]
 t=np.linspace(0,pi*.93,9)[:,None]
 offset=(1.-w*w)**.291
 band=Lip+P(-np.sin(t)*2.5*offset,2.5*(np.cos(t)-1.)*offset,0.)
 b.sheet('Paint',band,[-1,1,0])
 entry=band[-1]
 base=lower[0]
 b.sheet('Shadow',np.stack([entry,entry+[12,-1,0],entry+[28,0,0]]),[0,-1,0])
 b.sheet('Well',np.stack([entry+[27,0,0],base+[28,2,0],base]),[-1,0,0])
 for sg in [-1.,1.]:
  b.sheet('Shadow',np.stack([base,entry])[:,[0,1] if sg<0 else [-2,-1]],[-1,0,0])
def outlet(b,sg):
 from gills import cut
 from fittings import note
 F=flank(b,sg)
 # Oblong side opening and single tapered chrome spear. The rear
 # corners are swept forwards in elevation, not a punched rectangle.
 x,y=1419.,673.
 outline=smooth_loop([(-152,7),(-148,29),(-131,40),(-88,42),(-30,42),(38,42),(68,42),(104,38),
    (130,26),(147,9),(151,-15),(141,-32),(117,-40),(85,-41),(25,-42),(-31,-42),(-101,-42),(-129,-35),(-145,-20)],4,True)+[x,y]
 cut(b,sg,outline,54.,'wing outlet','Shadow',.885)
 F.seam('Paint',outline,2.78,.8,12.)
 F.seam('Gunmetal',[(x-133.,y+17.),(x+125.,y+18.)],2.17,-19.,12.)
 F.seam('Steel',[(x-128.,y-11.),(x+121.,y-11.)],2.19,-29.,12.)
 # The hollow blade projects outside the skin for its full length.
 u=np.linspace(-1.,1.,77);X=x+11.+u*201.;Y=y-2.1*u
 t=np.linspace(0.,pi*2,13)[:,None]
 r=9.4*np.maximum(.024,1.-u**12)**.46
 edge=b.wall(X,Y+r*np.cos(t),sg,8.2+r*np.sin(t)*.84)
 b.sheet('Bright',edge,edge-b.wall(X,Y,sg,8.2),loop=[0])
 note(b,'vent',b.wall(x,y,sg,8.))
 # Tall 2-level DB5 sill plate, dark backing with bright hand-drawn
 # strokes. View direction reverses the longitudinal axis on one side.
 X=1593.;Y=349.
 def pos(coords):return np.array([[X-sg*u,Y+v]for u,v in coords])
 wall=cv(pos([[-21.,36.],[21.,36.],[18.,-30.],[0.,-35.],[-18.,-30.]]),3.)
 F.plaque('Gloss',wall,3.4,1.,1.38,'Bright',7)
 db5_tail.stack_badge(F,pos,4.63)
def panels(b):
 p=b.press[0]
 cut=fairing(p)
 for sg in [-1.,1.]:headlamp(b,p,sg,cut)
 grille(b,p)
 apertures(b,p)
 bumper(b)
 bonnet(b,p)
 db5_tail.finish(b)
def build(path,detail=2):
 from body import Body
 from finish import dress
 from glb import export
 b=Body(10,detail,revision=6)
 setup(b)
 b.panels();b.cabin();dress(b)
 export(b,path)
if __name__=='__main__':
 import sys
 build(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 2)
