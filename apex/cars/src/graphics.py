"""Vector artwork; the sheet is clipped in the UV domain against actual triangles.
A second layer retains legibility of very small markings independently of body texture scale.
"""
from labels import *
from PIL import ImageOps
from collections import OrderedDict
def wordmark(color='#fffdf4',stroke='#db5712',width=12,frame=False):
 # Dinoco logo drawn as compact stroked paths to retain the shape of the counters
 p='<path fill-rule="evenodd" d="M8 9 H76 C180 9 183 163 76 163 H8 Z M46 42 V130 H72 C125 130 125 42 72 42 Z M185 9 H224 V163 H185 Z M264 9 H302 L377 101 V9 H415 V163 H378 L302 70 V163 H264 Z M526 5 A81 81 0 1 1 525.9 5 Z M526 40 A44 46 0 1 0 526.1 40 Z M780 35 C730 -22 637 7 636 85 C635 158 716 198 784 140 L761 112 Q726 150 690 120 C653 85 694 11 755 61 Z M891 5 A81 81 0 1 1 890.9 5 Z M891 40 A44 46 0 1 0 891.1 40 Z"/>'
 return f'<g stroke-linejoin="round"><g stroke="{stroke}" stroke-width="{width}" fill="{stroke}">{p}</g><g fill="{color}">{p}</g></g>'
def dino():
 # Reconstructed silhouette from hood marking on supplied The King
 logo=wordmark('#e66719','#e66719',0)
 return svg(1080,925,f"""
 <circle cx="540" cy="467" r="437" fill="#fffdf2"/>
 <circle cx="540" cy="467" r="404" fill="none" stroke="#e5671e" stroke-width="14"/>
 <g fill="#2261ab" stroke-linejoin="round">
 <path stroke="#fffcf1" stroke-width="19" d="M23 266
 C78 302 114 452 234 435 C310 425 376 257 459 197 Q555 120 668 148
 Q719 153 722 96 Q727 42 775 53 Q812 41 833 91 L892 142 Q924 154 934 186
 L930 222 Q921 239 901 236 L880 229 L864 234 L828 219 L801 213
 Q779 215 766 249 L742 317 Q722 348 682 358 L626 388 Q601 413 594 452
 L594 484 Q604 505 644 514 L652 533 L595 537 L558 526 L552 470 L524 448
 Q495 454 481 484 L481 510 Q489 514 511 521 L523 540 L437 544
 Q423 540 428 519 L432 454 Q427 429 394 433 L334 457
 C178 519 110 432 65 338 Z"/>
 <path d="M711 285 Q749 329 815 305 L820 318 L788 329 L829 335 L825 345 L749 340 L706 331 Z M681 311 Q704 338 718 365 L747 365 L764 380 L729 374 L729 395 L698 379 L658 334 Z"/>
 </g>
 <rect x="29" y="547" width="1022" height="185" fill="#fffdf4" stroke="#fffdf4" stroke-width="16"/>
 <rect x="32" y="547" width="1016" height="181" fill="#fffdf4" stroke="#e4661c" stroke-width="11"/>
 <g transform="translate(53 566) scale(1 .836)">{logo}</g>
 """,2)
def num43(shadow=True):
 art="""<path fill-rule="evenodd" d="M48 0 H76 V60 H87 V80 H76 V105 H51 V80 H6 L0 64 Z M51 22 L23 60 H51 Z M89 10 Q102 0 124 0 Q158 0 158 26 Q159 41 142 49 C168 58 164 104 124 106 Q102 108 86 97 L93 79 Q107 87 122 85 Q135 84 135 73 Q136 59 106 62 L106 43 Q131 44 132 31 Q132 13 97 28 Z"/>"""
 sh=f'<g transform="translate(-4 4)" fill="#111019" stroke="#130f19" stroke-width="2">{art}</g>' if shadow else ''
 return svg(210,124,f'<g transform="translate(38 6) skewX(-16)">{sh}<g fill="#fffdf3">{art}</g></g>',7)
def recttext(txt,background='#831e17',fg='#fff2c9',outline='#151829',italic=False,ratio=2.75):
 w,h=int(136*ratio),136
 pic=Image.new('RGBA',(w,h))
 d=ImageDraw.Draw(pic)
 d.rounded_rectangle((3,3,w-4,h-4),20,fill=background,outline=outline,width=6)
 d.rounded_rectangle((11,11,w-12,h-12),13,outline='#ffffff78',width=1)
 typeface(pic,txt,22,24,w-44,h-48,fg,italic=italic)
 return pic
def sponsor(key):
 if key=='piston':
  img=svg(754,200,"""<rect x="4" y="43" width="746" height="116" rx="31" fill="#0b2670" stroke="#ffc05b" stroke-width="7"/>
  <circle cx="412" cy="100" r="95" fill="#c81a14" stroke="#f4c667" stroke-width="6"/>
  <path fill="#f7c128" stroke="#7c3b14" stroke-width="2" d="M369 28 H454 Q460 79 423 104 V132 H447 V152 H376 V132 H400 V104 Q364 77 369 28 Z"/>
  <path d="M377 48 H344 Q346 86 395 81 M447 48 H480 Q478 86 427 81" fill="none" stroke="#ffbd3c" stroke-width="9"/>
  <path d="M373 166 H451" stroke="#131c54" stroke-width="11"/>
  <path fill="#fffdd1" d="M381 36 H403 L397 87 Q383 72 381 36"/><path d="M429 37 H446 Q446 72 424 86" fill="#e98916"/>""",1)
  typeface(img,'PISTON',22,65,277,73,'#ffd365')
  typeface(img,'CUP',525,65,202,73,'#ffd365')
  return img
 if key=='nitro':
  im=recttext('NITRO ADE','#f7a12a','#181221','#f7eac5',True,4.0);return im
 if key=='mood':
  img=recttext('MOOD','#3c9dd0','#fcfcfc','#183050',False,3.02)
  d=ImageDraw.Draw(img);d.rounded_rectangle((7,8,402,128),18,'#2884bb','#f8f3cf',5)
  typeface(img,'MOOD',27,17,361,74,'white',italic=True)
  typeface(img,'S P R I N G S',171,96,206,21,'#fcf0d8')
  return img
 if key=='gain':
  img=Image.new('RGBA',(532,132),(27,18,12,255))
  typeface(img,'OCTANE',10,13,255,107,'#f2ae27',edge=2)
  typeface(img,'GAIN',284,17,235,96,'#f98015',edge=4)
  return img
 if key=='leak':
  img=recttext('','#111117') if False else Image.new('RGBA',(274,142),(19,17,25,255))
  typeface(img,'Leak',17,9,242,64,'#ffc631',edge=4);typeface(img,'LESS',14,79,236,48,'#fffbe2',edge=2)
  return img
 if key=='vitoline':
  img=Image.new('RGBA',(398,148),'#f3efdc')
  ImageDraw.Draw(img).ellipse((65,9,352,141),'#95c206')
  typeface(img,'Vitoline',25,25,348,89,'#172317',italic=True,outline=('#ffffff',3))
  return img
 labels={
 'stall':('No Stall','#b41711','#fff4d0','#153c65',True),
 'revolt':('RE-VOLTING','#990c13','#ffe9c6','#351211',True,4.48),
 'gas':('Gasprin','#ea9228','#8ecdf6','#ffcca9',True),
 'idle':('easy idle','#6f82d5','#231827','#faf9f0',False,2.45),
 'rpm':('RPM','#563086','#ffba32','#ece3cb',True),
 'retread':('RETREAD','#fff9d3','#161823','#252536',True,4),
 'clutch':('Clutch Aid','#168882','#f8fff1','#044988',True,3.1),
 'lightyear':('LIGHTYEAR','#115983','#fff5e9','#186986',True,5.2),
 'fiber':('FIBER FUEL','#ffbf20','#a00e19','#2a140b',True,3.2),
 'slug':('Slug Oil','#e6bd26','#11216c','#dbc047',True,2.7),
 'small':('LITTLE TORQUEY','#faf3ec','#163468','#4c4878',False,3.33)}
 return recttext(*labels[key])
def texbox(b,label,im,rect,W=1024,H=512,flip='',offset=.0013):
 # Derive each decal from original barycentric coordinates. Clip precisely at UV boundaries.
 x,y,r,bot=rect
 m,_,v,n,uv,f=b.prime
 a=(uv+([0,1] if b.i==7 else [0,0]))*[W,H]
 q=(a-[x,y])/[r-x,bot-y]
 if 'v' in flip:q[:,1]=1-q[:,1]
 if 'h' in flip:q[:,0]=1-q[:,0]
 T=q[f];mask=(T.max(1)>=0).all(1)&(T.min(1)<=1).all(1)

 data=np.c_[v+offset*n,n,q]
 new=[];indices=[];k=0
 for face in f[mask]:
  pts=list(data[face])
  for j,s,t in [(6,1,0),(6,-1,-1),(7,1,0),(7,-1,-1)]:
   if len(pts)<3:break
   prev=pts[-1];q0=prev[j]*s-t;out=[]
   for cur in pts:
    q1=cur[j]*s-t
    if (q0<0)!=(q1<0):out.append(prev+q0/(q0-q1)*(cur-prev))
    if q1>=0:out.append(cur)
    prev=cur;q0=q1
   pts=out
  if len(pts)>2:
   new.extend(pts)
   for j in range(1,len(pts)-1):indices.append((k,k+j,k+j+1))
   k+=len(pts)
 if not new:raise ValueError('No panel for '+label)
 A=np.array(new)
 if label not in b.decals:
  if not b.hi:im=im.resize(tuple(max(24,round(a*.52)) for a in im.size),Image.Resampling.LANCZOS)
  b.decals[label]=(im,dict(rough=.328 if b.i==7 else .27,metal=.077 if b.i==7 else .13,coat=.319 if b.i==7 else .53,alphaMode='MASK',alphaCutoff=.411))
 b.add(label,A[:,:3],A[:,3:6],indices,A[:,6:])
def bunch(w,h,boxes):
 im=Image.new('RGBA',(w,h))
 for label,x,y,r,s in boxes:
  logo=sponsor(label)
  if r==0:r=x+int((s-y)*logo.width/logo.height)
  sub=logo.resize((r-x,s-y),Image.Resampling.LANCZOS)
  im.alpha_composite(sub,(x,y))
 return im
