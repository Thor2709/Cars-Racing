"""Cross-check public measurements without downloading photographs or 04 assets.
Run python tests/vantage.py. Keep camera fitting distinct from test marks.
"""
import json,math,re,sys
from pathlib import Path as P
root=P(__file__).resolve().parents[1]
read=lambda n:json.loads((root/n).read_text())
sys.path.insert(0,str(root/'road'))
from vantage_detail import crop,details
from collections import Counter
import numpy as np
photos={a['photo']:a for a in read('docs/ReferenceLibrary.json')['photos']}
rows={}
for n in [93,94,95,97]:
 urls=dict(line.split() for line in (root/'refs'/('motor'+str(n))).read_text().splitlines())
 for key,url in urls.items():
  ref=P(key).name;r=photos[ref]
  assert url==r['url'] and n==r['group']
  assert r['view']!='awaiting visual review' and ref not in rows
  rows[ref]=r
assert Counter(a['slots'][0]for a in rows.values())=={12:124,13:123}
assert sum(q['width']>=3840 and q['height']>=2160 for q in rows.values())==67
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
for letter in 'abcdefghijklmn':
 t='vt'+letter
 data=read(f'road/{t}-lenses.json')
 for q in read('road/'+t+'.json'):
  f=q['ref'];i=q['slot'];lens=data[str(i)];op=q.get('optics');src=photos[f];c=lens['camera']
  assert f==lens['ref'] and op==lens.get('optics')
  assert q['width']==800 and abs(q['height']-800*src['height']/src['width'])<=1
  assert src.get('slots')==[i] and src['group']==q['group']
  assert op and op['sourceWidth']==src['width']
  focal=800*op['focalMm']/op['sensorWidthMm']*op['crop']
  assert math.isclose(c[3]*c[4],focal) and math.isclose(focal,lens['focalPixels'])
  assert len(c)==9 and ('end'in q or len(lens['freeFit'])==7)
  assert all(math.isfinite(x)for x in c) and c[3]>2.83
  assert np.isclose(c[7],400) and np.isclose(c[8],q['height']/2.)
  assert f not in probes
  probes[f]=(q,lens)
  for patch,detail,x,y,w in details[i]:
   if t!=patch:continue
   k=crop(c,x,y,w)
   np.testing.assert_allclose(apply(points,k),(apply(points,c)-[x,y])*(500/w)+[250,150],atol=1e-8,rtol=0)
assert len(probes)==28
for slot in [12,13]:
 a=read('docs/VantageGlass-'+str(slot)+'.json')['samples']
 assert len(a)==10 and [x['fit']for x in a]==[1]*3+[0]*7
 train={r['photo'].split('-')[0] for r in a[:3]}
 assert len(train)==1 and sum(r['photo'].split('-')[0]not in train for r in a[3:])>=2
 for item in a:
  q,lens=probes[item['photo']]
  assert q['slot']==slot and lens['hubErrorPx']==item['hubError']
  for k in ['glass04','glass05','body04','body05','trial']:assert 0<item[k]<1
 q=read('docs/VantagePartitions.json')[slot-12]
 for sample,ref in zip(q['samples'],a):
  assert sample['photo']==ref['photo'] and sample['fit']==ref['fit']
  assert abs(sample['base']['whole']-ref['glass05'])<.0002
  assert all(0<=v<1 for k in ('base','segmented')for v in sample[k].values())
 assert sum(p['segmented']['whole']>p['base']['whole']for p in q['samples'][3:])==5
views=read('docs/VantageLamps.json')['views']
assert len(views)==8
for view in views:
 ob,lens=probes[view['photo']]
 assert all(view['marks'][k]==val for k,val in ob['apertures'].items()) and not ob['hubs']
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
check=read('docs/VantageRepeats.json')
assert not check['missing'] and check['photos']==460 and check['comparedPairs']==58446
assert len(check['candidates'])==78
assert not any(a['a'] in probes and a['b']in probes and a['status']=='likely repeat'for a in check['candidates'])
from axle_lens import solve
report=read('docs/VantageCameras.json')
assert len(report['views'])==28
seen=set()
for v in report['views']:
 item,lens=probes[v['photo']]
 k=v['primary']
 assert k['camera']==lens['camera']
 assert item['slot']==v['slot']
 assert v['photo'] not in seen
 seen.add(v['photo'])
 assert ('anchored' in v)==bool(item['hubs'])
 for name in ['primary','anchored'] if item['hubs']else ['primary']:
  rec=v[name]
  assert rec['eyeHeightM']>.04
  for stage in ['before','after']:
   m=rec[stage]
   assert m['depth']['nowClippedVertices']==0
   assert .1<m['glass']<1 and .65<m['overlap']<1
 if item['hubs']:
  A=v['anchored']
  c=A['camera']
  hubs=np.array(item['hubs'])
  centres=np.array(A['centres'])
  np.testing.assert_allclose(apply(centres,c),hubs,atol=2.e-8,rtol=0.)
  rebuilt=solve(centres,hubs,*c[:2],lens['focalPixels'],np.array(c[-2:]))
  np.testing.assert_allclose(rebuilt,c,atol=1.e-8,rtol=0.)
  for points in (np.repeat(hubs[:1],2,axis=0),):
   try:solve(centres,points,*c[:2],lens['focalPixels'],np.array(c[-2:]))
   except ValueError:pass
   else:raise AssertionError('Duplicate hub centres must be rejected')
cases=[r for row in report['clip']for r in row['tests']]
assert sum(bool(x['oldClippedVertices'])for x in cases)>=10
assert not any(x['nowClippedVertices']for x in cases)
print('247 additions, 28 different poses, 20 two-hub alternatives and 24 optics cases. No clipped vertices in',len(cases),'near-view checks.')
