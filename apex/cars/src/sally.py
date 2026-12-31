from optics import *
def setup(b):
 from stuttgart import lenses,fenders
 fenders(b);lenses(b)
 _,_,v,n,z,ff=b.part(7)
 D=Surface(v,ff,2,-1,selection=v[ff,2].mean(1)<-.5)
 for s in (-1,1):
  # The original light cover determines the exact three-dimensional wraparound.
  for row in range(8):
   d=.607+.009*row
   for x1,x2 in [(.427,.525),(.572,.791)]:
    t=np.linspace(x1,x2,26)
    x=t*s-.002;y=d+.038*(t-.45)
    f0=D.sample(x,y,True)
    points=D(x[f0],y[f0],.002)
    if len(points)>2:b.tube('Stop' if row%3 else 'Brake',points,.0026,sides=5)
  for row in range(3):
   t=np.linspace(.672,.79,14);x=t*s-.002;y=.705+.009*row+.045*(t-.45)
   f0=D.sample(x,y,True)
   if f0.sum()>2:b.tube('Beacon',D(x[f0],y[f0],.003),.002,sides=5)
  p=D(s*.643,.648,.02)
  b.stop(p,unit(B+.61*R*s+.43*U),.149)
  # Polished oval outlets and an internal liner
  exhaust(b,[s*.505-.002,.241,-2.104],B,.038,0,1.82,.76,back=1.4)
 from tail import cover
 cover(b)


