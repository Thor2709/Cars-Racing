"""Combine the final two exports and the preserved rear-only controls."""
from pathlib import Path
import json,sys,hashlib,numpy as np
from type930_wells import clearance
from audit import metrics
from type930_front_check import root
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
 points=dict(all=grouped(a,b),lamps=sub(lambda t:t['part']=='glass'),
  frontal=sub(lambda t:t['view']in ('U','V')),
  shared=sub(lambda t:t['view']in ('B','E')),
  legacy=sub(lambda t:t['view']in ('pgg','pgh','pgi')),
  registered=sub(lambda t:t['view']in ('U','V','J','K','M','N','O','P','Q')))
 return dict(totals=points,parts={k:sub(lambda t:t['part']==k)for k in sorted(set(t['part']for t in a))},
  regressions=[dict(view=x['view'],name=x['part'],side=x['side'],before=x['mean'],after=y['mean'])
    for x,y in zip(a,b)if x['mean']<y['mean']])
def run():
 study=dict(changes={},mesh={},trials={})
 for label,prefix in [('master','late'),('race','late-r')]:
  path=Path('face-'+label)
  file=root/'revision06'/('9-'+label+'.glb')
  before=read(Path(prefix)/'measures.json');after=read(path/'measures.json')
  mesh=read(path/'audit.json')
  lights=read('lamp9/'+label+'.json')
  rear=read(path/'metrics.json')
  z0=read(label+'/metrics.json')
  assert z0['sha256']==before['sha256']
  assert hashlib.sha256(file.read_bytes()).hexdigest()==mesh['sha256']==after['sha256']==lights['sha256']==rear['sha256']
  assert lights['model']['states']==196 and lights['model']['id']==9
  field=clearance(file)
  assert field['noHit']==field['throughSkin']==0
  assert field['minimumGapMm']>1.
  assert len(before['traces'])==len(after['traces'])==62
  assert len(rear['rows'])==34
  comparisons=summary(before['traces'],after['traces'])
  folder=base/'dev/road06/lamp9'/label
  assert file.samefile(folder/'9.glb')
  sizes=metrics(9,folder)
  study['changes'][label]=dict(controls=before,revised=after,result=comparisons,
    rearComparison=grouped(z0['rows'],rear['rows']),rear=rear)
  study['mesh'][label]=dict(structure=mesh,lighting=lights,wells=field,dimensions=sizes)
  print(label,comparisons['totals']['all'],field,'rear',study['changes'][label]['rearComparison'],flush=True)
 for part in ['nA','nB','nC','nD']:
  t=read(part+'/measures.json')
  study['trials'][part]=dict(sha256=t['sha256'],**summary(read('late/measures.json')['traces'],t['traces']))
 study['initialLiner']=read('nA/liner.json')
 early=read('nE/Type930FrontStudy.json')
 study['railTrial']={k:dict(sha256=early['mesh'][k]['structure']['sha256'],
  front=early['changes'][k]['result']['totals']['all'],
  rear=early['changes'][k]['rearComparison'])for k in ('master','race')}
 (base/'docs/Type930FrontStudy.json').write_text(json.dumps(study,indent=1)+'\n')
if __name__=='__main__':run()
