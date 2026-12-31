"""Appearance check for two fixed versions of the actual 3D model.
Read the native frames without painting or editing them. This is a screen-space
colour test in encoded sRGB, not a photometric or spectral measurement.
"""
import json,cv2,numpy as np,sys
from pathlib import Path
cv2.setNumThreads(1)
base=Path(__file__).resolve().parents[1]
out=base/'dev/film06/dj'
get=lambda path:json.loads(path.read_text())
images=get(out/'views.json')
table=get(base/'docs/DJMeasurement.json')['observations'][0]
def load(file):
 raw=cv2.imread(str(file))
 if raw is None:raise FileNotFoundError(file)
 return raw
def hues(pixels):
 r,g,b=pixels[:,::-1].astype(float).T/255
 bright=np.maximum(np.maximum(r,g),b)>.6
 cyan=bright&(g-r>.125)&(g>.58)&(b>.59)
 purple=bright&(b-g>.15)&(r-g>.072)&(b>.581)
 def describe(sel):
  if not np.any(sel):return {'share':0}
  a=np.column_stack([r[sel],g[sel],b[sel]])
  return dict(share=round(np.mean(sel).item(),5),rgbMedian=np.rint(255*np.median(a,axis=0)).astype(int).tolist())
 return dict(cyan=describe(cyan),violet=describe(purple),white=describe((r>.88)&(g>.88)&(b>.88)),pixels=len(r))
def sample(mode,source=None):
 view=images['macro']
 x0,y0,w=view['crop']
 if mode=='source':
  img=load(out.parent/'library'/view['photo'])
  xy=np.asarray(get(base/'cars/dj06.json')['side'][0]['points'])
  scale=1.
 else:
  img=load(source if source else out/('fx-web-'+mode+'-macro.jpg'))
  scale=img.shape[1]/w
  xy=(np.array(table['live'if mode=='live'else 'proposed']['predicted'])-[x0,y0])*scale
 h,w=img.shape[:2];rows,cols=np.mgrid[:h,:w]
 labels=np.zeros((h,w),np.uint8)
 for (x,y),r in zip(xy,[140,83,76,140]):
  d=(np.square(rows-y)+np.square(cols-x))/(r*scale)**2
  labels[(d>=.37)&(d<=1.11)]=2
  labels[d<.38**2]=1
 return img[labels==1],img[labels==2]
def compare(mode):
 a,b=sample(mode)
 return dict(centres=hues(a),rings=hues(b))
if __name__=='__main__':
 data={name:compare(name)for name in ['source','live','final']}
 for name in ('live','final'):
  front=load(out/('fx-web-'+name+'-plate.jpg'))
  off=load(out/('fx-web-'+name+'-plate-off.jpg'))
  assert front.shape==off.shape
  on_luma=front.mean(axis=2)
  off_luma=off.mean(axis=2)
  extra=on_luma-off_luma
  assert (extra>35).mean()>.02, 'Cabinet switch has little effect'
  data[name]['powerTest']=dict(frame=list(front.shape[:2][::-1]),rgbDeltaAbove35=round(float((extra>35).mean()),5),meanChange=round(float(extra.mean()),3))
 print(json.dumps(data))
 data['caveat']='Encoded screen RGB. JPEG, exposure, rear edge light and a studio environment affect the measurements. Rings use a circular mask approximation, so they include the gaps, reflections and surrounding material. Compare the two model renders at fixed settings. Film values provide context.'
 (base/'docs/DJColour.json').write_text(json.dumps(data,indent=1)+'\n')
