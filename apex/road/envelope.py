"""Final fitting pass on the authoring mesh, before positions are packed.
Measure the wheelbase and shell independently. Anchor a smooth correction to
each bumper and a separate one to each outside shoulder. Never stretch tyre
geometry or change axle centres to fit the body. Distances here are mm.
"""
from forms import *
def calibrate(b,parts):
 main={'Shell','PodL','PodR'}
 points=np.vstack([v for name,m,v,n,uv,f in parts if name in main])
 lo=points.min(0);hi=points.max(0)
 error=[lo[0],hi[0]-b.L,hi[1]-b.H,lo[2]+b.W*.5,hi[2]-b.W*.5]
 if np.max(np.abs(error))>96:raise ValueError((b.slot,'Revisit the profile',error))
 # The blend is confined to the overhangs, roof and outermost skin.
 limits=[b.fa-b.rad[0]-47,b.ra+b.rad[1]+47]
 def offset(p):
  x,h,z=p.T
  r=soften((limits[0]-x)/(limits[0]-lo[0]))
  q=soften((x-limits[1])/(hi[0]-limits[1]))
  ax=lo[0]*r+(hi[0]-b.L)*q
  ay=(hi[1]-b.H)*soften((h-848)/(hi[1]-848))
  az=(hi[2]-b.W*.5)*soften((z-517.)/(hi[2]-517.))+(lo[2]+b.W*.5)*soften((517.+z)/(517.+lo[2]))
  return P(ax,ay,az)
 for k,group in enumerate(parts):
  name,mat,v,n,uv,f=group
  if name not in main|{'Mirrors','Aerial','Fittings'}:continue
  orig=offset(v)
  # Analytic fields are separable. Estimate their diagonal Jacobian
  # over a tenth of a millimetre and carry the normals through it.
  scale=1.-(offset(v+.05)-offset(v-.05))*10.
  if np.min(scale)<.53:raise ValueError('Local deformation larger than intended')
  parts[k]=(name,mat,v-orig,unit(n/scale),uv,f)
 if hasattr(b,'rig'):
  for field in ['lamps','stops','jets']:
   for light in b.rig[field]:
    pt=np.array(light[:3])[::-1]*1000.+b.origins['Shell']
    light[:3]=(np.asarray(light[:3])-offset(pt[None,:])[0,::-1]*.001).tolist()
  if hasattr(b,'fittings'):
   b.fittings={tag:np.round(pt-offset(pt[None,:])[0],3).tolist()for tag,pt in b.fittings.items()}
  b.before_mm=np.round(error,3).tolist()

