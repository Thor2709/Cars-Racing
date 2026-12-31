"""Check that a trim edit leaves the measured surfaces and wheel rig unchanged."""
from pathlib import Path
import numpy as np, json, struct, hashlib,sys
def digest(path):
 raw=path.read_bytes();n=struct.unpack_from('<I',raw,12)[0]
 g=json.loads(raw[20:20+n]);d=memoryview(raw)[28+n:]
 h=hashlib.sha256()
 def array(i):
  e=g['accessors'][i];w=g['bufferViews'][e['bufferView']];k=w.get('byteOffset',0)
  return np.frombuffer(d[k:k+w['byteLength']],{5126:'<f4',5125:'<u4',5123:'<u2'}[e['componentType']]).reshape((e['count'],-1))
 for obj in g['nodes']:
  name=obj['name']
  if name not in ('Shell','FR','FL','RedFR','RedFL'):continue
  h.update(str(obj['translation']).encode())
  for q in g['meshes'][obj['mesh']]['primitives']:
   m=g['materials'][q['material']]['name']
   if m in ('Gaze','Eyelid assembly'):continue
   v=array(q['attributes']['POSITION'])
   if name!='Shell':h.update(v.tobytes());continue
   tri=v[array(q['indices']).reshape(-1,3)]
   pick=(np.abs(tri[:,:,0]).max(1)>.293)&(tri[:,:,1].min(1)<.84)&(tri[:,:,2].min(1)<-1.064)&(tri[:,:,2].max(1)>-2.262)
   h.update(tri[pick].tobytes())
 return h.hexdigest()
if __name__=='__main__':
 for title in ['Doc Hudson.glb','6.glb']:
  a,b=(digest(Path(p)/title)for p in sys.argv[1:])
  print(title,a,b);assert a==b
