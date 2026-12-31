from graphics import *
from optics import *
from PIL import ImageFilter
from pathlib import Path
def blue():
 # New continuous blue paint across each UV island. Preserve the seams and hardware.
 pic=Image.open("cache/7-0-4096.base").convert("RGB")
 a=np.array(pic)
 def slate(rect):
  x,y,r,b=(int(v*4) for v in rect)
  a[y:b,x:r]=[17,187,229]
 for box in [(31,7,73,43),(166,7,208,43),(39,60,201,204),
    (280,260,419,355),(218,394,363,489),(545,77,715,207),(683,279,810,359),
    (19,342,204,381),(442,372,628,408),(331,139,439,168),
    (94,394,213,409),(172,408,213,443),(429,308,476,343),(426,342,551,358),
    (456,433,512,457),(454,475,501,503)]:slate(box)
 # Preserve panel shading at low strength, remove baked-in dirt smears
 ar=a.astype(np.float32)
 R,G,B=ar.transpose(2,0,1)
 amount=np.clip((B-R-24)/30,0,1)*np.clip((B-44)/31,0,1)
 light=np.clip(.969+(G-97)*.00032,.954,1.001)
 col=light[...,None]*np.array([45,180,219])
 # Replace the old baked scuffs behind both arches and the back of the splitter.
 # Fresh grime is painted at the exposed edges after projection.
 for x,y,r,h in [(202,474,423,511),(11,460,84,510),(553,446,610,511),(239,20,453,110),(277,246,441,277),(400,269,441,302)]:
  sl=np.s_[y*4:h*4,x*4:r*4]
  amount[sl]=np.maximum(amount[sl],.94)
 # Polished rear bumper has no paint, keep it separate from the blue wing UVs.
 A=ar+amount[...,None]*(col-ar)
 for x,y,r,h in [(247,175,531,231),(952,94,1023,302)]:
  sl=np.s_[y*4:h*4,x*4:r*4]
  grey=np.clip(ar[sl].mean(2)*.21+151,115,217)
  A[sl]=grey[...,None]+[1,4,9]
 rng=np.random.default_rng(4301)
 Y=rng.normal(0,1.36,R.shape)
 A+=Y[...,None]*amount[...,None]
 A=Image.fromarray(A.clip(0,255).astype('uint8'))
 d=ImageDraw.Draw(A)
 # Pressed seams on hood, trunk and two door panels
 def curve(points):
  for tx,ty,colour,width in [(2,3,(75,211,241),4),(0,0,(4,100,134),4)]:
   d.line([(int(x*4)+tx,int(y*4)+ty) for x,y in points],colour,width,joint='curve')
 curve([(37,205),(37,58),(202,58),(202,205)])
 curve([(216,401),(215,437),(215,471),(222,492),(349,492),(360,482),(365,443),(365,401)])
 curve([(278,351),(278,296),(282,259),(289,255),(413,255),(422,270),(424,319),(422,352)])
 # Road specks in the same exposed areas as the film's race closeups
 for x,y,w,h,num in [(20,2,200,41,83),(2,6,226,44,21),(209,461,174,34,52),(276,264,151,30,44),(9,461,68,45,32),(556,449,43,51,29),(44,79,156,115,17)]:
  for j in range(num):
   px=(x+w*rng.random())*4;py=(y+h*rng.random())*4;r=rng.uniform(.45,2.4)
   if j%5==0:r*=1.52
   d.ellipse((px-r,py-r*.1,px+r*1.44,py+1.4*r),fill=(58,194,223))
   d.ellipse((px-r,py-r,px+r,py+.83*r),fill=(21,91,113) if j%4 else (18,57,68))
 # Random pinpricks in the clear coat and irregular rubber pickup along the rocker.
 for x,y,w,h,sign in [(196,470,220,37,1),(267,245,177,29,-1),(10,431,74,69,1),(553,424,46,80,1)]:
  for _ in range(247):
   u=rng.random();v=1-rng.random()**2
   px=(x+w*u)*4;py=(y+h*(v if sign>0 else 1-v))*4
   width=(.38+1.84*rng.random()**4)*(.5+v)
   d.ellipse((px-width,py-.59*width,px+width,py+.73*width),fill=(15,58,78) if rng.random()>.34 else (25,115,158))
 # Recalculate the matching metallic/roughness map for the new paint.
 mr=np.empty((2048,4096,3),'uint8');mr[:,:,0]=255
 mr[:,:,1]=(86+Y*2.25+np.clip((49-G)*2.6,0,87)).clip(39,194)
 mr[:,:,2]=np.where(amount>.4,35,np.where((R>99)&(B-R<22),202,34))
 for x,y,r,h in [(247,175,531,231),(952,94,1023,302)]:
  mr[y*4:h*4,x*4:r*4]=[255,52,243]
 P=Image.fromarray(mr)
 for S in [4096,1024]:
  for ext,im in [('base',A),('metal',P)]:
   path=Path(f'textures/7-0-{S}.{ext}')
   temporary=path.with_name(path.name+'.pending')
   im.resize((S,S//2),Image.Resampling.LANCZOS).save(temporary,'JPEG',quality=96,subsampling=0)
   temporary.replace(path)
def setup(b):
 import royal
 royal.setup(b)
 from stock43 import number,plate
 large=number()
 small=number(False)
 texbox(b,'Dinoco hood',dino(),(41,61,196,192),flip='hv')
 for rect in [(43,7,72,29),(173,7,202,29)]:
  texbox(b,'Nose forty-three',small,rect,flip='hv')
 for box,flip in [((218,409,344,487),''),((280,270,398,344),'v'),((544,81,713,202),''),((684,278,812,361),'')]:
  texbox(b,'Race number',large,box,flip=flip)
 for rect in [(470,437,504,453),(460,482,492,498)]:
  texbox(b,'Rear forty-three',small,rect)
 logo=svg(996,176,'<g transform="translate(10 2)">'+wordmark('#fffdf7','#e55e39',8)+'</g>',2)
 for box,flip in [((27,348,184,377),'v'),((473,376,622,404),''),((338,145,430,165),'')]:
  texbox(b,'Dinoco lettering',logo,box,flip=flip)
 # Top strip reads from door to nose. The 01367/01374 front fender
 # carries the Piston Cup, No Stall, Mood Springs and green rectangle.
 from stock43 import sponsors
 for negative in [True,False]:
  def strip(label,w,h,items):
   if not negative:items=[(key,w-x2,y,w-x,y2)for key,x,y,x2,y2 in items]
   sponsors(b,label+(' R'if negative else ' L'),bunch(w,h,items),-1 if negative else 1,label.startswith('Fender'))
  strip('Fender sponsors',1300,225,[('piston',5,18,557,211),('stall',581,59,828,178),('mood',850,54,1081,177),('vitoline',1095,59,1294,175 )])
  strip('Contingencies',626,650,[('slug',14,5,279,185),('gas',303,10,579,178),('retread',101,204,527,370),('small',182,396,400,564 )])
 # The fuel filler, keyed deck pins, fasteners and stamped steel on the wing.
 b.spec('Dinoco blue','2db2dc',.317,.193)
 for s in (-1,1):
  P=b.surface(0,s);a=R*s
  plate(b,s)
  from stock43 import scoop,blister
  scoop(b,s);blister(b,s)
  if s>0:
   p=P(.981,-2.039,.006)
   axis=P.normal(.981,-2.039,.019)
   b.lathe('Carbon',p,axis,[(.059,-.012),(.059,0),(.054,.009),(.045,.012),(.038,.007),(.036,-.001),(0,0)],60)
   b.ring('Blued steel',p+.011*axis,axis,.043,.006,52,sides=7)
   b.disc('Grease cover',p+.005*axis,axis,.031,.006,44)
   b.bar('Blued steel',p-.016*F+.009*axis,p+.016*F+.009*axis,.0058,axis)
  for x,z in [(.571,1.865),(.545,-1.624),(.488,1.018)]:
   p=b.surface(1,1)(x*s,z,.0019)
   normal=b.surface(1,1).normal(x*s,z,.018)
   b.disc('Gunmetal',p,normal,.022,.0067,26)
   b.bolt(p+.003*normal,normal,.009)
   b.ring('Platinum',p+.006*normal,normal,.011,.0016,24,sides=5)
   b.tube('Alloy',[p+normal*.007,p+normal*.01+R*.033*s-F*.01,p+normal*.006+R*.026*s-F*.025,p+normal*.007],.0012,16,5)
  if s>0:
   for j,z in enumerate([-.685,-.529]):
    # Side exhaust pair below the door sill
    p=np.array([1.052+j*.005,.146,z])
    route=unit(a-F*.554)
    exhaust(b,p,route,.051,0,1.04,1.,'Blued steel','Carbon')
    b.tube('Blued steel',[p-.035*route,p-.253*route,p-R*.51+U*.017+F*.166,p-.69*R+F*.433+U*.051,p-.743*R+F*.84+U*.09],.049,27,sides=14)
    for d in (.085,.194):
     b.ring('Alloy',p-route*d,route,.0495,.0028,34,sides=5)
    b.tube('Seal',[p-.22*route+U*.043,p-.225*route+U*.102],.012,sides=7)
  # Sharp metal rim along each side window
  if b.hi:
   for z in np.linspace(-.5,.4,9):b.bolt(P(.197,z,.001),a,.0031)
if __name__=='__main__':blue()
