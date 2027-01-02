"""Seat, dashboard, steering controls, mirrors and brightwork."""
from forms import *
def interior(b):
 a=b.a;idx=b.slot;vintage=idx in (10,11)
 # Units are in mm. Set the driver's eye line against the measured
 # waist and allow for the rear passenger cell of the longer G11.
 x=b.wind[1]+[412,521,551,421,392,428,546][a]
 if idx==14:x-=162
 if getattr(b,'tail951',False):x=2559. # Seat rails stay fixed as the windscreen moves.
 centre=b.rail0*.551
 bl=b.sash(b.wind[0])
 h=b.H-304 if idx!=10 else b.H-387
 sw=[231,218,239,259,251,261,269][a]
 contrast='Suede' if idx in (8,12,13,14) else 'Leather'
 mx=b.sides[0][-1,0]
 leather='Cognac' if idx==10 else 'Hide' if idx in (8,14) else 'Russet' if idx==9 else 'Leather'
 if getattr(b,'nose06',False):leather=contrast='Hide'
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
  if getattr(b,'nose06',False):
   b.ball(leather,P(px+18.,ht+46.,pz),[122.,272.,284.],22,14,r,.654)
   for sign in (-1.,1.):
    b.ball(leather,P(px-9.,ht-32.,pz+sign*107.),[97.,233.,102.],21,10,r,.639)
   for c in np.linspace(-108.,108.,9):
    b.tube('Suede',np.float64([[px-109.,ht-263.,pz+c],[px-107.,ht-208.,pz+c],
      [px-87.,ht-119.,pz+c],[px-68.,ht-46.,pz+c]]),1.07,5)
   return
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
 from controls import dashboard
 dashboard(b,x,centre)
 # Mirror stem descends from the curved top rail, clear of the glass.
 u=b.wind[1]
 top=min(b.H-24,b.roof(u+54)-17.) if getattr(b,'tail951',False) else b.H-24
 b.rod('Gloss',P(u+54,top,0),P(u+74,b.H-131,0),11,8)
 b.box('Gloss',[u+65,b.H-125,0],[38,65,228],16,rot(1,-.09))
 b.box('Steel',[u+86,b.H-125,0],[4,54,209],1,rot(1,-.09))
 # A transverse web at the back of the cabin to conceal the boot.
 from forming import bulkhead
 bulkhead(b)
def wipes(b):
 if getattr(b,'nose06',False):
  from type930_nose import wipers
  return wipers(b)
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
