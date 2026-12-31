"""Physical reflectors, lenses and light wiring."""
from panels import *
def roundlamp(b,p,axis,r,lit=True,metal='Bright',glass=True,flute=True,depth=.64):
 # The banded parabolic reflector sits behind a separate convex cover.
 # The lamp assembly can be mounted on a separate, hinged housing.
 p=np.float64(p);d,u,v=normal_frame(axis);N=56 if b.detail>1 else 36
 def cast(mat,shape,n=N):b.lathe(mat,p,d,np.array(shape)*r,n)
 cast('Shadow',[(-depth,.61),(-.091,1.05),(-.04,1.073),(.031,1.058),(.046,.96),(.02,.94)])
 cast(metal,[(-depth,.72),(-.128,1.021),(-.01,1.02),(.071,.979),(.089,.932),(.037,.876),(-.05,.866)])
 cast('Shadow',[(-.002,.902),(.04,.894),(.061,.872),(.035,.844)])
 cast('Bright',[(-.042,.88),(.018,.854),(.031,.83),(-.113,.736),(-.27,.516),(-.36,.257),(-.37,.01)])
 cast('Lamp' if lit else 'Light',[(-.186,.788),(-.075,.71),(.003,.572),(.041,.411),(.064,.134),(.062,.001)])
 if glass:cast('Clear',[(.045,.857),(.102,.749),(.152,.49),(.177,.21),(.183,.001)])
 if flute:
  for k in np.linspace(-.74,.74,13 if b.detail>1 else 9):
   h=np.linspace(-1,1,9)*np.sqrt(.83**2-k*k)
   arc=.176-.173*(h*h+k*k)
   q=r*(u*k+v*h[:,None]+d*arc[:,None])
   b.tube('Light',p+q,1.1,4)
  b.tube('Alloy',[p+r*(u*.79+d*.069),p+d*r*.178,p+r*(-u*.79+d*.069)],1.17,4)
 if lit:wire(b,True,p+d*.16*r,.038*np.sign(p[-1]))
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

