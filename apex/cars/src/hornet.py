"""Steel wheels, hand-set pit team livery and a removable radio rig for Doc."""
from form import *
from labels import typeface,svg
from PIL import Image,ImageDraw
import wheels
def red(b,c,a,h):
 b.spec('Signal','b8191a',.328,.261)
 b.spec('Carmine','97141a',.281,.32)
 def profile(mat,points):b.lathe(mat,c,a,np.array(points)*h,91)
 # Two rolled beads, a deep-drawn centre disc and a recessed bolting pad.
 profile('Seal',[(1.01,-.572),(.95,-.076),(.89,-.059),(.729,-.28),(0,-.391)])
 profile('Carmine',[(1.016,-.027),(1.013,-.003),(1.001,.007),(.953,.003),(.927,-.039),(.917,-.085),(.899,-.113),(.867,-.134),(.815,-.127),(.776,-.098),(.754,-.096),(.703,-.14),(.695,-.246),(.66,-.268)])
 profile('Signal',[(.674,-.237),(.653,-.201),(.617,-.168),(.57,-.093),(.555,-.066),(.522,-.037),(.48,-.029),(.44,-.036),(.41,-.064),(.385,-.114),(.349,-.142),(0.,-.142)])
 for d,z,r in [(.982,.009,.012),(.77,-.103,.011),(.48,-.032,.01)]:
  b.ring('Signal',c+z*h*a,a,d*h,r*h,73,sides=5)
 b.disc('Ink',c-.121*h*a,a,.177*h,.01,28)
 b.disc('Seal',c-.098*h*a,a,.143*h,.025,31)
 x,y,a=frame(a)
 for j in range(5):
  t=tau*j/5+.31
  p=c+h*(.277*(x*cos(t)+y*sin(t))-.117*a)
  b.disc('Seal',p,a,.066*h,.031*h,19)
  b.disc('Gunmetal',p+h*.033*a,a,.058*h,.033*h,6)
  b.disc('Carbon',p+h*.036*a,a,h*.03,.014*h,13)
 p=c-.89*h*x
 b.tube('Seal',[p-.018*a,p+.004*a-y*.005,p+.011*a-y*.019],.0038,9,sides=6)

def lettering():
 W,H=2180,633
 gold='#ffbf31';red='#e33a2e';white='#fff4e9'
 # Vary the cap height along an arc, then place the decal in body coordinates.
 img=Image.new('RGBA',(W,H))
 for word,x0,edge in [('FABULOUS',46,1059),('HUDSON',1146,2116)]:
  space=(edge-x0)/len(word)
  for j,ch in enumerate(word):
   x=round(x0+space*j);y=31+round(37*(x/W-.63)**2)
   height=round(241+283*max(0,1-x/780)**1.48)
   typeface(img,ch,x,y,round(space*.872),height,white,italic=True,outline=(red,9),edge=6)
 typeface(img,'HORNET',525,334,1235,264,gold,italic=True,outline=(red,9),edge=8)
 return img
def number():
 s='<path d="M10 7 H107 V36 H43 V68 H84 Q109 68 109 97 V154 Q109 182 83 182 H28 Q7 182 7 160 V123 H39 V147 Q40 152 46 152 H71 Q77 152 77 145 V105 Q77 99 70 99 H8 Z M126 22 L149 7 H178 V152 H202 V182 H119 V152 H145 V47 L125 56 Z"/>'
 return svg(218,197,f'<g transform="translate(8 4) skewX(-3)" stroke-linejoin="round" stroke="#e2341e" stroke-width="9" fill="#fec33c">{s}</g><g fill="#ffbf35" transform="translate(8 4) skewX(-3)">{s}</g>',4)
def little():
 pic=Image.new('RGBA',(1180,130))
 typeface(pic,'TWIN',21,40,386,75,'#fff4de',outline=('#e13525',5))
 typeface(pic,'H',425,11,174,106,'#fff4de',outline=('#e13525',5),edge=6)
 typeface(pic,'-POWER',622,41,529,74,'#fff4de',outline=('#e13525',5))
 return pic
def shield():
 # Crossed chequered flags, laurel wreath, Hudson triangle and three small stars.
 flag=''
 for i in [-1,1]:
  s=f'<g transform="translate(162 70) scale({i} 1)"><path d="M-4 180 L-105 -43" stroke="#f1e3bd" stroke-width="6"/>'
  for r in range(5):
   for c in range(7):
    color='#363642' if (r+c)%2 else '#fcf4d0'
    x=-104+11*c;y=-38-r*0+12*r+6*cos(c*1.166)+4*c
    s+=f'<path d="M{x} {y} l11 4 6 13 -11 -4 Z" fill="{color}"/>'
  flag+=s+'</g>'
 return svg(336,280,flag+'''<circle cx="162" cy="140" r="96" fill="#efecd2" stroke="#f3d69b" stroke-width="6"/>
 <circle cx="162" cy="140" r="84" fill="#232f60" stroke="#987235" stroke-width="8"/>
 <circle cx="162" cy="140" r="62" fill="#cc2b21" stroke="#fff7c8" stroke-width="5"/>
 <path d="M116 118 H208 L162 191 Z" fill="#1a3163" stroke="#f9c342" stroke-width="6"/>
 <path d="M147 122 V149 M177 122 V149 M147 137 H177" stroke="#fff6c0" stroke-width="7"/>
 '''+''.join(f'<circle cx="{162+72*cos(j*.314)}" cy="{140+72*sin(j*.314)}" r="4.1" fill="#ffc341"/>' for j in range(20)),3)
def roof():
 pic=Image.new('RGBA',(1546,149))
 for x in (0,1348):
  pic.alpha_composite(number().resize((184,148)),(x,0))
 typeface(pic,'HUDSON HORNET',227,40,1069,72,'#fff3dc')
 return pic
def addPaint(b):
 # Create a panel from the projection of every print onto the actual contour.
 # At a few isolated trim seams, avoid bridging in front of the chrome strip.
 def add(key,ink,surface,A,D):
  if key not in b.decals:
   if not b.hi:ink=ink.resize(tuple(round(n*.59) for n in ink.size),Image.Resampling.LANCZOS)
   b.decals[key]=(ink,dict(rough=.278,metal=.094,coat=.56,alphaMode="MASK",alphaCutoff=.376))
  n=b.seq(max(23,int(abs(A[1]-A[0])*112)))
  m=b.seq(max(21,int(abs(D[1]-D[0])*141)))
  u,v=np.meshgrid(np.linspace(0,1,m),np.linspace(0,1,n))
  if surface is side:
   # Project through the door and the moulding, clipping each original triangle
   # to the print boundary. Retain the full folding of the longitudinal seam.
   ms,ws,vs,ns,ts,fs=b.prime
   base=np.asarray(Image.open('cache/6-0-1024.base').convert('RGB'))
   iu,iv=np.floor(np.mod(ts[fs].mean(1),1.)*base.shape[1::-1]).astype('i').T
   red,green,blue=base[iv,iu].T.astype(int)
   visible=(vs[fs,0].mean(1)*s>.587)&(ns[fs,0].mean(1)*s>-.12)
   visible&=(blue>red+4)|(blue<113)
   from graphics import texbox
   temp=b.prime
   # UV uses U longitudinal, V vertical. The winding varies with the sign
   # of the side of the car in local space.
   chart=np.c_[(vs[:,2]-D[0])/(D[1]-D[0]),(vs[:,1]-A[0])/(A[1]-A[0])]
   b.prime=(ms,ws,vs,ns,chart,fs[visible])
   texbox(b,key,ink,(0,0,1,1),1,1,offset=.00146)
   b.prime=temp
   return
  S=surface(A[0]+(A[1]-A[0])*v,D[0]+(D[1]-D[0])*u)
  N=unit(np.cross(np.gradient(S,axis=1),np.gradient(S,axis=0)))
  b.sheet(key,S,np.stack([u,v],2),flip=np.median((S*N).sum(2))<0)
 _,_,v,n,t,f=b.prime
 x,y,z=v[f].mean(1).T
 for s in [-1,1]:
  side=None
  def along(z,r):return [z+s*r*.5,z-s*r*.5]
  add('Hudson Hornet',lettering(),side,[.942,.359],along(-.045,2.295))
  add('Stock 51',number(),side,[.858,.436],along(-1.618,.397))
  add('Championship',shield(),side,[.989,.786],along(1.51,.26))
  H=b.surface(1,1)
  def fender(x,z):return H(x,z,.0037)
  def shoulder(x,z):return H(x,z,.0027)
  add('Twin H-Power',little(),fender,[s*.409,s*.614],along(1.511,.792))
  add('Cantrail',roof(),shoulder,[s*.523,s*.608],along(.083,.893))


def headset(b):
 b.spec('Leather','1b1418',.518,.081)
 b.spec('Cup','282222',.49,.136)
 b.spec('Microphone','221f23',.68,.037)
 p=spline([[-.965,1.477,.262],[-.907,1.612,.262],[-.682,1.691,.262],[-.373,1.733,.262],[0,1.74,.262],[.373,1.733,.262],[.682,1.691,.262],[.907,1.612,.262],[.965,1.477,.262]],67)
 p[:,1]-=.061*(1.-.46*np.abs(p[:,0])**3)
 # Aluminium spring under the padded band.
 for k in [-1,1]:b.tube('Gunmetal',p+k*F*.061,.008,sides=9,up=F)
 b.sheet('Gunmetal',np.stack([p-.066*F,p+.066*F]))
 u=p[7:-7]
 t=np.linspace(0,tau,27)
 normal=unit(np.cross(F,np.gradient(u,axis=0)))
 edge=np.sign(np.sin(t))*abs(np.sin(t))**.611
 P=u[:,None,:]+normal[:,None,:]*(.065*edge[None,:,None]-.041)+F*(.128*np.cos(t)[None,:,None])
 b.sheet('Leather',P,closed=True)
 for j in [-1,1]:b.tube('Cup',u+F*.115*j-normal*.036,.0031,sides=6)
 for s in [-1,1]:
  a=unit(R*s+.326*U+.023*F);mid=np.array([s*.951,1.363,.259])
  x,y,a=frame(a)
  # Circumaural pads, hard casing, bezel and two pivots.
  b.lathe('Leather',mid,a,[(.191,-.16),(.223,-.132),(.247,-.096),(.253,-.055),(.248,-.034),(.227,-.013),(.151,-.009),(.123,-.053),(.117,-.103)],85,aspect=.876,shape=.81)
  b.ring('Cup',mid-.062*a,a,.25,.0033,78,aspect=.88,shape=.81)
  b.lathe('Seal',mid,a,[(.229,-.025),(.232,.006),(.228,.016),(.204,.018),(0,.018)],72,aspect=.906,shape=.81)
  b.lathe('Cup',mid,a,[(.212,.011),(.221,.019),(.219,.042),(.203,.089),(.174,.117),(.13,.137),(.067,.148),(0,.15)],79,aspect=.947,shape=.751)
  b.ring('Carbon',mid+.043*a,a,.216,.004,69,aspect=.959,shape=.79)
  b.ring('Leather',mid+.105*a,a,.167,.006,59,aspect=.907,shape=.841)
  for j in [-1,1]:
   q=mid+x*.202*j+a*.035
   side=np.array([[0,0,0],[0,.128,-.022],[-.042,.212,-.078],[-.043,.241,-.141],[-.038,.245,-.209]])
   Z=q+side[:,0:1]*a+side[:,1:2]*y+side[:,2:]*x*j
   path=spline(Z,27)
   b.tube('Alloy',path,.012,sides=8)
   b.bar('Platinum',q-.01*y,q+.11*y,.013,x*j)
   b.disc('Gunmetal',q+x*.023*j,x*j,.017,.043,20)
   b.bolt(q+x*.026*j,x*j,.008)
  if s<0:continue
  joint=mid-y*.165+x*0+a*.074
  b.ring('Alloy',joint,a,.024,.0059,24)
  b.disc('Gunmetal',joint+.011*a,a,.022,.046,27)
  b.bolt(joint+.015*a,a,.0134)
  bend=np.array([1.129,.73,1.413]);tip=np.array([.885,.417,2.425]);couple=np.array([1.12,.942,.734])
  # Folding radio boom with tension spring and twin leads.
  for sign in [-1,1]:
   b.tube('Alloy',[joint+U*.018*sign,couple+U*.015*sign],.0064,sides=7)
   b.tube('Gunmetal',[couple+U*.028*sign,bend+U*.021*sign],.008,sides=8)
   b.tube('Gunmetal',[bend+U*sign*.033,tip+U*sign*.017],.007,sides=7)
  b.tube('Carbon',[couple,bend],.027,sides=12)
  cable=spline([joint,couple-.044*U,bend+U*.017,.436*bend+.564*tip-.011*U,tip],41)
  b.tube('Seal',cable,.007,sides=7)
  for q in [bend,couple,tip]:
   b.tube('Chrome',[q-U*.048,q+U*.048],.015,sides=11)
   b.bolt(q+U*.048,U,.011)
  n=unit(tip-bend)
  b.lathe('Microphone',tip+n*.049,n,[(.0,-.071),(.063,-.061),(.082,-.02),(.085,.041),(.067,.09),(.043,.108),(0,.113)],43,aspect=1.15)
  b.ring('Cup',tip+n*.089,n,.086,.0027,48,aspect=1.15)
def setup(b):
 b.pivots={'Red'+s:b.hubs[w+1] for w,s in enumerate(['RR','FR','RL','FL'])}
 for key,fn in [('Fabulous',addPaint),('Headset',headset)]:
  b.pivots[key]=np.zeros(3)
  b.w=4+len(b.pivots)
  fn(b)
 b.w=0

