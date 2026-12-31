from optics import *
from PIL import Image

# The repeat is in metres. A lacquered 2x2 twill catches two highlights per tow.
PERIOD=.143
def weave(b):
 W=896 if b.hi else 352
 u=(np.arange(W,dtype='f')+.5)/W
 # integer cycles guarantee a continuous edge over the entire UV domain
 x=(u[:,None]+u)*12
 y=(u[:,None]-u)*12
 a=((np.floor(x)+np.floor(y))%4)<2
 q=np.where(a,y,x)
 # 4 crossing tows form a pair
 t=np.where(a,x+np.floor(y),y+np.floor(x)+2)%4
 radius=np.sin((q%1)*pi)**.38
 glint=np.sin((q+.116)*pi)**6
 summit=np.abs(np.sin((t*.5)*pi))**.48
 fringe=.73*np.cos(q*tau*6)+.2*np.cos(q*tau*4)+.17*np.cos(q*tau*11)
 depth=np.where(a,.417,.875)*radius*(.4+.6*summit)
 grey=20+85*depth+radius*(12*fringe+14*glint)-5*(1.-summit)
 pic=np.clip(grey[...,None]+np.array([0,0,4]),0,255).astype('uint8')
 pbr=np.empty_like(pic);pbr[...,0]=255;pbr[...,1]=109-38*radius-19*glint;pbr[...,2]=128+62*depth
 b.decals['Carbon twill']=(Image.fromarray(pic),dict(rough=1,metal=1,coat=.58,pbr=Image.fromarray(pbr)))
 # Re-UV only the carbon islands. Preserve the split boundaries of the paint seams.
 m,w,v,n,t,f=b.prime
 u,h=t[f].mean(1).T*1024
 mask=((u>550)&(h>202)&(h<856)&(u<1025))|((u>618)&(h>109)&(h<211))
 # Preserve lower grille, mirror and its mounting boss
 mask&=~((abs(u-755)<2)&(abs(h-868)<2))
 def remap(J,key,tex):
  idx,g=np.unique(f[J],return_inverse=True)
  return key,0,v[idx],n[idx],tex[idx],g.reshape(-1,3)
 i=next(i for i,o in enumerate(b.geo) if o is b.prime)
 b.geo[i]=remap(~mask,m,t)
 b.geo.append(remap(mask,'Carbon twill',t*(1024./(187*PERIOD))))
def plane(b,top):
 n=b.seq(72)
 # One closed cambered carbon shell across the span
 from boost_layout import foil_profile
 def loft(x,f):return foil_profile(x,f,top)
 t=np.linspace(0,2*pi,35 if b.hi else 20);u=np.linspace(-1,1,n+1)
 x,term=np.meshgrid(u,t)
 f=(1-np.cos(term))*.5
 depth=(.032 if top else .021)*np.sin(term)*(1.127-.644*f)+.005*np.sin(term)*f**5
 P=loft(x,f)
 P[...,1]+=depth
 # normal across span x chord direction, increasing f toward back
 b.sheet('Carbon twill',P,np.stack([P[...,0],term*.199],-1)/PERIOD)
 tail=loft(u,np.ones_like(u))
 front=loft(u,np.zeros_like(u))
 b.tube('Chrome',front,.0053,sides=7)
 b.tube('Gunmetal',tail+B*.002,.0092 if top else .006,sides=9)
 if top:
  from boost_trim import tube
  tube(b,tail+B*.0085,.0094,65)
  # The nose has a dark chrome return. Both trailing edges are luminous.
  for s in (-1,1):
   b.glow(tail[n//2+s*(n//3)]+B*.012,'ce00ff',.229,.336)
 else:
  from boost_trim import tube
  tube(b,tail+B*.005,.0061,78)
 for s in (-1,1):
  endplate(b,s,top)
def endplate(b,s,top):
 # Circular fillets on the free wing tips with a brushed-edged inlay.
 if top:
  points=np.array([[-1.623,1.028],[-1.607,1.112],[-1.656,1.222],[-1.739,1.298],[-1.878,1.365],[-2.332,1.481],[-2.367,1.476],[-2.360,.963],[-2.337,.937],[-2.273,.940]])
  d=.018
  def center(y,z):return 1.18-.069*(y-1.06)+.029*(z+1.654)
 else:
  points=np.array([[-1.382,.809],[-1.387,.896],[-1.427,.95],[-1.539,.994],[-2.022,1.045],[-2.054,1.029],[-2.02,.801],[-1.99,.779],[-1.914,.781]])
  d=.011
  def center(y,z):return .936-.043*(y-.91)+.022*(z+1.459)
 # Continue the leading arc but allow the blade tip to rise.
 def lift(z):
  a=np.clip((-z-(1.65 if top else 1.47))/(.708 if top else .525),0,1)
  return a**1.28*(.117 if top else .079)
 points[:,1]+=lift(points[:,0])
 for j in range(3 if b.hi else 2):
  t=np.roll(points,-1,axis=0)
  points=np.stack((.815*points+.185*t,.185*points+.815*t),1).reshape(-1,2)
 m=points.mean(0)
 outer=np.vstack([points,points[0]])
 def layer(offset,scale):
  z,y=(m+(outer-m)*scale).T
  return np.stack([s*(center(y,z)+offset),y,z],1)
 rings=[layer(-d,.98),layer(-d*.66,.997),layer(-d*.18,1),layer(d*.28,1),layer(.78*d,.994),layer(d,.98)]
 b.sheet('Platinum',np.array(rings),flip=s==1,closed=True)
 for face in [-1,1]:
  p=layer(face*d,.98)
  V=np.stack([p,p*.966+p.mean(0)*.034,p*.02+p.mean(0)*.98,p*0+p.mean(0)],0)
  b.sheet('Graphite plate',V,flip=face*s==1,closed=True)
  b.tube('Alloy',p,.00222,sides=5,closed=True)
 front=layer(0,1)
 a=np.argmin(front[:,2])
 b.tube('Chrome',front[:a],.0062 if top else .004,sides=6)
 if top:
  from boost_trim import tube
  j=np.argmin(front[:,2])
  y=np.linspace(1.079,1.569,41)
  z=-2.36-.006*(y-1.079)
  line=np.stack([s*(center(y,z)+d),y,z],1)
  tube(b,line,.0088,8)
 for u in (.087,.228,.872):
  y=(1.047+.19*u+.03*u**2 if top else .923+.029*u)
  z=(-1.651-.632*u if top else -1.473-.507*u)
  y+=lift(z)
  p=np.array([s*(center(y,z)+d+.002),y,z])
  b.disc('Carbon',p,s*R,.012 if top else .009,.004,16)
  b.bolt(p+s*R*.001,s*R,.0089 if top else .0067)
def setup(b):
 weave(b);b.spec('Graphite plate','58535f',.243,.61)
 plane(b,True);plane(b,False)
 for s in (-1,1):
  for y in [.999,1.021]:
   b.bolt(np.array([s*.316,y,-1.705]),s*R,.005)
  # Riveted base plates and slotted uprights on both rear pylons
  for z,y,w in [(-1.568,.859,.038),(-1.7,.965,.037)]:
   p=np.array([s*.303,y,z])
   for j in (-1,1):
    b.disc('Chrome',p+j*F*.034+U*.006,U,.008,.006,16)
    b.bolt(p+j*F*.034+U*.009,U,.005)
   b.tube('Seal',[p-U*.005,p+U*(.046 if y<.9 else .054)],.017,sides=8)
