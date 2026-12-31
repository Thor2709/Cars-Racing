"""New inks for the #95 fictional stock car. Body coordinates use the original UV layout."""
from graphics import *
import math,os
from functools import lru_cache

FRONT=[(89,517,167,596),(88,336,167,406)]
BACK=[(310,20,425,83),(69,20,184,83)]
HOOD=(160,365,333,564)
RUST=(189,22,304,79)
BUMPER=(429,32,744,73)

def number():
 return '''<defs>
 <linearGradient id="fire" x2="0%" y2="100%">
 <stop stop-color="#fff97e"/><stop offset=".42" stop-color="#ffb416"/>
 <stop offset=".77" stop-color="#fb5010"/><stop offset="1" stop-color="#df1e0e"/></linearGradient>
 <path id="a95" fill-rule="evenodd" d="M3 11 Q3 1 15 1 H32 Q44 1 44 12 V49 Q44 59 34 59 H5 V46 H29 L30 35 H13 Q3 35 3 25 Z M17 14 V23 H30 V14 Z M50 1 H87 V14 H64 V23 H78 Q89 23 89 34 V49 Q89 59 78 59 H51 V46 H75 V35 H50 Z"/>
 </defs>'''
def mark(x,y,transform=''):
 def draw(offset,fill,stroke,k):
  return f'<use xlink:href="#a95" transform="translate({offset})" fill="{fill}" stroke="{stroke}" stroke-width="{k}"/>'
 return f'<g xmlns:xlink="http://www.w3.org/1999/xlink" transform="translate({x} {y}) {transform}" stroke-linejoin="round">'+draw('1 3','#1c130c','#251726',6.4)+draw('0 0','#16131a','#17151a',5.4)+draw('0 0','url(#fire)','#fff6d5',1.6)+'</g>'
@lru_cache(None)
def head():
 # Printed foil headlamp. Vertical bands give the illusion of flutes.
 r=np.random.default_rng(95)
 shape='M55 56 Q56 44 78 53 L302 228 Q321 242 322 271 L332 344 Q322 352 283 331 C222 300 148 242 112 204 Q63 148 55 56 Z'
 glass='M131 72 L144 227 L301 380 L367 351 L363 207 Z'
 foil=''.join(f'<path d="M{i} 19 l{int(3+(i-125)*.108)} 360" stroke="{r.choice(["#ffffff","#192039","#eaf5fd","#ffffff","#444753"])}" stroke-width="{r.uniform(.74,4.3):.2f}" opacity="{r.uniform(.09,.57):.2f}"/>' for i in range(127,330,3))
 amber=''.join(f'<path d="M59 {j} l101 67" fill="none" stroke="#9d4009" stroke-width="2" opacity=".67"/><path d="M60 {j+2} l101 67" fill="none" stroke="#ffe796" opacity=".75"/>'for j in [88,134])
 amber+=''.join(f'<circle cx="{i+int(j%6==0)*2}" cy="{j}" r="1.2" fill="#ffecb6" opacity=".38"/>' for i in range(65,141,6)for j in range(55,220,4))
 p=f'''<defs>
 <clipPath id="h"><path d="{shape}"/></clipPath>
 <clipPath id="d"><path d="{glass}"/></clipPath>
 <linearGradient id="a" x1="17%" x2="100%" y1="20%" y2="51%">
 <stop stop-color="#ece9e7"/><stop offset=".17" stop-color="#37374b"/><stop offset=".24" stop-color="#d6d3cd"/><stop offset=".39" stop-color="#565c70"/><stop offset=".49" stop-color="#99999f"/><stop offset=".72" stop-color="#4a4b58"/><stop offset=".84" stop-color="#9da2af"/><stop offset="1" stop-color="#edf3fa"/></linearGradient>
 <linearGradient id="b" x1="0" x2=".44" y2="1"><stop stop-color="#ffdf7c"/><stop offset=".35" stop-color="#ff8623"/><stop offset=".8" stop-color="#df520a"/><stop offset="1" stop-color="#ffb333"/></linearGradient></defs>
 <g clip-path="url(#h)">
 <path fill="url(#b)" d="{shape}"/>{amber}
 <path fill="url(#a)" stroke="#343447" stroke-width="4" d="{glass}"/>
 <g clip-path="url(#d)">
 <path d="M133 62 L353 192 L320 278 L160 145 L152 164 Z" fill="#fbfbff" opacity=".84"/>
 <path d="M153 177 L223 224 L280 293 L310 255 L248 189 L206 202 Z" fill="#040612" opacity=".42"/>
 <path d="M162 192 L196 219 L239 257 L258 276 L219 271 L149 239 Z" fill="#dedbe0" opacity=".56"/>
 {foil}</g></g>
 <path fill="none" stroke="#24151c" stroke-width="5.6" d="{shape}"/>'''
 return p
def front(n):
 # Work in a head-on local view, then return to the panel's vertical UV axis.
 s=head()+number()+mark(185,126,'rotate(22) skewX(10) scale(1.25 1.42)') if not n else f'<g transform="translate(385 0) scale(-1 1)">{head()}</g>'
 w=389 if not n else 345
 if n:s='<g transform="translate(-4 0)">'+s+'</g>'
 return svg(w,384,s,3).transpose(Image.Transpose.TRANSVERSE)
@lru_cache(None)
def taillight():
 edge='M68 284 C57 226 63 153 76 114 C94 97 195 52 289 36 C358 26 420 77 439 198 C449 266 443 280 403 283 Z'
 lin=''.join(f'<rect x="58" y="{i}" width="308" height="24.5" fill="url(#red)"/><path d="M140 {i+4} H313" stroke="#fe4a25" stroke-width="1" opacity=".56"/>' for i in range(12,285,24))
 checker=''.join(f'<path d="M{i} {j} l3 -3 3 3 -3 3 Z" fill="#ffe963" opacity="{.39*math.exp(-((i-364)**2+(j-146)**2)/5800):.3f}"/>'for i in range(320,439,7) for j in range(42,289,7))
 return f'''<defs><clipPath id="ta"><path d="{edge}"/></clipPath>
 <linearGradient id="red" x2="0" y2="1"><stop stop-color="#77131b"/><stop offset=".15" stop-color="#bf1f20"/><stop offset=".35" stop-color="#97141b"/><stop offset=".94" stop-color="#550814"/><stop offset="1" stop-color="#3b0712"/></linearGradient>
 <linearGradient id="white" x2="0" y2="1"><stop stop-color="#f1eef9"/><stop offset=".23" stop-color="#fbf7f6"/><stop offset=".73" stop-color="#c3c1ce"/><stop offset=".94" stop-color="#565966"/><stop offset="1" stop-color="#ded4e3"/></linearGradient>
 <radialGradient id="orange" fx=".46" fy=".38"><stop stop-color="#ff9c24"/><stop offset=".65" stop-color="#d63a15"/><stop offset="1" stop-color="#b01d15"/></radialGradient></defs>
 <g clip-path="url(#ta)"><path fill="#850e13" d="{edge}"/>{lin}
 <path fill="url(#orange)" stroke="#650813" stroke-width="3" d="M335 16 Q320 40 322 81 L322 251 Q321 279 347 291 H476 V12 Z"/>
 {checker}
 <path d="M75 119 Q60 159 70 248 L129 248 Q142 181 131 117 Z" stroke="#640818" stroke-width="4" fill="url(#white)"/>
 <path d="M68 142 H134 M68 163 H134 M68 184 H134 M68 205 H134 M68 226 H134" stroke="#f5ebeb" stroke-width="2" opacity=".77"/>
 <path fill="none" stroke="#cb2128" stroke-width="12" d="{edge}"/></g>
 <path fill="none" stroke="#602229" stroke-width="3" d="{edge}"/>'''
def rear(n):
 d=number()+'<g transform="translate(-11 0) scale(1.147 1)">'+taillight()+'</g>'+mark(252,115,'skewX(-11) scale(1.55 1.87)')
 if n:d=f'<g transform="translate(566 0) scale(-1.147 1)">{taillight()}</g>'
 return svg(566,310,d,2).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
def bounds(rect,S=4096):
 return [round(r*S/832)for r in rect]
def reprint(pic,orm):
 # Separate yellow script, its old stroke and the varnished backing layer in the
 # supplied material at 4K. Preserve the anti-aliasing of the original contours.
 a=np.array(pic)
 def inks(box,function):
  x,y,r,b=bounds(box)
  sub=a[y:b,x:r];M=orm[y:b,x:r]
  function(sub,M)
 def lettering(p,M):
  f=p.astype('f')
  y=f[:,:,1];r=f[:,:,0];b=f[:,:,2]
  dark=np.clip((132-r)/33,0,1)
  gold=np.clip((y-84)/54,0.,1.)
  field=np.clip((200-r)*.037,0,1)*(1-dark)
  # Signed sub-pixel edge recovery for yellow type
  gold=np.clip((gold-.5)*2.16+.5,0,1)
  metal=M[:,:,2].copy()
  use=(r<164)|(y>63)
  M[:,:,2]=np.where(use,32+54*gold,metal)
  M[:,:,1]=np.where(use,72-13*gold,M[:,:,1])
  gold=gold[:,:,None]
  c=(1-dark[:,:,None])*((1-field[:,:,None])*[218,23,12]+field[:,:,None]*[155,26,15])+dark[:,:,None]*[75,12,21]
  new=(1-gold)*c+gold*[255,193,36]
  p[:]=np.where(use[:,:,None],new,f)
 for q in [RUST,HOOD,(6,114,56,211),(711,192,794,265),(711,658,792,730)]:
  inks(q,lettering)
 def typebar(p,M):
  x,y,r,b=bounds(BUMPER)
  u,v=np.meshgrid(np.linspace(0,1.,r-x),np.linspace(0,1.,b-y))
  f=p.astype('f')
  red=f[:,:,0];yellow=f[:,:,1]
  smooth=np.clip((yellow-67)*.011,0,1)
  w=(.04+v*.3+(u-.5)**2)
  q=(1.-smooth[:,:,None])*[211,20,10]+smooth[:,:,None]*[255,193,31]
  p[:]=np.where((yellow>43)[:,:,None],q,f)
  M[:,:,2]=np.where(yellow>82,63,M[:,:,2])
 inks(BUMPER,typebar)
 # Wipe both printed optic pairs then set die-cut graphics in exactly the original UV charts.
 for q,fn in [(FRONT,front),(BACK,rear)]:
  for j,box in enumerate(q):
   x,y,r,b=bounds(box)
   sub=a[y:b,x:r];M=orm[y:b,x:r]
   layer=np.array(fn(j).resize((r-x,b-y),Image.Resampling.LANCZOS))
   alpha=layer[:,:,3].astype('f')/255
   z=cv2.dilate(alpha,np.ones((22 if q==BACK else 33,)*2,'uint8'))
   if q==BACK:
    # Clear to the UV island edge, including the old outer amber reflector.
    z[9:-14,41:-50]=1.;z[38:-21,41:-41]=1.
    if not j:z[11:-14,344:528]=1.
    else:z[11:-14,36:228]=1.
   sub[z>.54]=[218,23,12]
   M[z>.54]=[255,65,32]
   sub[:]=layer[:,:,:3]*alpha[:,:,None]+sub*(1-alpha[:,:,None])
   M[alpha>.5]=[255,62,76 if q==BACK else 128]
 # Deepen the lacquer away from the yellow markings. Add fine, non-periodic
 # metallic grain and improve the finish at the panel transitions.
 rng=np.random.default_rng(95)
 for j in range(0,4096,128):
  t=a[j:j+128];mr=orm[j:j+128]
  paint=(t[:,:,0]>151)&(t[:,:,1]<65)&(t[:,:,2]<66)
  d=rng.normal(0,1.42,paint.shape).astype('f')
  mr[:,:,1][paint]=np.clip(68+d[paint]*2.27,0,255)
  mr[:,:,2][paint]=np.clip(29+d[paint]*2.2,0,255)
  t[paint]=np.clip(t[paint]*[1.018,.85,.865]+d[paint,None],0.,255.)
 return Image.fromarray(a),orm

def foils(b):
 # Add dedicated 1000 px decal sheets, independent of the in-game base texture.
 for side in range(2):
  name='95' if not side else 'Plain'
  for k,R,Q in [('Head',FRONT,front),('Rear',BACK,rear)]:
   texbox(b,k+' foil '+name,Q(side),R[side],832,832,offset=.00062)
   props=b.decals[k+' foil '+name][1]
   props.update(metal=.32 if k=='Head' else .19,rough=.227,coat=.49)

