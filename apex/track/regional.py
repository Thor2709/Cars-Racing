"""Stream AHN6 tiles. Keep surveyed ground, unclassified vertical structure and return intensity separate."""
import numpy as np,laspy,glob
from pathlib import Path
from scipy.ndimage import distance_transform_edt,median_filter
from time import perf_counter
start=perf_counter()
res=2
W=1600*res
N=W*W
def blank(t=np.float32):return np.zeros(N,t)
sums=blank()
count=blank(np.uint16)
ceil=blank()
tops=blank()
floor=np.full(N,90.,np.float32)
tall=blank(np.uint16)
intensity=blank()
veg=blank(np.uint16)
roofs=blank()
rng=np.random.default_rng(14)
def reduce(path):
  sel=laspy.DecompressionSelection.base().decompress_z().decompress_classification().decompress_intensity()
  with laspy.open(path,decompression_selection=sel)as f:
    print(f.header.point_count,path,perf_counter()-start,flush=True)
    for part in f.chunk_iterator(900000):
      x=np.asarray(part.x)-97000
      z=490200-np.asarray(part.y)
      h=np.asarray(part.z)
      c=np.asarray(part.classification)
      ok=(x>=0)&(z>=0)&(x<1600)&(z<1600)&(h>-.7)&(h<84.)
      idx=(z[ok]*res).astype(np.int32)*W+(x[ok]*res).astype(np.int32)
      h=h[ok].astype('f');c=c[ok]
      a=c==2
      t=idx[a]
      np.add.at(sums,t,h[a])
      np.add.at(count,t,1)
      np.add.at(intensity,t,np.asarray(part.intensity)[ok][a])
      mask=c==1
      a=idx[mask]
      np.add.at(veg,a,1)
      np.maximum.at(tops,a,h[mask])
      np.minimum.at(floor,a,h[mask])
      np.maximum.at(ceil,idx,h)
      k=c==6
      np.maximum.at(roofs,idx[k],h[k])
for path in sorted(glob.glob('../../Zandvoort/AHN6_2026*.LAZ')):reduce(path)
print("Total class 2 and unclassified",count.sum(),veg.sum(),flush=True)
base=(sums/np.maximum(count,1)).reshape(W,W)
holes=count.reshape(W,W)<1
# infill missing ground under buildings and vegetation
near=distance_transform_edt(holes,return_distances=False,return_indices=True)
dtm=base[tuple(near)]
strength=(intensity/np.maximum(count,1)).reshape(W,W)
strength=strength[tuple(near)]
print("missing plane",100*np.mean(holes),"intensity",np.percentile(strength,[1,25,50,75,99]))
def save(label,v):
 a=v.reshape(W,W)
 print(label,np.min(a),np.max(a),flush=True)
 np.save('cache/'+label+'.npy',a)
save('terrain',dtm)
save('density',count)
save('return',strength.astype('uint16'))
save('elevation',ceil)
save('vegetation',tops)
save('hits',veg)
save('base',floor)
save('roof',roofs)

