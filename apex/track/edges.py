from orthogonal import *
import subprocess
def scores(img):
  # Local contrast on the pavement side, achromatic bright strokes, no credit for gravel.
  a=img.reshape(8192,6,640,3).mean(1,dtype=np.float32)
  y=cv2.GaussianBlur(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY),(5,3),.63,sigmaY=.44)
  saturation=np.maximum(0,a.max(2)-a.min(2)-14)
  yy=y-1.7*saturation
  scores=[]
  for sign in [-1,1]:
   ref=sum(np.roll(y,k*sign,axis=1) for k in [3,5,7,10])/4
   distant=sum(np.roll(y,-k*sign,axis=1) for k in [3,4,5])/3
   bg=sum(np.roll(y,k*sign,axis=1) for k in [13,19,26])/3
   paint=np.clip((yy-184)*.015,0,1)
   inside=np.clip((y-ref-8)/49,0,1)
   outside=np.clip((y-distant-7)/57,0,1)
   confidence=(inside*.714+outside*.23+paint*.226)*(1.-np.clip((saturation-1)*.035,0,.95))
   confidence-=np.clip((bg-198)*.016,0,.37)
   scores.append(confidence[:,122:584])
  return np.hstack(scores).astype('f')
if __name__=='__main__':
 img=np.load('cache/unroll.npy',mmap_mode="r")
 if not (cache/'edges.f32').exists():scores(img).tofile('cache/edges.f32')
 subprocess.check_call(['cache/lines'])
 xy=np.fromfile('cache/pair.bin','i').reshape(-1,2)
 a=(xy-320)*.08
 np.save('cache/fitted.npy',a)
 print('width',np.percentile(a[:,1]-a[:,0],[0,1,5,25,50,75,90,99,100]),'centres',np.percentile(a.mean(1),[0,10,50,90,100]))
 chart('solved',img,np.repeat(a,6,axis=0).T,step=8,width=1536,scale=1/.64)
 chart('solvedbig',img[:,160:480],np.repeat(a,6,axis=0).T,step=4,width=1536,scale=1/.32)

