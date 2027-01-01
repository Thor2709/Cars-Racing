"""Doc Hudson. Use --save to record the packed and camera checks."""
from pathlib import Path
import json,sys,struct,hashlib,os,io
import numpy as np
from PIL import Image
app=Path(__file__).resolve().parents[1]
where=Path(os.getenv('APEX_CHECK_DIR',app/'cars/revision06')).resolve()
os.chdir(app/'cars')
sys.path.insert(0,'src')
import doc_measure as M
def check_glb(path,expected):
 blob=path.read_bytes()
 magic,version,n,m,kind=struct.unpack('<4sIII4s',blob[:20])
 assert (magic,version,n,kind)==(b'glTF',2,len(blob),b'JSON')
 d=json.loads(blob[20:20+m])
 data=memoryview(blob)[28+m:]
 assert len(data)==d['buffers'][0]['byteLength']
 def section(b):
  v=d['bufferViews'][b];k=v.get('byteOffset',0)
  assert k+v['byteLength']<=len(data)
  return data[k:k+v['byteLength']]
 def array(i):
  a=d['accessors'][i]
  return np.frombuffer(section(a['bufferView']),dtype={5123:'<u2',5125:'<u4',5126:'<f4',5121:'u1'}[a['componentType']]).reshape(a['count'],-1)
 mats={v['name']:v for v in d['materials']}
 assert set(mats).issuperset({'Eyelid assembly','Gaze','Glidewell sidewall','Hudson enamel','Hornet script','Hudson Hornet','Stock 51','Registration','Tail and brake','Headlamps'})
 assert d['meshes'][0]['extras']['targetNames']==['Focus','Smile','Blink']
 r=d['nodes'][0]['extras']['rig']
 assert not r['neon'] and len(r['stops'])==len(r['lamps'])==2 and not r['jets']
 assert d['scenes'][0]['nodes']==list(range(5)) and d['scenes'][1]['nodes']==list(range(5,11))
 for j in range(1,5):
  node=d['nodes'][j];alt=d['nodes'][j+4]
  assert alt['name']=='Red'+node['name'] and node['translation']==alt['translation']
 for item in r['stops']+r['lamps']+r['jets']:
  assert abs(np.linalg.norm(item[3:6])-1)<.001
 assert r['lamps'][0][0]>.53 and r['lamps'][1][0]<-.53
 tris=0;pos=[]
 for j,mesh in enumerate(d['meshes']):
  for p in mesh['primitives']:
   ix=array(p['indices']).reshape(-1,3)
   v=array(p['attributes']['POSITION']);norm=array(p['attributes']['NORMAL'])
   assert np.all(np.isfinite(v)) and np.max(abs(np.linalg.norm(norm,axis=1)-1))<1e-4 and ix.max()<len(v)
   tris+=len(ix)
   pos.append(v+np.array(d['nodes'][j]['translation']))
   if not j:assert len(p['targets'])==3
 # Test the actual bright-metal geometry, independently of the drawing
 # used for projection. A missing mast must fail both exports.
 part=next(q for q in d['meshes'][0]['primitives'] if d['materials'][q['material']]['name']=='Metal and rubber')
 chrome=array(part['attributes']['POSITION'])*[-1.,1.,-1.]
 x,y,z=chrome.T
 active=(np.abs(z-2.168)<.03)&(np.abs(x)<.041)
 assert np.any(active&(y>1.209)&(np.abs(x)<.005)),'Missing top of hood V'
 for sign in (-1,1):
  assert np.any(active&(y>1.182)&(y<1.2)&(x*sign>.009)&(x*sign<.027)),'Missing side of hood V'
 assert not np.any(active&(y>1.18)&(y<1.196)&(np.abs(x)<.002)),'Solid centre of hood V'
 sizes=[Image.open(io.BytesIO(section(im['bufferView']))).size for im in d['images']]
 assert any(s==(expected,expected//2)for s in sizes)
 assert max(s[0]for s in sizes)>=expected
 gaze=sizes[d['textures'][mats['Gaze']['pbrMetallicRoughness']['baseColorTexture']['index']]['source']]
 assert gaze==((4096,2048)if expected==4096 else (1536,768))
 return dict(path=path.name,sha256=hashlib.sha256(blob).hexdigest(),bytes=len(blob),triangles=tris,
    dimensionsM=np.ptp(np.vstack(pos),axis=0).round(6).tolist(),gaze=gaze,maxWidth=max(s[0]for s in sizes),
    neon=len(r['neon']),jets=r['jets'],stops=r['stops'],lamps=r['lamps'])


if __name__=='__main__':
 views=M.metrics()
 scores=M.score(views)
 for row in scores:print(row)
 res=dict(master=check_glb(where/'Doc Hudson.glb',4096),race=check_glb(where/'6.glb',1024),
  views=views,scores=scores,
  caution="Errors in the native source pixels at manually marked points. These are construction checks under a fixed camera fit. They do not measure overall likeness.")
 assert len(views)==5 and sum(s['count']for s in scores)==69
 if '--save'in sys.argv:(app/'docs/DocMeasurement.json').write_text(json.dumps(res,indent=1)+'\n')
