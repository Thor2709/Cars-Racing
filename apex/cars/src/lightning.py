from graphics import *
from optics import *
def sponsorbox(upper,right):
 if upper:
  boxes=[('piston',0,4,533,144),('nitro',548,25,950,121),
   ('mood',142,155,517,303),('revolt',546,130,932,224),
   ('gain',542,234,930,315),('stall',149,318,503,439),
   ('vitoline',538,325,872,467),('slug',192,456,514,587),
   ('gas',543,472,873,614),('idle',540,626,754,749)]
  w,h=954,754
 else:
  boxes=[('rpm',21,13,357,181),('small',383,29,666,172),('retread',4,203,365,321),('clutch',9,330,367,412),('leak',374,192,723,425)]
  w,h=729,434
 if right:boxes=[(label,w-r,y,w-x,q) for label,x,y,r,q in boxes]
 return bunch(w,h,boxes)
def repaint():
 im=Image.open('cache/4-0-4096.base').convert('RGB')
 a=np.array(im)
 # Pick up the local finish without deleting the black outline of the lightning bolt.
 fill=np.zeros_like(a[:,:,0])
 factor=4096/832
 for poly in [
  [(294,257),(294,222),(307,222),(307,176),(342,176),(343,192),(351,210),(383,210),(383,244),(399,244),(399,260),(294,260)],
  [(299,659),(399,659),(399,677),(383,677),(383,698),(363,714),(343,729),(343,745),(321,745),(321,731),(309,731),(309,697),(298,697)],
  [(321,117),(390,117),(390,134),(380,134),(380,148),(323,148)],
  [(321,777),(383,777),(383,792),(389,792),(389,812),(321,812)]]:
  cv2.fillPoly(fill,[np.round(np.array(poly)*factor).astype('i')],255)
 # Local eraser under the new vector inks
 col=np.array([218,23,12])
 x,y=np.meshgrid(np.arange(4096,dtype='f')/factor,np.arange(4096,dtype='f')/factor)
 for X,Y,T in [(387,236,13),(351,209,8),(319,697,4),(310,690,4),(391,135,4)]:
  q=((x-X)**2+(y-Y)**2<T*T)&((x>295)&(x<396))
  if Y!=236:continue
  fill[q]=255
 a[fill>0]=col
 pic=Image.fromarray(a)
 # Adjust the panel surfaces to give clear sticker reflections
 mr=Image.open('cache/4-0-4096.metal').convert('RGB')
 q=np.array(mr)
 q[fill>0]=[255,64,33]
 for r in [(95,341,158,397),(95,528,158,587),(81,24,171,79),(323,24,416,79)]:
  x0,y0,x1,y1=[int(x*factor) for x in r]
  w=q[y0:y1,x0:x1];Q=a[y0:y1,x0:x1]
  p=(Q[:,:,1].astype(float)>Q[:,:,0]*.58)&(Q.mean(2)>72)
  w[p]=[255,63,129]
 from ninetyfive import reprint
 pic,q=reprint(pic,q)
 from trade import varnish
 varnish(pic,q)
 for S in [4096,1024]:
  for ext,I in [('base',pic),('metal',Image.fromarray(q))]:
   I.resize((S,S),Image.Resampling.LANCZOS).save(f'textures/4-0-{S}.{ext}','JPEG',quality=96,subsampling=0)
def setup(b):
 from ninetyfive import foils
 foils(b)
 from trade import lettering
 lettering(b)
 for label,right,flags,fender,base in [
  ('Right',False,'h',(299,660,398,744),(322,777,388,810)),
  ('Left',True,'v',(295,177,399,259),(322,117,390,147))]:
  texbox(b,'Contingency '+label,sponsorbox(True,right),fender,832,832,flags)
  texbox(b,'Racing sponsors '+label,sponsorbox(False,right),base,832,832,flags)
 # side exit headers, curved into the black apron
 for s in [-1,1]:
  for h,z in [(.18,-.483),(.224,-.706)]:
   p=np.array([s*1.044,h,z])
   axis=unit(s*R-.18*F)
   exhaust(b,p,axis,.053,0,1.93,.901,'Platinum','Gunmetal',back=2.76)
   b.tube("Gunmetal",[p-axis*.072,p-axis*.267,p-axis*.375+F*.211+U*.036,p-axis*.627+F*.61+U*.167,p-axis*.733+F*.84+U*.266],.053,18,sides=11)
   for j in range(2):
    b.ring('Gunmetal',p-.016*axis,axis,.054+j*.001,.0016,30,aspect=2.03)
  for x,y,z in [(.757,.953,1.875),(.344,.86,2.086)]:
   bonnet(b,s*x,z)
  # tiny fasteners for the rear quarter window and wing hardware
  for z in [-1.003,-.911,-.816,-.722]:
   p=np.array([s*(.771-(abs(z)-.69)*.241),1.16,z])
   b.bolt(p,s*R,.0041)
  for z in np.linspace(-.339,.585,13):
   p=b.surface(0,s)(.285,z,.001)
   if abs(p[0])>.916:b.bolt(p,s*R,.003)
 braces(b)
 # recessed filler neck
 P=b.surface(0,1)
 c=P(1.179,-1.749,.011);a=P.normal(1.179,-1.749,.029)
 b.disc('Carbon',c,a,.054,.023,38)
 b.ring('Chrome',c+.002*a,a,.052,.003,40)
 b.ring('Alloy',c+.004*a,a,.044,.002,36)
 for t in np.arange(6)*tau/6:b.bolt(c+.005*a+.046*(cos(t)*F+sin(t)*unit(U-R*.446)),a,.0027)
if __name__=='__main__':repaint()


def braces(b):
 P=b.surface(2,-1)
 for k in range(-2,3):
  x=k*.327
  # Double-ended threaded steel link with clevis pins and two jam nuts.
  end=[]
  for h in [(1.215 if abs(k)==2 else 1.157),1.431]:
   c=P(x,h)
   n=unit(B+.16*U)
   q=c+.028*n
   b.disc('Seal',c+.002*n,n,.019,.011,27)
   b.lathe('Platinum',c,n,[(.018,-.001),(.018,.004),(.014,.009),(.013,.026),(.0146,.03),(.011,.034),(0,.034)],32)
   b.ring('Gunmetal',c+n*.034,n,.01,.0011,30)
   b.bolt(c+.036*n,n,.0064)
   end.append(q)
  c,d=end
  n=unit(d-c)
  r=.0096
  b.tube('Chrome',[c,d],.0041,sides=14)
  b.lathe('Alloy',c,n,[(.0067,.027),(r,.032),(r,np.linalg.norm(d-c)-.032),(.0067,np.linalg.norm(d-c)-.027)],16)
  for c0,k0 in [(c,1),(d,-1)]:
   a=n*k0
   b.disc('Platinum',c0+a*.028,a,.0106,.008,6)
   if b.hi:
    for j in range(4):b.ring('Alloy',c0+a*(.013+j*.0018),a,.00476,.00059,21,sides=5)
 # The circular opening immediately above the pale reflector in the reference.
 c=P(.498,1.114,.043)
 b.lathe('Gunmetal',c,B,[(.026,-.055),(.026,-.004),(.023,-.002),(.023,-.022)],28)
 b.ring('Alloy',c,B,.0255,.0024,41)
 b.disc('Void',c-.008*B,B,.0233,0,29)
 b.ring('Carbon',c-.005*B,B,.017,.003,31)
 # Beneath the rear valance, a light-coloured strapped box and two diagonal braces.
 c=np.array([0,.567,-2.066])
 b.lathe('Alloy',c,B,[(.131,-.535),(.13,-.018),(.125,-.004),(.117,0),(0,0)],56,aspect=3.53,shape=.109)
 for k in [-1,0,1]:
  b.lathe('Platinum',c+R*.235*k,B,[(.134,-.571),(.135,-.016),(.128,.005),(.117,.009),(0,.009)],36,aspect=.218,shape=.094)
  b.bolt(c+R*.235*k+B*.012-U*.093,B,.006)
  if k:b.tube('Gunmetal',[c+R*.327*k-U*.086,c+R*.599*k-U*.146,c+R*.819*k-U*.186+F*.42],.016,sides=10)
def bonnet(b,x,z):
 P=b.surface(1,1)
 p=P(x,z,.001)
 a=P.normal(x,z,.017)
 d,h,_=frame(a,F)
 b.disc('Seal',p,a,.0235,.006,38)
 b.lathe('Chrome',p,a,[(.0215,-.002),(.021,.002),(.019,.0026),(0,.0026)],41)
 b.ring('Gunmetal',p+.002*a,a,.015,.0013,26)
 b.disc('Platinum',p+.009*a,a,.0048,.0066,20)
 if b.hi:
  for j in range(4):b.bolt(p+.0032*a+(d*cos(j*pi/2)+h*sin(j*pi/2))*.0177,a,.00144)
 b.tube('Alloy',[p+a*.007-d*.007,p+a*.007+d*.021+h*.005,p+a*.007+d*.029-h*.003,p+a*.007+d*.018-h*.006,p+a*.007+d*.011-h*.003,p+a*.007-d*.008-h*.0032],.00115,20,sides=5)
