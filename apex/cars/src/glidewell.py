"""Chrome wheel set on the supplied Hudson. Coordinates in the rotating frame."""
from form import *
from labels import svg
from PIL import Image,ImageDraw

def mould(b):
 if 'Glidewell sidewall' in b.decals:return
 # Trace the word in the unwrapped parked wheel. The opposing mark shares
 # the drawing. Both curve with the rubber, independent of camera orientation.
 # Arc centre is 0.131 turns from the rear seam, prior to rolling.
 path=('M45 28 C52 0 30 1 17 24 S8 61 27 54 Q39 49 44 33 L30 36 M43 33 C41 49 37 56 47 50 Q65 41 75 16 Q85 -9 66 12 Q58 21 52 42 C45 67 72 46 76 36 L81 26 L71 46 Q67 62 86 46 '
       'M85 17 h.2 M110 33 Q103 21 92 37 C74 60 98 60 108 42 L131 8 L114 35 Q99 65 126 46 C155 37 151 20 135 32 C121 43 118 68 151 43 L164 27 Q131 83 175 34 L180 28 Q151 78 191 36 Q202 20 201 30 Q193 47 204 39 C222 31 220 25 212 28 C195 38 189 69 222 44 Q240 30 247 10 Q238 5 224 37 Q211 70 244 41 Q260 24 265 8 C261 -1 234 45 244 52 Q250 57 265 41')
 mark=svg(278,68,'<g transform="translate(1,4)"><path fill="none" stroke="white" stroke-width="6.2" stroke-linecap="round" stroke-linejoin="round" d="'+path+'"/></g>',4).getchannel('A')
 q=Image.new('RGB',(4096,320),'#d6cbb4')
 pen=ImageDraw.Draw(q)
 for y,c in [(7,'#ae9c88'),(14,'#e1d7bc'),(181,'#bdaf9a'),(186,'#f3e7d2'),(198,'#baac98'),(202,'#e7dac3'),(231,'#a6977e'),(237,'#e0d1b7'),(264,'#ad9d8c')]:
  pen.line((0,y,4095,y),fill=c,width=3)
 mark=mark.resize((504,124),Image.Resampling.LANCZOS)
 for x in (536,2584):
  for dx,dy,color in [(3,6,'#887c68'),(-3,-5,'#fbefda'),(0,0,'#cfc2ae')]:
   q.paste(color,(x-252+dx,36+dy,x+252+dx,160+dy),mark)
 # The two mould lines, typographic bevel and rubber grains are physically
 # separate from the polished trim. No baked-in studio reflection.
 a=np.float32(q)
 a+=np.random.default_rng(6151).normal(0,1.96,a.shape[:2])[...,None]
 q=Image.fromarray(a.clip(0,255).astype('uint8'))
 if not b.hi:q=q.resize((2048,160),Image.Resampling.LANCZOS)
 b.decals['Glidewell sidewall']=(q,dict(rough=.579,metal=.006,coat=.043))

def whitewall(b,c,a,r,w):
 m=frame(a);x,y,a=m
 mould(b)
 b.spec('Blue band','16224b',.265,.365)
 b.spec('Mould rib','c6bca7',.46,.017)
 # The outer shoulder of the white insert is rolled into the tyre. A blue
 # steel band separates the innermost bead from the chrome wheel.
 t=np.array([0,.024,.089,.276,.5,.616,.733,.84,.92,1.])
 radius=r*(.946-.208*t)
 depth=w*np.interp(t,[0,.024,.22,.55,.91,1],[.97,.992,1.025,1.038,1.022,1.014])
 phi=np.linspace(pi,-pi,b.seq(151)+1)
 axis=np.cos(phi[:,None])*x+np.sin(phi[:,None])*y
 uv=np.stack(np.meshgrid(np.linspace(0,1,len(phi)),t),2)
 b.sheet('Glidewell sidewall',c+axis[None]*radius[:,None,None]+a*depth[:,None,None],uv,True,closed=True)
 for frac in [.578,.679,.753]:
  b.ring('Mould rib',c+a*np.interp(frac,t,depth),a,np.interp(frac,t,radius),.00126,109,sides=5)
 b.lathe('Blue band',c,a,[(.744*r,w*1.008),(.741*r,w*1.024),(.733*r,w*1.032),(.699*r,w*1.029),(.688*r,w*1.022),(.683*r,w*.986)],116)

def hubcap(b,c,a,r):
 x,y,a=frame(a)
 def profile(label,points):b.lathe(label,c,a,np.array(points)*r,128)
 # Deep rolled rim with paired grooves. Four distinct pressed ribs follow
 # the change in curvature toward the shallow central crown.
 profile('Nickel',[(1.013,-.096),(1.02,-.009),(1.013,.014),(1.002,.023),(.977,.021),(.954,.009),(.942,-.003),(.931,.008),(.925,.013),(.901,.012),(.856,-.021),(.826,-.039),(.761,-.044)])
 b.ring('Gunmetal',c+.002*r*a,a,.94*r,.0075*r,123,sides=5)
 profile('Back of blade',[(.868,-.064),(.867,.001),(.847,.019),(.815,.022),(.802,.012),(.768,-.018),(0,-.093)])
 prof=[(.816,-.025),(.816,.019),(.808,.039)]
 for j in range(4):
  t=.801-.065*j
  h=.053+.026*j
  prof.extend([(t,h),(t-.017,h+.017),(t-.036,h+.021),(t-.053,h+.016),(t-.058,h+.012)])
 prof.extend([(.545,.155),(.528,.164),(.48,.175),(.39,.19),(.26,.201),(.15,.206),(.062,.209),(0,.21)])
 profile('Chrome',prof)
 b.ring('Nickel',c+.213*r*a,a,.101*r,.0082*r,49,sides=6)
 b.ring('Gunmetal',c+.21*r*a,a,.11*r,.0032*r,49,sides=5)
 b.disc('Silver hornet',c+.214*r*a,a,.095*r,.003,41)
 for radius,material in [(.086,'Gunmetal'),(.075,'Red acrylic')]:
  center=c+a*r*(.215 if radius>.08 else .218)
  points=np.array([center+r*radius*(u*x+v*y) for u,v in [(-.421,.968),(-.81,-.539),(.984,-.313)]])
  b.tri(material,points,a)
  if b.hi:b.tube(material,points,.00086,sides=6,closed=True)
