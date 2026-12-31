"""Tail light cartridges, plate recess and exhaust outlets on Boost."""
from optics import *
from boost_layout import strip,stop_bank,flange,lip
def rounded(center,X,Y,width,height,radius,points):
 # Tangent corners in an arbitrary plane. Close once, avoiding the
 # zero-length segments a repeated corner can generate.
 path=[]
 for i,(ax,ay)in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
  th=np.linspace(i*pi*.5,(i+1)*pi*.5,points)
  path.extend(center+((width*.5-radius)*ax+radius*np.cos(th))[:,None]*X+
                    ((height*.5-radius)*ay+radius*np.sin(th))[:,None]*Y)
 return np.array([*path,path[0]])
def dot(b,p,a,r,kind='Brake'):
 # Moulded caps on the LED board. A coarse cap is retained at race LOD.
 if b.hi:
  b.lathe(kind,p,a,[(r*1.11,-r*.45),(r,0),(r*.795,r*.266),(r*.48,r*.43),(0,r*.5)],9)
 else:b.lathe(kind,p,a,[(r*1.093,-r*.37),(r*.922,r*.159),(0,r*.528)],7)
def cartridge(b,p,a,r,index):
 x,y,a=frame(a)
 n=58 if r>.045 else 39
 b.lathe('Deep red',p,a,np.array([(1.09,-.27),(1.08,-.07),(1.04,.035),(.96,.09),(.88,.023),(.84,.006),(0,-.003)])*r,n)
 b.ring('Smoked chrome',p+.062*r*a,a,.985*r,.032*r,n,sides=7)
 b.disc('Red acrylic',p+.024*r*a,a,r*.89,.112*r,n)
 # The visible holes form a ring, a narrow unlit band and a central
 # amber field. Use staggered radii to avoid stacks of radial spokes.
 outer=[(22,15),(24,16),(34,29)][index]
 rows=[(.923,outer[0]),(.786,outer[1]),(.42,(12,13,17)[index]),(.267,8)]
 if index==2:rows=[(.932,34),(.805,30),(.665,24),(.366,14),(.211,8)]
 for row,(rad,num) in enumerate(rows):
  path=p+a*(.09 if row<2 else .102)*r
  b.ring('Lamp carrier',path-.021*r*a,a,rad*r,.00165,n,sides=5)
  for t in (np.arange(num)+.5*(row%2))*tau/num:
   z=path+rad*r*(cos(t)*x+sin(t)*y)
   dot(b,z,a,.00298 if row<2 else .00279,'Brake'if row>1 else 'Stop')
 b.disc('Lamp carrier',p+.081*r*a,a,r*.158,.022*r,16)
 dot(b,p+.106*r*a,a,.003)
 if index==2:b.stop(p+a*.017,a,.092)
def amber_bar(b,s):
 c=strip(s);a=unit(B+.115*U+s*R*.142)
 x,y,a=frame(a)
 # Three bright lines sit behind two loops. End points are rounded.
 band=rounded(c,x,y,.126,.027,.008,6)
 b.tube('Deep red',band,.006,sides=7,closed=True)
 b.tri('Red acrylic',[c+x*i*.059+y*j*.0135 for i,j in [(-1,-1),(-1,1),(1,1),(1,-1)]],a)
 for j in (-1,0,1):
  q=c+y*j*.009+a*.005
  b.bar('Lamp carrier',q-x*.062,q+x*.062,.003,a)
  for k in range(-8,9):dot(b,q+x*(k*.00704)+.0033*a,a,.00272)
 for t in [-1,1]:
  for j in [-.0046,.0046]:dot(b,c+t*.061*x+y*j+.008*a,a,.00262)
def surround(b):
 # Recess and light pipe outside the original plate. The painted bumper
 # changes depth at the sill. Keep the bottom return within the flat.
 c=np.array([0.,.627,-1.52])
 def loop(width,height,r,depth):
  path=rounded(c,R,U,width*.982,height*.92,r,9 if b.hi else 6)
  path[:,2]+=depth
  path[:,2]-=np.clip((path[:,1]-.719)/.019,0,1)*.005
  return path
 b.sheet('Shadow enamel',np.stack([loop(.546,.23,.048,.008),loop(.538,.225,.042,-.003),loop(.517,.209,.038,-.004),loop(.505,.2,.033,.004)]),closed=True,flip=True)
 b.tube('Amethyst tube',loop(.521,.212,.038,-.0063),.0055,sides=9,closed=True)
 b.tube('Chrome',loop(.539,.229,.045,.0002),.0022,sides=6,closed=True)
 # Raised black plate carrier. Four corner studs and a bent top shield
 # leave the text and the small date labels visible.
 p=np.array([0.,.62,-1.522])
 rim=rounded(p,R,U,.323,.163,.012,9)
 b.tube('Smoked chrome',rim,.0082,sides=8,closed=True)
 b.tube('Seal',rim+.005*B,.0053,sides=8,closed=True)
 mask=np.array([[-.138,.7],[-.119,.7],[-.092,.689],[.092,.689],[.119,.7],[.138,.7]])
 peak=np.array([[-.138,.7],[-.119,.694],[-.092,.681],[.092,.681],[.119,.694],[.138,.7]])
 upper=np.c_[mask[:,0],np.zeros(len(mask))+.701,np.zeros(len(mask))-1.523]
 peak=np.c_[peak,np.zeros(len(mask))-1.534]
 b.sheet('Plate shield',np.stack([upper,peak,peak+.004*F]),flip=True)
 b.tube('Gunmetal',peak,.0027,sides=6)
 for s in (-1,1):
  p=lip(s)+U*.010
  b.glow(p+.025*B,'9915ff',.144,.772)
  for j in [-1,1]:
   z=np.array([s*.095,.62+j*.081,-1.533])
   b.disc('Smoked chrome',z,B,.008,.004,16)
   b.bolt(z+.0009*B,B,.0046)
def install(b):
 for k,c,r,m in [('Deep red','340a15',.23,.44),('Plate shield','120e19',.201,.52),('Lamp carrier','872509',.288,.211),('Shadow enamel','735795',.252,.434),('Smoked chrome','282131',.162,.76),('Ceramic blue','171f34',.146,.624)]:
  b.spec(k,c,r,m)
 b.spec('Brake','ff7017',.197,.276,'ff880a',4.63)
 b.spec('Stop','e8530c',.213,.246,'ff650a',3.58)
 b.spec('Amethyst tube','9632ff',.174,.17,'a20aff',1.82)
 b.spec('Air gap','732dbb',.255,.4,'3163fb',1.37)
 surround(b)
 # The source's moulded backplane stays in its original recess. Mirror
 # the paint edge for the dark socket rather than laying on a flat box.
 m,w,v,n,t,f=b.part(1)
 b.add('Deep red',v+B*.003,n,f)
 for s in (-1,1):
  for j,(p,a,r) in enumerate(stop_bank(s)):cartridge(b,p,a,r,j)
  amber_bar(b,s)
def pod(b,s,p,a):
 # The smooth rear body tapers into the rectangular port. Its lower
 # apron is a second part that turns up under the black ceramic collar.
 x,y,a=frame(a)
 n=65 if b.hi else 37
 ph=np.linspace(0,tau,n)
 def ring(z,r,h,d,offset=0,power=.423):
  i,j=np.cos(ph),np.sin(ph)
  q=np.sign(i)*abs(i)**power;v=np.sign(j)*abs(j)**power
  return p+z*a+x*(r*q+s*offset)[:,None]+y*(d+h*v)[:,None]
 rack=[(-.601,.101,.109,.005,.002,.552),(-.457,.135,.138,.019,.009,.505),(-.358,.161,.154,.03,.014,.488),(-.282,.174,.166,.029,.015,.483),(-.20,.173,.162,.022,.012,.466),(-.153,.161,.155,.013,.009,.454),(-.108,.157,.151,.009,.006,.427),(-.082,.153,.145,.006,.005,.411),(-.078,.143,.142,.005,.003,.412)]
 skin=np.array([ring(*v)for v in rack])
 b.sheet('Ceramic blue',skin,closed=True)
 b.tube('Gunmetal',skin[-3]+.0012*a,.0032,sides=6,closed=True)
 b.tube('Black ceramic',skin[-1],.0044,sides=7,closed=True)
 # Continuous lower shell with a clear return on each side of the tip.
 rail=np.linspace(-1,1,25 if b.hi else 13)
 bottom=[]
 for z,r,h,up in [(-.56,.156,-.135,.087),(-.423,.182,-.149,.072),(-.338,.195,-.154,.054),(-.234,.191,-.16,.046),(-.155,.182,-.16,.039),(-.074,.173,-.156,.026),(-.056,.17,-.151,.023),(-.055,.17,-.137,.012)]:
  bottom.append(p+a*z+r*rail[:,None]*x+(h+up*abs(rail)**5)[:,None]*y)
 bottom=np.asarray(bottom)
 uv=np.stack([bottom[:,:,0]/.157,bottom[:,:,2]/.157],axis=-1)
 b.sheet('Carbon twill',bottom,uv)
 b.sheet('Carbon twill',bottom-.0032*U,uv,flip=True)
 for q in (bottom[:,0],bottom[:,-1],bottom[-1]):
  b.tube('Gunmetal',q,.0027,sides=6)
 # A lip of chamfered carbon bridges the gap between the upper rear
 # bumper and the broad end of the outlet fairing.
 z=np.linspace(-1,1,35 if b.hi else 19)
 points=[]
 for station,bias,depth in [(.313,.035,.055),(.27,.039,.077),(.218,.033,.079),(.186,.023,.074),(.162,.018,.055),(.163,.008,.054),(.198,.009,.059)]:
  v=p-station*a+U*(.139+bias*.886+depth*.54*np.clip(1.-abs(z)**3,0,1))[:,None]+R*s*(.192*z+.004)[:,None]
  points.append(v-.039*R*s*np.clip(z[:,None],0,1)**4)
 points=np.asarray(points)
 b.sheet('Carbon twill',points,np.stack([points[:,:,0],points[:,:,2]+.27*points[:,:,1]],-1)/.155,flip=s>0)
 b.tube('Cermet',points[-1],.0032,sides=7)
