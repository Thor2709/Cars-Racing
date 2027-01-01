"""Snot Rod checks. Use --screens for the local browser comparison and --save to record."""
from pathlib import Path
import json,sys,struct,hashlib,os,io
import numpy as np
from PIL import Image
app=Path(__file__).resolve().parents[1]
where=Path(os.getenv('APEX_CHECK_DIR',app/'cars/revision06')).resolve()
os.chdir(app/'cars')
sys.path.insert(0,'src')
import snot_measure as M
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
 assert set(mats).issuperset({'Eyelid assembly','Gaze','Intake spindle','Butterfly lacquer','Registration','Tail and brake','Headlamps'})
 assert d['meshes'][0]['extras']['targetNames']==['Focus','Smile','Blink']
 r=d['nodes'][0]['extras']['rig']
 assert not r['neon'] and len(r['stops'])==2 and len(r['lamps'])==4 and len(r['jets'])==8
 for item in r['stops']+r['lamps']+r['jets']:
  assert abs(np.linalg.norm(item[3:6])-1.)<.00001
 for name in ['Butterflies','Blower pulley']:
  p=next(q for q in d['nodes'] if q['name']==name)
  assert p['translation'][1]>.94 and 'mesh'in p
  if name=='Butterflies':
   assert np.allclose(p['translation'],M.aligned([[0.,1.493,1.983]])[0]*[-1,1,-1])
   parts={d['materials'][x['material']]['name']for x in d['meshes'][p['mesh']]['primitives']}
   assert {'Butterfly lacquer','Intake spindle','Metal and rubber'}.issubset(parts)
 from injector import port
 for i,item in enumerate(r['jets']):
  c,a,cut,radius=port(i%4,-1 if i<4 else 1)
  v=M.aligned([c-.004*a])[0]*[-1,1,-1]
  assert np.linalg.norm(v-item[:3])<.000002
  assert item[4]>.65 and item[5]>0 and item[0]*item[3]>.3
  assert abs(item[6]-.904*radius)<1e-6
  assert abs(item[7]-(2.81+.046*(3-i%4)))<1e-6
 tab=mats['Butterfly lacquer']
 assert tab['emissiveTexture']==tab['pbrMetallicRoughness']['baseColorTexture']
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
 gaze=sizes[d['textures'][mats['Gaze']['pbrMetallicRoughness']['baseColorTexture']['index']]['source']]
 assert gaze==((4096,2048)if expected==4096 else (1536,768))
 return dict(path=path.name,sha256=hashlib.sha256(blob).hexdigest(),bytes=len(blob),triangles=tris,
    dimensionsM=np.ptp(np.vstack(pos),axis=0).round(6).tolist(),gaze=gaze,maxWidth=max(s[0]for s in sizes),
    neon=len(r['neon']),jets=r['jets'],stops=r['stops'],lamps=r['lamps'])
def screen():
 folder=app/'dev/film06/snot'
 def fetch(key,label):
  if label=='source':
   info=json.loads((folder/'views.json').read_text())[key.split('-')[0]]
   x,y,w=info['crop']
   f=folder.parent/'library'/info['photo']
   with Image.open(f) as im:
    return np.array(im.crop((x,y,x+w,y+round(w*.6))).resize((810,486),Image.Resampling.LANCZOS)).astype(float)
  return np.array(Image.open(folder/('fx-'+label+'-'+key+'.jpg')).convert('RGB')).astype(float)
 def mask(key,p):
  r,g,b=p.transpose(2,0,1)
  y,x=np.indices(r.shape)
  if key in ['intake','intake-part']:
   return (r>72)&(r>1.66*g)&(r>1.64*b)&(x<450)&(x>80)&(y>78)&(y<345)
  if key=='press':return (r>220)&(g>186)&(y>216)&(y<397)&(x>154)&(x<561)
  if key=='stance-lift':return (r>177)&(g>116)&(x>381)&(x<545)&(y>245)&(y<354)
  if key=='burst-jet':return (r>209)&(g>117)&(x>388)&(x<729)&(y>27)&(y<419)
  return (r>186)&(g>111)&(x>282)&(y<346)&(y>93)
 labels=['source','web-live','web-sd','fast-sd']
 out={}
 for key in ['intake-part','fire-lift','header-lift-1.27','burst-jet','stance-lift','press']:
  scene=[fetch(key,tag)for tag in labels]
  assert all(img.shape==(486,810,3) for img in scene)
  m=[mask(key,p)for p in scene]
  size=[int(q.sum())for q in m]
  assert min(size[2:])>12
  rgb=np.abs(scene[2]-scene[3]).mean()
  def overlap(q):
   return round(float((q&m[0]).sum()/np.maximum(1,(q|m[0]).sum())),4)
  sample=dict(pixels=dict(zip(labels,size)),overlapWithSource=[overlap(q)for q in m[1:]],
    raceRatio=round(size[3]/size[2],4),meanAbsRGB=round(float(rgb),4))
  if key=='burst-jet':
   sample['brightHeight90Pct']=[round(float(np.ptp(np.percentile(np.where(v)[0],[5,95]))),1)for v in m]
  if key=='intake-part':
   # Darkening or brightening is distinct from matching the source chromaticity.
   mean=[p[m[0]].mean(0) for p in scene]
   sample['rgbAtSourceMask']=[e.round(1).tolist()for e in mean]
   sample['rgbError']=[round(float(np.linalg.norm(e-mean[0])),2)for e in mean[1:]]
  assert .96<sample['raceRatio']<1.05
  if key in ('intake-part','fire-lift','header-lift-1.27','burst-jet'):
   before,after,fast=sample['overlapWithSource']
   assert min(after,fast)>before+.1
  out[key]=sample
 return out
def evaluation():
 views=M.measurement()
 for k in ['mouth of scoop','fire','fire first cut','sweep','sweep first cut','blast']:
  a,b=views[k]['meanPx']
  assert a>b
 assert np.allclose(views['run']['meanPx'],[13.46,21.74],atol=.03)
 sweep=M.throttle_sweep();assert sweep['radialMinMm']>3 and sweep['rearMinMm']>14 and sweep['inverseErrorMm']<.001
 near=M.collector_gaps();assert min(near)>1.
 return dict(views=views,clearance=sweep,firstStraightMm=near,uncertainty=M.uncertainty())
if __name__=='__main__':
 results={name:check_glb(where/name,sz)for name,sz in [('Snot Rod.glb',4096),('3.glb',1024)]}
 print([(k,v['triangles'])for k,v in results.items()])
 data=evaluation()
 if '--screens'in sys.argv:
  results['screens']=screen()
  print(results['screens'])
 if '--save'in sys.argv:
  (app/'docs/SnotMeasurement.json').write_text(json.dumps(data,indent=1)+'\n')
  (app/'docs/SnotChecks.json').write_text(json.dumps(results,indent=1)+'\n')
 else:assert data==M.read('../docs/SnotMeasurement.json')
