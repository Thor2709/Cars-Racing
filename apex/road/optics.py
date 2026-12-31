"""Physical reflectors, lenses and light wiring."""
from panels import *
def roundlamp(b,p,axis,r,lit=True,metal='Bright',glass=True,flute=True,depth=.64,mount=True):
 # Deep-drawn bucket, separate mounting ring, lens, reflector and shield.
 # d is the optical axis. Align the moulded ribs with the road even on
 # the strongly inclined lamp of the 930 and the DB5.
 p=np.float64(p);d=unit(np.float64(axis))
 u=unit(np.cross(d,[0.,1.,0.]));v=unit(np.cross(u,d))
 N=64 if b.detail>1 else 38
 def cast(mat,shape,n=N):b.lathe(mat,p,d,np.array(shape)*r,n)
 def point(x,y,s):return p+r*(P(x,x,x)*u+P(y,y,y)*v+P(s,s,s)*d)
 cast('Well',[(-depth,.55),(-.37,.81),(-.27,1.042),(-.049,1.063),(.024,1.039),(.028,.906)])
 cast(metal,[(-.125,1.037),(-.083,1.063),(-.016,1.054),(.052,1.026),(.093,.963),(.101,.948),(.084,.914),(.062,.903),(.018,.895)])
 cast('Shadow',[(.018,.916),(.068,.918),(.091,.892),(.084,.866),(.05,.856)])
 # Reflector at different depth to the cover. A chrome ring picks up
 # grazing light even when the bulb is off.
 cast('Alloy',[(.07,.872),(.09,.845),(.074,.818),(.054,.809),(.047,.744)])
 # The lower facets redirect light upwards and the upper facets
 # fill the near field. Keep the cut-off on the shield horizontal.
 a=np.linspace(0.,2*pi,61 if b.detail>1 else 41)[:,None]
 rho=np.array([.104,.211,.312,.468,.587,.691,.788,.834])[None,:]
 h=.068-.394*(1.-(rho/.834)**2)
 step=.012*np.cos(a*(23 if b.detail>1 else 15))*(.611+.389*rho)
 surf=point(rho*np.cos(a),rho*np.sin(a),h+step)
 b.sheet(lit if isinstance(lit,str) else 'Lamp' if lit else 'Light',surf,d,loop=[0])
 cast('Bright',[(-.33,.161),(-.185,.165),(-.159,.114),(-.146,.102)],22)
 cast('Light',[(-.17,.102),(-.094,.135),(-.035,.137),(.017,.112),(.051,.069),(.054,.001)],22)
 cast('Gunmetal',[(.022,.087),(.059,.091),(.077,.068),(.094,.018),(.096,.001)],22)
 for sign in (-1,1):
  b.tube('Steel',point([sign*.122,sign*.163,sign*.431],[0,-.096,-.23],[.009,-.038,-.234]),1.45,5)
 def convex(x,y):return .203-.164*(x*x+y*y)
 if glass:
  rr=np.linspace(.863,.001,10)
  cast('Clear',np.c_[convex(rr,0.),rr])
 if flute:
  # Work in the lens plane. Give the outer Fresnel prisms a nonuniform
  # pitch, a shallow lower step and four fine horizontal zoning breaks.
  for k in np.linspace(-1,1,33 if b.detail>1 else 19):
   x=.784*np.sin(1.39*k)
   height=np.sqrt(.825**2-x*x)
   y=np.linspace(-height,height,11 if b.detail>1 else 7)
   q=point(x,y,convex(x,y)-.012)
   b.tube('Bright' if abs(k)>.413 else 'Steel',q,.69 if b.detail>1 else .87,4)
  for y in [-.33,-.214,.123,.471]:
   lim=np.sqrt(.827**2-y*y)
   x=np.linspace(-lim,lim,17)
   b.tube('Bead',point(x,y,convex(x,y)-.006),1.0,4)
 for s in [0.,2.094,-2.094]:
  h=unit(u*np.sin(s)-v*np.cos(s));q=p+r*(.963*h+.091*d)
  b.rod('Steel',q-.01*r*d,q+.014*r*d,2.74,8)
  b.tube('Shadow',[q+.016*r*d+u*1.9,q+.016*r*d-u*1.9],.56,4)
 if mount and lit:wire(b,True,p+d*.171*r,.038*np.sign(p[-1]))

def chamber(b,F,m,x,y,w,h,base,rad=7,div=8,metal='Gloss',edge=True):
 # Individual reflector chamber with a raised, translucent prismatic cover.
 shape=rect(x,y,w,h,rad)
 F.plaque(metal,shape,base,1.,1.86,'Shadow',4)
 W=w-5.3;H=h-5.3
 area=rect(x,y,W,H,max(rad-2,1))
 F.fill(m,area,base+2.6,3.7,5,2.8,17)
 red=m in ('Lens','Dual','Brake','Reflector','Rear guides')
 ink='Red glass' if red else {'Lens':'Red glass','Light':'Bright','Lamp':'Bead','Amber':'Amber'}.get(m,'Steel')
 for u in np.linspace(-.426,.426,div+(3 if b.detail>1 else 0)):
  v=.398 if abs(u)<.4 else .32
  F.seam(ink,[(x+W*u,y-v*H),(x+W*u,y+v*H)],1.06,base+6.1,21.,4)
 for s in (-.196,.014,.197):
  F.seam('Steel' if m=='Light' else ink,[(x-W*.41,y+H*s),(x+W*.41,y+H*s)],.81,base+6.32,23.,4)
 F.fill('Red glass' if red else 'Amber glass' if m=='Amber' else 'Clear',area,base+5.8,4.9,6)
 if edge:F.seam(metal,area,1.273,base+5.7,17.,5)
 return F.pts(P(x,y),base+11.6)

def silencer(b,positions,Y,radius=39,outlet=None,angle=0,mat='Bright'):
 for z in positions:
  high=b.L-28 if outlet is None else outlet
  o=P(high,Y,z);d=unit(P(1,angle,.015*np.sign(z)))
  r=radius
  b.lathe(mat,o,d,[(-234,r*.84),(-130,r),(-5,r),(-2,r-.6),(-1,r-2),(-1,r-5),(-8,r-7),(-15,r-7)],32)
  b.lathe('Shadow',o,d,[(-4,r-6),(-21,r-6),(-68,r-9),(-72,.01)],30,inside=True)
  b.lathe('Well',o,d,[(-53,.04),(-52,r-10)],29)
  b.lathe('Steel',o,d,[(-463,61),(-324,69),(-195,65),(-158,r)],18)
def blade(b,front,material,slices,W,wrap=100,ex=0):
 # For bumpers, ribs and splitters. Each row has an inset from the
 # extreme plane of the car, height and optional lateral taper.
 z=np.linspace(-1,1,59);t=abs(z)
 q=[]
 for s,y,*width in slices:
  dx=s+wrap*(.24*t**2+.39*t**6+.37*t**14)
  q.append(P(dx if front else b.L-dx,y+t**4*ex,z*W*.5*(width[0] if width else 1.)))
 face=[-1 if front else 1,0,0]
 g=np.stack(q)
 b.sheet(material,g,face)
 for k,sg in ((0,-1),(-1,1)):
  rim=g[:,k];p=np.tile(np.mean(rim,axis=0),(len(rim),1))
  b.sheet(material,np.stack([p,rim]),[0,0,sg])
def impact(b,front,width,y,rows,wrap):
 for (mat,profile) in rows:
  blade(b,front,mat,[(p,y+h,*w)for p,h,*w in profile],width,wrap)
def grille(b,front,width,height,Y,d,cells=19,shape=.46):
 face=cap(b,front)
 ring=squircle(0,Y,width,height,72,shape)
 face.plaque('Well',ring,d,0,5.3,'Gloss')
 for f in np.linspace(-.91,.91,cells):
  x=width*f*.5;h=height*.43*(1-abs(f)**(2/shape))**(shape*.5)
  face.seam("Shadow",[(x,Y-h),(x,Y+h)],2.8,d+3.5,22,4)
def lensband(b,field,x,y,width,height,d,material='Lens',trim='Gloss',filaments=8,r=10,relief=5):
 frame=rect(x,y,width,height,r)
 field.plaque(material,frame,d,relief,2.8,trim)
 if filaments>0:
  for q in np.linspace(-.443,.443,filaments):
   H=height*(.393 if abs(q)<.421 else .286)
   field.seam('Light' if material in ('Light','Lamp') else 'Red glass' if material=='Lens' else 'Amber',[(x+q*width,y-H),(x+q*width,y+H)],1.29,d+relief*(1-abs(q)*1.6),18,4)
 return field.pts(P(x,y),d+relief)

