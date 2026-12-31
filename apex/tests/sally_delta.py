"""Prove that the smile correction leaves all neutral proof images valid."""
from pathlib import Path as P
import json,struct,hashlib,sys,os
app=P(__file__).resolve().parents[1]
root=app/'dev/film06'
def inspect(p):
 blob=p.read_bytes()
 m=struct.unpack('<I',blob[12:16])[0]
 d=json.loads(blob[20:20+m])
 b=memoryview(blob)[28+m:]
 def h(a):
  v=d['bufferViews'][a]
  start=v.get('byteOffset',0)
  return hashlib.sha256(b[start:start+v['byteLength']]).hexdigest()
 def access(i):
  q=d['accessors'][i]
  if 'sparse'in q:return [q['count'],q['sparse']['count'],*[h(q['sparse'][k]['bufferView'])for k in ['indices','values']]]
  return [q['count'],q['type'],h(q['bufferView'])]if 'bufferView'in q else q
 out={k:d[k]for k in ['nodes','materials','textures','scenes','extensionsUsed']}
 out['pictures']=[h(a['bufferView'])for a in d['images']]
 for i,m in enumerate(d['meshes']):
  for j,p in enumerate(m['primitives']):
   key=str(i)+'/'+str(j)+'/'
   out[key+'material']=p['material']
   out[key+'indices']=access(p['indices'])
   for k,t in p['attributes'].items():out[key+k]=access(t)
   for idx,target in enumerate(p.get('targets',[])):
    for k,t in target.items():out[key+m['extras']['targetNames'][idx]+'/'+k]=access(t)
 return out
results={}
for name in ('Sally.glb','5.glb'):
 a,b=[inspect(root/'builds'/k/name)for k in ('ylh','yli')]
 assert a.keys()==b.keys()
 changes=[k for k in a if a[k]!=b[k]]
 print(name,len(a),changes)
 assert changes and all('/Smile/' in k for k in changes)
 results[name]=dict(compared=len(a),changed=changes)
(app/'docs/SallyDelta.json').write_text(json.dumps(results,indent=1)+'\n')
if '--link'in sys.argv:
 for pic in (root/'sally').glob('ylh-*.jpg'):
  copy=pic.with_name(pic.name.replace('ylh-','yli-'))
  if not copy.exists():os.link(pic,copy)
  assert os.path.samefile(pic,copy)
