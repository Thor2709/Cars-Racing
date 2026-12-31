"""Select and recoat each original UV island in the body textures. Preserve the painted panel gaps."""
from pathlib import Path
from PIL import Image
import numpy as np
import cv2
import sys
from bake import paint
cv2.setNumThreads(1)
def step(x,a=0,b=1):
 u=np.clip((x-a)/(b-a),0,1)
 return u*u*(3-2*u)
def hexfoil(X,Y):
 # Dual triangular lattices give an even hexagon field with a second specular ring
 X=X+.27;Y=Y+.66
 h=np.float32(1.7320508)
 def cell(x,y):
  x=x-np.floor(x+.5)
  y=y-h*np.floor(y/h+.5)
  return np.maximum(abs(x),.5*abs(x)+.8660254*abs(y))
 v=np.minimum(cell(X,Y),cell(X+.5,Y+.5*h))
 power=1.-np.exp(-((v-.459)/.067)**2)
 return power,v
def coat(i):
 W=4096;K=paint[i];src=f'{i}-{K}-{W}'
 img=np.array(Image.open('cache/'+src+'.base').convert('RGB'))
 orm=np.array(Image.open('cache/'+src+'.metal').convert('RGB'))
 rng=np.random.default_rng(891+i)
 if i in [1,2]:
  # Recover the unbroken chroma of the markings without blurring high-contrast edges
  clean=cv2.bilateralFilter(img,9,32 if i==2 else 44,3)
 else:clean=img
 for j in range(0,W,128):
  t=slice(j,j+128)
  a=img[t].astype('f')
  m=orm[t].astype('f')
  b=clean[t].astype('f')
  r,g,z=b.transpose(2,0,1)
  noise=rng.standard_normal(g.shape,dtype='f')
  xx=np.arange(W,dtype='f')[None,:]+.5
  yy=np.arange(j,j+128,dtype='f')[:,None]+.5
  def wash(C,weights,color):
   if not hasattr(color,'ndim'):color=np.float32(color)
   return C+(color-C)*weights[...,None]
  if i==0:
   metallic=step((z-g),6,15)*step(g,73,113)*step(r-g,-3,3)
   # warm titanium at normal incidence with a cooler clear reflection
   a=wash(a,metallic,b*np.float32([1.115,1.065,1.03]))
   m=wash(m,metallic,[255,77,138])
   m[...,1]+=noise*metallic*3
  if i==1:
   blue=step(z-r,64,120)*step(z-g,14,44)
   teal=step(g-r,51,89)*step(z-r,36,98)*step(z-g,17,43)*step(g,163,115)
   cyan=step(g-r,68,123)*step(g-z,18,53)
   a=wash(a,blue,b*np.float32([.746,.894,.967]))
   a=wash(a,teal,(.86*b+.14*a)*np.float32([.74,.83,.887]))
   a+=teal[...,None]*noise[...,None]*3.9
   m=wash(m,blue,[255,67,91])
   m=wash(m,teal,[255,73,136])
   # The slash wheel graphics are an iridescent metal foil on the promotional art.
   mask=cyan*step(yy,W*.681,W*.73)
   foil,_=hexfoil(xx/13,yy/13)
   tint=np.float32([34,198,151])[None,None,:]
   tint=tint*(.82+foil[...,None]*.18)+np.float32([46,18,-26])*np.sin(yy[...,None]*.003)
   a=wash(a,mask,tint)
   m=wash(m,mask,[255,61,158])
  if i==2:
   # Two-tone pearl. Resolve the lime paint, gold flames and violet nose separately.
   green=step(g-r,26,59)*step(g-z,34,83)
   gold=step(r-g,13,47)*step(g-z,38,81)
   lilac=step(z-g,29,52)*step(z-r,5,18)*step(r-g,13,32)
   ink=step(np.minimum(np.minimum(g,r),z),182,206)*step(abs(z-g),35,15)
   a=wash(a,green,b*np.float32([.97,1.077,1.19])+np.float32([0,5,5]))
   m=wash(m,green,[255,63,93])
   a=wash(a,lilac,b*np.float32([1.067,1.025,1.185])+np.float32([0,4,5]))
   m=wash(m,lilac,[255,71,79])
   a=wash(a,ink, .47*b+np.float32([134,135,137]))
   foil,q=hexfoil(xx/14.3,yy/14.3)
   laser=np.exp(-((q-.34)/.057)**2)
   reflective=b*np.float32([1.01,1.076,1.09])+np.float32([0,1,8])
   reflective*=((.852+.148*foil)+.036*laser)[...,None]
   a=wash(a,gold,reflective)
   m=wash(m,gold,np.stack((np.full_like(foil,255.),88-29*foil-9*laser,96+58*foil),2))
   variance=green*.86+gold+lilac*.76
   m[...,1]+=noise*variance*4
   a+=noise[...,None]*variance[...,None]*1.86
  if i==5:
   # Subtle lavender reflected tone in the lighter blue fenders
   mask=step(z-r,43,93)*step(g-r,16,39)
   a=wash(a,mask,(b*np.float32([1.078,1.017,1.03])+np.float32([5,0,0])))
   m=wash(m,mask,[255,72,94])
   m[...,1]+=noise*mask*3
  img[t]=np.uint8(np.clip(a+.5,0,255))
  orm[t]=np.uint8(np.clip(m+.5,0,255))
 for s in [4096,1024]:
  for label,tex in [('base',img),('metal',orm)]:
   pic=Image.fromarray(tex if s==W else cv2.resize(tex,(s,s),interpolation=cv2.INTER_AREA))
   pic.save(f'textures/{i}-{K}-{s}.{label}','JPEG',quality=96 if label=='base' else 93,subsampling=0)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(coat,map(int,sys.argv[1:]) if len(sys.argv)>1 else [2,0,1,5]))

