"""Cross-check public measurements without downloading photographs or 04 assets.
Run python tests/porsche.py. Keep camera fitting distinct from test marks.
"""
import json,math,re,sys
from pathlib import Path as P
root=P(__file__).resolve().parents[1]
read=lambda n:json.loads((root/n).read_text())
sys.path.insert(0,str(root/'road'))
from porsche_detail import crop,details
from collections import Counter
import numpy as np
photos={a['photo']:a for a in read('docs/ReferenceLibrary.json')['photos']}
rows={}
for n in [74,76,78]:
 urls=dict(line.split() for line in (root/'refs'/('motor'+str(n))).read_text().splitlines())
 for key,url in urls.items():
  ref=P(key).name;r=photos[ref]
  assert url==r['url'] and n==r['group']
  assert r['view']!='awaiting visual review' and ref not in rows
  rows[ref]=r
assert Counter(a['slots'][0]for a in rows.values())=={8:122,9:196}
assert sum(q['width']>=3840 and q['height']>=2160 for q in rows.values())==213
def apply(points,c):
 # Evaluate the same optical path as the GL renderer, with a noncentral
 # aim point and crop. Zeroing the pupil recovers the 7-parameter camera.
 A,B,R=np.deg2rad(c[:3]);D,s,u,v,ox,oy=c[3:]
 ca,cb,cr=np.cos([A,B,R]);sa,sb,sr=np.sin([A,B,R])
 M=np.array([[cr,sr,0],[-sr,cr,0],[0,0,1]])@np.array([[1,0,0],[0,cb,-sb],[0,sb,cb]])@np.array([[ca,0,sa],[0,1,0],[-sa,0,ca]])
 x,y,z=M@(points-[0,.85,0]).T
 return np.column_stack((ox+(s*x+u-ox)*D/(D-z),oy+(-s*y+v-oy)*D/(D-z)))
points=np.array([[x,y,z]for x in (-.81,0,.81)for y in (0,.8,1.25)for z in (-2.,0.,2.)])
probes={}
for letter in 'cdefghi':
 t='pg'+letter
 data=read(f'road/{t}-lenses.json')
 for q in read('road/'+t+'.json'):
  f=q['ref'];i=q['slot'];lens=data[str(i)];op=q['optics'];src=rows[f];c=lens['camera']
  assert f==lens['ref'] and op==lens['optics'] and op['sourceWidth']==src['width']
  assert q['width']==800 and abs(q['height']-800*src['height']/src['width'])<=1
  assert src['slots']==[i] and src['group']==q['group']
  focal=800*op['focalMm']/op['sensorWidthMm']*op['crop']
  assert math.isclose(c[3]*c[4],focal) and math.isclose(focal,lens['focalPixels'])
  assert len(c)==9 and len(lens['freeFit'])==7
  assert all(math.isfinite(x)for x in c) and c[3]>3.45
  assert np.isclose(c[7],400) and np.isclose(c[8],q['height']/2.)
  assert f not in probes
  probes[f]=(q,lens)
  for patch,detail,x,y,w in details[i]:
   if t!=patch:continue
   k=crop(c,x,y,w)
   np.testing.assert_allclose(apply(points,k),(apply(points,c)-[x,y])*(500/w)+[250,150],atol=1e-8,rtol=0)
assert len(probes)==14
for slot in [8,9]:
 a=read('docs/Glass06-'+str(slot)+'.json')['samples']
 assert len(a)==7 and [x['fit']for x in a]==[1,1,1,0,0,0,0]
 train={r['photo'].split('-')[0] for r in a[:3]}
 assert len(train)==1 and sum(r['photo'].split('-')[0]not in train for r in a[3:])==2
 for item in a:
  q,lens=probes[item['photo']]
  assert q['slot']==slot and lens['hubErrorPx']==item['hubError']
  for k in ['glass04','glass05','body04','body05','trial']:assert 0<item[k]<1
 assert all(x['trial']>x['glass05']for x in a[3:])
for test in read('docs/PorscheLamps.json')['views']:
 q,l=probes[test['photo']]
 assert [v['focalFactor'] for v in test['sweep']]==[.95,1.,1.05]
 assert test['sweep'][1]['camera']==l['camera']
 for v in test['sweep']:
  assert math.isclose(v['camera'][3]*v['camera'][4],v['focalFactor']*l['focalPixels'])
  for stage in ['before','after']:
   check=v[stage]
   e=np.array(check['modelBoxesPx'])-test['marks']
   np.testing.assert_allclose(e[:,2:]-e[:,:2],check['widthHeightDeltaPx'],atol=.0016)
   np.testing.assert_allclose((e[:,2:]+e[:,:2])*.5,check['centerDeltaPx'],atol=.0011)
check=read('docs/PorscheRepeats.json')
assert not check['missing'] and check['photos']==562 and check['comparedPairs']==83036
assert len(check['candidates'])==54
assert not any(a['a'] in probes and a['b']in probes and a['status']=='likely repeat'for a in check['candidates'])
print('318 catalogue rows, 14 optics, 8 matched crops, 8 withheld window projections, 12 lamp pairs at three fields of view and 83,036 repeat comparisons verified.')
