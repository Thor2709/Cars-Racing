"""Small exterior plates and badges. Camera-independent 3D placement."""
from form import *
from PIL import Image,ImageDraw,ImageFont
from wheels import font
import io,cairosvg
def svg(W,H,inner,scale=1):
 s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*scale}" height="{H*scale}" viewBox="0 0 {W} {H}">{inner}</svg>'
 return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode()))).convert("RGBA")
def typeface(pic,txt,x,y,w,h,color='#ffffff',weight=1,italic=False,outline=None,edge=0):
 f=ImageFont.truetype(font(weight,italic),245)
 m=Image.new("L",(int(f.getlength(txt)+158),492))
 p=ImageDraw.Draw(m)
 p.text((56,18),txt,255,font=f,stroke_width=edge)
 mask=m.crop(m.getbbox()).resize((w,h),Image.Resampling.LANCZOS)
 if outline:
  D=int(outline[1]);O=cv2.dilate(np.array(mask),np.ones((2*D+1,)*2,'uint8'))
  pic.paste(outline[0],(x,y,x+w,y+h),Image.fromarray(O))
 pic.paste(color,(int(x),int(y),int(x)+w,int(y)+h),mask)
def flat(b,mat,point,normal,w,h,up=U):
 x,y,a=frame(normal,up)
 u,v=np.meshgrid([0.,1.],[0.,1.])
 b.sheet(mat,np.asarray(point)+x*(u[...,None]-.5)*w+y*(.5-v[...,None])*h,np.stack([u,v],-1),flip=True)
def setup(b):
 i=b.i
 # plate centers taken from the mounted parts in the car files
 spec={0:('BOOST','NITROPOLIS','','FEB','01','e5e3dc','1e318a',.304,.143,[0,.62,-1.522]),2:('WINGO','SPOILERVILLE','','FEB','02','f2eee5','4ba7b6',.342,.162,[-.046,.53,-1.837]),3:('SNOT ROD','','','','','3b211b','f2eee6',.387,.185,[.001,.962,-2.345]),5:('301PCE','CALIFORNIA','','FEB','02','e4e1cf','18325f',.336,.161,[-.002,.40,-2.061]),6:('51HHMD','Carburetor','County','DEC','06','472725','f3f5f3',.34,.172,[0,.411,-2.417])}
 if i not in spec:return
 label,state,foot,month,year,back,front,w,h,c=spec[i]
 c=np.array(c,float);a=unit(B+([0.,-.014,0.,-.118,0.,0.,0.,0.][i])*U)
 x,y,a=frame(a)
 img=Image.new('RGB',(1024,512),'#'+back);d=ImageDraw.Draw(img)
 edge='#'+('babab4' if i==3 else '756254' if i==6 else '756e6b')
 for border,color,size in [(3,edge,8),(18,edge,3),(25,'#'+front,2)]:
  d.rounded_rectangle((border,border,1023-border,511-border),36,outline=color,width=size)
 if state:typeface(img,state,318,39,388,62,'#b81716' if i==5 else '#'+front,edge=2)
 if foot:typeface(img,foot,380,397,264,57,'#'+front)
 if month:
  for x0,word,fg,bg in [(62,month,'#171922','#f2e8bf'),(842,year,'#812920' if i!=0 else '#283058','#e1b366' if i!=0 else '#c4d8e9')]:
   d.rounded_rectangle((x0,42,x0+117,122),7,fill=bg,outline='#383b4e',width=3)
   typeface(img,word,x0+11,56,96,51,fg)
 width=[613,0,612,866,0,827,861][i];height=235 if i!=3 else 258
 for ox,oy,tint in [(3,5,'#130f15' if i in [3,6] else '#9d9da6'),(-2,-2,'#fff4de'),(0,0,'#'+front)]:
  typeface(img,label,(1024-width)//2+ox,141+oy if i!=3 else 125+oy,width,height,tint,edge=2)
 if not b.hi:img=img.resize((512,256),Image.Resampling.LANCZOS)
 b.decals['Registration']=(img,dict(rough=.34,metal=.18,coat=.12))
 b.tri('Carbon',[c+a*-.006+w*u*x+h*v*y for u,v in [(-.536,-.556),(.536,-.556),(.536,.556),(-.536,.556)]],a)
 flat(b,'Registration',c,a,w,h)
 for sign in (-1,1):
  b.tube('Gunmetal' if i==0 else 'Alloy',[c+w*.51*sign*x-y*.509*h,c+w*.51*sign*x+y*.509*h],.006,sides=7)
  b.tube('Gunmetal' if i==0 else 'Alloy',[c-y*.504*h*sign-x*.507*w,c-y*.504*h*sign+x*.507*w],.006,sides=7)
  if i==0:continue # fasteners on the plate carrier in boost_tail
  for k in [-1,1]:
   b.bolt(c+x*w*sign*.282+y*h*k*.382+a*.002,a,.0053)
