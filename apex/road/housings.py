"""Curved ducts, fluted optical chambers and closed, rolled grille bars.
Drive all of the tooling and wire positions from the car's own pressings.
"""
from optics import *
def intersections(edges,q,vertical=False):
 y,x=np.asarray(edges).T if vertical else np.asarray(edges).T[::-1]
 low=(y[:-1]<=q)!=(y[1:]<=q)
 return np.sort(x[:-1][low]+(q-y[:-1][low])*np.diff(x)[low]/np.diff(y)[low])
def cooler(p,outline,depth,rows,columns,slats='Gunmetal',edge='Gloss',seat=6.,brace='Shadow',width=2.7,roll=4.,label='radiator grille',cut=True):
 # Intersect the bars with the contour. Lateral bars have formed faces,
 # stiffening returns and small rolled edges, with stays further back.
 b=p.b;f=p.field
 if cut:p.pocket(outline,depth,wall='Shadow',taper=.915,label=label)
 if roll:f.seam(edge,outline,roll,1.3,12.,7)
 W=outline[:,0];H=outline[:,1]
 for direction,n in ((False,rows),(True,columns)):
  band=W if direction else H
  if np.isscalar(n):
   if not n:continue
   locations=np.linspace(band.min(),band.max(),n+2)[1:-1]
  else:locations=n
  for val in locations:
   hits=intersections(outline,val,direction)
   for x0,x1 in zip(hits[::2],hits[1::2]):
    if x1-x0<14.:continue
    x=np.linspace(x0+1.,x1-1.,max(5,int((x1-x0)/33.)+1))
    if direction:
     q=p.offset(val,x,-seat-min(depth*.34,18))
     b.tube(brace,q,width*.79,5)
     continue
    rim=[(-1.,-19.),(-1.,-4.),(-.53,-.35),(.69,.0),(1.,-3.7),(.93,-16.),(-1.,-19.)]
    g=np.stack([p.offset(x,val+w*width,-seat+d) for w,d in rim])
    b.sheet(slats,g,p.normal,loop=[0])
    if width>2.4:b.tube(slats,g[3],.87,4)
def seamtop(b,j,s,q,sg,X,t1):
 # Match the last sample of the pressed surface to the first division
 # along the main bonnet / luggage lid, using the actual first coordinate.
 p=b.press[j]
 target=p.max*np.interp(t1,p.upper_index(np.linspace(0.,p.max,109)),np.linspace(0.,1.,109))
 curve=open_cv([[s,q],[.5*(s+target),q+(p.hi-q)*.56],[target,p.hi]],33.)
 F=p.side(sg)
 F.seam('Shadow',curve,1.63,1.41,12.,6)
 x=np.linspace(p.join,X,37)
 ratio= t1+(-.093 if j else -.043)*soften((x-p.join)/(X-p.join))
 line=b.top(x,sg*ratio,1.39)
 b.tube('Shadow',line,1.61,6)
def numberplate(p,s,y,w,h,d,front=False,colour='Gloss'):
 b=p.b
 R=rect(s,y,w,h,6)
 f=p.field
 f.fill(colour,R,d,1.8,8,6.,19.)
 f.seam(colour,R,3.,d+.41,18.,7)
 f.art('front' if front else 'back',s,y,w-6.,h-5.,d+4.,30)
 for sign in [-1,1]:
  z=s+w*.466*sign
  v=p.offset(z,y,d+4.1);normal=p.normal_at(z,y)
  b.rod('Steel',v,v+normal*1.81,3.72,8)
def outlet(p,s,y,w,h,sg,material='Bright',depth=84.,slope=.0,power=1.,ring=6.2):
 # Snug oval pipes in a deep cut through the bumper, with a hollow
 # interior and rolled chrome edge. Keep the rim parallel to the skin.
 b=p.b;F=p.side(sg);shape=squircle(s,y,w,h,49,power,slope)
 C=shape.mean(0)
 p.pocket(shape,depth,sg,'Shadow','Well',.929,[1.,0,0],'exhaust aperture')
 F.seam('Rubber',shape,2.3,.6,12.)
 curves=[];samples=refine(shape,15.)
 centre=(samples.min(0)+samples.max(0))*.5
 for k,d in [(.864,-depth+3),(.883,-15.),(.871,.3),(.847,3.6),(.79,5.6),(.742,4.7),(.719,2.3),(.71,-7.5)]:
  v=F.pts(centre+(samples-centre)*k)
  curves.append(v+P(d,0.,0.))
 b.sheet(material,np.stack(curves),[1,0,0],loop=[1])
 a=curves[-1]
 b.sheet('Well',np.stack([a,a-P(24.,0.,0.),a-P(depth-9.,0,0)]),a.mean(0)-a,loop=[1])
 # Separate feed pipe, without a chrome cylinder outside the bumper.
 v=F.pts(centre)
 b.rod('Steel',v-[236.,0.,0.],v-[depth,0.,0.],min(w,h)*.317,26)
def marker(p,x,y,w,h,sg,m='Lens',r=10,drop=0):
 A=squircle(x,y,w,h,44,.49,drop)
 F=p.side(sg)
 F.fill(m,A,3.,2.,7,4.,16.)
 F.fill('Red glass' if m in ('Lens','Reflector') else 'Clear',A,5.1,3.,7)
 F.seam('Gloss',A,1.24,2.,14.)
def eyebrow(b,f,curve,r=1.8,d=3.1,colour='Bright'):
 # Eyelid detail, with the rubber bead behind the bright rim.
 f.seam('Gloss',curve,r+1.12,d-1.13,11.,6)
 f.seam(colour,curve,r,d,10.,7)

