from forms import *
from panels import *
import json
layouts=json.loads((root/'uv.json').read_text())
def prepare(b):
 def art(name,xyz,forward=None):
  x,y,w,h=layouts[name]
  n,m=xyz.shape[:2];u,v=uvgrid(m-1,n-1)
  dv,du=np.gradient(xyz,axis=(0,1))
  normal=np.cross(du,dv)
  if forward is None:forward=normal
  if np.sum(dot(normal,forward))>0:u=1-u
  if b.part in ('Shell','Fittings') and name in ('crest','script','lettering','mBadge','mark'):
   from enamel import fit
   fit(b,name,xyz[::-1,::-1]if u[0,0]>.5 else xyz[::-1],(x,y,w,h))
   return
  uv=P(x+u*w,y+(1-v)*h)/4096.
  b.sheet('Art',xyz,forward,uv=uv)
 def badge(name,origin,u,v):
  t,f=uvgrid(2,2);n=unit(np.cross(np.asarray(u),v))
  if name=='hub':n=np.array([0.,0.,np.sign(origin[2])])
  p=origin+np.asarray(u)*(t-.5)[...,None]+np.asarray(v)*(f-.5)[...,None]
  art(name,p,n)
 b.art=art;b.badge=badge
def plate(b,front,y,depth,w=485):
 field=cap(b,front);h=w/4.82
 field.plaque('Gloss',rect(0,y,w+18,h+18,9),depth,0,2.5,'Gloss',4)
 field.art('front' if front else 'back',0,y,w,h,depth+2.5,22)
 for s in (-1,1):
  c=field.pts(P(w*.464*s,y),depth+4)
  b.ball('Steel',c,[2.6,8,8],8,4)
def crest(b,x,size):
 # Physical crest size. The central square occupies 1034px of 1600.
 m=hood(b);w=size*1600/1034.
 u,v=uvgrid(14,12)
 z=(.5-u)*w;X=x+(v-.5)*size
 P0=b.top(X,z/b.half(X),2.5)
 b.art('crest',P0,[0,1,0])

