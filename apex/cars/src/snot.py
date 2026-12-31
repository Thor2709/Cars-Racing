from optics import *
from labels import *
def setup(b):
 import injector
 import shaker
 shaker.grille(b)
 injector.setup(b)
 import quarter
 quarter.setup(b)
 # The narrow horizontal grille bars sit in front of the yellow headlamps.
 for s in [-1,1]:
  for j in range(2):
   p=np.array([s*(.621+.15*j),.646,2.184-.033*j])
   a=unit(F+s*.219*R)
   lamp(b,p,a,.064 if not j else .057,'Dipped',halo='Dipped',flute=True)
   b.head(p+F*.066,a,.061)
  # Flush hood pins and chromed side markers
  D=b.surface(1,1)
  for x,z in [(.72,2.014),(.438,1.121)]:
   p=D(s*x,z,.003)
   b.disc('Platinum',p,U,.017,.008,19)
   b.bolt(p+U*.004,U,.006)

