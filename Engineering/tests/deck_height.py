"""Test alternative rear heights against all six rear angles.
Run after tests/mcqueen.py --save. No camera or wheel movement is fitted.
"""
from pathlib import Path
import numpy as np,json,sys
app=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(app/'cars/src'))
from mcqueen_measure import project,read
from mcqueen_form import drop,fade
data=json.loads((app/'docs/McQueenMeasurement.json').read_text())
obs=read('mcqueen06.json')
def check(scale):
 errors={};relative=[]
 for key,row in data['groups'].items():
  if key=='stage':continue
  c=data['camera'][key]['camera']
  pts=[]
  for label,r in row.items():
   v=np.array(data['after'][label])
   if key=='graphic' and label in ['links','lamps']:v=v[1:]
   # Recover the height before the monotone drop function. Keep the
   # width of every decal, mount and metal plate at the new value.
   p=v[:,1].copy()
   mix=fade(-v[:,2],1.458,2.178)
   for i in range(24):p=v[:,1]+mix*drop(p)
   assert np.max(abs(p-mix*drop(p)-v[:,1]))<1.e-6
   v[:,1]=p-mix*drop(p)*scale
   d=project(v,c)-np.array(obs[key]['offset'])-np.array(obs[key][label])
   pts.extend(np.linalg.norm(d,axis=1))
  value=np.mean(pts)
  if scale==1.:assert abs(value-data['summary'][key]['after']['meanPx'])<.01
  errors[key]=round(float(value),4)
  span=np.linalg.norm(np.diff(obs[key]['anchors'][-2:],axis=0)) if key!='graphic' else np.linalg.norm(np.diff(obs[key]['anchors'][7:9],axis=0))
  relative.append(value/span)
 return dict(dropFraction=round(float(scale),3),meanErrorPx=errors,relativePercent=round(float(np.mean(relative))*100,4))
rows=[check(x/100)for x in range(0,131)]
winner=min(rows,key=lambda r:r['relativePercent'])
out=dict(method="Fixed camera and width. Average across six views of each mean error divided by the span between bumper marks. Scale 1 is the exported shape.",minimum=winner,exported=rows[100],samples=rows[::5])
print(winner);print(rows[100])
if '--save' in sys.argv:(app/'docs/McQueenHeight.json').write_text(json.dumps(out,indent=1)+'\n')
