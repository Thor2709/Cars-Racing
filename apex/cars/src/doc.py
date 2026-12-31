from optics import *
from labels import flat,typeface,svg
from PIL import Image
def setup(b):
 import saloon
 saloon.setup(b)
 import hornet
 hornet.setup(b)
 # Round sealed beam lights with parallel prisms in their glass
 for s in (-1,1):
  c=np.array([s*.742,.886,2.309])
  a=unit(F+s*R*.079+.035*U)
  lamp(b,c,a,.089,'Dipped',base='Platinum',halo='Chrome',flute=True)
  b.head(c+.023*a,a,.112)
  # outer bezel and three recessed retaining screws
  b.ring('Chrome',c+.004*a,a,.108,.0058,68)
  for t in np.arange(3)*tau/3+pi*.5:
   b.bolt(c+.009*a+.103*(R*cos(t)+U*sin(t)),a,.0042)
  # lower fog lamps, cast metal surround
  p=np.array([s*.792,.585,2.292])
  a=unit(F+.34*R*s)
  x0,y0,a=frame(a)
  b.lathe("Chrome",p,a,[(.041,-.054),(.043,-.018),(.04,-.001),(.035,.006),(.033,.006),(.03,-.005),(0,-.005)],44,shape=.218,aspect=1.87)
  b.lathe("Porcelain",p,a,[(.032,-.008),(.032,.002),(.026,.006),(0,.008)],36,shape=.201,aspect=1.834)
  for j in range(-7,8):
   o=p+.00731*j*x0+.0086*a
   b.bar("Dipped",o+.023*y0,o-.023*y0,.00264,a)
  for sign in (-1,1):b.bolt(p+.063*x0*sign+.007*a,a,.0031)
  # die cast side trim medallion
  x=s*1.022;h=.584;z=1.145
  p=b.surface(0,s)(h,z,.003)
  b.bar('Chrome',p-.092*F,p+.092*F,.014,R*s)
  b.bar('Red acrylic',p-.065*F+.008*R*s,p+.065*F+.008*R*s,.009,R*s)
  for dk in [.031,.064]:
   p0=p+dk*F+.013*s*R
   b.tube("Platinum",[p0+.021*U+.019*F,p0-.024*U-.006*F],.004,sides=6)
  b.tube("Alloy",[p+.083*F+.0075*s*R,p+.122*F+.0075*s*R-U*.001],.0043,sides=6)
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
 # Hudson triangular escutcheon and raised enamel inserts
 q=np.array([0,.858,2.465])
 b.disc('Chrome',q,F,.057,.018,51)
 b.disc('Red acrylic',q+F*.004,F,.048,.004,48)
 b.tri('Gunmetal',[q+np.array([x,y,.005]) for x,y in [(-.041,.025),(0,-.045),(.041,.025)]],F)
 b.tube('Platinum',[q+np.array([x,y,.006]) for x,y in [(-.038,.022),(.038,.022),(0,-.041),(-.038,.022)]],.0024,sides=6)
 for x in [-.011,.011]:b.tube('Platinum',[q+np.array([x,-.012,.006]),q+np.array([x,.016,.006])],.0023,sides=6)
 b.tube('Platinum',[q+np.array([-.011,.004,.006]),q+np.array([.011,.004,.006])],.0023,sides=5)
 logo=Image.new('RGB',(672,129),'#a41214')
 typeface(logo,'HUDSON',31,22,610,85,'#fcf1d5',edge=1)
 b.decals['Hudson lettering']=(logo,dict(metal=.33,rough=.273))
 flat(b,'Hudson lettering',np.array([-.001,.682,-2.282]),unit(B+.23*U),.194,.04)
 exhaust(b,[-.471,.241,-2.327],B,.035,0,1.,1.,'Chrome',back=1.17)

