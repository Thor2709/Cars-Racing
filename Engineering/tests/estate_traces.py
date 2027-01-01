"""Audit the stored P2 measurement series and refresh the GLB projection.
Run with --record to include local intermediate experiments. A repeat
from the repository requires only the final candidate and stored metrics.
"""
from pathlib import Path
import json,sys,hashlib
import numpy as np
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'road'))
folder=base/'dev/estate06'
docs=base/'docs'
from p2_edges import assess
def read(p):return json.loads(p.read_text())
def summarise(series):
 counts={};improvements={}
 def flatten(d):
  return {(k,name,n):obj['meanPx']for k,row in d['views'].items()for name,ls in row.items()for n,obj in enumerate(ls)}
 first=flatten(series['alpha']);last=flatten(series['race'])
 for stage,trial in series.items():assert set(flatten(trial))==set(first)
 for label in ['body','glass','lamps']:
  idx=[k for k in first if k[1]==label]
  counts[label]=len(idx)
  improvements[label]=dict(improved=sum(first[k]>last[k]for k in idx),unchanged=sum(first[k]==last[k]for k in idx),
    worse=[dict(camera=int(k[0]),outline=k[2],first=first[k],last=last[k])for k in idx if first[k]<last[k]])
 return counts,improvements
def report():
 p=docs/'P2Contours.json'
 if '--record'in sys.argv:
  trial={name:read(folder/name/'edges.json') for name in ['alpha','optic','lines','race']}
  counts,improvements=summarise(trial)
  data=dict(source='p2-photos.json and p2_edges.py. First, optic, side glass and final race export. The same manual contours and lens solutions for all four experiments. Individual trials informed later revisions. Differences do not estimate physical error.',counts=counts,comparison=improvements,stages=trial)
  p.write_text(json.dumps(data,indent=1)+'\n')
 data=read(p)
 c,i=summarise(data['stages'])
 assert c==data['counts'] and data['comparison']==i and sum(c.values())==31
 print(c,i)
 cross=read(docs/'P2Cross.json')
 assert len(cross['views'])==10 and cross['registration']['n']==60 and cross['held']['n']==126
 for key,v in cross['views'].items():
  assert sum(m['anchor']for m in v['marks'])==6
  assert len(v['marks'])==6+v['score']['n']
 actual=assess(base/'road/revision06/15-race.glb')
 for key,v in actual['views'].items():
  o=data['stages']['race']['views'][str(key)]
  for n,parts in v.items():
   assert len(parts)==len(o[n])
   for a,b in zip(parts,o[n]):
    assert a['observed']==b['observed']
    # Small compilation differences at pixel boundaries are harmless.
    assert abs(a['meanPx']-b['meanPx'])<.03,(key,n,a,b)
if __name__=='__main__':report()
