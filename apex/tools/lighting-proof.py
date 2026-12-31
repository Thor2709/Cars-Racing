"""Collect only the matched pairs, their optics, measured switch states and settings UI.
Input directories follow the outputs of tests/lamps.cjs and road/lampstudy.py.
Usage from apex: python tools/lighting-proof.py lighting1 8=lighting2
"""
from pathlib import Path
import json, hashlib, shutil, sys
from PIL import Image
top=Path(__file__).resolve().parents[1]
dev=top/'dev/road05'
source=dev/sys.argv[1]
dest=top/'media/road/05/lamps'
override={int(k):dev/v for k,v in (pair.split('=',1)for pair in sys.argv[2:])}
def store(src,rel):
 target=dest/rel
 target.parent.mkdir(parents=True,exist_ok=True)
 tmp=target.with_name(target.name+'.pending')
 shutil.copyfile(src,tmp);tmp.replace(target)
def signature(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
report={'lights':[],'switchStates':0,'studioPairs':0,'popUpFrames':0}
for i in range(8,15):
 stage=override.get(i,source)
 state=json.loads((stage/'states.json').read_text())
 car=next(c for c in state['perVehicle']if c['id']==i)
 car['meshSHA256']=signature(stage/'mesh'/f'{i}.glb')
 report['switchStates']+=car['states']
 report['popUpFrames']+=car.get('interlockFrames',0)
 folder=stage/'optics'/str(i)
 car['camera']=json.loads((folder/'cameras.json').read_text())
 car['comparisons']=[]
 for path in sorted(folder.glob('before-*.jpg')):
  subject=path.name[len('before-'):]
  other=folder/('after-'+subject)
  with Image.open(path) as a,Image.open(other) as b:
   assert a.size==b.size and a.width>=800
   a.verify();b.verify()
  for p in (path,other):store(p,Path(str(i))/p.name)
  car['comparisons'].append(subject)
  report['studioPairs']+=1
 report['lights'].append(car)
for p in (source/'panel').glob('*.jpg'):store(p,Path('settings')/p.name)
for name,where in [('before','testA'),('after','testB')]:
 for stem,tag in [('0-0-0','midday'),('0-1-0','sunset'),('0-3-0','dawn'),('2-2-0','night'),('2-2-1','braking'),('5-2-0','headlamp'),('6-2-1','stop')]:
  p=dev/where/f'c13-{stem}--1.jpg'
  store(p,'circuit/'+name+'-'+tag+'.jpg')
assert report['switchStates']==1372 and report['studioPairs']==39 and report['popUpFrames']==90
(dest/'states.json').write_text(json.dumps(report,indent=2)+'\n')
print(report['switchStates'],report['studioPairs'],report['popUpFrames'])
