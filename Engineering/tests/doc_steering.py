"""Static and on-track front tyre envelope checks for the uploaded Doc Hudson.
Both wheel types share the hub and travel with the same rack and suspension.
"""
from pathlib import Path
from sally_steering import rig as make_rig, scan as measure, APP
import json,sys
def rig():return make_rig(6)
def scan(file,log=False,races=None):return measure(file,log,races,6)
def trials():
 body=APP/'cars'
 poses=json.loads((APP/'docs/DocPose.json').read_text())
 out={}
 for k,model in [('before',body/'output/Doc Hudson.glb'),('race',body/'revision06/6.glb'),('master',body/'revision06/Doc Hudson.glb')]:
  print(k,flush=True)
  out[k]=scan(model,True,poses['poses'] if k=='race' else None)
 (APP/'docs/DocSteering.json').write_text(json.dumps(out,indent=1)+'\n')
 for k in ['race','master']:
  assert all(item['worst']['supportMarginMM']>0 for item in out[k].values())
 assert all(p['withOverlap']==0 for item in out['race'].values()for p in item['poses'])
 return out
if __name__=='__main__':
 if '--save'in sys.argv:trials()
 else:
  for path in sys.argv[1:]:
   print(path)
   scan(Path(path),True)
