"""Check the race frames against the independent trajectories. Publish pairs only."""
from pathlib import Path
import json,hashlib,os,shutil,sys
app=Path(__file__).resolve().parents[1]
stage=app/'dev/traffic'
images=stage/'pictures'
dest=app/'media/race/06'
dest.mkdir(parents=True,exist_ok=True)
def link(p):
 target=dest/p.name
 if target.exists():
  if target.read_bytes()==p.read_bytes():return
 scratch=target.with_suffix('.pending'+p.suffix)
 try:os.link(p,scratch)
 except OSError:shutil.copy2(p,scratch)
 os.replace(scratch,target)
labels={
 'straight':('Starting straight','The same field approaches the pit exit. Check the space between cars on each side.'),
 'turnin':('Braking for Tarzan','The gap between Wingo and McQueen opens before turn-in.'),
 'aerial':('Turn 1 from above','The same time and positions as the preceding pair, viewed from the other side of the circuit.'),
 'bounds':('Body envelopes','Measured in plan at the instant shown above. Numbers identify the starting slots. Dashed lines indicate the last 1.33 seconds of travel.'),
 'bank':('Through the first corner','Low evening light. Compare the two rows of traffic as they follow different radii.'),
 'deeper':('Corner exit','The leader and the cars fighting for position are travelling at different speeds.'),
 'hazard':('Braking for Wingo','Wingo starts stationary in the middle of the road at 120 m. In the old test the field has already pushed him beyond 136 m.'),
 'space':('Passing the stopped car','At 9.02 seconds the earlier field has swept Wingo out of frame. In the revised run he stays at 120 m.')}
data={tag:json.loads((stage/(name+'.json')).read_text())['races'][0]['track'] for tag,name in [('before','base2'),('after','final')]}
def name(tag,item):return tag+'-'+item+('.png' if item=='bounds'else'.jpg')
index={}
def check(item):
 names=[images/name(stage,item)for stage in ('before','after')]
 if not all(p.exists()for p in names):return False
 if item=='bounds':
  for p in names:link(p)
  return True
 pair=[json.loads(p.with_suffix('.json').read_text()) for p in names]
 for prop in ['name','grid','seconds','ticks','hour','eye','target','fov']:
  assert pair[0][prop]==pair[1][prop],(item,prop)
 for tag,pose,p in zip(data,pair,names):
  if item not in ('space','hazard'):
   record=next(q for q in data[tag] if q[0]==pose['ticks']-1)
   for i,row in enumerate(pose['positions']):
    assert max(abs(a-b)for a,b in zip(row,record[2+i]))<=.00051,(item,tag,i)
  else:
   if tag=='after':assert abs(pose['positions'][0][0]-120)<.01
   else:assert pose['positions'][0][0]>136
  assert p.stat().st_size>50000
  pose['sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
  link(p)
 index[item]=dict(before=pair[0],after=pair[1])
 return True
pairs=[item for item in labels if check(item)]
if '--partial'not in sys.argv:assert len(pairs)==len(labels),pairs
report=['# Racing in traffic at Zandvoort','','The same geometry, camera, time of day and racing order at the start. Each pair was captured from two runs of the Three.js game using independently compiled Rust engines. The track and lighting did not change. The older planner uses the source at [8819b08](https://github.com/Thor2709/Cars-Racing/commit/8819b089ba9d7fd1d0a32cac5cfb174466a8a93a).','','[Read the measurements and limitations](../../../docs/Traffic.md) · [Camera and position records](frames.json)','']
for item in pairs:
 title,subtitle=labels[item]
 seconds=10.425 if item=='bounds' else index[item]['after']['seconds']
 report+=['## '+title+' · '+format(seconds,'.3f')+' seconds','',subtitle,'','| Earlier drivers | Revised drivers |','|---|---|','| ![Earlier '+title+']('+name('before',item)+') | ![Revised '+title+']('+name('after',item)+') |','']
(dest/'README.md').write_text('\n'.join(report).rstrip()+'\n')
(dest/'frames.json').write_text(json.dumps(index,indent=1)+'\n')
print(pairs)
