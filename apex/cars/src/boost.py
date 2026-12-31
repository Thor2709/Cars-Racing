from optics import *
from labels import *
def tanks(b):
 W=1536 if b.hi else 768
 # Continuous wound casing under a stencil. Weave direction reverses on every other row.
 x=np.arange(W,dtype='f')[None,:]/W*84
 y=np.arange(W,dtype='f')[:,None]/W*63
 u=x-y;v=x+y;high=((np.floor(u)+np.floor(v))%4)<2
 z=np.where(high,u,v)
 grey=171+25*np.sin(z*tau)+26*np.sin(pi*(z%1))+10*np.cos(8*pi*z)+np.where(high,-8,6)
 grey-=np.clip((abs(y/63-.5)-.401)*356,0,39)
 arr=np.clip(grey[...,None]+np.array([8,1,17]),0,255).astype('uint8')
 pic=Image.fromarray(arr)
 # Rounded lightning strokes hand-drawn in the letterforms, then wound onto a cylinder.
 decal=svg(610,407,'''<path fill="#331453" d="M94 199 Q76 169 116 158 Q156 146 72 112 L159 117 Q211 128 172 80 L227 109 Q257 116 252 84 L264 34 L287 81 Q301 121 338 77 L347 122 Q354 145 399 104 L446 84 L416 122 Q389 157 458 141 Q494 142 544 168 L502 192 Q491 211 540 244 L469 238 L513 273 Q490 293 438 263 L437 309 L412 290 Q379 269 365 293 L349 352 L313 301 Q293 286 274 320 L258 363 L253 301 Q246 270 201 303 L129 352 L173 294 Q182 270 114 273 L80 257 L41 261 L77 232 L31 221 Z"/>
 <g fill="#331453"><circle cx="107" cy="313" r="9"/><circle cx="67" cy="332" r="13"/><circle cx="145" cy="71" r="17"/><circle cx="98" cy="63" r="6"/><circle cx="568" cy="173" r="11"/><circle cx="599" cy="172" r="5"/><circle cx="367" cy="366" r="11"/><circle cx="39" cy="184" r="11"/><circle cx="26" cy="156" r="6"/></g>
 <g fill="#c0a1dd" transform="matrix(1 0 -.29 1 54 0)">
 <path d="M112 249 L112 151 171 151 198 205 198 151 243 151 243 249 185 249 157 193 157 249Z"/>
 <path d="M251 260 L251 245 293 217 Q306 207 289 207 L250 207 250 189 308 189 Q351 189 332 221 L296 243 331 243 331 260Z"/>
 <path d="M345 219 L345 187 Q345 149 388 149 H446 Q481 149 481 185 V222 Q481 251 445 251 H389 Q345 251 345 219 M391 191 V213 Q391 224 402 224 H419 Q434 224 434 207 V188 Q434 177 419 177 H407 Q391 177 391 191Z" fill-rule="evenodd"/>
 </g>''',2).transpose(Image.Transpose.ROTATE_90)
 w=round(W*.292);h=round(W*.574)
 decal=decal.resize((w,h),Image.Resampling.LANCZOS)
 pic.paste(decal,((W-w)//2,(W-h)//2),decal)
 b.decals['Nitrous braid']=(pic,dict(rough=.32,metal=.28,coat=.6))
 # Three custom-spun pressure bottles, with a woven sleeve and recessed bases
 for s in [-1,0,1]:
  p=np.array([s*.20,1.103,-.65])
  q=np.array([s*.504,.924,-1.19]) if s else np.array([.018,.986,-1.395])
  a=unit(q-p);x,y,a=frame(a)
  r=.135 if s else .171;L=np.linalg.norm(q-p)
  # cylinder mapped so the logo is visible from above
  A,V=np.meshgrid(np.linspace(-pi,pi,b.seq(68)+1),np.linspace(0,1,9))
  normal=y*np.cos(A[...,None])-x*np.sin(A[...,None])
  P=p+normal*r+a*L*(.047+.903*V[...,None])
  b.sheet('Nitrous braid',P,np.stack([A/tau+.5,1-V],2),N=normal,closed=True)
  b.lathe('Nitrous pearl',q,a,[(r,-.069*L),(r,-.036*L),(.97*r,-.021*L),(.83*r,0),(.783*r,.001),(.67*r,-.004),(0,-.004)],54)
  b.ring('Nitrous pearl',q,a,r*.777,.003,50)
  b.lathe('Alloy',p,-a,[(r,-.088*L),(r,-.048*L),(.94*r,-.019*L),(.728*r,.004),(.435*r,.02),(.18*r,.026),(0,.026)],54)
  for t in [.061]:
   mount=p+a*t*L;join=mount-r*y*.89
   b.tube("Gunmetal",[join,join-U*.074],.026,sides=10)
   b.disc("Carbon",join-U*.052,U,.044,.035,18)
   axis=p+a*t*L
   b.lathe('Chrome',axis,a,[(r,-.011),(r+.003,-.009),(r+.003,.009),(r,.011)],44)
   b.ring('Carbon',axis+a*.006,a,r+.003,.0018,44,sides=5)
   b.bolt(axis+y*(r+.006),y,.0055)
  b.disc('Gunmetal',p-.049*a,-a,.036,.031,8)
  b.disc('Gold',p-.066*a,-a,.018,.018,12)
  bend=p-.081*a
  b.tube('Seal',[bend+a*.027,bend,bend-U*.054+F*.035,bend-U*.07+R*(.023 if s<=0 else -.023),p-U*.101],.01,13)
  b.ring('Violet LED',p+a*.036,a,r*.977,.002,40,sides=5)
def setup(b):
 from twill import setup as foil
 foil(b)
 b.spec('Brake','ff6c0b',.16,.32,'ff590d',3.2)
 b.spec('Stop','fe3c0c',.22,.32,'ff3d0b',1.7)
 b.spec('Red acrylic','5c1010',.19,.43)
 b.spec('Nitrous pearl','b7b0ce',.35,.29)
 tanks(b)
 nozzles(b)
 # Violet line immediately above crisp projector lamps. Tint drops toward the innermost element.
 for p,a,r in projectors(b,2,'Projector','Violet LED'):
  if abs(p[0])>.644:b.head(p+F*.032,a,.05)
 for s in (-1,1):
  b.tube('Magenta',[[s*.286,.569,2.233],[s*.448,.59,2.179],[s*.568,.608,2.128],[s*.683,.624,2.079],[s*.761,.634,2.036]],.006,27,sides=7)
  b.glow([s*.588,.612,2.166],'cf00ff',.246,.93)
  b.tube('Violet LED',[[s*.694,.816,.534],[s*.613,.91,.548],[s*.478,1.05,.399],[s*.452,1.086,.166],[s*.446,1.087,-.115],[s*.461,1.049,-.33],[s*.51,.941,-.558],[s*.565,.827,-.677]],.0056,41)
  zz=np.linspace(-.42,.96,57);b.tube('Magenta',b.surface(0,s)(.112,zz,.002),.006)
  # Three discrete clusters and a connecting double LED strip on each smoked surround
  a=unit(np.array([s*.131,.109,-1.]))
  for u,y,r,n in [(.413,.686,.031,14),(.509,.733,.033,16),(.638,.716,.061,25)]:
   p=np.array([s*u,y,-1.561+(u-.37)*.14+(y-.692)*.112])
   stopdots(b,p,a,r,n,levels=2 if r>.045 else 1,inside='Brake')
   if u==.638:
    b.stop(p+a*.017,a,.092)
    b.disc('Red acrylic',p+a*.001,a,r*.42,0,27)
    b.ring('Brake',p+a*.002,a,r*.303,.0023,26,sides=5)
  for x in np.arange(.451,.572,.008):
   for y in [.662,.671,.681]:
    p=np.array([s*x,y,-1.562+(x-.37)*.14])
    b.disc('Brake',p,a,.0028,0,7)
  for z in np.linspace(-.27,.885,12):
   b.bolt(b.surface(0,s)(.129,z,.001),s*R,.0034)
 b.tri('Carbon',[[-.476,.194,-1.41],[.476,.194,-1.41],[.469,.238,-1.772],[-.469,.238,-1.772]],U)
 b.tri('Carbon',[[-.469,.238,-1.772],[.469,.238,-1.772],[.469,.278,-1.73],[-.469,.278,-1.73]],B)
 # Six strakes in the carbon diffuser
 for x in [-.33,-.239,-.128,.128,.239,.33]:
  for s in (-.003,.003):
   b.tri('Carbon',[[x+s,.208,-1.597],[x+s,.246,-1.732],[x+s,.135,-1.77],[x+s,.133,-1.571]],np.sign(s)*R)
  b.tube('Gunmetal',[[x,.132,-1.57],[x,.132,-1.768],[x,.243,-1.738]],.004,sides=5)

def nozzles(b):
 b.spec('Black ceramic','21212b',.139,.67)
 b.spec('Cermet','40353c',.194,.76)
 b.spec('Marker filament','ffa238',.21,.14,'ff5906',2.04)
 for s in (-1,1):
  p=np.array([s*.553,.269,-1.936])
  a=unit(B+U*.042)
  def box(name,profile):b.lathe(name,p,a,profile,68,shape=.421,aspect=1.126)
  box('Black ceramic',[(.104,-.62),(.125,-.473),(.138,-.416),(.141,-.237),(.142,-.117),(.139,-.087),(.134,-.079),(.124,-.063),(.121,-.023),(.115,0),(.084,0)])
  box('Gunmetal',[(.142,-.141),(.143,-.136),(.143,-.128),(.141,-.126)])
  box('Cermet',[(.123,-.046),(.125,-.038),(.125,-.036),(.123,-.034)])
  exhaust(b,p+a*.014,a,.106,2.081,1.161,.424,'Black ceramic','Carbon','Void',1.58)
  b.ring('Platinum',p+a*.015,a,.096,.0024,64,shape=.43,aspect=1.161)
  b.glow(p+a*.017,'a537ff',.28,.08)
  mark=p+U*.129+F*.088
  for j in (-1,1):
   b.tube('Gunmetal',[mark+R*j*.104,mark+R*j*.104+F*.096+U*.015],.009,sides=7)
  b.bar('Marker filament',mark+R*.074,mark-R*.074,.006,U)
  b.bar('Violet LED',[s*.157,.556,-1.521],[s*.157,.674,-1.521],.0038,B)
  b.glow([s*.135,.625,-1.551],'e714ff',.181,.47)
  b.bar('Magenta',[s*.028,.69,-1.52],[s*.095,.69,-1.52],.0025,B)

