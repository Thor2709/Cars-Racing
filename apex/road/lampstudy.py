"""Compare physical lamp pieces at the same crop and studio exposure.
The neutral light table uses the RGB radiances sampled by tests/lamps.cjs.
It is supplementary to full in-game screenshots. No image compositing.
Usage from road: python lampstudy.py <before> <after> <output> <id>...
Supply two glTF folders relative to road/ and states.json in <output>.
"""
from pathlib import Path
import json, sys, os, numpy as np
top=Path(__file__).resolve().parents[1]
old,new,dst=[Path(p).resolve() for p in sys.argv[1:4]]
os.chdir(top/'cars')
sys.path.insert(0,str(top/'cars/src'))
from proof import load,draw,project3
states=json.loads((dst/'states.json').read_text())
distance=os.environ.get('LAMP_DISTANCE')=='1'
prior=old.parent/'states.json'
baseline=json.loads(prior.read_text()) if prior.is_file() else None
# From the checkpoint 04 driver. Both lens materials switched as one bank.
def legacy(key):
 day=key=='day'
 a=(.255 if slot>=12 else 0.) if day else 1.
 front=a*(2.8 if day else 7.1)
 back=a*(.75 if day else 2.56)+(9.8 if key=='stop' else 0.)
 return {'Headlamps':front*np.array([.94,.962,1.]),'Tail and brake':back*np.array([1.,.01,.005])}
def axes(slot):
 with (new/f'{slot}.glb').open('rb') as f:
  header=f.read(20);d=json.loads(f.read(int.from_bytes(header[12:16],'little')))
 rig=next(z['extras']['rig']for z in d['nodes']if z.get('name')=='Shell')
 def lens(front):
  point=np.array((rig['lamps'] if front else rig['stops'])[0][:3])*[-1.,1.,-1.]
  span=1.034 if front else 1.11
  point[0]=-abs(point[0])
  if front and slot in (8,11):point[1]-=.116;span=1.31
  if not front and slot==12:point[0]=-.552;point[1]=.785
  if not front and slot==13:point[0]=-.619
  if not front and slot==14:point[0]=-.686
  base=[26 if front else 156,9 if front else 7,0,7.31,500./span]
  p=project3(point[None,:],[*base,0,0])[0]
  return [*base,*([250.,150.]-p)]
 return lens(True),lens(False)
for slot in map(int,sys.argv[4:]):
 target=dst/('distance' if distance else 'optics')/str(slot);target.mkdir(exist_ok=True,parents=True)
 front,back=axes(slot)
 now=next(o for o in states['perVehicle'] if o['id']==slot)['samples']
 for version,mesh in [('before',old),('after',new)]:
  os.environ['COACHWORK']=str(mesh/f'{slot}.glb')
  lamps={}
  overrides=None
  if distance and version=='before':
   assert old==new
   data=json.loads((dst/str(slot)/'prior-indices.json').read_text())
   # A missing second override inherits the first map.
   overrides={k:levels.get('2',levels.get('1'))for k,levels in data.items()}
   assert all(q is not None for q in overrides.values())
  obj,resources,_=load(slot,True,lamps,overrides)
  for key,side,camera in [('day','head',front),('low','head',front),('low','rear',back),('stop','rear',back),
                          ('reverse','rear',back),('high','head',front),('fog','head',front)]:
   if distance and key not in ('high','stop'):continue
   if key=='day' and (slot<13 or baseline is None):continue
   if key=='fog' and slot not in [8,9,11,14]:continue
   if version=='after':emission=now[key]
   elif baseline is not None:emission=next(o for o in baseline['perVehicle'] if o['id']==slot)['samples'][key]
   else:emission=legacy(key)
   for name,rgb in emission.items():
    assert name in lamps,(name,slot)
    for value in lamps[name]:value[:]=np.asarray(rgb)*.60
   f=target/(version+'-'+key+'-'+side+'.jpg')
   view=draw(obj,camera,True)
   temp=f.with_suffix('.tmp.jpg')
   view.save(temp,quality=96,subsampling=0);temp.replace(f)
  for r in resources:r.release()
  print(slot,version,flush=True)
 (target/'cameras.json').write_text(json.dumps(dict(front=front,rear=back),indent=2)+'\n')
