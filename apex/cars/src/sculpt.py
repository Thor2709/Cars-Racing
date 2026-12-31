from shape import *
from scipy.ndimage import gaussian_filter, maximum_filter, map_coordinates
from bake import paint,rim,eyes
def unit(x):
 return x/np.maximum(1e-10,np.linalg.norm(x,axis=-1,keepdims=True))
def smooth(v,n,uv,f,amount=.73):
 # Hermite interpolation with tangent-plane constraints shared across UV splits
 e=np.sort(f[:,[0,1,1,2,2,0]].reshape(-1,2),1)
 e,rev=np.unique(e,axis=0,return_inverse=True)
 a,b=e.T;t=v[b]-v[a];d=np.linalg.norm(t,axis=1)
 dp=lambda x,y:(x*y).sum(1)
 w=np.clip((dp(n[a],n[b])+.07)*1.8,0,1)*np.clip(1.35-d,0,1)
 w*=np.clip(1.6-d*3.8,0,1)
 w*=np.clip(2.5-3*np.maximum(np.abs(dp(t,n[a])),np.abs(dp(t,n[b])))/np.maximum(d,1e-8),0,1)
 off=(n[b]*dp(n[b],t)[:,None]-n[a]*dp(n[a],t)[:,None])*(amount*w[:,None]/4)
 u=(v[a]+v[b])*.5
 _,ind=np.unique(np.round(u*1e5).astype('i'),axis=0,return_inverse=True)
 cnt=np.bincount(ind)
 off=np.column_stack([np.bincount(ind,weights=r)/cnt for r in off.T])[ind]
 # shared midpoints all get the same world-space displacement
 p,q,r=rev.reshape(-1,3).T+len(v);j,k,l=f.T
 faces=np.vstack([np.c_[j,p,r],np.c_[p,k,q],np.c_[r,q,l],np.c_[p,q,r]])
 return np.vstack([v,u+off]),np.vstack([n,unit(n[a]+n[b])]),np.vstack([uv,(uv[a]+uv[b])*.5]),faces
# half span, bite line, opening, corner curl, left-right bias, tooth fraction
mouth=[(.435,.337,.084,.055,.009,.51),(.522,.533,.125,.054,.011,.53),(.457,.455,.138,.079,.004,.39),(.584,.462,.086,.044,.006,.72),(.656,.572,.238,.094,-.029,.43),(.365,.425,.117,.071,-.008,.42),None,(.624,.492,.118,.027,.004,.75)]
def grin(i,v,n,f):
 # Sample bumper exterior, then press a curved recess into the actual shell
 # and lay the enamel and occlusion surfaces inside it.
 a,top,h,curl,bias,teeth=mouth[i]
 ix=f[(v[f,2].max(1)>1.5)&(v[f,1].min(1)<.87)&(v[f,1].max(1)>.1)]
 D=380;Z=np.full((D,2*D),1.3)
 for face in v[ix]:
  (x,y,z),(x1,y1,z1),(x2,y2,z2)=face
  x0=max(0,int((min(x,x1,x2)+1)*D));u1=min(D*2,int((max(x,x1,x2)+1)*D)+1)
  y0=max(0,int(min(y,y1,y2)*D));u2=min(D,int(max(y,y1,y2)*D)+1)
  if u1<=x0 or u2<=y0:continue
  dx=x1-x;dy=y1-y;ex=x2-x;ey=y2-y
  det=dx*ey-dy*ex
  if abs(det)<1e-9:continue
  X=np.arange(x0,u1)[None,:]/D-1-x;Y=np.arange(y0,u2)[:,None]/D-y
  s=(X*ey-Y*ex)/det;t=(Y*dx-X*dy)/det
  cell=Z[y0:u2,x0:u1]
  np.maximum(cell,np.where((s>=0)&(t>=0)&(s+t<=1),z+s*(z1-z)+t*(z2-z),1.3),out=cell)
 Z=gaussian_filter(maximum_filter(Z,size=(10,4)),(6,5))
 def depth(x,y):return map_coordinates(Z,[D*y,D*(x+1)],order=1,mode='nearest')
 def levels(x):
  t=x/a;q=np.clip(1-t*t,0,1);u=top+curl*t*t+bias*t
  return u,h*q**.72
 x,y,z=v.T;u,th=levels(x)
 broad=np.maximum(0,1-(x/(a*1.18))**2)
 transition=np.clip((np.minimum(u-y,y+th-u)+.088)/.103,0,1)**1.55*np.minimum(broad*3,1)
 mask=(transition>0)&(z>depth(x,y)-.109)
 dr=np.clip(np.minimum(u-y,y+th-u)/.035,0,1)
 v[mask,2]-=(transition*(.017+dr*.04))[mask]
 n[mask,1]+=(.29*np.tanh((u-th*.5-y)/.044)*transition)[mask]
 n[:]=unit(n)
 def band(label,A,B,width,lift):
  q,s=np.meshgrid(np.linspace(-width,width,113),np.linspace(0,1,13))
  x=a*q;u,h1=levels(x)
  y=u-h1*(A*(1-s)+B*s)
  z=depth(x,y)+lift+.005*np.sin(s*np.pi)
  V=np.stack([x,y,z],axis=2)
  N=unit(np.cross(np.gradient(V,axis=0),np.gradient(V,axis=1)))
  j=np.arange(V.shape[0]*V.shape[1]).reshape(x.shape)[:-1,:-1].flatten()
  F=np.vstack([np.c_[j,j+113,j+114],np.c_[j,j+114,j+1]])
  return (label,0,V.reshape(-1,3),N.reshape(-1,3),np.zeros((x.size,2)),F)
 return [band("Depth",0,1,.999,-.001),band("Enamel",.076,teeth,.872,.005),band("Shade",teeth-.05,teeth,.853,.008)] + ([band("Lowlight",.823,.965,.723,.008)] if i in [2,4,5] else [])
def revolve(center,profile,label,w,sign):
 t=np.arange(113)*2*np.pi/112
 x,r=np.array(profile).T
 X=np.broadcast_to(sign*x[:,None],(len(x),len(t)));Y=r[:,None]*np.cos(t);Z=r[:,None]*np.sin(t)
 v=np.stack([X,Y,Z],2)
 n=unit(np.cross(np.gradient(v,axis=1),np.gradient(v,axis=0))*sign)
 j=np.arange(X.size).reshape(X.shape)[:-1,:-1].flatten()
 f=np.vstack([np.c_[j,j+1,j+114],np.c_[j,j+114,j+113]])
 if sign<0:f=f[:,::-1]
 return label,w,v.reshape(-1,3)+center,n.reshape(-1,3),np.zeros((X.size,2)),f
def rubber(i,w,v):
 lo,hi=v.min(0),v.max(0);center=(hi+lo)*.5
 r=(hi[1]-lo[1])*.5;b=(hi[0]-lo[0])*.5;sign=np.sign(center[0])
 # match the rolling radius and the outboard sidewall contour of each particular axle
 rr=np.hypot(v[:,1]-center[1],v[:,2]-center[2])
 b=np.quantile(np.abs(v[rr>.82*r,0]-center[0]),.986)
 prof=[(-1,.87),(-.975,.948),(-.913,.991),(-.78,1.002)]
 for x in ([-.57,-.20,.20,.57] if i not in [4,7] else []):
  prof.extend([(x-.05,1.003),(x-.033,.994),(x+.033,.994),(x+.05,1.003)])
 prof.extend([(.78,1.002),(.918,.989),(.978,.947),(1,.899),(.998,.866)])
 rings=[revolve(center,[(a*b,c*r) for a,c in prof],"Tread",w,sign)]
 def ring(rad,depth,cw,mat):
  rings.append(revolve(center,[(depth+cw*np.cos(t),rad+cw*np.sin(t)) for t in np.linspace(np.pi, -np.pi,9)],mat,w,sign))
 ring(r*.916,b*.999,.0035,"Sidewall")
 ring(r*.896,b*1.003,.0024,"Sidewall")
 edge=[.818,.814,.766,.675 if w%2==0 else .505,.603,.735,.603,.60][i]
 side=(v[:,0]-center[0])*sign
 mask=(rr>r*(edge-.095))&(rr<r*(edge+.095))
 if np.any(mask):b=max(b*.86,np.max(side[mask]))
 ring(r*edge,b+.0005,.0085,"Bead" if i not in (4,7) else "Steel")
 if i in [3,6]:ring(r*.856,b,.005,"Coach" if i==6 else "Stripe")
 return rings
def hudson(i,p):
 # A rolled upper edge fitted to each of the Hudson's split windshield panels.
 for sign in [-1,1]:
  for mat,u,dz in [("Brow",[0,.02,.065,.15,.65,1],.0),("Liner",[-.06,-.01,.002],.002)]:
   t,s=np.meshgrid(np.linspace(0,1,45),np.array(u))
   top=np.interp(t,[0,.25,.5,.75,1],[1.605,1.599,1.586,1.554,1.514])
   lower=1.425+.037*t-.07*t**2
   Y=lower+(top-lower)*s
   x=t*(.73-.036*s)+.01
   z=np.interp(t,[0,.25,.50,.75,1],[.67,.642,.601,.548,.482])+(top-Y)*.69+.014+dz
   V=morph(i,np.stack([sign*x,Y,z],2).reshape(-1,3),0,p)
   N=unit(np.stack([.29*t*sign,.69+.055*np.sin(s*4),1+0*t],2).reshape(-1,3))
   j=np.arange(x.size).reshape(x.shape)[:-1,:-1].flatten()
   f=np.vstack([np.c_[j,j+1,j+46],np.c_[j,j+46,j+45]])
   yield mat,0,V,N,np.zeros((len(V),2)),f if sign==1 else f[:,::-1]
def sculpt(i,quality):
 p=json.load(open(f'fit/{i}.json'))['p']
 result=[]
 for m,w,v,n,uv,f in items(i):
  if i==6 and m==7:continue
  if i==3 and m in (1,2) and not w:continue
  if i==5 and w:
   # the supplied mesh is posed at steering lock
   from scipy.spatial.transform import Rotation
   U=v-v.mean(0);axis=np.linalg.eigh(U.T@U)[1][:,0]
   A=Rotation.from_euler("y",np.arctan2(axis[2],axis[0])).as_matrix()
   mid=(v.max(0)+v.min(0))/2
   v=(v-mid)@A.T+mid;n=n@A.T
  v=morph(i,v,w,p)
  if i==2:
   f=f[:,::-1];n=-n
   if m in (0,3) and not w:
    # Open both lower projector shelves by 15 mm. Lens and beltline share
    # the offset, easing it out before the upper seam and central scoops.
    x,y,z=v.T
    y-=.015*np.exp(-((y-.674)/.078)**2)*np.clip((abs(x)-.266)/.091,0,1)*np.clip((z-1.493)/.185,0,1)
  if i==5 and m in (6,7) and not w:
   # Replace the original strip with optics on the movable lid
   x,y,z=v[f].mean(1).T
   f=f[~(((z< -1.9)&(y>.91))|(z>1.456))]
  if w:wheelBounds=v.min(0),v.max(0)
  if w:
   lo=v.min(0);hi=v.max(0);v[:,1]+=(hi[1]-lo[1])*.0015;result.append((m,w,v,n,uv,f));continue
  n=unit(n/np.array([p[0],p[4] if w else p[1],p[4] if w else 1]))
  body=m==[3,3,3,0,0,0,0,1][i]
  if body and i in (0,1,2,3,4,5,6,7):
   from survey import chunks
   # Exclude the flat legacy teeth and backing cards. Preserve the outer fascia.
   unwanted=[{0,1,3,6,18,19,24,25,29,45,46},{11,25,26,28,36,41,44,45,47,54,57,62,70,72,79,85,91,96,99},{16,18,20,23,26,31,32,35,45},{9,10,12,13},{1,2,5,6,7,9,10,14,15,16,17,18,19,20,21,25,26,28,30,31,32,33,34,38,39,41,42,43,44,45,46,47,48,49,50,51,52},{9,10,11,12,13,15,16,17,18,19,20,21,32,33,34,35},{2,4,5,6,7,9,24,25,59,63,68,69,70,71},{1,6,7,9,10,11,13,14,17}][i]
   if i==7:
    # The imported suspension, fixed rear axle, old filler and moulded
    # exhaust stubs now have independent replacements in the running gear.
    unwanted|={2,3,4,15,18,19,20,21,22,23}
   if i==2:
    # Discard all 30 legacy cylindrical lamp backs with the old lenses.
    unwanted|={8,11,12,13,15,19,21,24,25,27,28,29,30,33,34,40,41,42,43,44,46,47,48,49,50,51,53,56,57,59}
   if i==6:
    # Companion arches / V, spears, central ornament, old mirror, static lid
    # returns. These parts now use free-standing trim and fitted glass.
    unwanted|={11,12,13,14,15,16,22,38,43,44,45,46,47,48,52,53,61,62,64,65,72}
   keep=np.ones(len(f),bool)
   for k,J,_ in chunks(v,f):
    if k in unwanted:keep[J]=False
   if i==5:
    # New reflector dishes need space behind the lens. Preserve the shoulder
    # around each aperture where it meets the painted face.
    x,y,z=v.T;u,q=uv.T
    active=(u<.31)&(q>.393)&(q<.63)&(z>1.427)&(abs(x)>.39)&(y>.535)
    z[active]-=.067
   if i==0:
    # Square outlet and silencer will be replaced along with the rear wings
    x,y,z=v[f].mean(1).T
    keep&=~(((np.abs(uv[f].mean(1)*1024-[286,536])<2).all(1))|((z< -1.821)&(y<.5)))
   if i==6:
    x,y,z=v[f].mean(1).T
    u,q=uv[f].mean(1).T
    # Clear the original inboard suspension boxes and reshape the well
    # to the tyre at full outer and inner lock. The exposed arch retains
    # the tangent at its crown, including the fender emblem.
    left,up,fore=v.T
    inner=(np.abs(left)>.574)&(np.abs(left)<.655)&(fore>1.196)&(fore<2.06)&(up<.77)
    left[inner]*=.633
    side=(np.abs(left)>.85)&(up<.778)&(fore>1.19)&(fore<2.075)
    radial=np.hypot(fore-1.634,up-.379)
    ease=np.clip((.43-radial)/.065,0,1)*side
    fore+=.071*(fore-1.634)*ease
    up+=.059*np.clip(up-.379,0,None)*ease
    # Replace the thin, protruding lower apron with the continuous return.
    keep&=~((z>2.061)&(y<.382)&(u<.134))
    # UV island for the painted-in triangular repeaters.
    keep&=~((np.abs(x)>.953)&(z>1.624)&(z<1.91)&(u>.42)&(u<.472)&(q>.746)&(q<.795))
    # Remove the lip rail alone. The grille surround shares its edge with
    # the painted hood and remains part of the main body.
    keep&=~((z>2.17)&(q>.577)&(q<.615)&(u>.232)&(u<.519)&(y>.547)&(y<.621))
    # The single-piece lower bumper is replaced with a swept, moving blade.
    keep&=~((z>1.97)&(q>.619)&(q<.703)&(u>.183)&(y<.554))
   f=f[keep]
  steps=2 if body or w else 1
  if len(f)>10000:steps-=1
  if quality<4096 and w:steps=1
  for j in range(steps):v,n,uv,f=smooth(v,n,uv,f,.86 if w else .72)
  if False:result+=grin(i,v,n,f)
  if w:
   low,high=wheelBounds
   center=(low+high)/2
   center[1]=(high[1]-low[1])*.5015
   v=(v-(v.min(0)+v.max(0))*.5)*(high-low)/np.ptp(v,0)+center
   result+=rubber(i,w,v)
  result.append((m,w,v,n,uv,f))
 return result
