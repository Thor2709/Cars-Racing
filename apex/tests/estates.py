"""Standalone guards for estate research and the shared crank timeline.
Use python tests/estates.py from apex. No original photography is required.
"""
import json,math,re,sys
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'road'))
import p2_bundle as b
def read(name):return json.loads((root/name).read_text())
def trial():
 lib=read('docs/ReferenceLibrary.json')
 filenames={q['photo']:q for q in lib['photos']}
 assert len(filenames)==len(lib['photos'])
 vf=read('road/vf-photos.json')['views']
 assert [v['type'] for v in vf]==['wagon','wagon','shared sedan','shared sedan']
 for v in vf:
  row=filenames[v['photo']]
  assert row['slots']==[16] and row['status']==('observed' if v['type']=='wagon' else 'related')
  assert all(0<=x<800 and 0<=y<v['height'] for x,y in v['features'].values())
 dup=read('docs/EstateRepeats.json')
 assert len(dup['missing'])==0 and dup['comparedPairs']>35000
 assert any({'reviewVF-005.jpg','vfAU253-004.jpg'}=={d['a'],d['b']}and d['inliers']>150 for d in dup['candidates'])
 for d in dup['candidates']:assert d['a'] in filenames and d['b'] in filenames
 for name in ('p2-fit','vf-guides'):
  s=(root/f'media/road/06/{name}.svg').read_text()
  assert not re.search(r'<image|href=|data:|<script',s,re.I)
  assert (root/f'media/road/06/{name}.jpg').read_bytes()[:2]==b'\xff\xd8'
 bundle=read('docs/P2Bundle.json')
 before=bundle['before']['scores'];after=bundle['after']['scores']
 assert sum(v['hold'] for v in b.views.values())==2
 assert after['train']['n']==145 and after['hold']['n']==37
 assert 0<after['hold']['medianPx']<before['hold']['medianPx']
 assert after['hold']['worstPx']>10
 fitted=np.array([bundle['points'][k]['fittedMm']for k in b.names])
 for k,v in b.views.items():
  rec=bundle['after']['views'][str(k)]
  assert bool(v['hold'])==rec['check']
  pix=b.project(fitted[v['index']]*v['signs'],np.array(rec['parameters']))
  p=np.array([q['projected']for q in rec['features']])
  assert np.max(abs(pix-p))<.08
  if v['hold']:
   assert sum(v['aim'])==6
   # Move every scored pixel. The camera must depend solely on its anchors.
   altered={**v,'actual':v['actual'].copy()}
   altered['actual'][~v['aim']]+=200
   assert np.array_equal(b.register(fitted,v),b.register(fitted,altered))
   assert rec['stats']['medianPx']<bundle['before']['views'][str(k)]['stats']['medianPx']
 spec=read('docs/EstateSpecs.json')
 rust=(root/'road/crank.rs').read_text()
 for c in spec['cars']:
  assert c['mass']['kerbKg']is None and c['mass']['frontFraction']is None
  for section in ('mass','gearbox','engine','ride','geometry'):
   src=c[section]['source']
   for link in src if isinstance(src,list)else[src]:assert spec['sources'][link]['url'].startswith('https://')
  e=c['engine'];order=e['firingOrder'];n=len(order);d=e['derived']
  assert sorted(order)==list(range(1,n+1))
  snippet=rust.split('pub const '+e['code']+':')[1].split('};')[0].replace(' ','')
  assert ('order:&'+str(order).replace(' ',''))in snippet
  assert round(math.pi*e['boreMm']**2*e['strokeMm']*n/4000,3)==d['sweptCc']
  assert abs(d['sweptCc']-1000*e['litres'])<0.5 and 720/n==d['crankIntervalDeg']
  assert abs(e['kW']-e['powerRpm']*d['torqueAtRatedPowerNm']*math.pi/30000)<0.01
  assert len(c['gearbox']['ratios'])==c['gearbox']['speeds']
 assert spec['cars'][0]['engine']['Nm']==350 and spec['cars'][0]['alt']['Nm']==400
 assert spec['cars'][1]['mass']['tareKg']==1822
 print('Passed two body-style checks, repeated shot, diagram isolation, numerical projections, held-out camera isolation and two engine data checks.')
if __name__=='__main__':trial()
