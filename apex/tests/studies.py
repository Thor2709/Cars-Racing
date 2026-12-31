"""Fast checks of the committed review data, without source photographs or the GL renderer."""
from pathlib import Path as P
import json,math,collections,hashlib,csv
root=P(__file__).resolve().parents[1]
def get(name):return json.loads((root/name).read_text())
register=get("docs/ReferenceLibrary.json")
manifest={x['photo']:x for x in register['photos']}
assert len(manifest)==len(register['photos'])==register['counts']['files']
for k,q in manifest.items():
 assert q['width']>100 and q['height']>100 and q['url'].startswith("https://")
 assert len(q['sha256'])==64 and k==P(k).name
 if 'sameBytesAs'in q:assert manifest[q['sameBytesAs']]['sha256']==q['sha256']
with (root/'refs/film-checks.psv').open()as f:
 for row in csv.DictReader(f,delimiter='|'):
  assert any(d['slot']==int(row['slot']) and d['purpose']==row['purpose']for d in manifest[row['photo']+'.jpg']['observations'])
q=get('docs/FilmDetails.json')['studies'];assert set(q)==set(map(str,range(8)))
marks=0
for i,r in q.items():
 ob=r['observation']
 assert ob==get('cars/focus06.json')[int(i)]
 assert r['source']['sha256']==manifest[ob['ref']]['sha256']
 left,right=ob['map']
 def p(t):return complex(*t[:2])
 def target(t):return complex(*t[2:])
 a=(target(right)-target(left))/(p(right)-p(left))
 b=target(left)-a*p(left)
 errors=[]
 for original,test in zip(ob['validation'],r['landmarks'],strict=True):
  projected=a*p(original)+b
  assert abs(projected-p(test['model']))<.01
  assert abs(target(original)-p(test['target']))<.01
  err=abs(projected-target(original))
  assert abs(err-test['error'])<.01
  errors.append(err);marks+=1
 assert len(errors)==r['sampleSize'] and abs(r['meanPx']-sum(errors)/len(errors))<.01
 assert r['jitterMeanRange'][0]<r['jitterMeanRange'][1]
print('Camera studies',len(q),'anchors',2*len(q),'test points',marks)
g=get('docs/Glass06.json')['samples']
assert len([t for t in g if t['fit']])==2 and len([t for t in g if not t['fit']])==3
for k in g:
 assert k['photo']in manifest
 assert all(0<=k[t]<=1 for t in ('body04','body05','glass04','glass05','trial'))
print('Glass fits',len(g),'distinct views',len({k['photo']for k in g}))
p=get('road/p2-photos.json')
for a,t in zip(p['profiles'],get("docs/P2Projections.json")['sides'],strict=True):
 assert abs(math.dist(a['front'],a['rear'])-t['wheelbasePixels'])<1e-5
for a in p['profiles']+p['ends']:
 assert a['photo']in manifest
 for element in a['outline'].split():
  x,y=map(float,element.split(','))
  assert 0<=x<=p['viewWidth'] and 0<=y<=p['viewHeight']
# Full photo files may stay in the private review cache only.
hashes={q['sha256'] for q in manifest.values()}
for f in (root/'media/updates').glob('*.jpg'):
 assert hashlib.sha256(f.read_bytes()).hexdigest()not in hashes
print('Two P2 profiles, two end views, registered photo files',len(manifest))
