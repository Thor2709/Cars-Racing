"""Audit paired 05/06 meshes on G11 camera trials. No photos or downloads needed.
Local report assembly can use --make after running bmw_optics, lights and leaks.
"""
from pathlib import Path
import hashlib,json,sys,os
import numpy as np
app=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(app/'road'))
from bmw_optics import metrics_for,stats
def read(p):return json.loads((app/p).read_text())
def fmt(n):return round(float(n),5)
def compare(a,b):
 A,B=stats(a),stats(b)
 pairs={}
 for k in A:
  x=A[k];y=B[k];prime=x[:,0]==0
  assert np.array_equal(x[:,0],y[:,0])
  good=x[:,1]>y[:,1] if x.shape[1]>2 else x[:,1]<y[:,1]
  labels=['IoU']if x.shape[1]==2 else ['width','edges','horizontalCentre','height']
  pairs[k]=dict(photos=int(prime.sum()),trials=len(x),improved=int(good.sum()),primaryImproved=int(good[prime].sum()),
   primary={name:[fmt(x[prime,i].mean()),fmt(y[prime,i].mean())]for i,name in enumerate(labels,1)},
   all={name:[fmt(x[:,i].mean()),fmt(y[:,i].mean())]for i,name in enumerate(labels,1)})
 return pairs
def compile_data():
 d=app/'dev/bmw06'
 cars={k:read(d/(k+'.json'))for k in ('baseR','baseM','raceE','masterE')}
 trials={k:compare(cars['baseR'],read(d/(k+'.json'))) for k in ['raceB','trialC','raceD']}
 out=dict(slot=14,method='The 21 observations and 114 camera variants are the previously registered ones. The three front and three rear photo box readings were used to adjust the assemblies. For each projection take the mean absolute error of the two widths, not the absolute error of their mean. Edges use four sides of each box. Trial counts are shared poses, not independent photos. Pixel units are at width 800. Smaller errors and greater glass IoU are better.',
           cars=cars,steps=trials,comparisons={})
 for k,a,b in [('race','baseR','raceE'),('master','baseM','masterE')]:
  visual=read('dev/road05/bmw-'+b+'/14/inspection.json')
  out['comparisons'][k]=dict(before=a,after=b,opaque={k:visual[k]for k in ('views','width','height','total')},scores=compare(cars[a],cars[b]))
 el=read(d/'lighting.json')
 dis=read(d/'lamp-distance.json')
 vehicle=dis['result'][-1]
 out['lamps']=dict(roadStates=el['states'],states=el['perVehicle'][-1],distance={k:v for k,v in vehicle.items() if k not in ('after','before','original','revised')},unchanged=vehicle['revised']['changed']==0)
 return out
def check(d):
 cams=read('docs/BMWCameras.json')['views']
 for k,part in d['comparisons'].items():
  old=d['cars'][part['before']];new=d['cars'][part['after']]
  assert new['panes']==8 and old['panes']==6
  assert new['mesh_mm']==old['mesh_mm'] and new['joins']==6
  assert part['opaque']==dict(views=34,width=1000,height=600,total=0)
  for v in (old,new):
   assert len(v['views'])==21
   for q,cam in zip(v['views'],cams,strict=True):
    assert (q['view'],q['photo'])==(cam['study'],cam['photo'])
    assert len(q['trials'])==len(cam['trials'])
  result=compare(old,new)
  assert part['scores']==result
  for t in ['fog','combination','reflector']:
   assert result[t]['improved']==result[t]['trials']==27 and result[t]['primary']['width'][1]<2
  assert result['side']['improved']==52 and result['rear']['improved']==23
  for i,name in [(part['before'],'road/'+('models' if k=='race' else 'output')+'/14.glb'),(part['after'],'road/revision06/14-'+k+'.glb')]:
   assert hashlib.sha256((app/name).read_bytes()).hexdigest()==d['cars'][i]['sha256']
  if '--meshes' in sys.argv:
   # Keep the test independent of the working copy or the host's site.
   from tempfile import TemporaryDirectory
   with TemporaryDirectory() as folder:
    (Path(folder)/'14.glb').symlink_to(app/'road/revision06'/('14-'+k+'.glb'))
    measured=metrics_for(Path(folder))
    assert measured==new
  print(k,new['triangles'],new['seals'],[result[t]['primary']['width']for t in ['fog','combination','reflector']])
 e=d['lamps']
 assert e['unchanged'] and e['states']['id']==14 and e['states']['states']>100
 assert e['distance']['id']==14
 print('Both mesh versions passed. Electrical and distance checks',e['states']['states'],e['distance'])
p=app/'docs/BMWOptics.json'
if __name__=='__main__':
 data=compile_data() if '--make'in sys.argv else read(p)
 check(data)
 if '--make'in sys.argv:p.write_text(json.dumps(data,indent=1)+'\n')
