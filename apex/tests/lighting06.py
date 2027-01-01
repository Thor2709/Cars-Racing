"""Measure the fixed screenshots without retouching. Run from apex.
Use --reference with the selected e003 photograph available for an optical comparison.
"""
from pathlib import Path as P
from PIL import Image
import hashlib,sys,json,numpy as np
root=P('media/track/06/light')
ref=P('dev/circuit06/z003.jpg')
def luminance(file):
 with Image.open(file) as im:
  rgb=np.asarray(im,dtype=np.float32)
  return rgb[:,:,:3]@np.array([.2126,.7152,.0722],np.float32)
def image(code,stage):return luminance(root/f'{code}-{stage}.jpg')
def sample(Y,cx,cy,r):
 y,x=np.ogrid[:Y.shape[0],:Y.shape[1]]
 return Y[(x+.5-cx)**2+(y+.5-cy)**2<=r*r]
def flight(Y,center):
 # Distance to the blank sky just above the rim versus the dark disc.
 h,w=Y.shape
 x,y=np.array(center)*w/965
 disc=sample(Y,x,y,w*13.1/965)
 sky=sample(Y,x,y-w*49.1/965,w*8.43/965)
 return dict(disc=round(float(disc.mean()),2),sky=round(float(sky.mean()),2),
             difference=round(float(sky.mean()-disc.mean()),2))
def seam(Y,x):
 top=Y[:114]
 assert top.shape==(114,1210)
 score=abs(top[:,x:x+4]-.5*(top[:,x+1:x+5]+top[:,x-1:x+3]))
 return round(float(score.mean()),3)
def tests():
 poses=json.loads(P('docs/Skylight06Cameras.json').read_text())
 hashes={}
 for n in poses:
  stages=[]
  for st in 'ab':
   file=root/f'{n}-{st}.jpg'
   assert Image.open(file).size==((1210,745) if n.startswith('t') and n[1:].isdigit() else (1740,1158))
   stages.append(hashlib.sha256(file.read_bytes()).hexdigest())
  hashes[n]=stages
 assert len(set(sum(hashes.values(),[])))==len(hashes)*2
 seams={}
 for name,x in [('t11',961),('t12',195)]:
  start,after=[seam(image(name,st),x)for st in 'ab']
  assert after<start*.4,(name,start,after)
  seams[name]=dict(x=x,previous=start,revised=after)
 old,new=[flight(image('tarzan',st),[649.62,98.60])for st in 'ab']
 out=dict(units='BT.709 luma on sRGB JPEG codes, 0 to 255. No physical luminance implied.',
          seam='Rows 0 through 113, four columns starting at x, average absolute deviation from adjacent columns.',
          western_sky=seams,observation_wheel={'previous':old,'revised':new},paired_sha256=hashes)
 p=P('docs/Skylight06Readings.json')
 if '--reference' in sys.argv:
  library=json.loads(P('docs/CircuitLibrary06.json').read_text())['references']
  assert hashlib.sha256(ref.read_bytes()).hexdigest()==next(r['sha256']for r in library if r['key']=='e003')
  # e003 is 1280 x 853 with a 2 px border at the top of the 965 x 639 registration.
  out['observation_wheel']['photo']=flight(luminance(ref),[649.11,99.47+2*965/1280])
 else:
  prev=json.loads(p.read_text())
  out['observation_wheel']['photo']=prev['observation_wheel']['photo']
  assert out==prev
 print(seams,out['observation_wheel'],len(hashes))
 if '--reference' in sys.argv:
  p.write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':tests()
