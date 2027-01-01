"""Check all current VF contours, calipers, badge seating and arch widths.
Use --record to store a new local measurement series including A, B and C.
Without --record the repository's candidates and measurements suffice.
"""
from pathlib import Path
import json,sys,hashlib
import numpy as np
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'road'))
from vf_edges import assess
from vf_camera import cameras,solve
from wheelcheck import inspect
from contact import audit
from audit import decode,batches
folder=base/'dev/estate06'
docs=base/'docs'
def read(p):return json.loads(p.read_text())
def summarise(series):
 counts={};improvements={}
 def flatten(d):
  return {(int(k),name,n):obj['meanPx']for k,row in d['views'].items()for name,ls in row.items()for n,obj in enumerate(ls)}
 first=flatten(series['vfA']);last=flatten(series['race'])
 for stage,trial in series.items():assert set(flatten(trial))==set(first)
 for label,groups in {'body':['body'],'glass':['left','right','rear','front'],'lamps':['head','tail']}.items():
  idx=[k for k in first if k[1]in groups]
  counts[label]=len(idx)
  improvements[label]=dict(improved=sum(first[k]>last[k]for k in idx),unchanged=sum(first[k]==last[k]for k in idx),
    worse=[dict(camera=k[0],group=k[1],outline=k[2],first=first[k],last=last[k])for k in idx if first[k]<last[k]])
 return counts,improvements
def grade(file):
 d,read=decode(file)
 data={(nd,m):v for nd,m,v,n,faces in batches(d,read)}
 cover=data['Shell','Pearl base and lacquer'];wheels={}
 for corner in ['FR','RR','FL','RL']:
  tyre=data[corner,'Tyre']
  z=.5*(tyre[:,2].min()+tyre[:,2].max())
  q=cover[(abs(cover[:,2]-z)<20.)&(cover[:,1]>684.)&(cover[:,1]<810.)]
  side=1 if corner.endswith('R')else -1
  wheels[corner]=round(float((side*q[:,0]).max()-(side*tyre[:,0]).max()),3)
 return dict(archOverTyreMM=wheels,initialDeviationMM=d['asset']['extras']['originalDeviationsMm'])
def inspect_final(k):
 p=base/f'road/revision06/16-{k}.glb'
 # Check the published file itself. Both readers accept absolute paths
 # in addition to the numbered staging name for this test.
 wheels=inspect(16,p)
 badges=audit(16,p)
 for key,data in wheels.items():
  assert data['spinningWheelToCaliperMM']>4
  assert data['rotatingDiscToCaliperMM']>.7 and not data['unpairedTyreEdgesAboveBead']
 assert len(badges)==6 and max(row['maximumError']for row in badges)<.001
 raw=grade(p)
 assert min(raw['archOverTyreMM'].values())>10
 return dict(**raw,wheels=wheels,badges=badges,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
def main():
 p=docs/'VFContours.json'
 versions=('race','master')
 if '--record'in sys.argv:
  series={s:read(folder/s/'vf-edges.json')for s in ('vfA','vfB','vfC','race','master')}
  counts,comparison=summarise(series)
  data=dict(source='vf_camera.py and vf_edges.py with the original vf-photos.json. Fixed estimates for the same views. Compare mean symmetric boundary distances only within this series. Reference images at 800, 900 or 1000 pixels across. No physical error is implied. Arch check is the excess of the furthest painted edge over tyre width per side within 20 mm of the axle at heights 684 to 810 mm. Static, with wheels straight.',counts=counts,comparison=comparison,
   earlyGeometry={s:grade(folder/s/'16.glb')for s in ('vfA','vfB','vfC')},finished={s:inspect_final(s)for s in versions},stages=series)
  p.write_text(json.dumps(data,indent=1)+'\n')
 data=read(p)
 c,i=summarise(data['stages'])
 assert c==data['counts'] and data['comparison']==i and sum(c.values())==48
 views=read(docs/'VFCameras.json')['views']
 cage,rows=cameras()
 assert len(views)==len(rows)==10
 for row in rows:
  sol=solve(cage,row)
  assert np.allclose(views[str(row[0])]['lens'],sol['lens'],rtol=.0001,atol=.002)
 for name in versions:
  result=inspect_final(name)
  assert result==data['finished'][name]
  actual=assess(base/f'road/revision06/16-{name}.glb')
  for key,v in actual['views'].items():
   old=data['stages'][name]['views'][str(key)]
   for kind,parts in v.items():
    assert len(parts)==len(old[kind])
    for a,b in zip(parts,old[kind]):
     assert a['observed']==b['observed'] and abs(a['meanPx']-b['meanPx'])<.03
 print('Verified',c,{k:q['improved'] for k,q in i.items()})
if __name__=='__main__':main()
