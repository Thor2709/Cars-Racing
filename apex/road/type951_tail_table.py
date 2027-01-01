"""Compare the first 06 front export to the revised 06 front plus rear."""
from pathlib import Path
import json,sys,hashlib,numpy as np

from audit import metrics
from type951_check import root
base=root.parent
def read(p):return json.loads((base/'dev/road06'/p).read_text())
def grouped(aa,bb):
 assert len(aa)==len(bb)
 for a,b in zip(aa,bb):assert (a['view'],a['part'],a.get('side'))==(b['view'],b['part'],b.get('side'))
 avg=lambda arr,key:float(np.mean([x[key]for x in arr]))
 norm=lambda arr:round(float(np.mean([1000.*x['mean']/x['width'] for x in arr])),4)
 summary=dict(n=len(aa),improved=sum(a['mean']>b['mean']for a,b in zip(aa,bb)),
  unchanged=sum(a['mean']==b['mean']for a,b in zip(aa,bb)),
  before=round(avg(aa,'mean'),4),after=round(avg(bb,'mean'),4),
  overlapBefore=round(avg(aa,'overlap'),4),overlapAfter=round(avg(bb,'overlap'),4))
 if 'width'in aa[0]:summary.update(per1000Before=norm(aa),per1000After=norm(bb))
 return summary
def summary(a,b):
 def sub(f):
  return grouped([t for t in a if f(t)],[t for t in b if f(t)])
 points=dict(all=grouped(a,b),lamps=sub(lambda t:t['part']in ('cluster','amber','clear')),
  shared=sub(lambda t:t['view']in 'ABCDEFGHI'),
  registered=sub(lambda t:t['view'] in 'TLMKJV'))
 return dict(totals=points,parts={k:sub(lambda t:t['part']==k)for k in sorted(set(t['part']for t in a))},
  regressions=[dict(view=x['view'],name=x['part'],side=x['side'],before=x['mean'],after=y['mean'])
    for x,y in zip(a,b)if x['mean']<y['mean']])
def run():
 study=dict(changes={},mesh={},trials={})
 for label,prefix in [('master','r80'),('race','r80-r')]:
  path=Path('tail8-'+label)
  file=root/'revision06'/('8-'+label+'.glb')
  control=base/'dev/road06/r80'/file.name
  earlier=json.loads((base/'docs/Type951Study.json').read_text())['changes'][label]['revised']
  front=read(path/'front/score.json')
  assert front['sha256']==hashlib.sha256(file.read_bytes()).hexdigest()
  assert len(front['traces'])==66
  before=read(Path(prefix)/'score.json');after=read(path/'score.json')
  mesh=read(path/'audit.json')
  lights=read('lamp8/'+label+'.json')
  motion=read(path/'motion.json')
  assert len(motion)==2 and {m['part']for m in motion}=={'PodL','PodR'}
  assert all(m['steps']>=91 and not m['peak']for m in motion),motion
  assert hashlib.sha256(control.read_bytes()).hexdigest()==before['sha256']
  assert hashlib.sha256(file.read_bytes()).hexdigest()==mesh['sha256']==after['sha256']==lights['sha256']
  assert lights['model']['states']==196 and lights['model']['id']==8
  assert lights['model']['interlockFrames']==90
  assert len(before['traces'])==len(after['traces'])==105
  comparisons=summary(before['traces'],after['traces'])
  folder=base/'dev/road06/lamp8'/label
  assert file.samefile(folder/'8.glb')
  sizes=metrics(8,folder)
  study['changes'][label]=dict(controls=before,revised=after,result=comparisons)
  assert len(mesh['rearQuarters'])==2
  assert next(q for q in mesh['art']if q['tag']=='lettering')['components']==10
  assert next(q for q in mesh['art']if q['tag']=='mark')['components']==7
  assert before['sha256']==earlier['sha256']
  study['changes'][label].update(visibleBefore=read(Path(prefix)/'glass.json'),
   visibleAfter=read(path/'glass.json'),front=front,frontComparison=grouped(earlier['traces'],front['traces']))
  study['mesh'][label]=dict(structure=mesh,lighting=lights,motion=motion,dimensions=sizes)
  print(label,comparisons['totals']['all'],sizes['error_mm'],flush=True)
 for part in ['ra8','rb8','rc8','rd8']:
  if not (base/'dev/road06'/part/'score.json').is_file():
   if not (base/'docs/Type951TailStudy.json').exists():continue
   previous=json.loads((base/'docs/Type951TailStudy.json').read_text())
   if previous['changes']['master']['controls']['sha256']!=study['changes']['master']['controls']['sha256']:continue
   if part in previous['trials']:study['trials'][part]=previous['trials'][part]
   continue
  t=read(part+'/score.json')
  study['trials'][part]=dict(sha256=t['sha256'],**summary(read('r80/score.json')['traces'],t['traces']))
 (base/'docs/Type951TailStudy.json').write_text(json.dumps(study,indent=1)+'\n')
if __name__=='__main__':run()
