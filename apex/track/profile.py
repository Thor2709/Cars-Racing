"""Fit the racing surface and crossfall from local class 2 AHN6 returns.
Coordinates in RD New minus (97000,490200) with northing inverted for WebGL.
"""
from centre import *
import scipy.ndimage as ndi
def extra_ground():
 # A return strip in the infield was clipped by the earlier hand traced corridor.
 # Pull full returns from the source tile for the complete Hans Ernst chicane.
 import laspy
 dest='cache/hans.npy'
 if Path(dest).exists():return np.load(dest)
 sel=laspy.DecompressionSelection.base().decompress_z().decompress_classification()
 v=[]
 with laspy.open('../../Zandvoort/AHN6_2026_C_97000_489000.LAZ',decompression_selection=sel) as f:
  for part in f.chunk_iterator(950000):
   x=np.asarray(part.x)-97000;z=490200-np.asarray(part.y)
   m=(x>440)&(x<605)&(z>973)&(z<1080)&(part.classification==2)
   v.append(np.c_[x[m],z[m],np.asarray(part.z)[m]].astype('f'))
 ret=np.vstack(v);np.save(dest,ret);return ret
def circuit_cloud(cl=2):
 with open('../../Zandvoort/Circuit.ply','rb') as f:
  while f.readline().strip()!=b'end_header':pass
  a=np.fromfile(f,dtype='3f4,4u1')
 x=a['f0'];x[:,1]=1600-x[:,1]
 # At the tunnel the road is a classified bridge deck, not the lower class-2 apron.
 c=a['f1'][:,3]
 tunnel=((x[:,0]-297)**2+(x[:,1]-1060)**2<30**2)
 use=((c==cl)&~(tunnel&(x[:,2]<4.)))|((c==26)&tunnel&(x[:,2]>4.5)&(x[:,2]<7.1))
 use&=~((x[:,0]>440)&(x[:,0]<605)&(x[:,1]>973)&(x[:,1]<1080))
 return np.vstack([x[use],extra_ground()])
def plane(tree,v,p,nb=28):
 # Local least squares, rebased coordinates. A Huber second pass protects against
 # class-2 returns on the paint/kerbs and spreads between flight strips.
 ids=p.shape[:-1]
 q=p.reshape(-1,2)
 result=np.zeros((len(q),4),dtype='f')
 for j in range(0,len(q),12288):
  t=q[j:j+12288]
  d,i=tree.query(t,nb,workers=3)
  pts=v[i].astype('d')
  X=pts[:,:,:2]-t[:,None,:]
  y=pts[:,:,2]
  X=np.dstack((np.ones_like(y),X))
  weight=1./(1+(d/.51)**2)
  reg=np.diag([0,1e-5,1e-5])
  def fit(w):
   h=np.transpose(w[:,:,None]*X,(0,2,1))
   return np.linalg.solve(h@X+reg,h@y[:,:,None])
  c=fit(weight)
  dy=(X@c)[:,:,0]-y
  c=fit(weight/np.sqrt(1.+(dy/.041)**2))
  result[j:j+len(t),:3]=c[:,:,0]
  result[j:j+len(t),3]=d[:,0]
 return result.reshape(*ids,4)
def fit_terrain():
 data=np.load('cache/centre.npz')
 p,half,L=data['p'],data['half'],float(data['arc'])
 segs=8192;delta=L/segs
 p,r=pathline(p,np.arange(segs)/segs)
 v=circuit_cloud()
 print('cloud',len(v),flush=True)
 tree=cKDTree(v[:,:2])
 u=np.linspace(-1,1,41)
 q=p[:,None]+r[:,None]*u[None,:,None]*(half[:,None,None]-.246)
 raw=plane(tree,v,q)
 np.save('cache/raw.npy',raw)
 return raw
def model(raw):
 data=np.load('cache/centre.npz')
 p,half,L=data['p'],data['half'],float(data['arc'])
 n=len(p)
 p,r=pathline(p,np.arange(n)/n)
 u=np.linspace(-1,1,41)
 y=raw[:,:,0].astype('d')
 gap=raw[:,:,3]>.87
 if gap.any():
  y[gap]=y[tuple(ndi.distance_transform_edt(gap,return_distances=False,return_indices=True))][gap]
 print("coverage % within 0.2/0.4/0.8 m",np.round([np.mean(raw[:,:,3]<r)*100 for r in [.2,.4,.8]],3),'worst',raw[:,:,3].max())
 # The kerbside concrete parapet is also classified as part of the bridge.
 # Flag discontinuities over 10 cm in excess of the local crossfall before fitting.
 parapet=np.zeros_like(y,dtype=bool)
 for i in range(2,41):
  test=(np.arange(n)*L/n>3953)&(np.arange(n)*L/n<3988)
  term=2*y[:,i-1]-y[:,i-2]
  parapet[:,i]=test&((np.abs(y[:,i]-term)>.084)|parapet[:,i-1])
  y[parapet[:,i],i]=term[parapet[:,i]]
 smooth=ndi.median_filter(y,(5,1),mode='wrap')
 h=fair(smooth,3.406)
 # Fit a quartic vertical profile to every section, rejecting spurious jumps
 # from the slab edges. q=0 on centreline and +1 at the right edge.
 weights=np.ones_like(y);A=np.stack([u**k for k in range(5)],1)
 # The measured gradient at the last few road-side samples constrains
 # polynomial extrapolation through the outer quarter metre.
 A1=np.array([[0,1,-2,3,-4],[0,1,2,3,4]],dtype='d')
 m=np.column_stack([(h[:,4]-h[:,0])/.2,(h[:,-1]-h[:,-5])/.2])
 m=np.clip(m,-.348*(half[:,None]-.246),.348*(half[:,None]-.246))
 deriv=.16*A1.T@A1
 for _ in range(5):
  t=(weights[:,None,:]*A.T[None])
  coef=np.linalg.solve(t@A+deriv,t@h[:,:,None]+.16*(m@A1)[:,:,None])[:,:,0]
  residual=h-coef@A.T
  weights=1/np.sqrt(1+(residual/.021)**2)
 cf=fair(coef,4.6)
 cf*=(half[:,None]/(half[:,None]-.246))**np.arange(5)
 # Softly limit overshoot at the surveyed, steeply banked outer edge.
 b=(cf@A1.T)/half[:,None]
 adjust=(np.clip(b,-.35,.35)-b)*half[:,None]
 a0=(adjust[:,1]+adjust[:,0])*.25;b0=(adjust[:,1]-adjust[:,0])*.25
 cf[:,1]-=a0;cf[:,3]+=a0;cf[:,2]-=b0;cf[:,4]+=b0
 z=cf[:,0]
 g=np.gradient(np.vstack([np.c_[p,z]]),axis=0)
 seg=np.c_[p,z]
 incline=np.roll(z,-1)-z
 print('invalid bridge edge samples masked',int(parapet.sum()),'of',y.size)
 print('plan and 3D centreline',L,arclength(seg)[-1],'NAP range',z.min(),z.max(),'climb m',incline.clip(0).sum())
 q=np.arange(-10,11)/10
 bank=cf[:,1:]@np.stack([q**j*(j+1) for j in range(4)])/half[:,None]
 print('bank center',bank[:,10].min(),bank[:,10].max(),'edge',np.min(bank),np.max(bank))
 rgt=normalize(np.roll(p,-1,0)-np.roll(p,1,0))
 k=((np.roll(rgt,-1,0)-np.roll(rgt,1,0))*r).sum(1)*n/(2*L)
 print('curvature',k.min(),k.max())
 # Compare against the same class-2 survey before smoothing.
 dev=y-(cf@np.stack([(u**j) for j in range(5)])) 
 real=u*(1-.246/half[:,None])
 dev=y-np.sum([cf[:,j:j+1]*real**j for j in range(5)],axis=0)
 print("surface model residual median/95/99/max, cm",np.percentile(abs(dev)*100,[50,95,99,100]))
 for j in np.argsort(np.max(abs(dev),axis=1))[-5:]:print("outlier",j,(j*L/n).round(1) if isinstance(j,float) else round(j*L/n,1),round(abs(dev[j]).max(),3), np.round(bank[j,[0,10,20]],2))
 for i0 in range(0,n,512):
  k1=k[i0:i0+512]
  j=np.argmax(abs(k1))+i0
  print(f's {j*L/n:6.1f} x {p[j,0]:4.0f} z {p[j,1]:4.0f} y {z[j]:5.2f} radius {1/k[j]:6.1f}m width {2*half[j]:4.1f}m bank',np.round(bank[j,[0,5,10,15,20]],3))
 np.savez('cache/cross.npz',cf=cf,bank=bank,k=k,error=dev,p=p,r=r,half=half,arc=L,finish=data['finish'])
if __name__=='__main__':
 raw=np.load('cache/raw.npy') if Path('cache/raw.npy').exists() and not __import__('sys').argv[1:] else fit_terrain()
 model(raw)

