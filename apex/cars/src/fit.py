from shape import *
from scipy.optimize import minimize
import ctypes,sys
from PIL import Image
from scipy.ndimage import binary_erosion
lib=ctypes.CDLL('fit/lib.so');lib.render.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_void_p]
def trace(i):
 a=np.asarray(Image.open(f'fit/art{i}.png').convert('RGBA'))[:,:,3]
 return a>208
def project(v,cam):
 yaw,pitch,D,s,u,v0=cam
 A,B=np.deg2rad([yaw,pitch])
 x,y,z=v.T
 X=x*np.cos(A)+z*np.sin(A);Z=z*np.cos(A)-x*np.sin(A);Y=y-.85
 d=1-(Z*np.cos(B)+Y*np.sin(B))/D
 return np.stack([u+s*X/d,v0-s*(Y*np.cos(B)-Z*np.sin(B))/d],1)
def raster(xy,f,shape):
 a=np.zeros(shape,np.uint8)
 v=np.ascontiguousarray(xy,dtype='float64');ix=np.ascontiguousarray(f,np.int32)
 lib.render(v.ctypes.data,ix.ctypes.data,len(ix),a.shape[1],a.shape[0],a.ctypes.data)
 return a.astype(bool)
def iou(A,B):return (A&B).sum()/(A|B).sum()
def fit(i):
 a=trace(i);samp=2
 parts=list(items(i));fs=[];nv=0
 for m,w,v,n,uv,f in parts:fs.append(f+nv);nv+=len(v)
 f=np.vstack(fs).astype('i')
 def xyz(p):return np.vstack([morph(i,v,w,p) for _,w,v,*_ in parts])
 p=priors[i];base=np.vstack([v for _,w,v,*_ in parts])
 u=xyz(p)
 start=[35,38,32,47,-42,43,47,43][i]
 def init(yaw,pitch,D):
  q=project(u,[yaw,pitch,D,1,0,0])
  y,x=np.nonzero(a)
  s=(np.ptp(x)/np.ptp(q[:,0])*.6+np.ptp(y)/np.ptp(q[:,1])*.4)
  return [yaw,pitch,D,s,*((np.array([x.max()+x.min(),y.max()+y.min()])-s*(q.max(0)+q.min(0)))/2)]
 def loss(c,g=u,S=2):
  if abs(c[0]-start)>24 or not -4<c[1]<25 or not 5.8<c[2]<60:return 9.
  return 1-iou(raster(project(g,c)/S,f,a[::S,::S].shape),a[::S,::S])
 def opt(c,g,S,it):
  return minimize(lambda k:loss(k,g,S),c,method='Nelder-Mead',options={'maxiter':it,'initial_simplex':np.vstack([c,c+np.diag([2.,1.4,1.,3.,3.,3.])])}).x
 c=min([init(yaw,pitch,D) for yaw in np.arange(start-20,start+21,4) for pitch in [2,6,11,15] for D in [9,16,35]],key=lambda x:loss(x,u,3))
 c=opt(c,u,2,135)
 scales=np.array([.067,.055,.055,.12,.043])
 def obj(x):
  return loss(c,xyz(p+x*scales),2)+.003*np.sum(x*x)
 delta=minimize(obj,np.zeros(5),method='Nelder-Mead',options={'initial_simplex':np.vstack([np.zeros(5),np.eye(5)*.5]),'maxiter':108}).x
 d=p+delta*scales
 if i in [5,6]:d[3]=0
 c=opt(c,xyz(d),1,90)
 score=1-loss(c,xyz(d),1);before=1-loss(c,base,1)
 print(i,'score',round(before,3),round(score,3),'p',d.round(3),'cam',c.round(2),flush=True)
 json.dump(dict(p=d.tolist(),camera=c.tolist(),base=before,score=score),open(f'fit/{i}.json','w'))
if __name__=='__main__':
 import multiprocessing
 with multiprocessing.Pool(4) as pool:pool.map(fit,range(8))
