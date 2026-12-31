from graphics import *
from optics import *
from PIL import ImageFilter
def blue():
 # New continuous blue paint across each UV island. Preserve the seams and hardware.
 pic=Image.open("cache/7-0-4096.base").convert("RGB")
 a=np.array(pic)
 def slate(rect):
  x,y,r,b=(int(v*4) for v in rect)
  a[y:b,x:r]=[17,187,229]
 for box in [(31,9,71,43),(166,9,208,43),(39,60,201,204),
    (286,263,410,344),(219,405,340,487),(545,77,715,207),(683,279,810,359),
    (19,345,204,378),(442,372,628,408),(331,139,439,168),
    (94,394,213,409),(172,408,213,443),(429,308,476,343),(426,342,551,358),
    (456,433,512,457),(454,475,501,503)]:slate(box)
 # Preserve panel shading at low strength, remove baked-in dirt smears
 ar=a.astype(np.float32)
 R,G,B=ar.transpose(2,0,1)
 amount=np.clip((B-R-24)/30,0,1)*np.clip((B-44)/31,0,1)
 light=np.clip(.91+(G-97)*.00094,.89,1.033)
 col=light[...,None]*np.array([26,176,222])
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
 for x,y,w,h,num in [(20,2,200,41,48),(2,6,226,44,21),(209,461,174,34,52),(276,264,151,30,44),(9,461,68,45,32),(556,449,43,51,29),(44,79,156,115,17)]:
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
 mr[:,:,1]=(62+Y*2.4+np.clip((49-G)*2.6,0,87)).clip(39,194)
 mr[:,:,2]=np.where(amount>.4,51,np.where((R>99)&(B-R<22),202,34))
 for x,y,r,h in [(247,175,531,231),(952,94,1023,302)]:
  mr[y*4:h*4,x*4:r*4]=[255,52,243]
 P=Image.fromarray(mr)
 for S in [4096,1024]:
  for ext,im in [('base',A),('metal',P)]:
   im.resize((S,S//2),Image.Resampling.LANCZOS).save(f'textures/7-0-{S}.{ext}','JPEG',quality=96,subsampling=0)
def setup(b):
 import royal
 royal.setup(b)
 large=num43()
 small=num43(False)
 texbox(b,'Dinoco hood',dino(),(37,59,201,201),flip='hv')
 for rect in [(34,14,66,35),(172,14,204,35)]:
  texbox(b,'Nose forty-three',small,rect,flip='hv')
 for box,flip in [((218,405,343,488),''),((285,262,409,345),'v'),((544,81,713,202),''),((684,278,812,361),'')]:
  texbox(b,'Race number',large,box,flip=flip)
 for rect in [(469,436,504,453),(459,481,492,498)]:
  texbox(b,'Rear forty-three',small,rect)
 logo=svg(996,176,'<g transform="translate(10 2)">'+wordmark('#fff4dd','#ea4710',10)+'</g>',2)
 for box,flip in [((27,349,183,377),'v'),((465,376,620,404),''),((337,144,432,164),'')]:
  texbox(b,'Dinoco lettering',logo,box,flip=flip)
 sponsorstrip=bunch(1460,248,[('leak',12,97,211,194),('clutch',234,95,501,188),('gain',524,87,854,187),('nitro',863,78,1031,187),('piston',1033,55,1454,203)])
 for box,flip in [((86,391,214,411),''),((425,339,553,359),'v')]:
  if flip:
   rev=bunch(1460,248,[('piston',6,55,427,203),('nitro',429,78,597,187),('gain',606,87,936,187),('clutch',959,95,1226,188),('leak',1249,97,1448,194)])
   texbox(b,'Fender sponsors L',rev,box,flip=flip)
  else:texbox(b,'Fender sponsors',sponsorstrip,box,flip=flip)
 partners=bunch(693,740,[('mood',10,9,357,204),('slug',366,25,657,192),('revolt',181,222,673,405),('retread',227,430,676,636)])
 for box,flip in [((169,406,211,445),''),((428,305,469,345),'v')]:
  if flip:
   alt=bunch(693,740,[('mood',336,9,682,204),('slug',21,25,330,192),('revolt',20,222,511,405),('retread',18,430,462,636)])
   texbox(b,'Contingencies L',alt,box,flip=flip)
  else:texbox(b,'Contingencies',partners,box,flip=flip)
 # The fuel filler, keyed deck pins, fasteners and stamped steel on the wing.
 b.spec('Dinoco blue','1cb4df',.224,.25)
 for s in (-1,1):
  P=b.surface(0,s);a=R*s
  for y,z,r in [(.774,-.452,.0067),(.733,-.452,.0055),(.777,-.414,.0056)]:
   p=P(y,z,.0028)
   local=P.normal(y,z)
   b.disc('Sky edge',p,local,r,.009,16)
   b.bolt(p+local*.001,local,.004)
  p=P(.873,-2.068,.005)
  axis=P.normal(.873,-2.068,.034)
  if s>0:
   b.disc('Carbon',p,axis,.061,.019,41)
   b.ring('Chrome',p+axis*.003,axis,.061,.0044,48,sides=6)
   b.disc('Gunmetal',p+.005*axis,axis,.049,.009,44)
   b.bar('Alloy',p-.03*F+.012*axis,p+.03*F+.012*axis,.0058,axis)
  for x,z in [(.571,1.865),(.545,-1.624),(.488,1.018)]:
   p=b.surface(1,1)(x*s,z,.0019)
   normal=b.surface(1,1).normal(x*s,z,.018)
   b.disc('Gunmetal',p,normal,.022,.0067,26)
   b.bolt(p+.003*normal,normal,.009)
   b.ring('Platinum',p+.006*normal,normal,.011,.0016,24,sides=5)
   b.tube('Alloy',[p+normal*.007,p+normal*.01+R*.033*s-F*.01,p+normal*.006+R*.026*s-F*.025,p+normal*.007],.0012,16,5)
  for z in [-1.901,-1.966]:
   p=P(.949,z,.003)
   b.bolt(p,R*s,.0052)
  if s>0:
   for j,z in enumerate([-.685,-.529]):
   # Side exhaust pair below the door sill
    p=np.array([1.089+j*.009,.167,z])
    route=unit(a-F*.298)
    exhaust(b,p,route,.051,0,1.04,1.,'Gunmetal','Gunmetal')
    b.tube('Gunmetal',[p-.035*route,p-.253*route,p-R*.51+U*.017+F*.166,p-.69*R+F*.433+U*.051,p-.743*R+F*.84+U*.09],.049,27,sides=14)
    for d in (.085,.194):
     b.ring('Alloy',p-route*d,route,.0495,.0028,34,sides=5)
    b.tube('Seal',[p-.22*route+U*.043,p-.225*route+U*.102],.012,sides=7)
  # Sharp metal rim along each side window
  if b.hi:
   for z in np.linspace(-.5,.4,9):b.bolt(P(.197,z,.001),a,.0031)
if __name__=='__main__':blue()

