"""A symmetric deformation field shared by both reference cameras.
All dimensions fitted in object space, before glTF's 180 degree heading change.
Tyres stay circular, with an independent width and radial scale for each axle.
"""
import numpy as np
from pathlib import Path
import json
from shape import lengths
from scipy.special import expit
def bases(i):
 # cx, cy, cz, then standard deviations in metres and displacement priors by axis.
 # Soft basis functions provide continuous first derivatives. Mirrored at the midline.
 L=lengths[i]/2
 h=[1.104,1.69,1.39,1.315,1.524,1.419,1.594,1.35][i]
 f=[1.28,1.19,1.22,1.31,1.352,1.303,1.503,1.415][i]
 t=[1.5,1.23,1.32,1.43,1.425,1.27,1.49,1.451][i]
 a=[
 (.66,.55,0,1.02,1.02,3.41,.046,.031,.011), # overall stance
 (.98,.42,0,.45,.39,.886,.031,.036,.021), # sill
 (.95,.511,f,.43,.63,.552,.042,.041,.051), # front arch
 (.947,.526,-t,.442,.664,.58,.04,.044,.056), # rear arch
 (1.,.52,L-.225,.28,.495,.394,.051,.061,.049), # outside corner
 (1.,.627,-L+.221,.331,.454,.414,.039,.049,.043), 
 (.54,.216,L-.066,.785,.286,.374,.03,.045,.046),
 (.411,.591,L-.015,.593,.29,.401,.024,.058,.043), # face
 (.75,.864,L-.494,.387,.323,.435,.036,.045,.04), # top of fender
 (.184,.882,L-.761,.684,.437,.591,.028,.047,.031), # bonnet
 (.771,.912,.435,.657,.363,.64,.033,.047,.037), # cowl
 (.33,h-.067,.135,.83,.438,1.11,.047,.076,.044), # cabin
 (.811,h-.16,.457,.315,.39,.617,.044,.044,.047), # window rake
 (.694,h-.213,-.735,.425,.485,.557,.04,.049,.044), # sail
 (.682,1.09,-L+.419,.56,.352,.622,.046,.046,.048), # boot line
 (.518,.321,-L+.116,.804,.292,.392,.035,.042,.04)]
 if i in (0,1,2,4,7):
  y=[1.463,2.121,2.507,0,1.355,0,0,1.987][i]
  a.extend([
   (.542,y,-L+.43,.897,.648,.694,.064,.075,.062),
   (1.12,y,-L+.437,.28,.476,.437,.053,.05,.046)])
 if i==3:a.append((.331,1.519,1.62,.532,.447,.72,.053,.04,.079))
 if i==6:a.append((.835,.871,2.108,.304,.311,.463,.026,.024,.052))
 return np.array(a,float)
def nvar(i):return len(bases(i))*3+8
def linear(i,v,w,centres):
 # Features for the body reduce to small translations and a global linear scale in the
 # wheel plane for the rotating pieces. No rotation or elliptical tyre distortion.
 c=bases(i)
 a=np.zeros((len(v),3,nvar(i)),'f')
 mask=(w==0)|(w>4)
 P=v[mask];sx=P[:,0]
 if len(P):
  p=np.stack([np.abs(sx),P[:,1],P[:,2]],1)
  # Mirror image term makes derivatives smooth on X=0.
  x2=(p[:,0,None]+c[None,:,0])**2/(2*c[None,:,3]**2)
  mid=(p[:,0,None]-c[None,:,0])**2/(2*c[None,:,3]**2)
  E=np.exp(-.5*(((p[:,1,None]-c[None,:,1])/c[None,:,4])**2+((p[:,2,None]-c[None,:,2])/c[None,:,5])**2))
  P0=np.exp(-mid);P1=np.exp(-x2)
  a[mask,0,:len(c)]=((P0-P1)*E)*np.sign(sx[:,None])*c[None,:,6]
  for d in (1,2):
   G=(P0+P1)/(1+np.exp(-1.52*(c[None,:,0]/c[None,:,3])**2))
   a[mask,d,len(c)*d:len(c)*(d+1)]=G*E*c[None,:,6+d]
 for j in range(1,5):
  mask=(w==j)
  if not mask.any():continue
  k=3*len(c)+(j%2)*4
  core=np.array(centres[int(j)])
  rad=core[1]
  a[mask,0,k]=np.sign(core[0])*.038
  a[mask,0,k+1]=(v[mask,0]-core[0])*.053
  a[mask,1,k+2]=v[mask,1]*.068
  a[mask,2,k+2]=(v[mask,2]-core[2])*.068
  a[mask,2,k+3]=.048
 return a
def move(i,v,w,centres,ctrl,eps=0):
 if not len(v):return v
 n=12000
 dest=np.empty_like(v,dtype=np.float64)
 for j in range(0,len(v),n):
  pts=v[j:j+n]
  a=linear(i,pts,w[j:j+n],centres)
  dest[j:j+n]=pts+np.einsum('ijk,k->ij',a,ctrl,optimize=False)
 if i==4:
  # Keep #95's body, ink and hardware together with circular tyres.
  from mcqueen_form import sweep
  mask=(w==0)&(dest[:,2]<-1.458)
  dest[mask]=sweep(dest[mask])
 if i==7:
  from stock_well import pocket
  mask=(w==0)&(dest[:,2]>.738)&(dest[:,2]<1.896)
  dest[mask]=pocket(dest[mask])
 if i==6:
  # Give the front tyre a pocket above the shoulder under combined bump
  # and heave. Use the same smooth displacement on the body, trim and
  # secondary livery. Tangent-plane normals are updated in use().
  mask=((w==0)|(w==9))&(dest[:,2]>1.11)&(dest[:,2]<2.19)
  from hudson_well import flare
  dest[mask]=flare(dest[mask])
 return dest
def use(b):
 path=Path(f'align/match{b.i}.json')
 if not path.exists():return
 params=np.array(json.loads(path.read_text())['ctrl'])
 i=b.i
 hubs=b.hubs.copy()
 # Move every layer together, including inset lettering, trim and accessory pivots.
 def points(P,w=0):
  return move(i,P,np.full(len(P),w),hubs,params)
 def one(p,w=0):return points(np.array(p)[None],w)[0]
 for key in b.hubs:
  b.hubs[key]=one(b.hubs[key],key)
 for key in getattr(b,'pivots',{}):
  if key.startswith("Upright"):b.pivots[key]=b.hubs[['UprightRR','UprightFR','UprightRL','UprightFL'].index(key)+1]
  elif i==6 and key.startswith("Red"):b.pivots[key]=b.hubs[['RedRR','RedFR','RedRL','RedFL'].index(key)+1]
  else:b.pivots[key]=one(b.pivots[key])
 for tag,items in b.extra.items():
  if tag=='gaze':continue
  for q in items:
   p=np.array(q[:3]);p1=one(p)
   q[:3]=p1.tolist()
   if tag not in ('neon','markers'):
    d=one(p+.001*np.array(q[3:6]))-p1
    q[3:6]=(d/np.maximum(1e-8,np.linalg.norm(d))).tolist()
 P=np.vstack([e[2] for e in b.geo])
 N=np.vstack([e[3] for e in b.geo])
 W=np.concatenate([np.full(len(e[2]),e[1],'i') for e in b.geo])
 for key,hub in getattr(b,'uprights',{}).items():W[W==key]=hub
 if i==6:W[(W>4)&(W<=8)]-=4
 mapped=move(i,P,W,hubs,params)
 # Transform normals by the inverse-transpose Jacobian. Reuse the Jacobian for
 # the eyelid/cheek morphs in the exporter.
 tri=np.stack([(move(i,P+step,W,hubs,params)-mapped)*1000. for step in np.eye(3)*.001],axis=2)
 inv=np.linalg.inv(tri)
 normal=np.einsum('nja,nj->na',inv,N)
 normal/=np.maximum(1e-6,np.linalg.norm(normal,axis=1,keepdims=True))
 start=0;history={}
 for k,(label,w,v,n,uv,f) in enumerate(b.geo):
  z=slice(start,start+len(v));vv=mapped[z]
  b.geo[k]=(label,w,vv,normal[z],uv,f)
  history[id(vv)]=(v,tri[z])
  start+=len(v)
 if i==7:
  # The coarse underlying paint triangles move as planes, while the very
  # fine type has many more samples. Fit to the actual final paint after
  # both have passed through the arch cage. These patches never animate.
  from stock_well import settle
  settle(b)
 b.field=history
def shaped(fn,b,l,v):
 if hasattr(b,'field'):
  v0,d=b.field[id(v)]
  return np.einsum('vnm,tvm->tvn',d,fn(b,l,v0)).astype('f')
 return fn(b,l,v)


def normal_keys(b,v,N):
 vert,d=b.field[id(v)] if hasattr(b,'field') else (v,None)
 blink=b.blink.get(id(vert))
 levels=3 if b.i==1 else 2
 if blink and blink[1] is not None:
  after=blink[1][None]
  if d is not None:
   after=np.einsum('vab,tva->tvb',np.linalg.inv(d),after)
  delta=np.zeros((levels+1,len(N),3),'f')
  delta[-1]=after[0]/np.maximum(1e-6,np.linalg.norm(after[0],axis=1,keepdims=True))-N
  return delta
 if id(vert) not in getattr(b,'mouth',{}):return None
 after=b.mouth[id(vert)][1]
 if d is not None:
  after=np.einsum('vab,tva->tvb',np.linalg.inv(d),after)
 after=after/np.maximum(np.linalg.norm(after,axis=2,keepdims=True),1.e-6)
 delta=after-N
 delta[np.abs(delta)<.0001]=0.
 return np.concatenate([delta,np.zeros_like(delta[:1])]).astype('f')
