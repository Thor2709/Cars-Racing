"""Both export levels of the AM6. Verify light, structural, dimensional
and image reports refer to the same GLB bytes before comparing them."""
from pathlib import Path
import json,sys,hashlib,numpy as np

from audit import metrics
from am6_check import root
base=root.parent
def read(p):return json.loads((base/'dev/aston06'/p).read_text())
def grouped(aa,bb):
 assert len(aa)==len(bb)
 for a,b in zip(aa,bb):assert (a['view'],a['part'],a.get('side'))==(b['view'],b['part'],b.get('side'))
 avg=lambda arr,key:float(np.mean([x[key]for x in arr]))
 norm=lambda arr:round(float(np.mean([1000.*x['mean']/x['width'] for x in arr])),4)
 summary=dict(n=len(aa),improved=sum(a['mean']-b['mean']>.01 for a,b in zip(aa,bb)),
  unchanged=sum(abs(a['mean']-b['mean'])<=.01 for a,b in zip(aa,bb)),
  before=round(avg(aa,'mean'),4),after=round(avg(bb,'mean'),4),
  overlapBefore=round(avg(aa,'overlap'),4),overlapAfter=round(avg(bb,'overlap'),4))
 if 'width'in aa[0]:summary.update(per1000Before=norm(aa),per1000After=norm(bb))
 return summary
def summary(a,b):
 def sub(f):
  return grouped([t for t in a if f(t)],[t for t in b if f(t)])

 nose=lambda t:t['view'] not in 'RWDCNJ'
 common=lambda t:t['part']not in ('crest','wings','wind','third')
 points=dict(all=grouped(a,b),front=sub(nose),rear=sub(lambda t:not nose(t)),
  frontBody=sub(lambda t:nose(t) and common(t)),
  lamps=sub(lambda t:t['part'] in ('beam','drive','clear')),
  close=sub(lambda t:t['view'] in 'KLNJ'),
  wide=sub(lambda t:t['view'] not in 'KLNJ'),
  shared=sub(common),
  rearLamps=sub(lambda t:t['part'] in ('third','backup','tail')))
 return dict(totals=points,parts={k:sub(lambda t:t['part']==k) for k in sorted(set(t['part']for t in a))},
  regressions=[dict(view=x['view'],name=x['part'],side=x['side'],before=x['mean'],after=y['mean'])
    for x,y in zip(a,b)if y['mean']-x['mean']>.01])
def run():
 study=dict(changes={},mesh={},trials={})
 for label,prefix,stage in [('master','control13','output'),('race','control13race','models')]:
  path=Path('13-'+label)
  file=root/'revision06'/('13-'+label+'.glb')
  control=root/stage/'13.glb'
  before=read(Path(prefix)/'score.json');after=read(path/'score.json')
  mesh=read(path/'audit.json')
  lights=json.loads((base/'dev/road06/lamp13'/(label+'.json')).read_text())
  assert hashlib.sha256(control.read_bytes()).hexdigest()==before['sha256']
  assert hashlib.sha256(file.read_bytes()).hexdigest()==mesh['sha256']==after['sha256']==lights['sha256']
  assert lights['model']['states']==196 and lights['model']['id']==13
  assert len(before['traces'])==len(after['traces'])==134
  comparisons=summary(before['traces'],after['traces'])
  folder=base/'dev/road06/lamp13'/label
  assert file.samefile(folder/'13.glb')
  sizes=metrics(13,folder)
  assert np.max(abs(np.array(sizes['error_mm'])))<.61
  assert len([item for item in mesh['art'] if item['tag']=='lettering'])==1
  assert comparisons['totals']['lamps']['before']>comparisons['totals']['lamps']['after']
  assert comparisons['totals']['shared']['before']>comparisons['totals']['shared']['after']
  study['changes'][label]=dict(controls=before,revised=after,result=comparisons)
  study['mesh'][label]=dict(structure=mesh,lighting=lights,dimensions=sizes)
  print(label,comparisons['totals']['all'],sizes['error_mm'],flush=True)
 for part in ['da13','db13','dc13','dd13','de13','df13','dg13']:
  if not (base/'dev/aston06'/part/'score.json').is_file():
   if not (base/'docs/AM6Study.json').exists():continue
   previous=json.loads((base/'docs/AM6Study.json').read_text())
   if previous['changes']['master']['controls']['sha256']!=study['changes']['master']['controls']['sha256']:continue
   if part in previous['trials']:study['trials'][part]=previous['trials'][part]
   continue
  t=read(part+'/score.json')
  study['trials'][part]=dict(sha256=t['sha256'],**summary(read('control13/score.json')['traces'],t['traces']))
 (base/'docs/AM6Study.json').write_text(json.dumps(study,indent=1)+'\n')
if __name__=='__main__':run()
