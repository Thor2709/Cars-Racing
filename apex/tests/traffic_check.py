"""Combine the per-run measurements and stop on a regression.
Use the named inputs in docs/Traffic.md. No renders are required.
"""
import json,hashlib
from pathlib import Path

app=Path(__file__).resolve().parents[1]
src=app/'dev/traffic'
output=app/'docs'
prior='8819b089ba9d7fd1d0a32cac5cfb174466a8a93a'
def read(name):return json.loads((src/(name+'.json')).read_text())
def trials(tag):
 record=read(tag)
 for item in record['races']:item.pop('track',None)
 return record
def check(item,expected,hazard=False):
 rows=item['races']
 assert len(rows)==expected
 assert len({(r['grid'],r['id'],r.get('location'),r.get('station'),r.get('angle'))for r in rows})==len(rows)
 for r in rows:
  assert len(r['models'])==len(set(r['models']))==8
  assert r['margin']>0 and r['minGap']>0,r
  assert not any(r[k] for k in ['pairStarts','pairSteps','railStarts','railSteps','speedExchanges','outside','overlap'])
  if hazard:
   assert r['passed']+r['waiting']==7 and r['playerHits']==0,r
  else:
   assert len(r['times'])==8 and min(r['times'])>0
   assert r['passes']>0,r
def by_station(data):
 records=data['races']
 stations=[]
 for s in sorted({r['station']for r in records}):
  group=[r for r in records if r['station']==s]
  stations.append(dict(metres=s,runs=len(group),passed=sum(r['passed'] for r in group),
      waiting=sum(r.get('waiting',0)for r in group),minGap=min(r['minGap']for r in group),
      minMargin=min(r['margin']for r in group),playerHitSteps=sum(r['playerHits']for r in group),
      overlaps=sum(r['overlap']for r in group)))
 keys=['grid','id','station','location','angle','passed','waiting','minGap','margin','seconds']
 return dict(summary=data['summary'],byStation=stations,columns=keys,rows=[[r.get(k)for k in keys]for r in records])
def main():
 before=trials('base2');after=trials('final')
 assert before['summary']['pairSteps']==33067
 assert before['summary']['pairStarts']==8536
 assert after['summary']['passes']>=160
 assert [r['models']for r in before['races']]==[r['models']for r in after['races']]
 check(after,16)
 levels={k:trials('wide-'+v)for k,v in zip(['Rookie','Club','Pro','Expert'],['0.79','0.92','1','1.025'])}
 for item in levels.values():
  assert item['laps']==4
  check(item,30)
 long=trials('long')
 assert long['laps']==72 and long['races'][0]['grid']==1
 check(long,1)
 comparative=trials('park6')
 stationary=trials('park6all')
 angle=trials('spin6')
 for data,n in [(comparative,140),(stationary,1400),(angle,180)]:
  check(data,n,True)
 assert stationary['summary']['waiting']==0
 assert 0<angle['summary']['waiting']<.3*len(angle['races'])*7
 assert {(q['station'],q['id'],q['grid'],q['location']) for q in comparative['races']}=={(q['station'],q['id'],q['grid'],q['location']) for q in read('park0r')['races']}
 checksums={str(p.relative_to(app)):hashlib.sha256(p.read_bytes()).hexdigest()for p in
  [app/'build/engine.rs',app/'build/tarmac.rs',app/'build/impulse.rs',app/'build/circuit.json',app/'docs/FilmLaps06.json',app/'tests/traffic.py',app/'tests/traffic.cjs',app/'tests/footprints.cjs',app/'tests/hazard.cjs']}
 full=[r for d in levels.values()for r in d['races']]
 summed=dict(races=len(full),finishes=len(full)*8,laps=len(full)*32,
  minGap=min(r['minGap'] for r in full),minMargin=min(r['margin'] for r in full),
  **{k:sum(r[k]for r in full)for k in ['overlap','envelopes','passes','pairStarts','pairSteps','railStarts','outside']})
 summary=dict(previousSource=prior,stepHz=120,sha256=checksums,before=before,after=after,extended=summed,difficulty=levels,fullDistance=long,
  stoppedBefore=by_station(trials('park0r')),stoppedAfter=by_station(comparative),stopped=by_station(stationary),turned=by_station(angle))
 (output/'Traffic06.json').write_text(json.dumps(summary,separators=(',',':'))+'\n')
 for q in (before['summary'],after['summary'],summed,stationary['summary'],angle['summary']):print(q)
if __name__=='__main__':main()
