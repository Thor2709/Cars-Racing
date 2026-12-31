from optics import *
from labels import flat,typeface,svg
from PIL import Image
def setup(b):
 import saloon
 saloon.setup(b)
 import hornet
 hornet.setup(b)
 import hudson
 hudson.setup(b)
 for s in (-1,1):
  # Teardrop, ribbed tail lamp in a chrome bezel
  c=np.array([s*.667,.556,-2.379])
  a=unit(B+.095*R*s+.071*U)
  b.lathe('Chrome',c,a,[(.089,-.052),(.098,-.029),(.095,-.008),(.087,-.003),(.08,-.006)],57,aspect=.394,shape=.77)
  b.lathe('Red acrylic',c,a,[(.082,-.009),(.081,0),(.068,.004),(0,.01)],44,aspect=.394,shape=.8)
  for j in range(16):
   y=(j-7.5)*.009
   l=.029*np.sqrt(1-(y/.077)**2)
   p=c+y*U+.013*a
   b.bar('Brake' if j%4==0 else 'Stop',p-R*l,p+R*l,.0028,a)
  b.stop(c+.01*a,a,.064)
  # Fasteners at each bumper overrider
  for r in [.226,.539]:
   p=b.surface(2,-1)(r*s,.401,.004)
   b.bolt(p,B,.0084)
 logo=Image.new('RGB',(672,129),'#a41214')
 typeface(logo,'HUDSON',31,22,610,85,'#fcf1d5',edge=1)
 b.decals['Hudson lettering']=(logo,dict(metal=.33,rough=.273))
 flat(b,'Hudson lettering',np.array([-.001,.682,-2.282]),unit(B+.23*U),.194,.04)
 exhaust(b,[-.471,.241,-2.327],B,.035,0,1.,1.,'Chrome',back=1.17)
