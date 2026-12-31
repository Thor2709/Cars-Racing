"""Woven tank sleeves and the alternating coloured cells on Boost's wing."""
from form import *
from PIL import Image
from labels import svg
def trim(b):
 b.spec('Chip red','bb2148',.24,.317,'e00249',1.52)
 b.spec('Chip blue','4327af',.24,.31,'2105ff',1.48)
 b.spec('Filter edge','77299c',.276,.218,'b900fe',.57)
def tube(b,path,r,n,loop=False):
 # A single unbroken guide with individual paired emitters set in it.
 a=np.asarray(path)
 s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(a,axis=0),axis=1))]
 curve=CubicSpline(s,a)
 k=s[-1]/n
 b.tube('Filter edge',curve(np.linspace(0,s[-1],n+1)),r*.92,sides=7)
 # Join all segments of a given shade into one draw group on export.
 for i in range(n):
  sa=i*k
  for left,right,key in [(.015,.594,'Chip red'),(.612,.989,'Chip blue')]:
   xyz=curve(sa+k*np.array([left,(left+right)*.5,right]))
   b.tube(key,xyz,r,sides=7)
def texture(b):
 # Two counter-wound helical tapes cross at shallow angles. A pair of
 # narrow tracer filaments, shoulder binder and roughness vary independently.
 W=2048 if b.hi else 768
 u=(np.arange(W,dtype=np.float32)[None,:]+.5)/W
 v=(np.arange(W,dtype=np.float32)[:,None]+.5)/W
 x=u*51+v*32
 y=u*49-v*31
 a=np.mod(x,1);c=np.mod(y,1)
 # Taper the cross weave into the two bound edges of the sleeve.
 winding=np.clip((abs(v-.5)-.465)*54,0,1)
 strand=(np.sin(2*pi*(a+.064))**4+np.sin(2*pi*(c-.079))**4)*.54
 thread=8*np.cos(10*pi*a)+6*np.cos(12*pi*c)+5*np.sin(4*pi*(a+c))
 ir=np.clip((1-np.minimum(1,np.abs(a-.44)*5.8)),0,1)
 jr=np.clip((1-np.minimum(1,np.abs(c-.42)*7.5)),0,1)
 g=np.clip(.54*ir+.48*jr,0,1)
 glint=np.sin(pi*a)**.53*np.sin(pi*c)**.53
 weave=174+14*strand+8*glint-58*g+thread*.625
 edge=165+18*np.cos(2*pi*102*u)**2+20*np.cos(2*pi*106*u)
 grey=(1-winding)*weave+winding*edge
 rgba=np.clip(grey[...,None]+np.array([9,-1,24],'f'),0,255).astype('uint8')
 pic=Image.fromarray(rgba)
 plate=np.empty((W,W,3),'uint8')
 plate[...,0]=255
 plate[...,1]=np.clip(117-47*strand+68*g+19*winding,0,255)
 plate[...,2]=np.clip(47+61*glint-18*g,0,255)
 # A rounded splash follows the visible shoulders of the stamp in 2272.
 # It includes a smaller separate subscript and a hollow slanted O.
 decal=svg(640,402,'''<g fill="#29153d">
 <path d="M125 122 Q95 88 157 100 Q211 101 202 68 Q193 41 225 49 Q237 53 253 79 Q272 106 288 82 Q299 59 318 55 Q341 51 348 75 Q352 95 378 82 Q415 61 435 87 Q439 100 470 97 Q517 91 522 123 Q531 142 558 143 Q603 144 594 179 Q586 197 556 200 Q533 202 540 226 Q571 267 517 263 Q499 258 485 276 Q477 302 452 300 Q430 296 423 286 Q403 275 399 304 Q383 332 358 324 Q338 322 328 308 Q303 287 293 314 Q277 350 257 333 Q245 326 246 305 Q244 280 219 286 Q180 297 173 274 Q160 254 143 260 Q97 269 107 234 Q113 204 84 202 C28 194 43 152 98 150 Q134 148 125 122Z"/>
 <ellipse cx="91" cy="118" rx="12" ry="6" transform="rotate(15 91 118)"/>
 <circle cx="62" cy="111" r="6"/><ellipse cx="191" cy="311" rx="15" ry="8" transform="rotate(-36 191 311)"/>
 <circle cx="167" cy="333" r="6"/><ellipse cx="234" cy="365" rx="10" ry="19" transform="rotate(18 234 365)"/>
 <circle cx="516" cy="309" r="12"/><circle cx="530" cy="337" r="5"/>
 <ellipse cx="563" cy="250" rx="9" ry="14" transform="rotate(-46 563 250)"/><circle cx="582" cy="266" r="5"/>
 <circle cx="374" cy="35" r="8"/><circle cx="369" cy="17" r="5"/>
 <ellipse cx="487" cy="66" rx="13" ry="7" transform="rotate(-36 487 66)"/>
 <circle cx="606" cy="174" r="9"/><circle cx="631" cy="177" r="5"/></g>
 <g transform="matrix(1 0 -.26 1 51 0)" fill="#cea5e7">
 <path d="M114 256V140H183L211 205V140H265V256H199L169 196V256Z"/>
 <path d="M273 272V252L314 218Q322 210 309 210H272V188H329Q369 188 351 218L308 252H352V272Z"/>
 <path fill-rule="evenodd" d="M365 225V169Q365 140 399 140H489Q522 140 522 172V222Q522 256 489 256H399Q365 256 365 225ZM423 184V211Q423 218 430 218H456Q464 218 464 210V185Q464 178 457 178H430Q423 178 423 184Z"/></g>''',3).transpose(Image.Transpose.ROTATE_90)
 w=round(W*.289);h=round(W*.579)
 decal=decal.resize((w,h),Image.Resampling.LANCZOS)
 box=((W-w)//2,(W-h)//2)
 pic.paste(decal,box,decal)
 pbr=Image.fromarray(plate)
 pbr.paste((255,90,32),(*box,box[0]+w,box[1]+h),decal.getchannel('A'))
 b.decals['Nitrous braid']=(pic,dict(rough=1,metal=1,coat=.419,pbr=pbr))
def body(b,s,p,q,a,x,y,r,L):
 from boost_layout import stamp
 # Move only the stamped image on the cylinder. Keep each axis, hose
 # and mounting face fixed. The UV seam lies below the clamp.
 roll=stamp(s)[1]
 a0=np.linspace(-pi,pi,b.seq(88)+1)
 t=np.array([.015,.026,.044,.052,.115,.23,.37,.50,.626,.768,.868,.931,.954,.968,.985,.99,.995])
 s0=np.array([.89,.943,.989,1.,1.,1.,1.,1.,1.,1.,1.,1.,1.,1.,.994,.971,.932])
 A,V=np.meshgrid(a0,t)
 normal=y*np.cos(A[...,None])-x*np.sin(A[...,None])
 P=p+normal*r*s0[:,None,None]+a*L*V[...,None]
 # Endpoint-preserving piecewise UVs ensure full sleeve wrap and a
 # precise imprint centre, irrespective of the axial length.
 station=stamp(s)[0]
 uv=np.where(V<station,.5*V/station,.5+.5*(V-station)/(1.-station))
 b.sheet('Nitrous braid',P,np.stack([(A-roll)/tau+.5,1-uv],2),closed=True)
 # Tightly stitched edge and a shallow, pearl-finished base.
 b.lathe('Nitrous pearl',q,a,[(r*.946,-.008),(.94*r,-.002),(.92*r,0),(.887*r,.001),(.834*r,.0015),(0,.0016)],72)
 b.ring('Nitrous pearl',q-.002*a,a,r*.942,.0019,76)
 if b.hi:
  phi=np.linspace(0,tau,121)
  ray=np.cos(phi)[:,None]*x+np.sin(phi)[:,None]*y
  wave=(np.arange(len(ray))%2)*.004
  b.tube('Nitrous pearl',q+ray*(.957*r+wave[:,None])-.0035*a,.00155,sides=5,closed=True)
