"""Trace model and reference outlines in the same two virtual cameras."""
import os,sys
import cv2,ctypes,numpy as np,json
from pathlib import Path
from scipy.spatial import cKDTree
import outlines
cv2.setNumThreads(1)
lib=ctypes.CDLL('tmp/profile.so')
ptr=ctypes.c_void_p
lib.visible.argtypes=[ptr,ptr,ctypes.c_int,ptr,ptr,ptr,ctypes.c_int,ctypes.c_int]
def model(i):
 # Lower-detail glTF or rebuilt meshes before the deformation field.
 file=Path('tmp/unfit%d.npz'%i)
 if file.exists()and 'RETRACE' not in os.environ:
  a=np.load(file)
  return a['p'],a['w'],a['f'],a['c']
 from details import create
 b=create(i,False)
 V,W,F=[],[],[];n=0
 c=np.zeros((5,3))
 for w,v in b.hubs.items():c[w]=v
 for m,w,v,_,uv,f in b.geo:
  # Interior voxels of the grille and the projected badges don't affect the measurements.
  if not len(f):continue
  if isinstance(m,str) and m not in ('Gaze','Tread','Eyelid','Moulded sidewall','Lid edge') and max(np.ptp(v,0))<.14:continue
  V.append(v.astype(float));W.append(np.full(len(v),w,'i'));F.append(f+n)
  n+=len(v)
 v=np.vstack(V);w=np.hstack(W);f=np.vstack(F)
 # No change in shading or detail in the actual export. Merge duplicate positions just for the solver.
 _,un,idx=np.unique(np.c_[np.rint(v*100000).astype('i'),w],axis=0,return_index=True,return_inverse=True)
 v=v[un];w=w[un];f=np.ascontiguousarray(idx[f],dtype=np.int32)
 np.savez(file,p=v,w=w,f=f,c=c)
 return v,w,f,c
def camera(i,j):
 if j==1:return np.array(json.load(open('poses.json'))[i])
 img=cv2.imread('fit/art%d.png'%i,-1)
 h,w=img.shape[:2]
 A,B,D,s,u,v=json.load(open(f'fit/{i}.json'))['camera']
 f=min(500/w,300/h)
 return np.array([A,B,0,D,s*f,250+(u-w/2)*f,150+(v-h/2)*f])
def project(P,c,inv=False):
 A,B,R=np.deg2rad(c[:3]);D,s,u,v0=c[3:]
 x,y,z=P.T;X=x*np.cos(A)+z*np.sin(A);Z=z*np.cos(A)-x*np.sin(A);Y=y-.85
 d=1.-(Z*np.cos(B)+Y*np.sin(B))/D
 a=X/d;b=(Z*np.sin(B)-Y*np.cos(B))/d
 xy=np.c_[u+s*(a*np.cos(R)-b*np.sin(R)),v0+s*(a*np.sin(R)+b*np.cos(R))]
 return np.c_[xy,1/d] if inv else xy
class View:
 def __init__(self,i,j,S=3):
  self.i=i;self.j=j;self.size=500*S,300*S;self.S=S;self.cam=camera(i,j)
  def load():
   if j:
    img=cv2.imread(f'../../screen/{i}/Reference.jpg')
    img=cv2.resize(img,self.size,interpolation=cv2.INTER_LANCZOS4)
    mask=np.zeros(img.shape[:2],'uint8')
    cv2.fillPoly(mask,[S*np.array(outlines.outlines[i],'i')],255)
    return img,mask
   image=cv2.imread(f'fit/art{i}.png',-1)
   h,w=image.shape[:2]
   f=S*min(500/w,300/h)
   M=np.array([[f,0,250*S-.5*w*f],[0,f,150*S-.5*h*f]])
   a=cv2.warpAffine(image,M,self.size,flags=cv2.INTER_CUBIC)
   t=a[:,:,3:4]/255.
   rgb=np.round(251+(a[:,:,:3].astype(float)-251)*t)
   return rgb.astype('uint8'),(a[:,:,3]>202).astype('uint8')*255
  self.ref,self.mask=load()
  # Pixel centres, not centreline markings. The movie matte is a hand trace of
  # the major exterior only. Do not use internal holes or body reflections as constraints.
  self.query=self.boundary(self.mask)
 def boundary(self,mask):
  contours,_=cv2.findContours(mask,cv2.RETR_EXTERNAL if self.j else cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
  return np.vstack([v.reshape(-1,2) for v in contours if len(v)>self.S*21])
 def render(self,p,f,c):
  xyz=project(p,c,True)
  xyz[:,:2]*=self.S
  xyz=np.ascontiguousarray(xyz,dtype=np.float64);f=np.ascontiguousarray(f,dtype=np.int32)
  wh=self.size[::-1];ix=np.full(wh,-1,'i');coords=np.zeros(wh+(2,),'f');z=np.zeros(wh,'f')
  lib.visible(xyz.ctypes.data,f.ctypes.data,len(f),ix.ctypes.data,coords.ctypes.data,z.ctypes.data,*self.size)
  self.ix,self.coords,self.z=ix,coords,z
  visible=(ix>=0).astype('uint8')
  if self.j:
   # The film outline does not try to describe gaps between spoilers.
   v,_=cv2.findContours(visible,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
   cv2.drawContours(visible,v,-1,1,cv2.FILLED)
  self.trace=self.boundary(visible)
  self.trace=self.trace[ix[self.trace[:,1],self.trace[:,0]]>=0]
  self.occupancy=visible
  self.iou=np.count_nonzero(visible&(self.mask>0))/np.count_nonzero(visible|(self.mask>0))
 def pick(self,uv,f):
  x,y=uv.T.astype(int)
  m=self.ix[y,x]<0
  if m.any():
   tree=cKDTree(self.trace)
   x[m],y[m]=self.trace[tree.query(np.c_[x[m],y[m]])[1]].T
  face=f[self.ix[y,x]]
  a,b=self.coords[y,x].T
  return face,np.c_[1.-a-b,a,b]
 def guide(self,save):
  # Measurement guide in 500 x 300 lens coordinates, for marking landmarks.
  img=self.ref.copy()
  for n in range(0,500,25):
   strength=1 if n%50==0 else 0
   val=(30,130,155)if strength else (85,111,143)
   x=self.S*n
   cv2.line(img,(x,0),(x,300*self.S-1),val,1)
   if n<300:cv2.line(img,(0,x),(500*self.S-1,x),val,1)
  img=cv2.addWeighted(img,.41,self.ref,.59,0)
  for u in range(50,500,50):
   for v in range(50,300,50):cv2.circle(img,(u*self.S,v*self.S),2,(177,207,220),-1)
  for x in range(50,500,50):cv2.putText(img,str(x),(x*self.S-11,22),0,.52,(36,152,218),2)
  for y in range(50,300,50):cv2.putText(img,str(y),(4,y*self.S+6),0,.52,(36,152,218),2)
  cv2.imwrite(save,img,[cv2.IMWRITE_JPEG_QUALITY,95])
 def preview(self,save):
  ext=self.ref.copy()
  overlay=ext.copy()
  overlay[self.occupancy>0]=[251,185,74]
  ext=cv2.addWeighted(ext,.87,overlay,.13,0)
  ext[self.query[:,1],self.query[:,0]]=[110,230,51]
  ext[self.trace[:,1],self.trace[:,0]]=[13,132,255]
  cv2.imwrite(save,ext,[cv2.IMWRITE_JPEG_QUALITY,97])
def run(i):
 p,w,f,c=model(i)
 print(i,len(p),len(f),c[:3].round(3).tolist(),flush=True)
 for j in range(2):
  a=View(i,j,2)
  a.render(p,f,a.cam)
  u=f'tmp/mark{i}{j}.jpg'
  a.guide(u)
  a.preview(f'tmp/start{i}{j}.jpg')
if __name__=='__main__':
 import multiprocessing
 with multiprocessing.Pool(3)as pool:pool.map(run,range(8))

