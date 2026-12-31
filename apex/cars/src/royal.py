"""Stamped Superbird body hardware: rear aerofoil, Lexan surrounds, window clips, drains."""
from form import *
from scipy.interpolate import PchipInterpolator
from fairing import ease,blend
def wing(b):
 # Continuous rolled cap and swept pylons. The section follows the inside turns
 # at variable chord, with a radiused leading edge and a thin seam underneath.
 b.spec('Airfoil','2db4dc',.305,.185)
 b.spec('Base pad','155379',.423,.381)
 b.spec('Sky edge','429fc6',.221,.537)
 b.spec('Pin','a1acb2',.242,.766)
 pitch=np.array([[.932,1.041],[.931,1.104],[.927,1.148],[.913,1.177],[.901,1.204],
    [.882,1.32],[.839,1.608],[.794,1.908],[.787,1.944],[.78,1.963],[.768,1.986],[.754,2.001],[.732,2.011],[.701,2.015],[.59,2.017],[.24,2.019]])
 pitch=np.r_[pitch,[[0,2.019]],pitch[::-1]*[-1,1]]
 g=spline(pitch,183 if b.hi else 127)
 dx,dy=np.gradient(g,axis=0).T
 vec=unit(np.c_[dy,-dx,np.zeros_like(dx)])
 x,y=g.T
 t=blend(y,1.075,1.998);t2=blend(y,1.03,1.26)
 chord=.6-.105*t2-.248*t
 rear=-2.192-.254*blend(y,1.106,1.977)
 mid=rear+chord*.5
 center=np.c_[x-.01,y,mid]
 depth=.013+.0081*(1-t)+.043*(1-t2)+.004*blend(y,1.943,2.001)
 u=np.linspace(0,tau,b.seq(56)+1)
 co=np.sign(np.cos(u))*abs(np.cos(u))**.836
 si=-np.sign(np.sin(u))*abs(np.sin(u))**.759
 # Camber and material thickness taper toward the trailing edge.
 value=(depth[:,None]*si)*(1+.186*co)+.004*(1-co**2)
 P=center[:,None]+F*(chord[:,None,None]*.50*co[None,:,None])+vec[:,None]*value[:,:,None]
 b.sheet('Airfoil',P,closed=True,flip=True)
 for sign in [-1,1]:
  p=np.array([.92*sign-.01,1.114,-1.889])
  for k,(d,r) in enumerate([(.045,.239),(.056,.284)]):
   # Pressed rail at the deck, and a rubber packing strip beneath the flange.
   b.lathe('Airfoil' if k==0 else 'Base pad',p-U*(.019*k),U,[(r,-.036),(r*.997,-.009),(r*.98,0),(r*.824,.012),(r*.63,.013),(0,.015)],n=64,aspect=d/r,shape=.64)
  for z in [-2.077,-1.73]:
   q=p+R*(-sign*.042);q[2]=z
   b.bolt(q+U*.009,U,.0072)
  for z in [-2.243,-2.36]:
   p=np.array([-.01+sign*.803,1.944,z])
   b.disc('Sky edge',p,sign*R,.007,.004,14)
   b.bolt(p+R*sign*.006,R*sign,.0048)
 for x in [-.691,.686]:
  b.bar('Base pad',[x,2.034,-2.432],[x,2.034,-2.206],.0028,U)
def glazing(b):
 # The donor used a painted window. Lift the exact triangles, trim their
 # surrounds and give the side glass separate reflectance and champagne tint.
 b.spec('Tint','596570',.193,.264)
 b.spec('Corner seal','141c29',.417,.078)
 b.spec('Stainless','c1d1d8',.198,.892)
 _,_,v,n,t,f=b.prime
 uv=(t+[0,1])*[1024,512]
 u,h=uv[f].mean(1).T
 X,Y,Z=v[f].mean(1).T
 sv=(u>845.)&(h>286)&(h<394)&(abs(Z)<1.089)&(abs(X)<.796)&(Y>.939)
 # Preserve the window's convex curvature but soften wild highlights at
 # old UV splits. Always offset along X, so neighbouring triangles meet.
 for sign in (-1,1):
  q=f[sv&(X*sign>0)]
  k,inv=np.unique(q,return_inverse=True)
  p=v[k].copy()
  p[:,0]+=.0021*sign
  N=unit(.51*n[k]+np.array([sign*.494,.16,-.028]))
  b.add('Tint',p,N,inv.reshape(-1,3))
  perimeter=[
   [[.731,.972,.467],[.699,1.119,.352],[.638,1.26,.239],[.625,1.293,.142],[.624,1.296,-.089],[.627,1.296,-.345],[.69,1.177,-.715],[.731,1.082,-.921],[.734,1.048,-.715],[.731,.981,-.363],[.732,.978,-.345],[.741,.968,.062],[.749,.959,.456]],
   [[-.724,.955,.472],[-.665,1.125,.36],[-.613,1.257,.253],[-.613,1.286,.169],[-.616,1.293,-.063],[-.621,1.293,-.32],[-.685,1.172,-.699],[-.733,1.078,-.908],[-.727,1.044,-.703],[-.718,.977,-.349],[-.718,.975,-.333],[-.719,.962,.051],[-.724,.955,.472]]
  ][int(sign<0)]
  # The rubber and polished mouldings carry through at the quarter-light break.
  z=np.asarray(perimeter,float)
  if sign>0:z[0]=z[-1]
  path=spline(z,144,True)
  b.tube('Corner seal',path,.0128,sides=7)
  b.tube('Stainless',path+sign*R*.009,.0063,sides=7)
  lo=np.array([sign*(.727 if sign<0 else .736),.979,-.345 if sign>0 else -.339])
  hi=np.array([sign*(.621 if sign<0 else .628),1.295,-.332 if sign>0 else -.331])
  b.tube('Corner seal',[lo,hi],.016,sides=11)
  b.tube('Stainless',[lo+sign*.014*R,hi+sign*.014*R],.0109,sides=11)
  for s in np.linspace(.068,.934,6):b.bolt(lo*(1.-s)+s*hi+sign*R*.025,sign*R,.0029)
  # Two windscreen spring clips and a black seal along each A-pillar.
  side=[]
  pane=next(o for o in b.geo if o[0]=='Gaze')
  vv=pane[2];k=vv[:,0]*sign
  Y=vv[:,1];bins=np.arange(np.min(Y),np.max(Y),.041)
  for j in range(len(bins)-1):
   group=np.where((Y>=bins[j])&(Y<=bins[j+1]+.0015))[0]
   if len(group):side.append(vv[group[np.argmax(k[group])]])
  # The pane may be triangulated near its centre. Keep the outer profile only.
  if len(side)>2:
   side=np.array([p for p in side if p[0]*sign>.529])
   if len(side)>2:
    # Keep the dark gasket tucked behind the eyelid's outer radius.
    b.tube('Corner seal',side+F*.0014,.0061,sides=9)
def rear(b):
 # Stepped bumper guard, thin belt line and two flush key fasteners.
 P=b.surface(2,-1)
 xs=np.linspace(-.91,.882,128)
 path=P(xs,.732,.002)
 b.tube('Stainless',path,.0038,sides=6)
 for s in (-1,1):
  for h in (.785,.961):
   p=P(s*.844-.006,h,.003)
   b.disc('Stainless',p,B,.0066,.0034,19)
   b.bolt(p+B*.003,B,.003)
  # Sheet above the bumper is held to the fender cap by a recessed cam lock.
  q=P(s*.884,.914,.003)
  b.ring('Pin',q,B,.012,.0024,18,sides=5)
  b.disc('Gunmetal',q,B,.0095,.0031,21)
  b.bar('Pin',q-R*.007+B*.002,q+R*.007+B*.002,.0024,B)
  p=P(.643*s,.678,.004)
  b.disc('Stainless',p,B,.0125,.003,28)
  b.bolt(p+.002*B,B,.0073)
 # Lower bumper corners are darker underneath, with a tiny highlight at the rolled edge.
 # In frame 01429 a narrow red reflector sits just above a segmented
 # steel bumper. No powered light is visible on the race version.
 xs=np.linspace(-.93,.914,b.seq(104))
 height=.718+.008*(xs/.93)**4
 p=P(xs,height,.0024)
 b.spec('Tail insert','6f121a',.329,.216)
 # Lay the band across the curved rear cap with returned ends.
 section=np.linspace(-1.,1.,b.seq(9))[:,None]
 b.sheet('Tail insert',P(xs,height+.017*section,.0026+.0041*(1.-section**4)),flip=True)
 b.tube('Stainless',P(xs,height-.019,.0033),.0027,sides=6)
 for s in (-1,1):
  for x in [.28,.804]:
   q=np.linspace(.527,.679,18)
   b.tube('Corner seal',P(x*s,q,.0017),.0022,sides=5)
   for y in [.55,.653]:b.bolt(P(x*s+.019,y,.005),B,.0051)
def side(b):
 # Steel rocker panel underneath each door.
 for s in [-1,1]:
  P=b.surface(0,s)
  z=np.linspace(-.642,.719,69)
  p=P(.201,z,.0017)
  if np.min(abs(p[:,0]))>.86:
   b.tube('Sky edge',p,.006,sides=8)
   for q in p[3::7]:b.bolt(q+R*s*.004,R*s,.0044)
  # On both sides the rivets sit in the plate, not in the surround.
def setup(b):
 wing(b);glazing(b);rear(b);side(b)
