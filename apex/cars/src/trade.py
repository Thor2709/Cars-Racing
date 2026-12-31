"""Racing typography on the trunk, bumper and wing. Curves in local printing units."""
from graphics import *
from functools import lru_cache
from ninetyfive import RUST,BUMPER,bounds,HOOD

# Brushed script outline. Combine the long swash and letter R at the join.
def script():
 return '''<path d="M10 37 L44 10 Q125 -1 131 59 Q130 111 68 127 C84 136 88 159 103 177 L464 177 Q450 216 426 216 H111 Q90 216 80 191 Q63 144 53 132 L32 171 L2 182 L50 61 L78 61 L60 107 Q100 97 100 60 C100 26 65 22 10 37 Z"/>
 <path d="M128 72 H151 L119 149 Q115 164 128 152 L161 72 H184 L152 148 Q142 174 109 164 Q89 158 100 137 Z
 M207 95 Q217 66 201 85 Q197 91 200 127 Q204 168 175 168 Q153 168 153 158 L166 134 Q163 166 176 155 Q181 150 176 111 Q173 78 191 72 Q206 64 224 73 L215 96 Z
 M229 71 Q256 61 273 41 L259 71 H276 L270 79 H255 L224 151 Q219 162 237 150 L230 161 Q189 178 198 153 L230 79 H221 Z"/>
 <path fill-rule="evenodd" d="M301 129 L322 129 Q310 170 275 166 C255 166 253 149 262 130 L278 94 Q289 65 315 69 Q342 70 330 96 L318 120 H285 L272 151 Q276 162 284 151 Z
 M290 111 H302 L314 81 Q307 74 302 83 Z
 M334 92 L347 71 H393 L389 81 L334 156 Q355 160 366 146 L357 166 H300 L304 158 L363 80 Q348 77 334 92 Z
 M414 129 L435 129 Q422 169 391 167 C365 166 368 143 374 131 L390 94 Q400 66 428 69 C455 72 447 91 438 108 L431 120 H398 L386 151 Q391 162 399 151 Z
 M403 111 H415 L428 81 Q420 73 416 83 Z"/>
 <path d="M252 110 Q248 103 240 110 L236 121 Q241 128 247 121 Z"/>'''
@lru_cache(None)
def rust():
 p=script()
 # Redraw the lower swash independently from the wing so the counters remain open.
 design=f'''<defs><linearGradient id="r" x2="0" y2="1"><stop stop-color="#ffdf54"/><stop offset=".91" stop-color="#ffb521"/></linearGradient></defs>
 <g transform="translate(46 37) scale(1.026 .98)" stroke-linejoin="round">
 <g transform="translate(0 3)" stroke="#b01512" stroke-width="4" fill="#a00f13">{p}</g>
 <g fill="url(#r)" stroke="#912117" stroke-width="1.7">{p}</g></g>'''
 return svg(566,281,design,3).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
@lru_cache(None)
def ointment():
 # Die-cut trapezoid follows the curve of the bumper UVs.
 handwritten='''<path d="M4 17 C24 10 32 3 31 18 L11 91 M19 68 C44 9 67 -17 57 23 L36 91 Q104 -26 96 16 Q84 49 75 69 Q68 95 98 75
 C126 60 125 42 105 52 C79 77 94 105 134 68
 M153 55 C147 39 115 56 124 81 Q131 94 148 68 L175 6 Q143 88 153 85 Q165 86 176 67 L185 52 Q158 110 200 73 C233 42 210 40 194 62 Q181 99 227 76 C251 54 251 50 242 50 Q221 56 222 77 Q224 97 248 71 L258 51 Q234 111 275 69 L303 15 L274 77 Q272 96 316 68 Q342 44 321 49 Q308 51 302 72 Q295 100 345 72
 M375 56 Q371 41 353 54 C327 77 344 103 367 72 L403 5 L367 77 Q365 96 394 71 M268 46 L300 43 M192 34 L193 32" fill="none" stroke="#b61414" stroke-width="11.6" stroke-linejoin="round" stroke-linecap="round"/>'''
 im=svg(1551,202,'''<defs><linearGradient id="y" x2="0" y2="1"><stop stop-color="#ffc22e"/><stop offset="1" stop-color="#ffad1d"/></linearGradient></defs>
 <path d="M23 22 H1528 C1525 119 1513 131 1463 138 Q774 193 86 138 Q22 135 23 22 Z" stroke="#b92213" stroke-width="3" fill="url(#y)"/>'''+f'<g transform="translate(176 35) scale(1.084 .965)">{handwritten}</g>',2)
 # Printed lettering has taller initials and a slight oblique angle.
 for x,width,word in [(641,305,'BUMPER'),(970,424,'OINTMENT')]:
  typeface(im,word[0],2*x,85,110,154,'#ad1416',italic=True,edge=10)
  step=(2*width-111)/(len(word)-1)
  for j,ch in enumerate(word[1:]):
   typeface(im,ch,2*x+111+round(j*step),122,int(step*.932),117,'#af1416',italic=True,edge=11)
 return im.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
def varnish(pic,q):
 for box,gen in [(RUST,rust),(BUMPER,ointment)]:
  x,y,r,s=bounds(box)
  im=gen().resize((r-x,s-y),Image.Resampling.LANCZOS)
  base=np.array(pic.crop((x,y,r,s)))
  col=q[y:s,x:r]
  residue=(base[:,:,1]>55)|(base[:,:,0]<192)
  # Leave the tiny original attachment shadows at the top edge of the UV strip.
  if box==RUST:residue[-28:]=False
  base[residue]=[222,19,10]
  col[residue]=[255,68,29]
  patch=Image.fromarray(base)
  patch.paste(im,(0,0),im.getchannel("A"))
  pic.paste(patch,(x,y))
  col[np.asarray(im)[:,:,3]>121]=[255,71,47]
def lettering(b):
 for name,box,gen in [('Trunk swash',RUST,rust),('Bumper ribbon',BUMPER,ointment)]:
  texbox(b,name,gen(),box,832,832,offset=.00069)
  b.decals[name][1].update(metal=.088,rough=.286,coat=.46)
