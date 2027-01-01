"""Check both #43 exports, the projected graphic placement and the fender patches."""
from pathlib import Path
import json,sys,struct,hashlib,os,io
import numpy as np
from PIL import Image
app=Path(__file__).resolve().parents[1]
where=Path(os.getenv('APEX_CHECK_DIR',app/'cars/revision06')).resolve()
os.chdir(app/'cars')
sys.path.insert(0,'src')
import king_markings as M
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
 assert set(mats).issuperset({'Eyelid assembly','Gaze','Dinoco hood','Dinoco lettering','Race number','Nose forty-three','Rear forty-three','Moulded sidewall','Fender sponsors L','Fender sponsors R','Contingencies L','Contingencies R'})
 assert d['meshes'][0]['extras']['targetNames']==['Focus','Smile','Blink']
 r=d['nodes'][0]['extras']['rig']
 assert not any(r[k]for k in ('neon','stops','lamps','jets','markers'))
 assert np.max(np.abs(np.array(r['gaze'])-[-.016,1.045,2.25,1.125]))<.0001
 assert [node['name'] for node in d['nodes']]==['Shell','RR','FR','RL','FL','UprightRR','UprightFR','UprightRL','UprightFL']
 from form import Surface
 paint=next(p for p in d['meshes'][0]['primitives'] if mats['Pearl base and lacquer']==d['materials'][p['material']])
 shell=array(paint['attributes']['POSITION'])*[-1,1,-1]
 faces=array(paint['indices']).reshape(-1,3)
 proj={}
 patches={}
 gaps={}
 for prim in d['meshes'][0]['primitives']:
  name=d['materials'][prim['material']]['name']
  if not name.startswith(('Fender sponsors','Contingencies')):continue
  ix=array(prim['indices']).reshape(-1,3)
  v=array(prim['attributes']['POSITION'])
  uv=array(prim['attributes']['TEXCOORD_0']).astype(float)
  a,b,c=uv[ix].transpose(1,0,2)
  e=b-a;f=c-a
  signed=e[:,0]*f[:,1]-e[:,1]*f[:,0]
  # All triangles share one winding, tile the unit square exactly and sit
  # on the intended fender, clear of the underside and wheel opening.
  assert np.all(signed>0)or np.all(signed<0)
  area=abs(signed.sum())*.5
  assert abs(area-1.)<1e-6,(name,area)
  assert np.all((uv>=-1e-6)&(uv<=1.+1e-6))
  assert (v[:,0]*(1 if name.endswith('R')else -1)).min()>.70
  assert v[:,2].max()<-.69 and v[:,1].min()>.49
  patches[name]=round(float(area),8)
  side=-1 if name.endswith('R') else 1
  if side not in proj:proj[side]=Surface(shell,faces,0,side,box=[.46,.59,.56,1.17],step=.0014,sigma=0.,hole=0.)
  xyz=v*[-1,1,-1]
  delta=(xyz[:,0]-proj[side].sample(xyz[:,1],xyz[:,2]))*side
  # Measure at a different grid pitch from the export to detect clipping.
  gaps[name]=[round(float(k)*1000,4)for k in (delta.min(),np.median(delta),delta.max())]
  assert delta.min()>0,(name,gaps[name])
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
 assert any(s==(expected,expected//2)for s in sizes)
 gaze=sizes[d['textures'][mats['Gaze']['pbrMetallicRoughness']['baseColorTexture']['index']]['source']]
 assert gaze==((4096,2048)if expected==4096 else (1536,768))
 return dict(path=path.name,sha256=hashlib.sha256(blob).hexdigest(),bytes=len(blob),triangles=tris,
    dimensionsM=np.ptp(np.vstack(pos),axis=0).round(6).tolist(),gaze=gaze,maxWidth=max(s[0]for s in sizes),
    patches=patches,gapsMM=gaps,neon=len(r['neon']),jets=r['jets'],stops=r['stops'],lamps=r['lamps'])

def run():
 master=where/'The King.glb';race=where/'7.glb'
 report=dict(master=check_glb(master,4096),race=check_glb(race,1024))
 assert report['master']['triangles']>report['race']['triangles']
 assert report['master']['bytes']>report['race']['bytes']
 current=M.score(Path('output/The King.glb'),master)
 report.update(current)
 report['raceScores']=M.score(Path('output/The King.glb'),race)['scores']
 cams=M.read('king06-camera.json')
 assert len(cams)==14 and len(current['views'])==45
 report['cameraSupport']={k:dict(median=round(o['median'],3),count=len(o['errors']))for k,o in cams.items()}
 better=sum(s['nearer']for s in current['scores'])
 assert better>=39
 print('Marks closer to reference',better,len(current['views']))
 print('Door',current['scores'][2:4])
 print(report['master'])
 if '--save'in sys.argv:
  (app/'docs/KingMeasurement.json').write_text(json.dumps(report,indent=1)+'\n')
if __name__=='__main__':run()
