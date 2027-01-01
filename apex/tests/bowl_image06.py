"""Read unmodified WebGL images and check the two fitted views. No rendering or image editing.
Usage from apex: python tests/bowl_image06.py --reference --save
"""
from pathlib import Path
from PIL import Image
import numpy as np, json,sys,hashlib
base=Path('media/track/06/bowl')
spec=json.loads(Path('docs/Bowl06Cameras.json').read_text())
def read(p):
 with Image.open(p) as im:return np.array(im,dtype=np.float32)[:,:,:3]
def area(img,bbox,scale):
 w=img.shape[1]
 a,b,c,d=[round(x*w/scale)for x in bbox]
 return img[b:d,a:c],a,b
def measure(img):
 # Use the outer yellow rectangle in a fixed gate around both low markers and the higher suspended case.
 # Report the box centre and size in e005 source pixels.
 out=[]
 for rect in [(599,244,727,336),(1010,412,1189,495),(1022,253,1153,347)]:
  tile,a,b=area(img,rect,1280)
  r,g,z=tile.transpose(2,0,1)
  threshold=66
  if rect[1]>400:
   # The near board overlaps the wall, in shadow. Require 17 levels
   # above the local yellow wall field in the green channel there.
   wall=area(img,[1007,379,1103,415],1280)[0]
   u,v,w=wall.transpose(2,0,1)
   mask=(u>83)&(u>1.10*v)&(v>1.53*w+11)&(v>66)
   if mask.sum()>55:threshold=float(np.median(v[mask]))+17
  yy,xx=np.where((r>83)&(r>1.10*g)&(g>1.53*z+11)&(g>threshold))
  # Suppress isolated pixels from the adjacent yellow wall.
  if len(xx)<22 or np.ptp(xx)<20*img.shape[1]/1280 or np.ptp(yy)<10*img.shape[1]/1280:
   out.append(None);continue
  x0,x1=np.percentile(xx,[1,99])+a+.5
  y0,y1=np.percentile(yy,[1,99])+b+.5
  out.append((np.array([.5*(x0+x1),.5*(y0+y1),x1-x0,y1-y0])*1280/img.shape[1]).round(2).tolist())
 return out
def bowl(img):
 # The shoulder just outside the kerb. Avoid the grandstand, sky and cars.
 q,_,_=area(img,[245,470,326,503],1080)
 m=np.median(q.reshape(-1,3),axis=0)
 return np.round(m.astype(float),2).tolist()
def main():
 hashes=set();changed={}
 for k in spec:
  y=[]
  for stage in 'cd':
   f=base/(k+'-'+stage+'.jpg')
   if '--partial' in sys.argv and not f.is_file():continue
   data=hashlib.sha256(f.read_bytes()).hexdigest()
   assert data not in hashes,(k,stage)
   hashes.add(data)
   img=read(f)
   assert img.shape[:2]==((837,1620) if k=='bankreg' else (1040,1560))
   y.append(img)
  if len(y)==2:
   changed[k]=round(float(np.mean(np.abs(y[0]-y[1]))),3)
 out={'unique_images':len(hashes),'mean_absolute_rgb_difference_8bit':changed,
      'roi_description':'Fixed gates on the far and near low signs then the suspended face in the e005 view. Midpoint between 1st and 99th percentile edges, then width and height, expressed in original photo pixels. The near gate uses green levels at least 17 above the local yellow wall. Occlusions or wall advertising can interrupt the targets. Null means no matching yellow face. The formerly visible back of the braking panel is a separate fixture. For the bank, median RGB on a fixed strip near the inner rail.',
      'gerlach':{},'bank':{}}
 for name,f in [('C',base/'gerreg-c.jpg'),('D',base/'gerreg-d.jpg'),('e005',Path('dev/circuit06/z005.jpg'))]:
  if name=='e005' and '--reference' not in sys.argv:continue
  out['gerlach'][name]=measure(read(f))
 for name,f in [('C',base/'bankreg-c.jpg'),('D',base/'bankreg-d.jpg'),('n087',Path('dev/circuit06/n087.jpg'))]:
  if name=='n087' and '--reference' not in sys.argv:continue
  out['bank'][name]=bowl(read(f))
 if '--reference' in sys.argv:
  out['centre_error_pixels']={key:[round(float(np.linalg.norm(np.array(x)[:2]-np.array(y)[:2])),2) if x and y else None for x,y in zip(out['gerlach'][key],out['gerlach']['e005'])] for key in ('C','D')}
 print(json.dumps(out))
 if '--save' in sys.argv:
  assert '--reference' in sys.argv and len(hashes)==2*len(spec)
  Path('docs/Bowl06Readings.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':main()
