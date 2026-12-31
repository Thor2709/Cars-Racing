"""Seat, dashboard, steering controls, mirrors and brightwork."""
from forms import *
def interior(b):
 a=b.a;idx=b.slot;vintage=idx in (10,11)
 # Units are in mm. Set the driver's eye line against the measured
 # waist and allow for the rear passenger cell of the longer G11.
 x=b.wind[1]+[319,351,332,383,356,412,500][a]
 if idx==14:x-=162
 centre=b.rail0*.551
 bl=b.sash(b.wind[0])
 h=b.H-304 if idx!=10 else b.H-387
 sw=[231,218,239,259,251,261,269][a]
 contrast='Suede' if idx in (8,12,13,14) else 'Leather'
 mx=b.sides[0][-1,0]
 leather='Cognac' if idx==10 else 'Leather'
 def seat(px,pz,ht,back=False):
  # Bucket side bolsters are stitched to the insert. DB5 front seats
  # have an uninterrupted rounded back without a separate head restraint.
  ht-=[45,48,0,34,76,69,65][a]+(27 if back else 0)
  r=rot(2,-.202)
  b.ball(leather,P(px-94,547,pz),[444,121,sw*2],14,7,pow=.48)
  b.ball(leather,P(px,ht-172,pz),[133,360,sw*1.74],18,9,r,.49)
  b.ball(contrast,P(px-54,ht-168,pz),[54,321,sw*1.556],12,7,r,.53)
  for sg in [-1,1]:
   b.ball(leather,P(px-34,ht-143,pz+sg*(sw-47)),[164,320,107],14,8,r,.599)
   if b.detail>1:
    b.tube('Suede',[P(px-131,ht-264,pz+sg*(sw-77)),P(px-115,ht-172,pz+sg*(sw-83)),P(px-91,ht-21,pz+sg*(sw-79))],2.7,5)
  if back and idx!=14:return
  if idx==10:
   for dz in np.linspace(-136,136,8):
    b.ball(leather,P(px-69,ht-163,pz+dz),[44,315,40],9,6,r,.67)
   return
  if idx in (12,13) and not back:
   b.ball(leather,P(px+31,ht+34,pz),[127,185,299],14,9,r,.63)
   b.ball(contrast,P(px-19,ht+60,pz),[45,137,213],12,7,r,.57)
  else:
   for dz in [-73.,73.]:
    b.rod('Bright',P(px+19,ht-22,pz+dz),P(px+23,ht+76,pz+dz),6.,7)
   b.ball(leather,P(px+15,ht+91,pz),[123,139,sw*1.22],15,8,r,.538)
  if idx==13:
   b.tube('Paint',P(px+np.array([-45,-11,-42]),ht+np.array([-2,55,-2]),np.array([-108,0,108])+pz),4,5)
 for sg in [-1,1]:
  seat(x,centre*sg,h)
  if idx in (8,9,10,11,14):
   rear=x+(909 if idx==14 else 651)
   high=min(h-36,b.roof(clamp(rear,b.roofStart,b.roofEnd))-227)
   if high>678:seat(rear,centre*sg,high,True)
 # Belt webbing and storage compartment between seats.
 b.box('Leather',[x-139,629,0],[449,183,197],32,rot(2,.087))
 b.box('Suede',[x-57,738,0],[235,55,193],12)
 tunnel=bl-50
 deck=b.wind[0]+135
 b.ball('Well',[deck,tunnel,0],[328,178,b.rail0*2],22,8,pow=.498)
 b.box('Leather',[deck+106,tunnel-98,0],[189,179,b.rail0*1.9],24)
 b.box('Wood' if vintage else 'Gunmetal',[deck+193,tunnel-50,0],[33,87,b.rail0*1.79],9)
 col=centre if vintage else -centre
 # Instrument binnacle or digital cluster, steering column and rim.
 hub=P(min(deck+398,x-333),tunnel-14,col)
 b.ball('Well',[deck+100,tunnel+56,col],[253,136,410],16,7,pow=.618)
 b.rod('Well',P(deck+91,tunnel-24,col),hub,41,14)
 axis=unit(P(1.,.34,0))
 rim=191 if vintage else 177
 a1=P(0,0,1.);a2=np.cross(axis,a1)
 c=hub+axis*51
 b.rod('Gloss' if not vintage else 'Bright',hub-axis*11,c+axis*3,59 if vintage else 81,16)
 for angle in [0,pi*.5,pi]:
  p=a1*np.cos(angle)+a2*np.sin(angle)
  b.tube('Alloy' if vintage else 'Leather',[hub,c+p*(rim-3)],14 if vintage else 24,8)
 t=np.linspace(0,pi*2,53);q=c+a1*np.cos(t[:,None])*rim+a2*np.sin(t[:,None])*rim
 b.tube('Wood' if vintage else 'Well',q,14 if vintage else 18,9,True,axis)
 for i in range(-1,2):
  p=P(deck+216,tunnel+39,col+i*115)
  b.rod('Bright' if vintage else 'Gunmetal',p,p+P(13,0,0),52,13)
  b.rod('Shadow',p+P(12,0,0),p+P(16,0,0),46,13)
  # A pair of enamel instruments plus the centre telltale. Face the
  # markings toward the driver and stand them clear of the brow.
  if i:
   b.badge('dial' if i<0 else 'rotor',p+P(16.7,0,0),[0,0,89],[0,89,0])
  else:
   b.tube('Flag',[p+P(17,0,0),p+P(17,21,7)],2,4)
   for t in np.linspace(-1.7,1.7,9):
    q=P(17,34.*np.cos(t),34.*np.sin(t))
    b.tube('Alloy',[p+q,p+P(1.,.85,.85)*q],1.0,5)
 if idx>=12:b.box('Gloss',[deck+182,tunnel+5,0],[45,157,276],9)
 # Mirror stem descends from the curved top rail, clear of the glass.
 u=b.wind[1]
 b.rod('Gloss',P(u+54,b.H-24,0),P(u+74,b.H-131,0),11,8)
 b.box('Gloss',[u+65,b.H-125,0],[38,65,228],16,rot(1,-.09))
 b.box('Steel',[u+86,b.H-125,0],[4,54,209],1,rot(1,-.09))
 if idx in (8,9,10,11,12):
  p=P(deck+427,616,0);q=p+P(21,115,0)
  b.rod('Bright',p,q,8.,8);b.ball('Wood' if vintage else 'Gloss',q,[54,56,51],12,7)
 # A transverse web at the back of the cabin to conceal the boot.
 b.box('Leather',[b.wind[-1]-145,637,0],[47,336,b.rail0*1.79],9)
def mirrors(b):
 a=b.a;idx=b.slot
 for sg in (-1,1):
  # A single chrome side mirror on the right-hand-drive DB5.
  if idx==10 and sg<0:continue
  offset=[315,187,196,140,294,233,248][a]
  u=b.wind[0]+offset
  y=b.sash(u)+[-19,-9,28,-7,18,19,9][a]
  half=b.half(u)
  o=b.pane_side(u,y,sg)
  p=P(u-24,y-16,sg*(half-53))
  edge=P(u+19,y+61,sg*(b.W*.5+[10,-34,-3,-39,11,-49,7][a]))
  c=edge+P(23,20,sg*36)
  if idx==10:
   b.rod('Bright',p-[0,72,0],edge,12,10)
   b.ball('Bright',c,[88,109,111],18,9)
   b.rod('Bright',c+P(9,0,0),c+P(44,0,0),56,23)
   b.rod('Steel',c+P(44,0,0),c+P(47,0,0),49,23)
  else:
   b.ball('Gloss',p,[157,71,88],11,6,pow=.66)
   b.tube('Gloss',[p,lerp(p,c,.51)+[0,-21,0],c],24,10)
   if idx in (8,9):
    b.tube("Paint",[p+[2,0,0],lerp(p,c,.44)+[0,-26,0],c],27,10)
   size=np.float64([[125,106,187],[96,95,150],[93,120,120],[96,97,165],[152,103,201],[156,111,210],[163,121,202]][a])
   R=rot(1,-.2*sg)
   b.ball('Gloss',c,size,18,9,R,.64 if idx<12 else .867)
   b.ball('Bright' if idx==11 else 'Paint',c+[-9,10,0],size*[.968,.935,1.012],20,10,R,.65 if idx<12 else .89)
   lens=c+P(size[0]*.442,1,-6*sg)
   b.ball('Gloss',lens,size*[.25,.91,.929],19,9,R,.615)
   b.ball('Steel',lens+[8,0,0],size*[.18,.81,.837],19,9,R,.61)
   if idx>=13:
    b.tube('Light',[c+P(-.48*size[0],-13,sg*-17),c+P(-.43*size[0],-13,sg*49),c+P(-42,-13,sg*89)],4,5)
def wipes(b):
 a,h=b.front_lt,b.wind[1]
 old=b.slot in (10,11)
 for x in [-.14,.82]:
  t=np.linspace(x,x-.791,20)
  s=lerp(a,h,np.linspace(.032,.115,len(t)))
  line=b.roof_skin(s,t,13)
  b.tube('Rubber',line,5,6)
  arm=b.roof_skin(a+9,x,24)
  b.tube('Bright' if old else 'Gloss',[arm,lerp(arm,line[10],.63)+P(6,15,7),line[10]+P(0,4,0)],6,6)
  b.ball('Gloss',arm,[17,18,22],9,5)

