"""Fit a continuous, deformable opening into the painted front panel."""
from form import *
from fairing import *
from scipy.interpolate import RBFInterpolator,PchipInterpolator
from scipy.sparse.csgraph import connected_components
from scipy.sparse import coo_matrix
import shapely
def outer(item,debug=False):
 m,w,v,n,t,f=item
 x,y,z=v[f].mean(1).T
 u,b=(t[f].mean(1)*832).T
 region=(abs(x)<.758)&(y<.624)&(y>.182)&(z>1.979)&(u<151)&(b>312)&(b<612)
 hide=(b<=312)&(abs(x)<.621)&(z>1.818)&(y>.221)&(y<.731)
 dropped=region|hide
 bd=f[region][:,[0,1,1,2,2,0]].reshape(-1,2)
 bd.sort(1);bd,counts=np.unique(bd,axis=0,return_counts=True)
 bd=bd[counts==1]
 gr=coo_matrix((np.ones(len(bd)),bd.T),shape=(len(v),len(v)))
 count,comp=connected_components(gr,directed=False)
 groups,size=np.unique(comp[bd[:,0]],return_counts=True)
 I0=groups[np.argmax(size)]
 outline=np.flatnonzero(comp==I0)
 edges=bd[comp[bd[:,0]]==I0]
 ix,cnt=np.unique(edges,return_counts=True)
 if debug:
  for k in groups:
   K=np.flatnonzero(comp==k)
   print(len(K),fmt(v[K].min(0)),fmt(v[K].max(0)))
  print('non-manifold',len(ix[cnt!=2]),len(edges),len(f[hide]))
  a=np.zeros((610,1450,3),np.uint8)+27
  for p,q in bd:
   P=(v[[p,q],:2]-[0,.453])*[822,-822]+[725,305]
   color=(73,221,242)if comp[p]==I0 else (183,55,172)
   cv2.line(a,*P.astype(int),color,1,cv2.LINE_AA)
  for u in np.arange(-.8,.81,.1):
   for yv in np.arange(.2,.701,.05):
    pos=np.array([u,yv-.453])*[822,-822]+[725,305]
    cv2.circle(a,pos.round().astype('i'),2,(237,178,117),-1)
  cv2.imwrite('tmp/arch.png',a)
 assert np.all(cnt==2)
 adj=defaultdict(list)
 for a,d in edges:adj[a].append(d);adj[d].append(a)
 walk=[outline[0]]
 for j in range(len(outline)-1):
  walk.append(next(k for k in adj[walk[-1]] if k not in walk))
 # Two tiny triangles at either shoulder lie outside the principal component.
 contour=shapely.Polygon(v[walk,:2])
 patch=np.flatnonzero(region)
 region[patch]=shapely.contains_xy(contour,x[patch],y[patch])
 return np.array(walk),region|hide
if __name__=='__main__':
 from sculpt import sculpt
 item=next(t for t in sculpt(4,1024) if t[0]==0)
 walk,dropped=outer(item,True)
 print(shapely.is_valid_reason(shapely.Polygon(item[2][walk,:2])))


def replace(b):
 from scipy.interpolate import RectBivariateSpline
 m,w,v,n,t,f=b.prime
 old=b.prime
 ii,retire=outer(old)
 XY=v[ii,:2];rim=v[ii,2]
 # Fit the unbroken surround between the airdam and the front of the bonnet.
 zmed=PchipInterpolator([.13,.174,.221,.295,.387,.51,.577,.63,.67],[2.175,2.264,2.304,2.335,2.352,2.366,2.365,2.352,2.329])
 def original(x,y):
  return zmed(y)-.231*x*x-.078*x**4-.106*x**4*blend(y,.43,.17)
 residual=rim-original(XY[:,0],XY[:,1])
 interpolator=RBFInterpolator(XY,residual,smoothing=.00039,kernel="thin_plate_spline")
 X=np.linspace(-.785,.785,117);Y=np.linspace(.16,.66,73)
 U0,V0=np.meshgrid(X,Y,indexing='ij')
 offset=interpolator(np.c_[U0.ravel(),V0.ravel()]).reshape(U0.shape)
 surface=RectBivariateSpline(X,Y,offset+original(U0,V0))
 def height(x,y):
  return surface.ev(x,y)
 def mapping(V):
  x,y,_=V.T
  return np.c_[(y-.51)*112+64,461.5-137.6*x]/832.
 # Link the rolled annulus to the scanned perimeter with a dense strip.
 N=240 if b.hi else 152
 a=np.linspace(0,2*pi,N+1)
 co=np.cos(a);si=np.sin(a)
 g=(np.abs(co)**7+np.abs(si)**7)**(-1./7.)
 tip=.503+.041*co**4
 x0=.688*co*g
 y0=tip+np.where(si>0,.598-tip,tip-.213)*si*g
 z0=height(x0,y0)
 ring=np.stack([x0,y0,z0],axis=1)[:-1]
 zeta=.00037
 rx=(height(x0-zeta,y0)-height(x0+zeta,y0))/(2*zeta)
 ry=(height(x0,y0-zeta)-height(x0,y0+zeta))/(2*zeta)
 rn=unit(np.c_[rx,ry,rx*0+1])[:-1]
 S=shapely.Polygon(XY,[ring[:,:2]])
 assert S.is_valid,shapely.is_valid_reason(S)
 A=shapely.constrained_delaunay_triangles(S)
 ids={tuple(v[q,:2]):q for q in ii}
 ids.update({tuple(o[:2]):len(v)+idx for idx,o in enumerate(ring)})
 sew=np.array([[ids[tuple(pt)]for pt in list(tri.exterior.coords)[:3]] for tri in A.geoms])
 V=np.vstack([v,ring]);P=V[sew]
 inv=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0])[:,2]<0
 sew[inv]=sew[inv,::-1]
 f0=np.vstack([f[~retire],sew])
 k0,k1=np.unique(f0,return_inverse=True)
 b.prime=(m,w,V[k0],np.vstack([n,rn])[k0],np.vstack([t,mapping(ring)])[k0],k1.reshape(-1,3))
 b.geo[next(k for k,t0 in enumerate(b.geo)if t0 is old)]=b.prime
 b.panels.clear()
 gen=[]
 # Three facial profiles, each has identical topology.
 # Neutral race smile, concentration and the wider slanted promotional grin.
 poses=[(.56,.535,.137,.004,.012,.593,.931),
        (.445,.507,.086,.034,.016,.078,.93),
        (.569,.519,.172,.032,.016,.604,.964)]
 def curve(k,u):
  width,T,H,r,bias,_,_=poses[k]
  fall=np.maximum(0.,1-u*u)
  z=T+r*u*u+bias*u+(-.003 if k==0 else .003)*np.sin(3.04*u)
  if k==0:z+=.009*np.sin(3.32*u+.5)-.009*np.cos(4.18*u)-.014*u**12
  return width*u,z,H*fall**(.412 if k==0 else .622)
 def skin(k):
  x,y,d=curve(k,co)
  y=y-d*(si<0)
  # Build the inside, the rolled red lip, then the crease into the cheeks.
  X=[];Y=[];Z=[]
  for level,depth in [(0.,-.067),(.0012,-.041),(.002,-.023),(.005,-.011),(.009,-.003),(.016,.002),(.023,.0036),(.029,.0046)]:
   u=x+co*level
   v=y+si*level
   dent=(.015+.009*float(k==2))*np.exp(-np.square(si/.242))
   w=height(u,v)+depth-dent
   X.append(u);Y.append(v);Z.append(w)
  for j in np.linspace(.024,1.,22 if b.hi else 14):
   s=u+(x0-u)*j;t0=v+(y0-v)*j
   cheek=(.019+.017*(k==2))*np.exp(-((j-.424)/.31)**2)*co**6*np.minimum(1.,j*11)
   lips=.00445+.00127*np.sin(j*2.72*pi+si*.783)
   alpha=1.-ease(j)
   X.append(s);Y.append(t0);Z.append(height(s,t0)+(lips-dent*(1-j)**4+cheek)*alpha)
  Z[-1]=z0
  S=np.stack([X,Y,Z],axis=2)
  # The same interpolation is used at each point on all three animated surfaces.
  return S
 def enamel(k,l,u,extent,behind,crown,edge=0):
  _,T,H,r,bias,teeth,span=poses[k]
  q,v=np.meshgrid(np.linspace(-extent,extent,121 if b.hi else 79),np.linspace(0,1,9))
  x,y,h=curve(k,q)
  start=l(k) if callable(l) else l
  stop=u(k) if callable(u) else u
  w=stop+(start-stop)*(1.-edge*(q/extent)**6)
  y=y-h*(stop+(w-stop)*v)
  depth=height(x,y)-behind-crown*(2*v-1.)**2-.009*(q/extent)**8
  return np.stack([x,y,depth],axis=2)
 def tooth(k):return poses[k][5]
 for k in range(3):
  skin0=skin(k)
  gen.append([
   (m,skin0),
   ('Throat',enamel(k,1.29,-.31,1.03,.073,.022)),
   ('Throat',enamel(k,1.13,-.125,1.,.038,.004)),
   ('Gum',enamel(k,.154,-.025,.94,.029,.001)),
   ('Dentin',enamel(k,lambda k:tooth(k)+.029,.007,.945,.022,.002,.512)),
   ('Ivory',enamel(k,tooth,.006,.934,.019,.0015,.494)),
   ('Bounce',enamel(k,.975,.781,.871,.021,.003,.939)),
   ('Ivory',enamel(k,.997,(.761,.967,.75)[k],.91,.019,.001,.372)),
  ])
 b.spec('Throat','110817',.57,.01)
 b.spec('Gum','541822',.522,.023)
 b.spec('Dentin','c7c2b7',.383,.07)
 b.spec('Ivory','faf9f4',.36,.03)
 b.spec('Bounce','8a2a38',.643,.005)
 b.mouth={}
 for j,(label,Q) in enumerate(gen[0]):
  shape=Q.shape[:2]
  ix=gridfaces(*shape)
  # dQ/dtheta x dQ/du points inwards on this ring.
  ix=ix[:,::-1]
  def make(S):
   tang=np.gradient(S,axis=1)
   if j==0:tang[:,0]=tang[:,-1]=S[:,1]-S[:,-2]
   n=unit(np.cross(np.gradient(S,axis=0),tang))
   if j==0:
    n[-1,:-1]=rn;n[-1,-1]=rn[0]
   return S.reshape(-1,3),n.reshape(-1,3)
  p0,n0=make(Q)
  b.add(label,p0,n0,ix,mapping(p0) if j==0 else None)
  chan=[make(layer[j][1])for layer in gen[1:]]
  b.mouth[id(b.geo[-1][2])]=(np.stack([a[0]-p0 for a in chan]),np.stack([a[1]for a in chan]))
