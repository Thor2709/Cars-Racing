"""Raised enamel crests, boot lettering and side plinths from our atlas.

No font or bitmap is loaded per frame. The same alpha contours drive the
coloured inlays and the physically stamped metal. Coordinates below are mm.
"""
from forms import *
import cv2,shapely
from scipy.interpolate import RectBivariateSpline
from functools import lru_cache

@lru_cache(maxsize=3)
def sheet(slot):
 img=cv2.imread(str(root/'textures'/f'{slot}.png'),cv2.IMREAD_UNCHANGED)
 assert img.shape==(4096,4096,4)
 return img[:,:,3].copy()

def trim(b,tag,surface,rect):
 # Surface samples are in atlas order, right and down. Size each mark at
 # its visible bounds, ignoring the transparent border around the drawing.
 i=b.slot
 if getattr(b,'db5press',False) and tag=='mark':return 93.,10.25,1.48,'Bright'
 if getattr(b,'nose540',False) and tag=='mark':return 161.,16.1,1.58,'Bright'
 if getattr(b,'am6',False):
  if tag=='crest':
   return (176. if surface[...,0].mean()<b.axis else 135.),None,2.36,'Bright'
  if tag=='lettering':return 376.,21.2,3.0,'Bright'
 if getattr(b,'vh43',False):
  if tag=='script':return 109.,20.8,2.9,'Bright'
  if tag=='crest':
   return (121.7 if surface[...,0].mean()<b.axis else 122.),None,2.76,'Bright'
 if i==16:
  if tag=='crest':
   diameter=144. if surface[...,0].mean()<b.axis else 104.
   if getattr(b,"vf_redline",False):diameter=124. if surface[...,0].mean()<b.axis else 87.
   return diameter,diameter,4.,'Bright'
  return {'mBadge':(94.,28.,3.1,'Bright'),'script':(147.,34.,3.1,'Bright'),'mark':(86.,17.,2.4,'Bright')}[tag]
 if i==15:
  return {'mBadge':(43.,24.,2.7,'Bright'),'script':(123.,24.,3.,'Bright'),'lettering':(158.,19.,2.7,'Bright'),'mark':(71.,13.,2.1,'Bright')}[tag]
 if tag=='crest':
  front=surface[...,0].mean()<b.axis
  if i==14:return (82.,82.,4.,'Bright') if front else (78.,78.,4.,'Bright')
  if i<=9:return 51.,67.,2.8,'Gold'
  return ([122.,127.,118.,146.][i-10]if front else[93.,108.,92.,126.][i-10]),None,3.28,'Gold' if i==11 else 'Bright'
 if getattr(b,'tail951',False):
  if tag=='mark':return 244.,13.45,1.15,'Charcoal'
  if tag=='script':return 223.,38.,3.34,'Alloy'
  if tag=='lettering':return 837.,23.4,.34,'Bead'
 if tag=='mBadge':return 55.,21.,2.7,'Bright'
 if tag=='mark':return 45.,16.,2.03,'Bright'
 if tag=='script':
  if i==9 and b.revision>=6:return 129.,31.3,3.8,'Gloss'
  w,h,d={8:(183.,33.,4.3),9:(189.,34.,4.1),10:(83.,28.,3.),11:(97.,11.,.89),12:(110.,17.,2.6),14:(162.,28.,3.)}[i]
  return w,h,d,'Gloss' if i<10 else 'Bright'
 side=abs(surface[...,2].mean())>720
 if i==9 and b.revision>=6:return 434.,26.5,.78,'Moulded letters'
 if i==9:return 593.,44.,.68,'Gloss'
 if i==14:return 135.,22.,2.72,'Bright'
 return (111.,6.7,.83,'Bright')if side else (418.,23.,3.,'Bright')

def contours(mask,extent,width,height):
 x,y,w,h=extent
 sy=height/h;sx=width/w
 polys=[]
 vec,tree=cv2.findContours(mask,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_SIMPLE)
 for j,(n,p,child,parent) in enumerate(tree[0]):
  if parent!=-1:continue
  def loop(k):return (vec[k][:,0]-[x+w/2,y+h/2]+.5)*[sx,sy]
  if len(vec[j])<3:continue
  holes=[]
  while child!=-1:
   if len(vec[child])>=3:holes.append(loop(child))
   child=tree[0,child,0]
  region=shapely.Polygon(loop(j),holes)
  if not region.is_valid:region=region.buffer(0.)
  precision=np.clip(height*.005,.06,.232)
  for poly in shapely.get_parts(region.simplify(precision)):
   if poly.area<.035:continue
   poly=shapely.orient_polygons(shapely.segmentize(poly,7.7))
   polys.append(poly)
 assert polys
 return polys

def fit(b,tag,g,rect):
 x,y,w,h=rect
 mask=np.uint8(sheet(getattr(b,'atlas',b.slot))[y:y+h,x:x+w]>110)
 area=cv2.boundingRect(mask)
 l,t,sx,sy=area
 width,height,deep,trimMat=trim(b,tag,g,rect)
 if height is None:height=width*sy/sx
 poly=contours(mask,area,width,height)
 H,W=g.shape[:2]
 # Arc distance along the centre of the plaque. Sample the actual hood
 # or trunk across these coordinates. This avoids oval BMW roundels and
 # compensates for the varying slope through a recessed fascia.
 L=g[H//2];R=g[:,W//2]
 def path(line):
  dist=np.r_[0,np.cumsum(mag(np.diff(line,axis=0)))]
  assert np.min(np.diff(dist))>1e-6,(b.slot,tag,dist)
  return dist-dist[-1]*.5
 ax=path(L);ay=path(R)
 assert width<=np.ptp(ax)*1.15 and height<=np.ptp(ay)*1.15,(b.slot,tag,width,height,np.ptp(ax),np.ptp(ay))
 fields=[RectBivariateSpline(ay,ax,k,kx=min(H-1,3),ky=min(W-1,3))for k in g.transpose(2,0,1)]
 def point(u,v):return P(*[f.ev(v,u)for f in fields])
 xy=[];outer=[];inset=[];edges=[];indices=[]
 cursor=0
 for shape in poly:
  pairs={}
  for ring in [shape.exterior,*shape.interiors]:
   a=np.array(ring.coords)[:-1]
   # Limit the lip width on a very short spline or around a counter.
   e0=a-np.roll(a,1,axis=0);e1=np.roll(a,-1,axis=0)-a
   tangent=unit(unit(e0)+unit(e1))
   out=P(tangent[:,1],-tangent[:,0])
   bevel=np.minimum(np.minimum(mag(e0),mag(e1))*.25,min(.49,deep*.21,height*.029))
   xy.append(a);outer.append(out);inset.append(bevel)
   I=np.arange(len(a))+cursor
   cursor+=len(a)
   pairs.update({tuple(p):j for j,p in zip(I,a)})
   edges.append(P(I,np.roll(I,-1)))
  tri=shapely.get_coordinates(shapely.constrained_delaunay_triangles(shape)).reshape(-1,4,2)[:,:3]
  for v0,v1,v2 in tri:indices.append([pairs[tuple(q)]for q in (v0,v1,v2)])
 I=np.array(indices);E=np.vstack(edges)
 a=np.vstack(xy);r=np.vstack(outer)
 size=np.concatenate(inset)[:,None]
 u,v=a.T;V=point(u,v)
 ex=unit(point(u+.046,v)-point(u-.046,v))
 ey=unit(point(u,v+.046)-point(u,v-.046))
 n=unit(np.cross(ex,ey));assert mag(n).min()>.991,(b.slot,tag)
 normal=unit(ex*r[:,:1]+ey*r[:,1:])
 p=V[I]
 flip=dot(np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]),n[I].mean(1))<0
 I[flip]=I[flip,::-1]
 # A small crown follows the radius of the vehicle at each contour.
 cap=V+n*min(.49,deep*.16)
 edge=cap+normal*size-n*size
 sole=V+normal*size-n*deep
 uv=(a*[sx/width,sy/height]+[x+l+sx/2,y+t+sy/2])/4096.
 enamel=tag in ('crest','mBadge')
 mat='Art' if enamel else trimMat
 # Each top consists only of real triangles within the glyph, including
 # the counters in letters. UVs carry the reading order on solid faces too.
 if not hasattr(b,'inlays'):b.inlays=[];b.mounts=[]
 begin={name:len(lst)for name,lst in b.geo.items()}
 b.inlays.append(dict(tag=tag,part=b.part,material=mat,batch=len(b.geo[b.part,mat]),
   count=len(V),widthMM=width,heightMM=round(height,3),depthMM=deep,components=len(poly),holes=sum(len(p.interiors)for p in poly)))
 b.add(mat,cap,n,I,uv)
 if enamel:b.add(trimMat,cap-n*.095,n,I)
 def join(mat,top,bottom,n0,n1):
  w=len(V);i,k=E.T
  triangles=np.vstack([P(i,i+w,k),P(k,i+w,k+w)])
  b.add(mat,np.vstack([top,bottom]),np.vstack([n0,n1]),triangles)
 join(trimMat,cap,edge,unit(n+.41*normal),unit(normal+.26*n))
 join('Gunmetal' if trimMat=='Bright'else trimMat,edge,sole,normal,normal)
 b.add('Shadow',sole,-n,I[:,::-1])
 assert b.part=='Shell',(b.slot,b.part)
 field=b.inlays[-1]
 field['carrier']='Lens' if tag=='lettering' and b.slot==9 else 'Gloss' if abs(V[:,2].mean())>731 and tag in ('lettering','script') else 'Paint'
 if getattr(b,'tail951',False) and tag=='mark':field['carrier']='Rubber'
 if getattr(b,'rear5',False) and tag=='crest' and V[:,0].mean()>b.axis:field['carrier']='Silvered'
 if b.slot==15 and tag=='mBadge' and V[:,0].mean()<b.axis:field['carrier']='Gloss'
 if b.slot==16:
  field['carrier']='Gloss' if tag=='crest' and V[:,0].mean()<b.axis else 'Paint'
 change=[(m,j)for (k,m),lst in b.geo.items()if k==b.part for j in range(begin.get((k,m),0),len(lst))]
 b.mounts.append((field,change))
