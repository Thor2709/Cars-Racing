"""Final game path. Width, steering curvature, kerb stations, crossfall and a minimum-curvature driving line."""
import numpy as np, json
from centre import fair,arclength,along,normalize,pathline
from scipy.interpolate import CubicSpline
from scipy import sparse
from scipy.sparse.linalg import factorized
from math import comb
K={-1:[(376,454,1.9),(539,597,.69),(668,711,1.96),(745,860,.995),(1199,1241,.94),(1448.92,1471.26,.898),
       (1746.95,1806.04,1.974),(1836.52,1881.82,.975),(2025,2193,2.08),(2279,2315,1.0),(2428,2516,1.04),
       (2727,2754,.94),(2951,2994,1.12),(3082,3159,1.12),(3399,3427,.95),(3499,3584,1.98)],
 1:[(288,333,1.54),(504,532,.85),(607,641,1.05),(840,922,1.98),(1320,1349,.81),
    (1646.12,1698.27,.678),(1963.21,1987.09,1.778),(2191.24,2219.66,.836),(2524,2598,2.02),(3024,3054,1.31),
    (3156,3242,2.03),(3470,3500,.88),(3730,3788,.99)]}
turns=[(301,'Tarzanbocht'),(648,'Gerlachbocht'),(792,'Hugenholtzbocht'),(990,'Hunserug'),(1196,'Slotemakerbocht'),(1385,'Scheivlak approach'),(1654,'Scheivlak'),(1965,'Mastersbocht'),(2206,'Turn 9'),(2448,'Turn 10'),(3038,'Hans Ernst'),(3108,'Hans Ernst exit'),(3461,'Turn 13'),(3755,'Arie Luyendykbocht')]
def smooth(x):return x*x*(3-2*x)
def ramp(x,a,b):return smooth(np.clip((x-a)/(b-a),0,1))
def direction(p):return normalize(np.roll(p,-1,0)-np.roll(p,1,0))
def kappa(p):
 direct=direction(p)
 normal=direct[:,::-1]*[-1,1]
 dp=(np.roll(p,-1,0)-np.roll(p,1,0))
 return (((np.roll(direct,-1,0)-np.roll(direct,1,0))*normal).sum(1)/np.linalg.norm(dp,axis=1))
def line(pos,half):
 # Bounded convex minimum-curvature path. Penalize steering oscillation, not progress.
 q=pos[::4];n=len(q);right=direction(q)[:,::-1]*[-1,1]
 step=arclength(q)[-1]/n
 R=sparse.eye(n,format="csc")
 S=R[np.roll(np.arange(n),1)]
 A=(R-S)/step
 # Small-offset curvature variation d(k) = d²x/ds² + k²x in the track frame.
 K=along(kappa(q),1.4)
 B=(S+S.T-2*R)/step**2+sparse.diags(K*K)
 G=A.T@A
 J=(B.T@B)+.000286*G+R*.000000034
 target=-B.T@K
 penalty=.000011
 solve=factorized((J+R*penalty).tocsc())
 z=np.zeros(n);v=z.copy()
 limit=half[::4]-1.58
 for _ in range(570):
  h=solve(target+penalty*(z-v))
  z=np.clip(h+v,-limit,limit)
  v+=h-z
 center=along(np.interp(np.arange(len(pos)),np.arange(n)*4,z,period=n*4),5.6)
 right=direction(pos)[:,::-1]*[-1,1]
 return center,along(kappa(pos+right*center[:,None]),5.6)
def make(out=None):
 source=np.load('cache/cross.npz')
 p=source['p'];r=source['r'];a=source['half'];cf=source['cf'];L=float(source['arc'])
 s=np.arange(len(p))*L/len(p)
 # Use the long left rail to keep the pit-merge taper out of the centreline.
 d=normalize(p[320]-p[0]);normal=d[::-1]*[-1,1]
 dev=(p-p[0])@normal
 straight=np.maximum(1-ramp(s,233,248),ramp(s,L-385,L-348))
 bend=1-ramp(abs(s-3040),27,56)
 # Filter long sweeps more than tight corners.
 P=fair(p,15.3)
 q=ramp(abs(along(source['k'],8)),.01,.027)
 q=np.maximum(q,bend)
 P=P*(1-q[:,None])+fair(p,8.8)*q[:,None]
 P-=np.outer(straight*((P-p[0])@normal+.018),normal)
 # Preserve the exact height reference after lateral alignment.
 delta=((P-p)*r).sum(1)
 half=along(a+delta*straight,4.1)
 q0=delta/a;q1=half/a
 cf2=np.stack([sum(comb(m,j)*cf[:,m]*q0**(m-j)*q1**j for m in range(j,5)) for j in range(5)],1)
 # The highest transverse terms at the tunnel edge are masked by a parapet.
 # Interpolate those coefficients across the narrow gap while retaining surveyed centre height.
 mask=(s>3957)&(s<3984)
 for j in range(1,5):cf2[mask,j]=np.interp(s[mask],s[~mask],cf2[~mask,j])
 cf2=fair(cf2,5.9)
 C=arclength(P)
 old=L;L=C[-1]
 z=np.c_[P,cf2,half]
 ar=np.arange(4096)*L/4096
 fit=CubicSpline(C,np.vstack([z,z[0]]),bc_type='periodic')(ar)
 P=fit[:,:2];cf=fit[:,2:7];half=fit[:,7];k=along(kappa(P),2.)
 B=cf[:,1]/half
 ideal,ika=line(P,half)
 kside={}
 for sign in [-1,1]:
  code=np.zeros(len(P))
  for start,end,width in K[sign]:
   signal=width*np.minimum(ramp(ar,start,start+3.1),1-ramp(ar,end-3.1,end))
   # Measured starts and terminals can be substantially shorter than
   # the generic bevel in the oldest road fit.
   tapers={1448.92:(1.12,.94),1646.12:(1.47,1.66),1746.95:(4.62,4.14),
           1836.52:(1.05,1.51),1963.21:(3.89,4.46),2191.24:(.92,.86)}
   if start in tapers:
    enter,leave=tapers[start]
    signal=width*ramp(ar,start,start+enter)*ramp(ar,end,end-leave)
   code=np.maximum(code,signal)
  kside[sign]=code
 # x east, z south, height, bank at centre, curvature, half-width, quadratic/cubic/quartic,
 # left/right kerbs, optimum lane and its curvature.
 data=np.c_[P,cf[:,0],B,k,half,cf[:,2:],kside[-1],kside[1],ideal,ika].round(6)
 R=direction(P)[:,::-1]*[-1,1]
 lap3=arclength(data[:,:3])[-1]
 print('Length pre/post alignment/3D',old,L,lap3,'width',np.percentile(2*half,[0,50,100]))
 print('centreline movement',np.percentile(abs(delta),[50,95,99,100]))
 for t,(s0,label) in enumerate(turns):
  where=np.abs(ar-s0)<(40 if t in [10,11] else 65)
  id=np.flatnonzero(where)[np.argmax(abs(k[where]))]
  print('%2d s %4d x %4d z %4d, curve %.4f ideal %.4f, lane %.1f in ±%.1f'%(t+1,round(ar[id]),*np.rint(P[id]),k[id],ika[id],ideal[id],half[id]))
 assert np.isfinite(data).all()
 desc=dict(L=round(L,6),road=data.tolist(),turns=turns,control=round(float(source['finish']),3),official=4259,spatial=round(lap3,5))
 if out:json.dump(desc,open(out,'w'),separators=(',',':'))
 np.savez('cache/game.npz',road=data,r=R,s=ar,L=L)
 return desc
if __name__=='__main__':make("../build/circuit.json")
