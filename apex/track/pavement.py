"""Orthophoto reflectance residual for the asphalt. PDOK 2025 winter RGB, RD New grid.
Trace each image sample through the final horizontal reference frame. The two edge lines,
saturated paint, vehicles and hard winter shadows are deliberately excluded.
"""
import sys
from field import *
from orthogonal import aerial,remap
from scipy.ndimage import gaussian_filter1d as gaussian,maximum_filter
def measure():
 a=aerial()
 across=(np.arange(160)+.5)/80-1.
 width=4096-32
 size=width*8
 station=(np.arange(size)+.5)/size*L
 h=interp(station,road[:,5])
 lane=point(station[:,None],across[None,:]*h[:,None])
 img=remap(a,lane)
 np.save('cache/wear.npy',img)
 return img
def inspect(a):
 gray=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)
 print('Level distribution',np.percentile(gray,[.1,1,5,15,25,50,75,85,95,99,99.9]))
 for start in range(0,len(a),4064):
  m=gray[start:start+4064]
  print('station',round(start*L/len(a)),np.percentile(m,[1,10,50,90,99]))
 # Technical inspection image. Types of remaining marks and shadow length by station.
 b=[]
 for s in [0,210,671,1350,2370,3100,3825,4127]:
   start=int(s*len(a)/L)
   b.append(a[np.arange(start,start+1100)%len(a)].transpose(1,0,2))
 cv2.imwrite('cache/lanes.png',np.concatenate(b))
def bake(a):
 a=np.array(a)
 lum=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype('f')
 # Winter shadows and lane strokes must not reappear after relighting.
 center=np.median(lum[:,7:-7],axis=1)
 ref=gaussian(center,39.,mode='wrap')
 shade=lum<np.maximum(ref[:,None]-28.,131.)
 paint=lum>np.minimum(ref[:,None]+31.,199.)
 saturated=(a.max(2).astype('f')-a.min(2))>39
 t=(np.arange(len(a))[:,None]+.5)*L/len(a)
 across=(np.arange(lum.shape[1])[None,:]+.5)/80.-1.
 # Shadow edge pixels can have the same brightness as fresh tarmac.
 # Exclude the cross-track footprints and the strip beside the winter pit fence.
 reject=np.zeros_like(shade)
 for location in [31.09,1089.52,1876.86,2779.83]:
  reject|=abs(t-location)<11.
 reject|=((t>L-307.)|(t<184.))&(across>.687)
 reject|=(lum<ref[:,None]-18.)&(lum<142.)
 bad=maximum_filter(shade|paint|saturated|reject,size=(6,6))
 bad[:,:3]=True;bad[:,-3:]=True
 wt=(~bad).astype('f')
 def smooth(x,s):
  # Avoid a visible discontinuity where the lap wraps.
  n=max(3,int(3*s))
  z=cv2.GaussianBlur(np.pad(x,((n,n),(0,0)),mode='wrap'),(0,0),s*1.367,sigmaY=s,borderType=cv2.BORDER_REPLICATE)
  return z[n:-n]
 near=smooth((lum-ref[:,None])*wt,2.43)/np.maximum(.075,smooth(wt,2.43))
 diffuse=gaussian(ref,168.,mode='wrap')
 field=np.where(bad,near,lum-ref[:,None])
 field=.389*field+.611*smooth(field,.658)
 # Preserve different asphalt batches and build-up at the apex. Limit
 # broad exposure changes and keep high-frequency normal variation independent.
 weight=np.where(reject,.0,1.).astype('f')
 weight=gaussian(smooth(weight,3.8),24.,axis=0,mode='wrap')
 spread=field+.381*(ref-diffuse)[:,None]+.253*(diffuse-162.)[:,None]
 detail=(spread+1.05*(field-smooth(field,2.42)))*weight
 detail[:,0:10]*=np.linspace(.08,1.,10)
 detail[:,-10:]*=np.linspace(1.,.08,10)
 print('valid',wt.mean(),'residual',np.percentile(detail,[.1,1,5,50,95,99,99.9]))
 field=(np.clip(127.5+4.716*detail,9,242)).astype('u1')
 strip=np.concatenate([np.pad(field[np.arange(i*4064-16,i*4064+4080)%len(field)].T,((16,16),(0,0)),mode='edge')for i in range(8)])
 assert strip.shape==(1536,4096)
 path=Path('../build/env/lineage.webp')
 assert cv2.imwrite(str(path),strip,[cv2.IMWRITE_WEBP_QUALITY,82])
 d=cv2.imread(str(path),0)
 print('pavement atlas',path.stat().st_size,np.percentile(abs(d.astype('f')-strip),[50,90,99]))
 cv2.imwrite('cache/residual.png',cv2.resize(strip[:768,:2048],(1024,384),interpolation=cv2.INTER_AREA))
if __name__=='__main__':
 a=measure() if 'survey' in sys.argv else arr('wear')
 inspect(a)
 bake(a)

