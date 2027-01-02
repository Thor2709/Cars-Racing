"""Front and rear coachwork from station sections.
Each row in the table describes the complete cross-section in millimetres.
Coordinate s follows the corner of the car. q goes from the undertray past
the bumper to the bonnet / deck. Both the panel surface and the tools used
to locate an optic, intake or panel line sample the same bicubic surface.
"""
from forms import *
from panels import Field
from scipy.interpolate import PchipInterpolator,RectBivariateSpline
from scipy.optimize import least_squares
from stampings import data
def front_only(b):
 return getattr(b,"db5press",None) and not hasattr(b,"rear5")
def joints(b):
 if getattr(b,'vh43',False):return [421.,3895.]
 if getattr(b,"nose540",False):return [442.,4258.]
 if hasattr(b,"rear5"):
  from db5_tail import JOIN
  return [398.,JOIN]
 if getattr(b,"db5press",False):return [398.,b.tail]
 if not b.detail or b.slot not in data:return None
 return [float(b.fa-b.arch[0]-54),max(float(b.ra+b.arch[1]+54),float(b.wind[-1]+32.))]
def attach(b,t):
 b.press=[Press(b,0)] if front_only(b)else [Press(b,j)for j in (0,1)]
 for p in b.press:p.skin(t)
class Press:
 def __init__(self,b,index):
  self.b=b;self.index=index;self.sign=-1 if not index else 1
  self.normal=[self.sign,0,0]
  seam=self.join=joints(b)[index]
  if getattr(b,'am6',False):grid,upper,rows=b.am6[index]
  elif getattr(b,'vh43',False):grid,upper,rows=b.vh43[index]
  elif getattr(b,"nose540",None):grid,upper,rows=(b.nose540,b.tail540)[index]
  elif hasattr(b,"db5press"):grid,upper,rows=(b.rear5 if index else b.db5press)
  else:grid,upper,rows=data[b.slot][index]
  S=self.max=grid[-1]
  grid=np.asarray(grid,dtype='d')
  controls=np.asarray(rows,dtype='d')
  self.lo=controls[0,0];self.hi=upper
  end=np.array([b.rock(seam),b.crown(seam)])
  joinH=controls[:,-1].copy()
  joinH[0]=end[0]
  assert np.all(np.diff(np.r_[joinH,end[1]])>0),(b.slot,index,joinH,end)
  sideH=PchipInterpolator(np.r_[controls[:,0],upper],np.r_[joinH,end[1]])
  self.sideH=sideH
  # Upper parameter has a horizontal tangent at the corner. This keeps
  # the samples along the shoulder distributed in arc length.
  def index_at(s):
   x=s/S
   return x*(1.246-.246*x**4)+(.133*x**2*(1.-x**4)**2 if b.slot==13 and not index else 0.)
  self.upper_index=index_at
  # The last column includes the actual sidewall using the longitudinal
  # derivative of the wing. The perimeter is also inserted exactly at
  # existing edge stations in skin(), for both master and race meshes.
  xs=np.unique(np.r_[grid,np.linspace(0,S,110)])
  sections=[]
  for j,row in enumerate(controls):
   center=np.array([row[1],row[2],0.])
   way=row[3:-1].reshape(-1,3)
   line=np.vstack([center,way])
   if index:line[:,0]=b.L-line[:,0]
   p=b.wall(seam,joinH[j])
   guide=unit(b.wall(seam-self.sign*.21,joinH[j])-p)
   line=np.vstack([line,p])
   factor=clamp(mag(line[-2]-line[-1])/(grid[-1]-grid[-2]),.39,1.32)
   sections.append(CubicSpline(grid,line,bc_type=((1,[0,0,1]),(1,guide*factor)))(xs))
  T=index_at(xs)
  end=b.top(seam,T)
  along=(b.top(seam-.23*self.sign,T)-end)/.23
  height=end[None,:,:]-sections[-1]
  speed=clamp(mag(height)[0]/(upper-controls[-1,0]),.09,1.81)
  tangent=unit(along)*speed[:,None]
  tangent[-1]=unit(b.wall(seam,b.crown(seam)+.03)-end[-1])*sideH(upper,1)
  H=np.r_[controls[:,0],upper]
  k=CubicSpline(H,np.stack(sections+[end]),bc_type=('natural',(1,tangent)))
  ys=np.unique(np.r_[np.linspace(H[0],H[-1],119),H])
  mesh=k(ys)
  if not index and hasattr(b,"frontFair"):mesh=b.frontFair(mesh,xs,ys)
  if index and hasattr(b,"rearFair"):mesh=b.rearFair(mesh,xs,ys)
  # Anchor the wall at each elevation along the actual corner.
  wall=b.wall(seam,sideH(ys))
  alpha=soften((xs-grid[-3])/(S-grid[-3]))
  mesh+=alpha[None,:,None]*(wall-mesh[:,-1])[:,None,:]
  mesh[-1]=end
  self.patches=[RectBivariateSpline(xs,ys,m.T) for m in mesh.transpose(2,0,1)]
  self.field=self.side(1)
 def point(self,s,h,d=0):
  return self.offset(s,h,d)
 def sample(self,s,h,ds=0,dh=0):
  s,h=np.broadcast_arrays(s,h)
  return P(*[p.ev(abs(s),h,dx=ds,dy=dh)for p in self.patches])*P(1.,1.,np.where(s<0,-1.,1.))
 def gradients(self,s,h):
  right=self.sample(s,h,1)*np.where(np.asarray(s)<0,-1.,1.)[...,None]
  up=self.sample(s,h,0,1)
  return right,up
 def normal_at(self,s,h):
  return unit(np.cross(*self.gradients(s,h)))*(-self.sign)
 def offset(self,s,h,d=0):
  f=self.sample(s,h)
  if np.any(d):
   normal=self.normal_at(s,h)
   f=f+normal*np.asarray(d)[...,None]
  return f
 def locate(self,xyz):
  p=np.float64(xyz)
  init=[np.clip(p[2],-self.max+1,self.max-1),np.clip(p[1],self.lo+1.,self.hi-1.)]
  v=least_squares(lambda a:self.sample(*a)-p,init,bounds=([-self.max,self.lo],[self.max,self.hi])).x
  return np.r_[v,dot(p-self.sample(*v),self.normal_at(*v))]
 def side(self,sg):
  return Field(self.b,lambda s,h,d:self.offset(sg*s,h,d),self.normal)
 def skin(self,t):
  b=self.b;seam=self.join
  # Use the same nodes as the original bonnet and side. For the added
  # subdivisions the boundary samples lie along the original edge, so
  # there is no light gap when two different tessellations meet.
  t=np.unique(t);r=np.linspace(0,self.max,10001);index=self.upper_index(r)
  st=np.interp(t,index,r)
  rows=len(t)
  n=2 if b.detail==1 else 3
  u=np.linspace(0.,rows-1,n*(rows-1)+1)
  steps=np.interp(u,np.arange(rows),st)
  sign=np.r_[-steps[:0:-1],steps]
  edge=np.r_[-t[:0:-1],t]
  sideN=17 if b.detail==1 else 26
  sideY=np.linspace(b.rock(seam),b.crown(seam),sideN)
  a=np.linspace(self.lo,self.hi,3000)
  L=np.interp(sideY,self.sideH(a),a)
  count=3 if b.detail==1 else 4
  q=np.interp(np.linspace(0.,sideN-1,(sideN-1)*count+1),np.arange(sideN),L)
  if hasattr(b,'rear5') and self.index:
   # Uniform steps in wing height can skip the radius where the
   # raised boot meets the deck. Sample along the lid as well.
   extra=np.arange(875.,1305.,6. if b.detail==1 else 4.)
   q=np.sort(np.r_[q,extra[np.min(abs(extra[:,None]-q),axis=1)>.62]])
  if getattr(b,'nose540',False) and self.index:
   # The Vantage script sits on the narrow return above the lock. The
   # normal run of wing stations skips this bevel in the race mesh.
   extra=np.r_[np.arange(633.,673.,5.),np.arange(766.,850.,3.)]
   q=np.sort(np.r_[q,extra[np.min(abs(extra[:,None]-q),axis=1)>.36]])
  if getattr(b,'am6',False) and self.index:
   # Sample the shelf under the wings and the lettering closely enough
   # to resolve the return onto the badge land, including at race LOD.
   extra=np.arange(734.,907.,4.)
   q=np.sort(np.r_[q,extra[np.min(abs(extra[:,None]-q),axis=1)>.36]])
  if b.slot==14 and self.index:
   # The height parameter runs onto the nearly flat boot. Uniformly
   # stepping along the wing height misses the sharp return above the
   # G11 roundel. Keep the wing stations and sample the bend itself.
   extra=np.r_[np.arange(944.,1024.,10.),np.arange(1024.,1075.,4.),1086.,1101.,1121.,1167.]
   q=np.sort(np.r_[q,extra[np.min(abs(extra[:,None]-q),axis=1)>.42]])
  # Tight corner rolls can span a long panel arc at nearly constant
  # height. Keep the existing wing stations when adding local samples.
  if hasattr(b,'press_knots'):
   q=b.press_knots(self.index,q)
   assert np.all(np.diff(q)>0) and q[0]>=self.lo and q[-1]<=self.hi
  self.sideKnots=np.searchsorted(q,L)
  assert np.allclose(q[self.sideKnots],L)
  rowParameter=np.interp(q,L,np.arange(sideN))
  def flankInterp(line):return np.stack([np.interp(rowParameter,np.arange(sideN),z)for z in line.T],axis=1)
  S,H=np.meshgrid(sign,q)
  g=self.sample(S,H)
  fine=self.normal_at(S,H)
  def interp(p,n):
   i=np.arange(len(p))
   a=np.linspace(0.,len(p)-1,(len(p)-1)*n+1)
   return np.stack([np.interp(a,i,v) for v in p.T],axis=1)
  g[-1]=interp(b.top(seam,edge),n)
  dx=b.top(seam+.15,edge)-b.top(seam-.15,edge)
  dt=b.top(seam,edge+.00009)-b.top(seam,edge-.00009)
  fine[-1]=unit(interp(unit(np.cross(dt,dx)),n))
  for k,sg in [(0,-1),(-1,1)]:
   g[:,k]=flankInterp(b.wall(seam,sideY,sg))
   dx=b.wall(seam+.5,sideY,sg)-b.wall(seam-.5,sideY,sg)
   dy=b.wall(seam,sideY+.5,sg)-b.wall(seam,sideY-.5,sg)
   fine[:,k]=unit(flankInterp(sg*unit(np.cross(dx,dy))))
   fine[-1,k]=unit(P(-b.half(seam,1),0.,sg))
  # Use panel-space tangents for consistent specular highlights at
  # the shoulder and oriented triangle winding on the two ends.
  self.pockets=[]
  self.saved=len(b.geo['Shell','Paint'])
  b.sheet('Paint',g,self.normal,norm=fine*(-self.sign))
  # Return the painted lip 20 mm inboard, then close the tray.
  lip=g[0]
  arc=soften((abs(sign)-self.max*.63)/(.37*self.max))
  edge=lip+P(-self.sign*21*(1-arc),2,-np.sign(sign)*arc*23.)
  b.sheet('Paint',np.stack([lip,edge]),[0,-1,0])
  target=edge.copy();target[:,1]+=8.
  target[:,0]=seam-self.sign*219.;target[:,2]*=.91
  from tubs import tray
  b.sheet('Well',np.stack([edge,tray(b,target,0 if self.sign<0 else 1)]),[0,-1,0])
  self.surface=(S,H,g,fine)
 def pocket(self,contour,depth,sg=1,wall='Shadow',base='Well',taper=.96,axis=None,label=None):
  # Insert only physical openings. Badge outlines and skin seams sit on
  # the uncut pressing. Coordinates are s, q on the original surface.
  from forms import refine
  import shapely
  outline=shapely.Polygon(refine(np.float64(contour)*[sg,1.],14 if self.b.detail>1 else 19))
  assert outline.is_valid and outline.area>5.,(label,shapely.is_valid_reason(outline))
  assert shapely.box(-self.max,self.lo,self.max,self.hi).contains_properly(outline)
  assert not any(outline.intersects(k[0]) for k in self.pockets),(label,'overlapping cut')
  self.pockets.append((outline,depth,wall,base,taper,axis,label))
 def finish(self):
  # Trim the sampled shell rather than stacking a black panel on it.
  # Map the real intersections of station lines with cut edges into the
  # turned walls. Front and back cassettes can now sit below the paint.
  import shapely
  from upper import region
  if not self.pockets:return
  S,H,g,fine=self.surface
  b=self.b
  stock=shapely.box(-self.max,self.lo,self.max,self.hi)
  shape=stock-shapely.union_all([q[0] for q in self.pockets])
  assert shape.is_valid
  tiles=shapely.box(S[:-1,:-1].ravel(),H[:-1,:-1].ravel(),S[1:,1:].ravel(),H[1:,1:].ravel())
  parts=shapely.get_parts(shapely.intersection(shape,tiles))
  parts=parts[shapely.area(parts)>1.e-6]
  tris=shapely.get_parts(shapely.constrained_delaunay_triangles(parts))
  corners=shapely.get_coordinates(tris).reshape(-1,4,2)[:,:3]
  coords,ix=np.unique(corners.reshape(-1,2).round(7),axis=0,return_inverse=True)
  s,h=coords.T;ix=ix.reshape(-1,3)
  points=self.sample(s,h)
  normals=self.normal_at(s,h)
  # Reuse the exact outer border. It matches both the hood and the side.
  row=np.rint(np.interp(h,H[:,0],np.arange(len(H)))).astype(int)
  col=np.rint(np.interp(s,S[0],np.arange(len(S[0])))).astype(int)
  old=(abs(S[row,col]-s)<1.e-6)&(abs(H[row,col]-h)<1.e-6)
  points[old]=g[row[old],col[old]]
  normals[old]=fine[row[old],col[old]]
  v=points[ix]
  reverse=dot(np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]),normals[ix].mean(1))<0
  ix[reverse]=ix[reverse,::-1]
  raw=b.geo['Shell','Paint']
  b.add('Paint',points,normals,ix)
  raw[self.saved]=raw.pop()
  self.inspection=[]
  vertices=shapely.points(coords)
  for poly,depth,wall,base,taper,axis,label in self.pockets:
   ring=poly.exterior
   j=np.where(shapely.dwithin(vertices,ring,1.e-5))[0]
   j=j[np.argsort(shapely.line_locate_point(ring,vertices[j]))]
   assert len(j)>7
   j=np.r_[j,j[0]]
   uv=coords[j];surface=points[j]
   normal=normals[j]if axis is None else np.broadcast_to(unit(np.float64(axis)),surface.shape)
   origin=np.asarray(poly.centroid.coords[0])
   def inner(x,y):
    n=self.normal_at(x,y) if axis is None else unit(np.float64(axis))
    return self.sample(x,y)-depth*n
   bottom=origin+(uv-origin)*taper
   floor=inner(*bottom.T)
   q=unit(floor-surface)
   mouth=surface-.75*normal
   # Return the surround into the aperture at the outer edge.
   skin=np.stack([surface,mouth,mouth+q*min(4.,depth*.215),floor])
   assert b.part=='Shell'
   wallbatch=len(b.geo['Shell',wall])
   b.sheet(wall,skin,surface.mean(0)[None,None,:]-skin,loop=[1])
   if base:
    from flanges import backing
    backing(b,base,bottom,floor,inner,normal.mean(0),22 if b.detail>1 else 27)
   self.inspection.append(dict(assembly=label or 'recess',floorMaterial=base,edges=int(len(j)-1),depthMM=depth,returnMaterial=wall,batch=wallbatch))
