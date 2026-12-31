"""Summarise *all* 120 Hz poses. No inference of mechanical safety.
Run after road/arches.py --all and tests/driverseat.cjs for each revision.
"""
import sys, json, hashlib
from pathlib import Path
root=Path(__file__).resolve().parents[1]
work=root/'dev/road05'
def read(p):return json.loads(p.read_text())
def dials(log):
 reports={}
 for l in (root/'logs'/log).read_text().splitlines():
  if ' driver ' not in l:continue
  n,mode,val=l.split(' ',2)
  meters=json.loads(val)
  assert len(meters)==4 and not meters[-1].get('obstructed')
  t=meters[-1]
  reports[int(n)]={name:{'tickCount':d['ticks'],'hidden':len(d['blocked']),
    'indices':[j for j,_ in d['blocked']],'tipErrorDegrees':d['miss']}for name,d in t.items()}
 assert sorted(reports)==list(range(8,15))
 return reports
def summary(path,travel,i):
 q=read(path)
 motion=read(work/travel/f'{i}.json')
 result={'steps':motion['frames'],'driver':'automatic test driver','timeSeconds':round(motion['time'],3),
  'maxRackDegrees':round(motion['lock']*180/3.141592653589793,3),
  'minTravelMM':[round(1000*v,3)for v in motion['lo']],
  'maxTravelMM':[round(1000*v,3)for v in motion['hi']],
  'poseHash':hashlib.sha256((work/travel/f'{i}.bin').read_bytes()).hexdigest(),
  'hubHeightPivotM':motion.get('pivot',0),'envelope':{}}
 for key,k in q.items():
  assert k['states']==motion['frames']+(26 if key.startswith('F')else 1)
  for tst in ['straight','steered','lap']:
   if tst=='steered' and key.startswith('R'):continue
   groups={name:a[tst]for name,a in k['interference'].items()}
   top=max(groups,key=lambda m:groups[m]['depthMM'],default=None)
   hit=groups[top] if top else {'depthMM':-3.}
   result['envelope'].setdefault(key,{})[tst]={
      'overlapMM':max(0.,hit['depthMM']),'clearanceCappedAt3MM':max(0.,-hit['depthMM']),
      'partWithin3MM':top,'step':hit.get('index')}
 return result
def flatten(q,key):
 return max(p[key]['overlapMM']for p in q['envelope'].values()if key in p)
def create(rev,travel,dial,archive):
 baseline=dials('dialOld');test=dials(dial);base=work/rev
 out={'source':'Actual glTF tyre envelope, measured against shell and fittings. Positive distance means intersection. Steering at 25 points plus rest and one complete recorded lap per model.','notes':['The two revisions each use their own test lap. High and standard detail use the same motion.','Maxima refer to a convex envelope with 37 support directions. The branch bound tolerance is 0.16 mm. The gap statistic saturates at 3 mm.','The driver view samples every gauge tick at straight ahead at the default seat. It checks the farthest vertex on each tapered needle against the dial artwork. A tilted or offset seat can change visibility.'],
 'vehicles':[]}
 counts=[0,0,0,0]
 for i in range(8,15):
  orig=summary(work/'archOld'/str(i)/'arches.json','travel',i)
  here=summary(base/str(i)/'arches.json',travel,i)
  for name in ('straight','steered','lap'):assert flatten(here,name)<=.001,(rev,i,name)
  before=baseline[i];after=test[i]
  counts[0]+=here['steps']*4
  counts[1]+=sum(a['tickCount']for a in after.values())
  counts[2]+=sum(a['hidden']for a in before.values())
  counts[3]+=sum(a['hidden']for a in after.values())
  out['vehicles'].append({'id':i,'prior':orig,'measured':here,'priorDials':before,'measuredDials':after})
 assert counts[3]==0,counts
 out['totals']=dict(zip(['movingWheelPositions','ticks','originalHiddenTicks','hiddenTicks'],counts))
 path=root/'docs'/archive
 path.write_text(json.dumps(out,indent=1,ensure_ascii=False)+'\n')
 print(archive,counts,flush=True)
if __name__=='__main__':create(*sys.argv[1:])

