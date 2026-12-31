"""Boost geometry and circuit checks. The optional screen test needs the paired shots."""
from pathlib import Path
import json,sys,struct,hashlib,os,io
import numpy as np
from PIL import Image
app=Path(__file__).resolve().parents[1]
where=app/'cars/revision06'
os.chdir(app/'cars')
sys.path.insert(0,'src')
import boost_check as M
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
 assert set(mats).issuperset({'Carbon twill','Nitrous braid','Accent LEDs','Registration','Tail and brake','Headlamps'})
 assert d['meshes'][0]['extras']['targetNames']==['Focus','Smile','Blink']
 r=d['nodes'][0]['extras']['rig']
 assert len(r['neon'])==8 and len(r['stops'])==len(r['lamps'])==len(r['jets'])==2
 for item in r['stops']+r['lamps']+r['jets']:
  assert abs(np.linalg.norm(item[3:6])-1)<.001
 for key in ['jets','stops']:
  p,q=np.asarray(r[key])
  assert max(abs(p[:3]*[-1,1,1]-q[:3])) <1e-4
 for key in ['Nitrous braid','Carbon twill']:
  props=mats[key]['pbrMetallicRoughness']
  assert props['baseColorTexture']['index']!=props['metallicRoughnessTexture']['index']
 tab=mats['Registration']
 assert tab['emissiveTexture']==tab['pbrMetallicRoughness']['baseColorTexture']
 assert all(s>.1 for s in tab['emissiveFactor'])
 tris=0;pos=[]
 for j,mesh in enumerate(d['meshes']):
  for p in mesh['primitives']:
   ix=array(p['indices']).reshape(-1,3)
   v=array(p['attributes']['POSITION']);norm=array(p['attributes']['NORMAL'])
   assert np.all(np.isfinite(v)) and np.max(abs(np.linalg.norm(norm,axis=1)-1))<1e-4 and ix.max()<len(v)
   tris+=len(ix)
   pos.append(v+np.array(d['nodes'][j]['translation']))
   if not j:assert len(p['targets'])==3
 sizes=[Image.open(io.BytesIO(section(im['bufferView']))).size for im in d['images']]
 assert any(s==(expected,expected)for s in sizes)
 braid=sizes[d['textures'][mats['Nitrous braid']['pbrMetallicRoughness']['baseColorTexture']['index']]['source']]
 assert braid==((2048,2048)if expected==4096 else (768,768))
 return dict(path=path.name,sha256=hashlib.sha256(blob).hexdigest(),bytes=len(blob),triangles=tris,
    dimensionsM=np.ptp(np.vstack(pos),axis=0).round(6).tolist(),braid=braid,maxWidth=max(s[0]for s in sizes),
    neon=len(r['neon']),jets=r['jets'])
def switch():
 root=app/'dev/film06/boost'
 cam=M.read('boost06-camera.json')['film06-02277.jpg']
 x,y,w=json.loads((root/'views.json').read_text())['plate']['crop']
 # Sample the centre of the plate. No glow pipe, bumper or lights in this ROI.
 uv=np.meshgrid(np.linspace(-.136,.136,174),np.linspace(.573,.658,62))
 pts=np.c_[np.asarray(uv).reshape(2,-1).T,np.full(174*62,-1.522)]
 source=M.proj(pts,cam)
 def measure(variant):
  img=np.array(Image.open(root/('fx-web-'+variant+'.jpg')).convert('RGB'))
  xy=np.rint((source-[x,y])*img.shape[1]/w).astype(int)
  pix=img[xy[:,1],xy[:,0]].astype(float)
  intensity=pix@[.2126,.7152,.0722]
  return dict(median=round(float(np.median(intensity)),2),percentiles=np.percentile(intensity,[10,90]).round(2).tolist())
 raw={k:measure(k) for k in ('live-plate','boost2-plate','boost2-plate-off')}
 print(raw)
 assert raw['boost2-plate']['median']-raw['boost2-plate-off']['median']>45
 assert np.diff(raw['boost2-plate']['percentiles'])[0]>52
 return raw
if __name__=='__main__':
 results={name:check_glb(where/name,sz)for name,sz in [('Boost.glb',4096),('0.glb',1024)]}
 print(results)
 study=M.read('../docs/BoostMeasurement.json')
 assert all(q['live']['mean']>q['proposed']['mean']for q in [*study['sides'],study['tanks'],*study['wing'].values()])
 assert all(q['sensitivity']['better']==q['sensitivity']['count']for q in study['sides'])
 if '--repeat' in sys.argv:assert M.measure()==study
 if '--screens'in sys.argv:
  results['plateLumaEncoded']=switch()
  (app/'docs/BoostChecks.json').write_text(json.dumps(results,indent=1)+'\n')
