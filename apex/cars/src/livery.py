from PIL import Image,ImageDraw,ImageFont
import numpy as np
# Vector lettering for the four large number placements and three word marks on the blue stock car.
def stock(im):
 s=im.width/1024
 def draw_box(rect,kind,flip):
  X,Y,R,B=[round(p*s) for p in rect];w,h=R-X,B-Y
  x,y=np.meshgrid(np.linspace(0,1,w)[:,None],np.linspace(0,1,h)[:,None])
  def C(x,y):return np.float32(im.getpixel((x,y)))
  if kind=='43':
   a,b,c,d=C(X+3,Y+7),C(R-4,Y+7),C(X+3,B-6),C(R-4,B-6)
   if w>130*s:a=b=c=d=np.array([9,189,232])
   def rgb(a,b,c,d):return a*(1-x)*(1-y)+b*x*(1-y)+c*(1-x)*y+d*x*y
   bg=np.stack([rgb(*k) for k in zip(a,b,c,d)],2).astype('uint8')
   A=Image.fromarray(bg)
   u=6
   em=Image.new("RGBA",(160*u,116*u))
   dr=ImageDraw.Draw(em)
   for color,dx,dy in [('#101419',-5,4),('#fffdf7',0,0)]:
    def pos(x,y):return int(u*(x+dx-.235*y+26)),int(u*(y+dy+5))
    def polygon(ps):dr.polygon([pos(*p) for p in ps],fill=color)
    polygon([(38,1),(64,1),(64,58),(72,58),(72,77),(64,77),(64,103),(42,103),(42,77),(5,77),(0,60),(38,1),(43,26),(19,58),(42,58),(42,22)])
    polygon([(77,10),(89,3),(102,0),(115,1),(126,6),(132,15),(134,26),(131,38),(124,47),(119,50),(130,55),(135,65),(135,81),(129,94),(118,101),(103,104),(87,102),(73,96),(80,79),(91,84),(103,85),(110,82),(113,73),(111,65),(104,61),(89,61),(89,43),(101,43),(109,39),(112,30),(110,23),(102,19),(92,21),(83,26)])
   if flip:em=em.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
   em=em.resize((w,h),Image.Resampling.LANCZOS)
   A.paste(em,(0,0),em)
  else:
   A=Image.new('RGB',(w,h))
   l=np.mean(np.array(im.crop((X,Y,X+3,B))),axis=1)
   r=np.mean(np.array(im.crop((R-3,Y,R,B))),axis=1)
   bg=l[:,None,:]*(1-x[:,:,None])+r[:,None,:]*x[:,:,None]
   A=Image.fromarray(bg.astype('uint8'))
   font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',190)
   em=Image.new('RGBA',(920,200))
   d=ImageDraw.Draw(em);d.text((20,0),'DINOCO',fill='#fffdf8',stroke_width=5,stroke_fill='#af5223',font=font)
   em=em.crop(em.getbbox()).resize((w-4,h-4),Image.Resampling.LANCZOS)
   if flip:em=em.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
   A.paste(em,(2,2),em)
  im.paste(A,(X,Y))
 for rect,flip in [((548,82,711,197),0),((220,404,340,488),0),((288,261,407,345),1),((686,279,804,360),0)]:draw_box(rect,'43',flip)
 for rect,flip in [((20,344,204,380),1),((444,372,627,408),0),((333,140,437,168),0)]:draw_box(rect,'name',flip)
 return im
