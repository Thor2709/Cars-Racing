"""G11 lenses, topology, viewpoint scores and lamps. No remote data required."""
import sys,json,math,hashlib
from pathlib import Path as P
import numpy as np
root=P(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'road'))
from audit import metrics
from weatherstrip import inspect
from stitch import report
from closures import audit
read=lambda p:json.loads((root/p).read_text())
assets=read('docs/ReferenceLibrary.json')
photos={v['photo']:v for v in assets['photos']}
repeats=read('docs/BMWRepeats.json')
assert repeats['photos']==406 and repeats['comparedPairs']==math.comb(406,2) and not repeats['missing']
assert all(s[k] in photos for s in repeats['candidates'] for k in ('a','b'))
d=read('docs/BMWOpenings.json')
pairs=read('docs/BMWCameras.json')['views']
assert len(d['views'])==len(pairs)==21
wins=dict(side=[],front=[],rear=[],profile=[])
for a,b in zip(d['views'],pairs,strict=True):
 t=a['study'];lens=read('road/'+t+'-lenses.json')['14'];ob,=read('road/'+t+'.json')
 assert b['study']==t and a['photo']==b['photo']==lens['ref']==ob['ref']
 r=photos[a['photo']]
 assert r['width']==ob['optics']['sourceWidth'] and abs(800*r['height']/r['width']-ob['height'])<3
 assert len(a['trials'])==len(b['trials'])==(4 if ob['hubs'] else 9)
 assert not b.get('rejected',[])
 for j,(g,c)in enumerate(zip(a['trials'],b['trials'],strict=True)):
  assert g['index']==j and g['scale']==c['scale'] and g['offsetM']==c['offsetM']
  assert c['primary']==(j==0)
  if j==0:assert c['camera']==lens['camera']
  if ob['hubs'] and j:assert max(c['hubErrorPx'])<.00001
  if not ob['hubs']:assert abs(c['eyeHeightM']-g['offsetM']-ob['heightPriorM'])<.0001
  for stage in ('before','after'):
   assert c[stage]['depth']['nowClippedVertices']==0
  for stage in ('live','trial'):
   assert 0<g[stage]['iou']<=1 and g[stage]['area']>0
  if b['end']!='side':
   for key,m in g['hardware'].items():
    boxes=np.array(m['modelBoxesPx'])
    err=boxes-np.array(ob['apertures'][key])
    np.testing.assert_allclose(m['centerDeltaPx'],(err[:,:2]+err[:,2:])*.5,atol=.0011)
    np.testing.assert_allclose(m['widthHeightDeltaPx'],err[:,2:]-err[:,:2],atol=.0016)
    widths=np.array(m['widthHeightDeltaPx'])[:,0].mean()
    if key in ('fog','combination'):assert widths<-10
    if key=='reflector':assert widths>2
  good=g['trial']['iou']>g['live']['iou']
  wins[b['end']].append(good)
  if t[2]in 'abepqrs':wins['profile'].append(good)
assert {k:(sum(v),len(v))for k,v in wins.items()}==dict(side=(52,60),front=(0,27),rear=(23,27),profile=(28,28))
stage='revision06'
mesh=root/'road'/stage/'14.glb'
assert hashlib.sha256(mesh.read_bytes()).hexdigest()=='7e448470f70c527ec949d91ac73c531948732721e31ad232facb23b172de1441'
joins=inspect(14,stage)
assert len(joins)==16 and not any(q['unpaired']for q in joins)
assert sum(q['count']for q in joins)==d['stages']['trial']['edges']==3012
rails=report(14,stage)
assert not any(q['orientation'] or q['open'] for q in rails) and sum(q['segments']for q in rails)==940
seams=audit(14,stage)
assert len(seams)==6 and not any(q['issues']for q in seams)
spec=metrics(14,stage)
assert spec['triangles']==819476 and max(map(abs,spec['error_mm']))<.01
print('21 BMW views, 114 projections, 3,012 glazing edges, 940 rail segments and six panel joins verified.')
