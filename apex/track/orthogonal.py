"""Road-space analysis of the 2025 PDOK orthophoto. RD New in metres, positive z is south."""
import cv2,zipfile,numpy as np,json
from pathlib import Path
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d
cv2.setNumThreads(2)
cache=Path('cache')
def normalize(a):
 return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-10)
def along(x,blur):return gaussian_filter1d(x,blur,axis=0,mode="wrap")
def pathline(p,t):
 j=np.r_[np.arange(len(p)),len(p)]
 interp=CubicSpline(j,np.vstack((p,p[0])),bc_type='periodic')
 u=np.asarray(t)*len(p)
 return interp(u),normalize(interp(u,1))[:,::-1]*[-1,1]
def aerial():
 with zipfile.ZipFile('../../Aerial.zip') as z:
  img=np.empty((20000,20000,3),np.uint8)
  for i in range(8):
   for j in range(8):
    a=z.read(f'tile{i}{j}.jpg')
    img[(7-j)*2500:(8-j)*2500,i*2500:(i+1)*2500]=cv2.imdecode(np.frombuffer(a,np.uint8),1)
 return img
def remap(img,p):
 return cv2.remap(img,(p.astype(np.float32)*12.5-.5),None,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def approx():
 d=json.load(open('cache/approx.json'))
 return d['L'],np.array(d['road'])[:,:2]
def ribbon(img,p,t,u):
 c,r=pathline(p,t)
 return np.concatenate([remap(img,c[j:j+1000,None]+r[j:j+1000,None]*u[None,:,None]) for j in range(0,len(t),1000)])
def chart(name,pic,tracks=[],variables=[],step=8,width=1600,scale=1,grid=True):
 n=pic.shape[0]
 rows=int(np.ceil(n/(width*step)))
 v=pic.shape[1]//step;D=np.full(((v+19)*rows,width,3),24,'uint8')
 for row in range(rows):
  start=row*width*step;end=min(n,start+width*step)
  if start>=end:continue
  l=(end-start)//step
  y=(19+v)*row+19
  out=cv2.resize(pic[start:end].transpose(1,0,2),(l,v),interpolation=cv2.INTER_AREA)
  for tr,col in zip(tracks,[(255,227,15),(230,243,14),(70,248,223),(109,34,220),(33,32,233)]):
   a=tr[start:end].reshape(l,step).mean(1)
   pts=np.stack([np.arange(l),v/2+a*scale],1)
   cv2.polylines(out,[np.rint(pts).astype(np.int32)],False,col,1,cv2.LINE_AA)
  D[y:y+v,:l]=out
  for j in range(0,l,100):
   cv2.putText(D,str((j+start//step)*step),(j+1,y-5),cv2.FONT_HERSHEY_SIMPLEX,.39,(216,227,255),1,cv2.LINE_AA)
   if grid:D[y:y+v:6,j]=(79,236,249)
 cv2.imwrite('cache/'+name+'.jpg',D,[cv2.IMWRITE_JPEG_QUALITY,94])
if __name__=='__main__':
 L,p=approx()
 t=np.arange(49152)/49152
 u=np.arange(-320,320)*.08
 pic=ribbon(aerial(),p,t,u)
 np.save('cache/unroll.npy',pic)
 chart('line',pic,step=16,width=1536)
 chart('fine',pic,step=8,width=1536)

