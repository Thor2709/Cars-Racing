from optics import *
from dj_layout import upper,lower,side as side_units
from acoustics import driver as speaker,platter,install,glass
def bay(b):
 install(b);glass(b)
 # Dark acoustic lining, set behind the actual window apertures
 for m in (4,5):
  _,_,v,n,uv,f=b.part(m)
  if m==4:
   side=f[v[f,2].mean(1)<.004]
   # Remove the old opaque window over the new speaker bay.
   old=b.part(4)
   b.geo[next(j for j,p in enumerate(b.geo)if p is old)]=(4,0,v,n,uv,f[v[f,2].mean(1)>=.004])
  else:
   rear=f[v[f,2].mean(1)<-.2]
   from dj_layout import cover_relief
   p=v.copy();p[:,2]+=.074
   # A gently swept outer cover, local to the rear panel. Its tangent
   # needs the same displacement derivative as the surface normal.
   ids=np.unique(rear)
   depths,slopes=cover_relief(v[ids,1])
   v[ids,2]-=depths
   n[ids,1]+=slopes*n[ids,2]
   n[ids]=unit(n[ids])
   b.add('Carbon',p,n,rear)
   # Join the backing to the original aperture. An offset patch by itself
   # exposes the floor through the corners during oblique views.
   from acoustics import return_seal
   return_seal(b,v,p,rear)
 # arc fits in the upper third of the rear hatch, in its tilted plane
 a=unit(B+U*.399);x,y,_=frame(a)
 from dj_layout import shelf
 c=shelf(True)
 def arc(radius,offset=0):
  t=np.linspace(0,pi,87 if b.hi else 45)
  return c+radius*(np.cos(t)[:,None]*R+np.sin(t)[:,None]*y)+offset*a
 b.tube('Turntable',arc(.38),.099,sides=22)
 b.tube('Acoustic green',arc(.38,.096),.008,sides=7)
 b.tube('Rear trace',arc(.483,.036),.0089,sides=7)
 b.tube('Rear trace',arc(.275,.052),.0109,sides=7)
 # Accordion ribs around the sub enclosure
 for j,t in enumerate(np.linspace(.035,pi-.035,163 if b.hi else 118)):
  spoke=R*cos(t)+y*sin(t);p=c+.38*spoke
  b.ring(('Copper band' if sin(t)>.4 and j%8 else 'Rib') if j%5 else 'Turntable',p,np.cross(a,spoke),.0989,.0034 if b.hi else .0049,26,sides=4)
 for s in [-1,1]:
  b.lathe('Spun alloy',c+R*.38*s,y,[(.116,-.029),(.118,.004),(.114,.055),(.102,.058)],36)
  b.ring('Mint',c+R*.38*s+y*.053,y,.109,.005,40)
  b.glow(c+.481*(.52*R*s+.853*y)+a*.09,'00ff4c',.33,.82)
 platter(b,c,y,a)
 # Five transducers around each side, a triple lower bank and a quad in each quarter window
 for s in (-1,1):
  for driver in upper(s,True):speaker(b,*driver,'hatch')
  speaker(b,*lower(s,True),'bass')
  for driver in side_units(s,True):speaker(b,*driver,'side')
  # light guides at each side window
  path=np.array([[.649*s,1.523,-.018],[.657*s,1.531,-.51],[.661*s,1.562,-.916],[.704*s,1.48,-1.02],[.762*s,1.278,-1.079]])
  b.tube('Blue LED',path,.0052)
 speaker(b,*lower(0,True),'bass')
 from acoustics import rack
 rack(b)
 from acoustics import contour
 contour(b)
 for s in (-1,1):
  for j in range(2):
   p=np.array([s*.431,.534+j*.034,-1.474]);q=p+np.array([s*.265,.055,.016])
   b.bar('Gunmetal',p,q,.016,B)
   b.bar('Blue LED' if j==0 else 'Cyan',p+B*.008,q+B*.008,.005,B)
   for u in np.linspace(-.01,1.01,7):
    if b.hi:b.bolt(p+u*(q-p)+B*.012,B,.004)

def setup(b):
 bay(b)
 projectors(b,1,amber=True)
 for s in [-1,1]:
  a=unit(s*.22*R+U*.24+B)
  for j in range(2):
   p=np.array([s*.638-.005,.929+.075*j,-1.505+.018*j-.005*s])
   q=p+np.array([s*.182,0,.044])
   b.bar('Red acrylic',p,q,.024,a)
   b.bar('Stop',p+a*.006,q+a*.006,.017,a)
   b.bar('Brake',p+a*.014,q+a*.014,.009,a)
   if j==1:b.stop(.5*(p+q)+a*.022,a,.097)
  turn(b,np.array([s*.707-.005,.822,-1.533-.004*s]),a,.046)
  exhaust(b,[-.007+s*.201,.232,-2.039],B,.149,1.75)
  # Blue guide follows the flared wheel arches, then the swept belt line.
  p=np.array([[-1.325,.608],[-1.262,.704],[-1.126,.834],[-.959,.915],[-.792,.934],[-.624,.918],[-.442,.838],[-.301,.712],[-.19,.684],[.17,.665],[.55,.645],[.667,.684],[.793,.786],[.952,.849],[1.126,.87],[1.30,.839],[1.458,.77],[1.565,.65],[1.621,.532],[1.658,.372]])
  q=spline(p,105)
  # close up holes in the wheel arches before projecting
  D=b.surface(0,s)
  side=s*D.sample(q[:,1],q[:,0])
  side=np.maximum(side,np.where(q[:,0]>1.56,.784,.912))
  side=gaussian_filter(side,.85)
  xyz=np.stack([s*(side+.006),q[:,1],q[:,0]],1)
  b.tube('Cobalt fibre',xyz,.0117,sides=8)
  # Silver-blue edge light on the extreme wing tips
  path=np.array([[1.132,1.625,-.493],[1.063,1.964,-.707],[1.036,2.032,-.8],[1.014,2.086,-.947],[.977,2.146,-1.287],[.932,2.247,-1.849],[1.062,1.73,-1.584],[1.084,1.633,-1.473],[1.132,1.625,-.493]])
  path[:,0]=s*(path[:,0]-.003)-.004
  path[:,2]-=.006*(1+s)
  # Light guide on both edges of the wing end plate. A night track
  # camera can see its smooth inside face as well as the painted face.
  b.tube('Wing blade',path,.014,sides=9,closed=True)
  inset=path-s*.022*R
  b.tube('Wing blade',inset,.0106,sides=8,closed=True)
  b.sheet('Wing blade',np.stack([path,inset]),closed=True,flip=s<0)

  for j in range(5):
   # Individual 15 mm-segment bargraphs instead of the printed bars.
   def line(h):
    z=-.04+(j*.135)-.635*(h-.24)-.004*(1+s)
    x=(.936+.139*(h-.24)-.016*z)*s
    return np.array([x,h,z])
   low=.238-.003*j
   high=.543-.005*j
   first,last=line(low),line(high)
   wd=unit(np.cross(R,last-first))*.029
   b.tri('Void',[first+wd,first-wd,last-wd,last+wd],s*R)
   for k in range(16):
    t=(k+.07)/16;u=(k+.93)/16
    p=first+t*(last-first)+R*s*.002;q=first+u*(last-first)+R*s*.002
    tint='EQ limit' if k>=14 else 'EQ peak' if k>9 else 'EQ level'
    b.tri(tint,[p+.83*wd,p-.83*wd,q-.83*wd,q+.83*wd],s*R)
    b.geo[-1][4][:,1]=(j*16+k+.5)/80.
