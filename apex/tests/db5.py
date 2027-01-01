"""Aston camera, trace and glass checks against the published GLBs.
Run from apex with python tests/db5.py. Pass --recompute to rasterise
the outlines again. No source photograph or third-party token is needed.
"""
import hashlib,json,sys
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'road'))
from db5_view import crop,project
from db5_table import summary
from db5_check import observed,measure
from db5_space import measure as glass
from audit import decode
def read(p):return json.loads((root/p).read_text())
catalog={v['photo']:v for s in ['ReferenceLibrary','RoadReference06'] for v in read('docs/'+s+'.json')['photos']}
data=read('docs/DB5Cameras.json');study=read('docs/DB5Study.json')
assert len(data['views'])+len(data['details'])==48
for k,c in data['views'].items():
 ref=catalog[c['photo']]
 assert ref['status'] in ('detail','observed') and 10 in ref['slots'],(k,ref['photo'])
 assert len(c['lens'])==9 and c['lens'][3]>3 and np.isfinite(c['lens']).all()
 assert c['size'][0]==c['refW']
 assert abs(c['size'][1]-ref['height']/ref['width']*c['refW'])<=1.5,(k,c['size'])
 if k in observed:assert c['refW']==1070
for key,(view,x,y,w) in data['details'].items():
 c=data['views'][view]
 assert w>0 and x>0 and y>0
 pts=np.float64([[-.543,.269,1.87],[.620,.806,1.62],[.028,.882,1.711]])
 target=(project(pts,c['lens'])-[x,y])*(500/w)+[250,150]
 np.testing.assert_allclose(project(pts,crop(c['lens'],[x,y],w)),target,rtol=0,atol=1.e-6)
for variant,sub in [('master','output'),('race','models')]:
 values=study['changes'][variant]
 info=study['mesh'][variant];mesh=info['structure']
 for tag,glb in [('controls',sub+'/10.glb'),('revised','revision06/10-'+variant+'.glb')]:
  file=root/'road'/glb
  tok=hashlib.sha256(file.read_bytes()).hexdigest()
  assert tok==values[tag]['sha256']
  if tag=='revised':
   assert tok==mesh['sha256']==info['lighting']['sha256']==info['clearance']['sha256']
   assert info['lighting']['model']['states']==196
   assert all(m['fractionUnderCover']>.995 and m['clearanceMM']>=4. for m in info['clearance']['lamps'])
   doc,_=decode(file);openings=doc['asset']['extras']['openings'][0]
   assert len(openings)==6
   assert len(doc['asset']['extras']['wingVents'])==2
  if '--recompute' in sys.argv:
   out=root/'dev'/'db5check'/variant/tag/'score.json'
   measure(file,out)
   assert json.loads(out.read_text())==values[tag]
   assert glass(file)==info['clearance' if tag=='revised' else 'originalGap']
 a,b=[values[k]['traces']for k in ('controls','revised')]
 assert {v['view']for v in a}==set(observed)
 for item in a:assert data['views'][item['view']]['photo']==item['photo']
 s=summary(a,b)
 assert s==values['result']
 for tag in ('all','withoutBadges','lamps','other','silver'):
  r=s['totals'][tag]
  assert r['after']<r['before']
 assert s['totals']['all']['n']==66
 assert s['parts']['gate']['improved']==8
 assert s['parts']['pilot']['improved']==16
 print(variant,mesh['triangles'],'triangles',s['totals']['all']['improved'],'of',len(a),'improved')
print('48 fixed views and two paired sets of 66 outlines verified')
