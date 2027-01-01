"""Inspect paired game captures and sample the full circuit and sea.
Supply the original n276 photograph in dev/circuit06.
"""
from PIL import Image
from pathlib import Path as P
import numpy as np
import json,hashlib,sys
root=P('media/track/06/dunes')
d=P('dev/circuit06')
spec=json.loads(P('docs/Scheivlak06Cameras.json').read_text())
assert len(spec)==20
seen=set()
for k in spec:
 for suffix in ('f','g'):
  f=root/(k+'-'+suffix+'.jpg')
  if not f.exists() and '--early' in sys.argv:continue
  im=Image.open(f)
  assert im.size==(1320,880)
  im.load()
  assert np.asarray(im.convert('L')).std()>5, f
  sig=hashlib.sha256(f.read_bytes()).hexdigest()
  assert sig not in seen, f
  seen.add(sig)
source=[d/'n276.jpg',root/'allsea-f.jpg',root/'allsea-g.jpg']
regions={'sea far':[108,42,1088,80],'sea near':[186,165,1128,202],'sand':[331,228,866,234],'paddock':[682,339,866,361],'north infield':[935,403,1112,453],'golf':[184,622,307,662],'pond':[299,569,408,585],'slope':[887,624,999,725],'turn7gravel':[1140,690,1161,719],'tarmac':[646,732,678,742],'outer dune':[655,789,887,852],'lower tree':[224,711,346,753],'low pond':[595,675,700,701],'hotel':[31,246,74,267],'pit seats':[643,312,694,330]}
def compare(q):
 x,y,u,v=q
 def stats(im):
  a=im[y:v,x:u,:3].astype(float)
  return np.median(a.reshape(-1,3),axis=0).astype(int), round(a.mean(axis=2).std(),2)
 rgb,c=zip(*(stats(im) for im in ims))
 ae=[round(float(abs(m-rgb[0]).mean()),2)for m in rgb[1:]]
 return dict(box=q,median=[m.tolist()for m in rgb],contrast=list(c),error=ae)
ims=[np.asarray(Image.open(f).resize((1314,876),Image.Resampling.LANCZOS))for f in source]
rows={k:compare(v) for k,v in regions.items()}
ae=np.asarray([q['error'] for q in rows.values()])
delta=np.mean(ae,axis=0)
summary=dict(captures=len(seen),reference='n276, 1314 x 876',measurement='Mean absolute channel offset of sRGB patch medians. Order is photo, earlier, revised. Contrast is the standard deviation of per-pixel average RGB.',mean=delta.round(2).tolist(),improved=int(np.sum(ae[:,1]<ae[:,0])),areas=rows)
print(len(seen),'frames',summary['mean'],summary['improved'])
for k,r in rows.items():print(k,r['median'],r['error'])
if '--early' not in sys.argv:
 assert len(seen)==40
 P('docs/Scheivlak06Images.json').write_text(json.dumps(summary,indent=1)+'\n')
