from shape import *
from livery import stock
from PIL import Image,ImageFile,ImageFilter
import io,os,sys
ImageFile.LOAD_TRUNCATED_IMAGES=True
paint=[3,3,4,0,0,0,0,0]
rim=[0,0,7,3,5,8,4,2]
eyes=[5,5,1,4,2,4,2,1]
iris=[
[(.355,.272,.086,.252),(.64,.272,.086,.252)],
[(.32,.33,.076,.18),(.605,.33,.076,.18)],
[(.383,.69,.085,.19),(.644,.69,.085,.19)],
[(.342,.35,.073,.226),(.654,.35,.073,.226)],
[(.375,.321,.079,.196),(.665,.324,.079,.196)],
[(.248,.248,.249,.249),(.75,.248,.249,.249)],
[(.5,.5,.49,.49)],[(.5,.5,.499,.499)]]
tints=np.array([[73,111,189],[73,99,188],[143,79,41],[54,139,94],[25,136,182],[42,136,125],[35,116,168],[167,98,41]])
def source(i):
 b=Path('../grid8/models/%d.glb'%i).read_bytes();s=int.from_bytes(b[12:16],'little');a=json.loads(b[20:s+20])
 def get(k):
  v=a['bufferViews'][a['images'][k]['bufferView']];o=s+28+v.get('byteOffset',0);return Image.open(io.BytesIO(b[o:o+v['byteLength']]))
 return a,get
def mix(rgb,target,amount):
 return rgb+(target-rgb)*np.expand_dims(np.clip(amount,0,1),2)
def dye(i,C):
 r,g,b=C.transpose(2,0,1)
 if i==0:return mix(C,(r[...,None]*.87+np.array([13,9,25])),(r-g-4)/20)
 if i==1:return mix(C,np.stack([r*.39,g*1.12+9,b*1.03],2),(b-r-6)/39)
 if i==2:
  A=mix(C,np.stack([r*1.17,g*1.3,b+17],2),(b-g-4)/35)
  return mix(A,np.stack([r*1.1,g*1.18,b+20],2),(g-r-5)/37)
 if i==3:return mix(C,np.stack([r*1.2,g*.91,b*.66],2),(r-g-8)/36)
 if i==4:return mix(C,np.stack([r*1.13,g*.93+3,b*.64],2),(r-g-5)/44)
 if i==5:return mix(C,np.stack([r*.914,g*1.136,b*1.223],2),(b-r-3)/31)
 if i==6:return mix(C,np.stack([r*.73,g*.9,b*1.05],2),(b-r-4)/22)
 if i==7:return mix(C,np.stack([r*.43,g*.99,b*1.08],2),(b-r-5)/43)
def draweye(i,C,x,y):
 r,g,b=C.transpose(2,0,1)
 if i<5:
  u=1-y if i==2 else y
  xx=2*(x-.5)
  arch=np.sin(3.1416*np.abs(xx))
  L=[.34+.076*xx**2-.017*xx,.435+.086*xx**2-.041*xx,.295+.175*np.abs(xx)**.82,.343+.197*np.abs(xx)**.75,.68+.15*arch+.081*xx][i]
  lid=np.array([[149,137,159],[12,101,188],[139,233,11],[247,108,39],[223,26,17]])[i]
  C=(np.zeros((len(y),x.shape[1],3),'f')+[249,249,249])*(1-.062*xx**4)[...,None]
 elif i==7:C[:]=244
 for cx,cy,rx,ry in iris[i]:
  X=(x-cx)/rx;Y=(y-cy)/ry;R=np.sqrt(X*X+Y*Y);a=np.arctan2(Y,X)
  fibre=.83+.18*np.sin(117*a+1.1*np.sin(13*a)+7*R)+.14*np.cos(246*a+7*np.cos(59*a)-3*R)+.12*np.cos(a*55+R*9)
  u=Y*(-1 if i in [0,1,3,4,5] else 1)
  strength=(1.16+u*.58)*fibre*(1-.8*np.clip((R-.79)*6.5,0,1))
  col=10+strength[...,None]*tints[i]
  col+=np.exp(-((R-.55)/.042)**2)[...,None]*[55,34,9]
  col=mix(col,np.array([4,8,15]),(.56-R)*60)
  glow=np.exp(-((X+.26)**2+(u+.68)**2)*96)+.58*np.exp(-((X-.32)**2+(u+.57)**2)*336)
  col=mix(col,255,glow*2)
  a=np.clip((1.005-R)*91,0,1)
  C=mix(C,col,a)
 if i<5:
  d=(1-y if i==2 else y)-L
  C*=1-.36*np.exp(-np.abs(d)*15)[:,:,None]
  C=mix(C,np.array([37,26,32]),(d+.013)*420)
  C=mix(C,lid*(.75+.25*np.clip(d*16,0,1))[...,None],(d-.009)*420)
 return C
def bake(i,k,im,sz):
 rgba=im.mode in ('LA','RGBA') or 'transparency' in im.info
 w,h=im.size;W,H=round(sz*w/max(w,h)),round(sz*h/max(w,h))
 inp=im.convert('RGB').resize((W,H),Image.Resampling.LANCZOS).filter(ImageFilter.UnsharpMask(radius=sz/1536,percent=73,threshold=3))
 out=Image.new('RGB',(W,H))
 mr=Image.new('RGB',(W,H)) if k in (paint[i],rim[i]) else None
 rng=np.random.default_rng(247*i+k)
 for y0 in range(0,H,128):
  y1=min(y0+128,H);box=(0,y0,W,y1)
  C=np.asarray(inp.crop(box),dtype=np.float32)
  x=np.arange(W,dtype='f')[None,:]/W;y=np.arange(y0,y1,dtype='f')[:,None]/H
  luma=C.mean(2);s=np.ptp(C,axis=2)
  if k==eyes[i]:C=draweye(i,C,x,y)
  if i==5 and k==2:C=dye(i,C)
  if mr is not None:
   grain=rng.standard_normal(luma.shape,dtype=np.float32)
   if k==paint[i]:
    C=dye(i,C)
    chrome=np.clip((luma-84)/78,0,1)*np.clip((26-s)/21,0,1)
    if i in (4,7,2):chrome*=.14
    if i==0:
     weavemask=((x>.555)&(y<.85)&(s<22)&(luma<125))|((y>.855)&(x>.34)&(x<.792)&(luma<93))
     A=4096*(x+y)/17;B=4096*(x-y)/17
     d=np.where((np.floor(A)+np.floor(B))%2==0,A,B)
     weave=13*np.sin(np.pi*(d%1))**2+3*np.cos(6*np.pi*d)-4
     C=mix(C,((luma*.47+36+weave)[...,None]+np.array([0,1,5])),weavemask)
     chrome=np.where(weavemask,.32,chrome)
    if i==7:
     C=mix(C,np.array([11,190,242]),np.clip((C[...,2]-C[...,0]-57)/90,0,1)*.37)
    C+=grain[...,None]*.86
    rough=63+grain*5.7+np.clip((50-luma)*2,0,119)-chrome*25
    metal=[102,81,66,42,27,87,55,45][i]+chrome*138
   else:
    alloy=np.clip((luma-40)/54,0,1)
    if i==4: alloy=np.maximum(alloy,np.clip((s-21)/43,0,1))
    if i in (4,7):alloy*=np.where((s<25)&(luma>121),.2,1)
    if i==0:alloy=np.clip((luma-24)/36,0,1)
    C=C*(1+alloy[:,:,None]*[1.45,.51,.47,.26,.43,.51,.34,.43][i])+np.maximum(0,30-luma)[...,None]*.5
    rough=168-125*alloy+grain*7
    metal=213*alloy
   mr.paste(Image.fromarray(np.stack([np.full_like(metal,255),rough,metal],2).clip(0,255).astype('uint8')),(0,y0))
  out.paste(Image.fromarray(C.clip(0,255).astype('uint8')),(0,y0))
 if i==7 and k==0:stock(out)
 if rgba:out.putalpha(im.convert("RGBA").getchannel("A").resize((W,H),Image.Resampling.LANCZOS))
 return out,mr
def bakeall(i,sz):
 a,get=source(i)
 for k in sorted(set(m['pbrMetallicRoughness']['baseColorTexture']['index'] for m in a['materials'] if 'baseColorTexture' in m['pbrMetallicRoughness'])):
  im=get(k)
  if max(im.size)<=8:continue
  base=f'cache/{i}-{k}-{sz}'
  if os.path.exists(base+'.base'):continue
  rgb,mr=bake(i,k,im,sz)
  if mr:mr.save(base+'.metal','JPEG',quality=88,subsampling=0)
  if rgb.mode=='RGBA':rgb.save(base+'.base','PNG',compress_level=3)
  else:rgb.save(base+'.base','JPEG',quality=95,subsampling=0)
 print(i,sz,flush=True)
if __name__=='__main__':
 import multiprocessing
 with multiprocessing.Pool(3) as pool:pool.starmap(bakeall,[(i,int(sys.argv[1])) for i in range(8)])
