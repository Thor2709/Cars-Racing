"""Cross-check public measurements without downloading photographs or 04 assets.
Run python tests/aston.py. Keep camera fitting distinct from test marks.
"""
import json,math,re,sys
from pathlib import Path as P
root=P(__file__).resolve().parents[1]
read=lambda n:json.loads((root/n).read_text())
sys.path.insert(0,str(root/'road'))
from aston_detail import crop,details
from collections import Counter
import numpy as np
photos={a['photo']:a for a in read('docs/ReferenceLibrary.json')['photos']}
rows={}
for n in [81,84,85,88,91]:
 urls=dict(line.split() for line in (root/'refs'/('motor'+str(n))).read_text().splitlines())
 for key,url in urls.items():
  ref=P(key).name;r=photos[ref]
  assert url==r['url'] and n==r['group']
  assert r['view']!='awaiting visual review' and ref not in rows
  rows[ref]=r
assert Counter(a['slots'][0]for a in rows.values())=={10:275,11:117}
assert sum(q['width']>=3840 and q['height']>=2160 for q in rows.values())==136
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
for letter in 'abcdefghij':
 t='hm'+letter
 data=read(f'road/{t}-lenses.json')
 for q in read('road/'+t+'.json'):
  f=q['ref'];i=q['slot'];lens=data[str(i)];op=q.get('optics');src=rows[f];c=lens['camera']
  assert f==lens['ref'] and op==lens.get('optics')
  assert q['width']==800 and abs(q['height']-800*src['height']/src['width'])<=1
  assert src['slots']==[i] and src['group']==q['group']
  if not op:
   assert f.startswith('dbworks')and len(c)==7
   probes[f]=(q,lens)
   continue
  assert op['sourceWidth']==src['width']
  focal=800*op['focalMm']/op['sensorWidthMm']*op['crop']
  assert math.isclose(c[3]*c[4],focal) and math.isclose(focal,lens['focalPixels'])
  assert len(c)==9 and ('end'in q or len(lens['freeFit'])==7)
  assert all(math.isfinite(x)for x in c) and c[3]>3.45
  assert np.isclose(c[7],400) and np.isclose(c[8],q['height']/2.)
  assert f not in probes
  probes[f]=(q,lens)
  for patch,detail,x,y,w in details[i]:
   if t!=patch:continue
   k=crop(c,x,y,w)
   np.testing.assert_allclose(apply(points,k),(apply(points,c)-[x,y])*(500/w)+[250,150],atol=1e-8,rtol=0)
assert len(probes)==20
for slot in [10,11]:
 a=read('docs/Glass06-'+str(slot)+'.json')['samples']
 assert len(a)==7 and [x['fit']for x in a]==[1,1,1,0,0,0,0]
 train={r['photo'].split('-')[0] for r in a[:3]}
 assert len(train)==1 and sum(r['photo'].split('-')[0]not in train for r in a[3:])>=2
 for item in a:
  q,lens=probes[item['photo']]
  assert q['slot']==slot and lens['hubErrorPx']==item['hubError']
  for k in ['glass04','glass05','body04','body05','trial']:assert 0<item[k]<1
 q=read('docs/AstonPartitions.json')[slot-10]
 for sample,ref in zip(q['samples'],a):
  assert sample['photo']==ref['photo'] and sample['fit']==ref['fit']
  assert abs(sample['base']['whole']-ref['glass05'])<.0002
  assert all(0<v<1 for k in ('base','segmented')for v in sample[k].values())
 assert sum(p['segmented']['whole']>p['base']['whole']for p in q['samples'][3:])==(4 if slot==10 else 2)
views=read('docs/AstonLamps.json')['views']
assert len(views)==6
for view in views:
 ob,lens=probes[view['photo']]
 assert ob['apertures']==view['marks'] and not ob['hubs']
 assert lens['camera']==view['sweep'][1]['camera']
 for step in view['sweep']:
  c=step['camera']
  assert math.isclose(c[3]*c[4],lens['focalPixels']*step['focalFactor'])
  a,b,r=np.deg2rad(c[:3]);d,s,u,v,h,k=c[3:]
  height=.85+d*np.sin(b)+((u-h)*np.sin(r)+(v-k)*np.cos(r))/s*np.cos(b)
  assert abs(step['eyeHeightM']-height)<.00006 and 0<height<2.1
  if 'heightPriorM'in ob:assert math.isclose(height,ob['heightPriorM'])
  for phase in ['before','after']:
   assert 0<view['screens'][phase]['screenIoU']<1
   for name,box in step[phase].items():
    e=np.array(box['modelBoxesPx'])-view['marks'][name]
    np.testing.assert_allclose(e[:,2:]-e[:,:2],box['widthHeightDeltaPx'],atol=.0016)
    np.testing.assert_allclose((e[:,2:]+e[:,:2])*.5,box['centerDeltaPx'],atol=.0011)
check=read('docs/AstonRepeats.json')
assert not check['missing'] and check['photos']==489 and check['comparedPairs']==68278
assert len(check['candidates'])==61
assert not any(a['a'] in probes and a['b']in probes and a['status']=='likely repeat'for a in check['candidates'])
print('392 Aston photos, 20 cameras, 8 detail poses, 2 glazing trials, 18 head-on and tail fits. 68,278 within-model repeat checks.')

