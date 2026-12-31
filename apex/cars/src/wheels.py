"""Machined wheels and sidewalls. All geometry remains attached to the four original hub nodes."""
from form import *
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
from math import atan2
def font(bold=True,italic=False):
 return str(next(Path('/usr/share/fonts').rglob('LiberationSans-'+('BoldItalic' if italic else 'Bold' if bold else 'Regular')+'.ttf')))
def wallprint(b):
 i=b.i
 # Unwrapped sidewall measured from shoulder down to bead.
 W,H=4096,384
 q=Image.new('RGB',(W,H),(31,29,33));d=ImageDraw.Draw(q)
 for k in [46,53,301,314]:
  d.line([0,k,W,k],(45,43,43),width=3)
  d.line([0,k+3,W,k+3],(16,15,18),width=3)
 def word(s,center,w,h,color,italic=True,raise_=True):
  f=ImageFont.truetype(font(1,italic),214)
  t=Image.new('L',(int(f.getlength(s)+156),400))
  g=ImageDraw.Draw(t);g.text((70,15),s,255,font=f,stroke_width=6 if s=='LIGHTYEAR' else 1)
  t=t.crop(t.getbbox()).resize((w,h),Image.Resampling.LANCZOS)
  x=center-w//2;y=174-h//2
  if raise_:
   q.paste((13,12,14),(x+2,y+3,x+w+2,y+h+3),t)
   q.paste((79,77,76),(x-2,y-2,x+w-2,y+h-2),t)
  q.paste(color,(x,y,x+w,y+h),t)
 for center in [1024,3072]:
  if i==4:
   from piston import tyre_print
   tyre_print(q,center)
  elif i==7:
   word('LIGHTYEAR',center,1360,203,(240,228,208))
   for u in [-1,1]:
    x=center+u*802;y=185
    d.polygon([(x-52,y+39),(x-11,y-33),(x+47,y-33),(x+16,y+1),(x+54,y+1),(x-27,y+54),(x-2,y+21)],(211,199,175))
  elif i==6:
   word('SUPER • TRACK',center,1057,103,(193,185,167),0)
   word('6.70 − 15',center+775,302,44,(109,106,101),0)
  else:
   word(['ZR-7','STEREO','AERO','DRAG RADIAL','','SPORT','',''][i],center,610,91,(46,44,45),1)
   word('ROTATION  ➤',center-631,350,45,(47,45,48),0)
   word('TUBELESS',center+626,392,46,(47,45,48),0)
 for k in range(W):
  if k%7==0 and (k<140 or k>3940 or abs(k-2048)<140):
   d.line((k,63,k+29,293),(47,45,48),width=2)
 if not b.hi:q=q.resize((1536,144),Image.Resampling.LANCZOS)
 b.decals['Moulded sidewall']=(q,dict(rough=.675,metal=0,coat=0))
def cover(b,c,a,r,w,l,rad):
 # Radius r, face half width w, outboard lip distance l, bead fraction rad
 x,y,a=frame(a);i=b.i
 n=128 if b.hi else 60
 profile=[(rad,-.85),(.812,-.987),(.925,-.96),(.97,-.91),(.997,-.78),(1.,-.68)]
 if i not in (4,7) and not(i==3 and r>.5):
  for t in [-.48,-.17,.17,.48]:
   profile.extend([(1.001,t-.042),(.988,t-.031),(.987,t+.031),(1.001,t+.042)])
 profile.extend([(1.001,.68),(.997,.78),(.987,.862),(.965,.915),(.931,.96),(.908,.975)])
 b.lathe('Tread',c,a,[(t*r,z*w) for t,z in profile],128)
 # Sidewall as smooth convex torus section, correctly oriented text for either side
 t=np.linspace(0,1,13 if b.hi else 7)
 phi=np.linspace(pi,-pi,n+1)
 cir=np.outer(np.cos(phi),x)+np.outer(np.sin(phi),y)
 D=np.interp(t,[0,.17,.45,.76,.90,1],[w*.975,w*.998,w*1.01,w*.991,(l+.96*w)*.5,l])
 rr=r*(.908+(rad-.908)*t)
 V=c+rr[:,None,None]*cir[None,:,:]+D[:,None,None]*a
 T,Q=np.meshgrid(np.linspace(0,1,n+1),t)
 b.sheet("Moulded sidewall",V,np.stack((T,Q),2),True,closed=True)
 if b.hi:
  for frac in [.06,.12,.93]:
   b.ring("Sidewall",c+a*np.interp(frac,t,D),a,np.interp(frac,t,rr),.0014,116,sides=4)
  # Injection and inspection marks, aligned to the actual tyre shoulder.
  for j in range(28):
   phi=j*tau/28
   m=x*cos(phi)+y*sin(phi)
   p=c+m*.939*r+.951*w*a
   b.disc('Seal',p,unit(.48*m+a),.0022,0,6)
 if i==3:
  b.lathe('Stripe',c,a,[(.879*r,.991*w),(.868*r,.998*w),(.846*r,1.012*w)],120)
 if i==6 and b.w<5:
  b.lathe('Coach',c,a,[(.83*r,1.017*w),(.796*r,1.027*w),(.69*r,1.02*w),(.638*r,1.015*w)],112)
 # In the absence of tread blocks on dry race rubber, keep the film stock cars slick.
 if b.hi and i not in (4,7) and not (i==3 and r>.5):
  for k in range(51):
   phi=k*tau/51
   for s in [-1,1]:
    phi1=phi+s*.021
    def angle(t):return x*cos(t)+y*sin(t)
    b.tri('Cut',[
      c+r*.999*angle(phi1-.012)+s*.785*w*a,
      c+r*1.003*angle(phi-.062)+s*.533*w*a,
      c+r*1.003*angle(phi-.047)+s*.526*w*a,
      c+r*.999*angle(phi1+.009)+s*.785*w*a],angle(phi))
def spoke(b,origin,norm,r,angle,par,mat):
 # Closed beveled airfoil. Entries are radius / swept angle / width / depth
 x,y,a=frame(norm)
 sec=np.array([[-.86,-.96],[-1,-.72],[-1,-.19],[-.86,-.038],[-.61,.006],[0,.034],[.61,.006],[.86,-.038],[1,-.19],[1,-.72],[.86,-.96],[.45,-1],[-.45,-1],[-.86,-.96]])
 if not b.hi:sec=sec[[0,2,3,5,7,8,10,13]]
 path=[]
 for f,s,w,t in par:
  u=angle+s
  rv=cos(u)*x+sin(u)*y;side=np.cross(a,rv)
  path.append(origin+r*(f*rv+sec[:,0:1]*side*w+(t+sec[:,1:2]*(.092 if b.i in [0,1,5] else .118))*a))
 b.sheet(mat,np.array(path),flip=True,closed=True)
def bolts(b,c,a,h,s=5,material='Platinum'):
 x,y,a=frame(a)
 for j in range(s):
  t=tau*j/s+pi*.5;d=x*sin(t)+y*cos(t)
  p=c+d*.215*h
  b.disc('Carbon',p,a,.069*h,.019*h,18)
  b.disc(material,p+.013*h*a,a,.052*h,.03*h,6)
  if b.hi:
   b.disc('Gunmetal',p+.016*h*a,a,.027*h,0,10)
   b.disc('Platinum',p+.02*h*a,a,.021*h,.005*h,10)
 b.lathe('Gunmetal',c,a,[(.156*h,-.049*h),(.16*h,.003*h),(.12*h,.045*h),(0,.046*h)],36)
 b.ring('Chrome',c+.032*h*a,a,.131*h,.007*h,29,sides=6)
def brake(b,c,a,h):
 x,y,a=frame(a)
 b.disc('Seal',c-a*.078,a,h*.897,.011,62)
 b.lathe('Rotor',c,a,np.array([(.761,-.06),(.766,-.005),(.731,0),(.363,0),(.343,-.023),(.32,-.041),(0,-.041)])*h,74)
 # Machined concentric friction paths on the rotor
 for j in range(4 if not b.hi else 12):
  b.ring('Satin trace' if j%2 else 'Satin grey',c+a*.00029,a,h*(.405+.312*j/(4 if not b.hi else 12)),.00058 if b.hi else .00076,81,sides=4)
 if b.hi or b.i in [2,5]:
  for k in range(27):
   for j in range(2 if b.hi else 1):
    t=tau*k/27+j*.033
    p=c+a*.0008+h*(.573+j*.111)*(x*cos(t)+y*sin(t))
    b.disc('Seal',p,a,h*.014,0,8)
 if b.hi:
  for d in [.455,.472,.714]:b.ring('Gunmetal',c,a,h*d,.0006,69,sides=4)
def rim(b,c,a,h):
 i=b.i;x,y,a=frame(a)
 mat=['Alloy','Platinum','Platinum','Chrome','Racing Red','Bright satin','Chrome','Ivory alloy'][i]
 def profile(label,pr,n=96):b.lathe(label,c,a,np.array(pr)*h,n)
 def ring(label,z,r,w,n=80):b.ring(label,c+h*z*a,a,h*r,h*w,n,sides=6)
 if i==5:
  from five_spoke import forged
  forged(b,c,a,h)
  return
 if i==4:
  from piston import steel
  brake(b,c-a*.508*h,a,h)
  steel(b,c,a,h)
  return
 # three steps of the machined outer lip and the interior barrel
 profile('Gunmetal',[(1.01,-.38),(.989,-.023),(.96,.006),(.939,-.01),(.895,-.08),(.877,-.51)])
 profile(mat,[(1.016,-.047),(1.008,.001),(.992,.016),(.964,.016),(.948,-.006),(.921,-.053),(.897,-.08),(.874,-.112),(.871,-.233)])
 ring('Chrome' if i not in [4,7] else 'Gunmetal',.006,1.011,.011)
 if i in (0,1,2):
  tint=['Violet LED','Cyan','Mint'][i]
  ring(tint,.018 if i==2 else .014,.967,[.018,.023,.034][i],96)
  if i==2:
   ring('Laser',.000,.915,.017,96)
   ring('Mint',.025,.269,.023,74)
  ring('Chrome',-.023,.936,.007)
 if i==6:
  profile('Alloy',[(.985,-.051),(.893,-.014),(.769,-.011),(.716,.03),(.61,.041),(.601,.045),(0,.045)])
  profile('Chrome',[(.812,-.005),(.824,.027),(.813,.055),(.773,.092),(.677,.135),(.531,.176),(.34,.197),(.168,.214),(0,.219)])
  for r0 in [.62,.66,.704]:ring('Gunmetal',.144-(r0-.62)*.42,r0,.0055)
  b.disc('Red acrylic',c+.226*h*a,a,h*.114,.009,36)
  b.tri('Platinum',[c+.232*h*a+h*(z*x+v*y) for z,v in [(0,.091),(-.083,-.049),(.083,-.049)]],a)
  return
 brake(b,c-a*.288*h,a,h)
 stock=i==7
 if stock:
  # Deep painted pressed-steel wheel with discrete vent holes between the flared webs
  profile(mat,[(.912,-.136),(.917,-.124),(.885,-.104),(.85,-.102),(.836,-.111),(.815,-.135),(.79,-.159),(.764,-.184),(.758,-.212)])
  profile(mat,[(.509,-.236),(.516,-.158),(.49,-.106),(.429,-.054),(.412,-.053),(.33,-.064),(.301,-.086),(.25,-.097),(0,-.098)])
  count=5
  for j in range(count):
   t=tau*j/count
   w=2.5
   spoke(b,c,a,h,t,[(.383,0,.164*w,-.071),(.498,0,.13*w,-.096),(.56,0,.094*w,-.114),(.632,0,.087*w,-.134),(.746,0,.119*w,-.154),(.821,0,.183*w,-.135)],mat)
  bolts(b,c-h*.084*a,a,h)
  b.disc('Seal',c-.027*h*a,a,.104*h,.014,24)
  if i==7:ring('Chrome',-.063,.395,.012)
  else:ring('Racing Red',-.034,.474,.014)
 else:
  profile(mat,[(.338,-.283),(.346,-.113),(.339,-.087),(.305,-.061),(.281,-.054),(.147,-.043),(0,-.04)],56)
  if i==0:
   for j in range(5):
    t=tau*j/5+.32
    spoke(b,c,a,h,t,[(.249,0,.095,-.083),(.414,0,.085,-.104),(.526,0,.095,-.103),(.638,0,.13,-.086),(.872,0,.216,-.08)],'Gunmetal')
    for s in [-1,1]:
     spoke(b,c,a,h,t,[(.427,.077*s,.038,-.092),(.59,.115*s,.042,-.083),(.78,.173*s,.046,-.067),(.927,.203*s,.056,-.071)],'Platinum')
  if i==1:
   for j in range(12):
    spoke(b,c,a,h,tau*j/12,[(.243,.006,.069,-.056),(.465,0,.065,-.068),(.766,-.032,.051,-.087),(.941,-.048,.063,-.081)],mat)
  if i==2:
   for j in range(5):
    t=tau*j/5
    spoke(b,c,a,h,t,[(.253,-.346,.089,-.096),(.398,-.292,.118,-.065),(.555,-.19,.169,-.041),(.699,.008,.17,-.018),(.838,.226,.133,-.044),(.922,.412,.073,-.102)],mat)
    path=[]
    for f,o,w,z in [(.35,-.324,.063,-.057),(.493,-.23,.106,-.033),(.688,-.008,.119,-.007),(.816,.21,.096,-.032),(.919,.407,.042,-.088)]:
     angle=t+o
     path.append(c+h*((f*cos(angle)-w*sin(angle))*x+(f*sin(angle)+w*cos(angle))*y+z*a))
    b.tube('Mint',path,.0036,13,sides=6)
  if i==3:
   for j in range(5):spoke(b,c,a,h,tau*j/5,[(.247,0,.066,-.072),(.369,0,.117,-.054),(.589,0,.131,-.034),(.781,0,.082,-.046),(.94,0,.044,-.061)],mat)
  bolts(b,c-.036*h*a,a,h,5 if i!=1 else 6,'Platinum' if i!=3 else 'Chrome')
  if i in [1,2]:
   ring('Blue LED' if i==1 else 'Mint',-.012,.305,.013,48)
   b.disc('Chrome',c+h*.049*a,a,h*.139,.025,32)
   ring('Carbon',.048,.13,.007)
   if i==1:ring('Cyan',.054,.094,.008)
  if i==3:b.disc('Chrome',c+h*.057*a,a,h*.134,.025,30)
 # Rubber tyre valve and brass insert
 p=c+x*.859*h
 b.disc('Carbon',p+h*a*.007,a,h*.016,h*.1,10)
 b.disc('Gunmetal',p+h*a*.012,a,h*.012,.005,8)
def setup(b):
 i=b.i
 b.spec('Bright satin','e6e1da',.23,.73);b.spec('Racing Red','cb2213',.307,.34)
 b.spec('Ivory alloy','e9e1ca',.31,.38);b.spec('Rotor','686364',.39,.74);b.spec('Cut','0e0f12',.91,.01)
 b.spec('Satin trace','565454',.419,.745);b.spec('Satin grey','898482',.324,.86)
 wallprint(b)
 b.hubs={};b.bearings={}
 originals=[o for o in b.geo if o[1] and type(o[0])!=str]
 b.geo=[o for o in b.geo if not o[1]]
 for m,w,v,*rest in originals:
  b.w=w;c=(v.min(0)+v.max(0))*.5
  if i==5 and c[2]>0:
   # The supplied mesh has different left/right offsets at steering lock.
   # Keep the track centre and align both spin axes at their mean Z.
   c[2]=1.165065
  r=np.ptp(v[:,1])*.5;a=R*np.sign(c[0])
  width=np.ptp(v[:,0])*.5
  width*=[.934,.902,.966,.98,.969,.983,.827,.98][i]
  b.hubs[w]=c
  rad=[.804,.826,.77,.659 if w%2==0 else .476,.642,.759,.614,.617][i]
  l=width*[.993,.978,.944,.962,.944,.99,.985,.913][i]
  b.bearings[w]=(c,a,r,width,l,rad)
  cover(b,c,a,r,width,l,rad)
  rim(b,c+l*a,a,r*rad)
  if i==6:
   from hornet import red
   b.w=w+4
   cover(b,c,a,r,width*1.02,l*1.021,.625)
   red(b,c+l*a*1.021,a,r*.625)
 b.w=0
