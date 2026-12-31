"""Extend the scene to a 6.4 x 6.4 km coastal tile.
The central 1.6 km square, including all four course quadrants, stays in AHN6.
A coarser DTM, DSM and 2025 orthophotos define the background outside the seam.
"""
import os
os.environ['OPENCV_LOG_LEVEL']='ERROR'
from field import *
import struct,json,glob
from scipy.spatial import Delaunay
from scipy.ndimage import median_filter,gaussian_filter1d
from shapely.geometry import shape
from shapely import get_parts,oriented_envelope
import mapbox_earcut as earcut
from PIL import Image
root=Path('../refs/pdok')
dest=Path('../build/env')
def image(k):
 def tile(n):
  path=root/('coast%s%d.%s'%(k,n,'jpg' if k=='' else 'tif'))
  with Image.open(path)as im:
   if k:
    x0,y0=im.tag[33922][3:5];sx,sy=im.tag[33550][:2]
    assert sx==sy==2 and x0==94600+(n%2)*3200 and y0==489400+(n//2)*3200
   assert im.size==(1600,1600)
   return np.asarray(im)
 return np.vstack([np.hstack([tile(j),tile(j+1)])for j in (2,0)])
def at(im,q):
 return sample(im,(q+2400.)*.25)
def refline(land):
 good=(land<100)&(land>-.05)
 landfall=np.argmax(cv2.blur(good.astype('f'),(3,5))>.771,axis=1)
 brink=gaussian_filter1d(median_filter(landfall.astype('d'),size=41),6.436)
 # DTM invalid cells are over water, inside buildings, under hedges and beyond tip rows.
 shore=np.column_stack((brink*2.-2399.,np.arange(3200)*2.-2399.))
 return shore
def ortho(dt,canopy,shore):
 img=image('')
 # Reduce projected bin size on the sea. Sky tints and specular detail are evaluated live.
 x=np.arange(3200)*2-2399.
 d=x[None,:]-shore[:,0:1]
 shape=ramp(d,-56,84)[...,None]
 water=np.array([29.,58.,72.],np.float32)
 a=water+(img.astype('f')-water)*shape
 # Moderate high contrasts of the dark static photographic shadows of trees.
 a=np.clip(a+7.6*ramp(canopy,0,6)[...,None],0,255)
 im=Image.fromarray(a.astype('uint8'))
 im.resize((2048,2048),Image.Resampling.LANCZOS).save(dest/'horizon.webp','WEBP',quality=83,method=4)
def smooth(a,b):
 return cv2.GaussianBlur(a,(0,0),b)
def boundary(xz):return np.max(np.abs(xz-800),axis=-1)-800.
def extend(dt,treeH,shore):
 rng=np.random.default_rng(32823)
 land=np.load('cache/land.npz')
 V=land['v']
 border=V[np.abs(boundary(V[:,::2]))<.00001]
 p=border[:,::2]
 idx=np.argsort(np.arctan2(p[:,1]-800,p[:,0]-800));border=border[idx];p=p[idx]
 blocks=[p]
 for lo,hi,step in [(0,133,11.7),(133,476,19.61),(476,1155,30.88),(1155,2400,49.17)]:
  axis=np.arange(-2400.+step/2,4000.,step)
  q=np.stack(np.meshgrid(axis,axis),-1).reshape(-1,2)
  q+=rng.uniform(-.22*step,.22*step,q.shape)
  d=boundary(q)
  blocks.append(q[(d>max(6.,lo))&(d<hi)])
 # Resolve the height break at the edge of the sand and wave run-up.
 q=shore[1::13]
 for step in [-81.,-36.,0.,44.,100.,148.]:
  x=q+[step,0];blocks.append(x[boundary(x)>5.9])
 for edge in [-2400.,4000.]:
  u=np.linspace(-2400,4000,128)
  blocks.extend([np.column_stack([np.full(len(u),edge),u]),np.column_stack([u[1:-1],np.full(len(u)-2,edge)])])
 loc=np.concatenate(blocks)
 d=boundary(loc)
 triangles=Delaunay(loc).simplices[:,::-1]
 triangles=triangles[boundary(loc[triangles].mean(1))>.0001]
 seg=triangles[:,[[0,1],[1,2],[2,0]]].reshape(-1,2)
 seg=seg[(seg<len(p)).all(1)]
 missing=set((j,(j+1)%len(p))for j in range(len(p)))-set(map(tuple,seg))-set(map(tuple,seg[:,::-1]))
 print('coast triangles',len(triangles),'vertices',len(loc),'sealed perimeter',len(p),'missing',len(missing),flush=True)
 assert not missing and len(loc)<65536
 # Low-frequency canopy height contributes to the skyline far from the racing area.
 lt=at(smooth(dt,1.28),loc)
 high=at(smooth(dt,4.),loc)
 volume=at(smooth(np.clip(treeH-.6,0.,16.),2.715),loc)
 cloud=volume*ramp(d,43,242)*ramp(lt,1,3)
 y=lt+ramp(d,115,850)*(high-lt)*.625+cloud
 dx=loc[:,0]-np.interp(loc[:,1],shore[:,1],shore[:,0])
 y=np.where(dx<-8.,-.35,y)
 y[:len(p)]=border[:,1]
 pos=xyz(loc,y)
 a,b,c=pos[triangles].transpose(1,0,2)
 n=normalize(np.cross(b-a,c-a))
 assert np.min(n[:,1])>0
 normal=np.zeros_like(pos)
 for j in range(3):np.add.at(normal,triangles[:,j],n)
 normal=normalize(normal)
 # 10 cm horizontal, 1 cm vertical quantisation. Supply full-precision inner border separately.
 packed=np.empty((len(pos),12),'u1')
 packed[:,:6]=np.rint((pos+[2400,10,2400])*[10,100,10]).astype('<u2').view('u1')
 packed[:,6:8]=np.rint(np.clip(dx*25,-32768,32767)).astype('<i2').reshape(-1,1).view('u1')
 packed[:,8:11]=np.rint(normal*127).astype('i1').view('u1')
 packed[:,11]=np.rint(np.clip(cloud*16,0,255)).astype('u1')
 exact=(np.round(border*[250,2000,250])/[250,2000,250]).astype('<f4')
 (dest/'coast.bin').write_bytes(struct.pack('<III',len(pos),len(p),triangles.size)+exact.tobytes()+packed.tobytes()+triangles.astype('<u2').tobytes())
 line=np.rint(shore[:,0]*10).astype('<i2')
 (dest/'shore.bin').write_bytes(line.tobytes())
 return dx
def fill(dtm,top,shore):
 bad=(np.abs(dtm)>100)
 west=np.arange(len(dtm))[None,:]*2.-2399.<shore[:,0:1]-8.
 bad&=~west
 dtm[west]=-.35
 dtm[bad]=0.
 # Normalised convolution. Avoid a blind extrapolation through buildings on a slope.
 weight=(~bad).astype('f')
 q=dtm
 for sigma in (1.,3.,8.,19.):
  v=smooth(weight,sigma)
  f=bad&(v>.024)
  q[f]=(smooth(q,sigma)[f]/v[f])
  weight[f]=1.;bad[f]=False
 if bad.any():
  print('unresolved height samples',bad.sum())
  q[bad]=12.
 top[top>100]=0.
 return q,np.clip(top-q,0,65)
if __name__=='__main__':
 dt=image('dtm')
 coast=refline(dt)
 dsm=image('dsm')
 dt,cover=fill(dt,dsm,coast)
 print('coast',np.round(coast[::400].T),flush=True)
 ortho(dt,cover,coast)
 extend(dt,cover,coast)
 np.savez('cache/coast.npz',dt=dt,dsm=dsm)

