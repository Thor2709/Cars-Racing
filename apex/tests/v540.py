"""Aston camera, trace and lighting checks against the published GLBs.
Run from apex with python tests/v540.py. Pass --recompute to rasterise
the outlines again. No source photograph or third-party token is needed.
"""
import hashlib,json,sys
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'road'))
from v540_view import crop,project
from v540_table import summary
from v540_check import observed,measure
from audit import decode
def read(p):return json.loads((root/p).read_text())
catalog={v['photo']:v for s in ['ReferenceLibrary','RoadReference06'] for v in read('docs/'+s+'.json')['photos']}
data=read('docs/V540Cameras.json');study=read('docs/V540Study.json')
assert len(data['views'])+len(data['details'])==62
for k,c in data['views'].items():
 ref=catalog[c['photo']]
 assert ref['status'] in ('detail','observed') and 11 in ref['slots'],(k,ref['photo'])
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
 for tag,glb in [('controls',sub+'/11.glb'),('revised','revision06/11-'+variant+'.glb')]:
  file=root/'road'/glb
  tok=hashlib.sha256(file.read_bytes()).hexdigest()
  assert tok==values[tag]['sha256']
  if tag=='revised':
   assert tok==mesh['sha256']==info['lighting']['sha256']
   assert info['lighting']['model']['states']==196
   doc,_=decode(file)
   meta=doc['asset']['extras']
   assert meta['series']=='V540-manual'
   f,r=meta['openings']
   assert len(f)==8 and len(r)==3
   from collections import Counter
   assert Counter(q['assembly'] for q in f)=={'main beam tunnel':2,'sealed radiator panel':1,'radiator inlet':1,
       'position and indicator':2,'outboard cooling duct':2}
   assert Counter(q['assembly'] for q in r)=={'rear combination lamp':2,'exhaust panel':1}
   names=set(m['name']for m in doc['materials'])
   assert {'Headlamps','Position','Reverse','Tail and brake','Full beam','Brake','Reflector'}<=names
   assert 'Fog lamp' not in names
   rig=next(n for n in doc['nodes']if n['name']=='Shell')['extras']['rig']
   assert len(rig['lamps'])==4 and len(rig['stops'])==len(rig['jets'])==2
   assert all(.388<j[1]<.423 and .505<abs(j[0])<.53 for j in rig['jets'])
   assert np.max(abs(np.float64(info['dimensions']['error_mm'])))<.61
   assert all(q['maximumError']<=.01 for q in mesh['mounts'])
   assert len(doc['asset']['extras']['wingVents'])==2
  if '--recompute' in sys.argv:
   out=root/'dev'/'v540check'/variant/tag/'score.json'
   measure(file,out)
   assert json.loads(out.read_text())==values[tag]
 a,b=[values[k]['traces']for k in ('controls','revised')]
 assert {v['view']for v in a}==set(observed)
 for item in a:assert data['views'][item['view']]['photo']==item['photo']
 s=summary(a,b)
 assert s==values['result']
 for tag in ('all','shared','lamps','other','silver','rear','frontBody','rearLamps'):
  r=s['totals'][tag]
  assert r['after']<r['before']
 assert s['totals']['all']['n']==161
 assert s['parts']['gate']['improved']==8
 assert s['totals']['all']['improved']>=122
 print(variant,mesh['triangles'],'triangles',s['totals']['all']['improved'],'of',len(a),'improved')
print('62 fixed views and two paired sets of 161 outlines verified')
