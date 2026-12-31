"""Two sculpt blendshapes and per-car gaze space."""
from face import *
def shapes(b,m,v):
 out=base_shape(b,m,v)
 blink=b.blink.get(id(v))
 return np.concatenate([out,(blink[0] if blink else np.zeros_like(v))[None]],axis=0)
def base_shape(b,m,v):
 i=b.i
 x,y,z=v.T
 out=np.zeros((3 if i==1 else 2,len(v),3),'f')
 if i==1 and id(v) in getattr(b,'voice',{}):
  out[2]=b.voice[id(v)]
  return out
 if hasattr(b,'mouth'):
  if id(v) in b.mouth:return b.mouth[id(v)][0].astype('f')
  if m not in ('Lid edge','Eyelid','Brow underside','Brow bead'):return out
 if m in ('Lid edge','Eyelid','Brow underside','Brow bead'):
  # Slide the eyelid along the original glass rake. Top seam stays fixed.
  y0=edge(i,x)
  falloff=np.clip(1-(y-y0)/[.123,.211,.246,.264,.146,.111,.106,.166][i],0,1)
  taper=np.clip(1-(x/[.63,.74,.65,.86,.75,.69,.737,.69][i])**6,0,1)
  close=[.033,.059,.041,.048,.063,.069,.041,.055][i]
  opened=[.047,.029,.056,.057,.033,.018,.038,.053][i]
  rake=[1.66,.463,1.45,.646,.904,1.16,.668,.857][i]
  impact=falloff*taper
  for j,k in enumerate([-close*(1.04-abs(x)*1.13),opened*(1.-.52*x)]):
   if i==4:k=k-(.044*x if j==0 else -.006*x)
   out[j,:,1]=k*impact
   out[j,:,2]=-(rake+.1*np.abs(x))*k*impact+.001*impact
 elif i!=6 and (m==b.prime[0] or m in ('Carbon twill','Throat','Gum','Dentin','Ivory','Bounce')):
  a,H,T,h,curl,bias,teeth,ew=specs[i]
  t=x/a;q=np.maximum(0,1-t*t)
  center=T+curl*t*t+bias*t-h*.5*q**.77
  narrow=np.clip((1.376-abs(t))/.334,0,1)
  near=np.clip((z-[2.,1.68,1.93,2.045,2.04,1.72,0,2.02][i])/.146,0,1)
  clip=np.clip((.205-abs(y-H))/.111,0,1)*narrow*near
  if i in [3,5,7]:clip*=np.clip((H+.176-y)/.099,0,1)
  clip=clip*clip*(3-2*clip)
  focus=-.053*(t**2-.16)+.017*t-.123*(y-center)
  grin=.059*(t*t-.113)+(.26 if i!=4 else .66)*(y-center)*q-.006*t
  if i==7:
   # Offset smile from frame 01267 without pulling the stationary slit
   # open in the banked frontal pose. Translate each lip in opposite ways.
   grin=(-.074*t+.049*t*t+.057*np.tanh((y-center)*122)*(1-.91*t)*q**.69)*np.clip((.114-abs(y-center))/.065,0.,1.)
  for j,k in enumerate([focus,grin]):
   offset=clip*k*(.54 if i==7 else .8 if i in (0,3,5) else 1)
   out[j,:,1]=offset
   out[j,:,0]=clip*x*([-.059,.069][j] if i!=4 else [-.06,.255][j])
   # Follow the curvature of each front bumper instead of moving into the unaltered body
   out[j,:,2]=offset*[.24,.08,.118,.577,.067,.63,.0,.825][i]
 out[np.abs(out)<.00002]=0
 return out
