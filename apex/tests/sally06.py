"""Sally checks. Use --screens for the local browser comparison and --save to record."""
from pathlib import Path
import json,sys,struct,hashlib,os,io
import numpy as np
from PIL import Image
app=Path(__file__).resolve().parents[1]
where=Path(os.getenv('APEX_CHECK_DIR',app/'cars/revision06')).resolve()
os.chdir(app/'cars')
sys.path.insert(0,'src')
import sally_measure as M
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
 assert set(mats).issuperset({'Eyelid assembly','Gaze','Side markers','Pinstripe','Tail on deck','Tail at roof','Registration','Tail and brake','Headlamps'})
 assert d['meshes'][0]['extras']['targetNames']==['Focus','Smile','Blink']
 r=d['nodes'][0]['extras']['rig']
 assert not r['neon'] and len(r['stops'])==len(r['lamps'])==2 and not r['jets']
 for item in r['stops']+r['lamps']:
  assert abs(np.linalg.norm(item[3:6])-1)<.001
 assert r['lamps'][0][0]>.53 and r['lamps'][1][0]<-.53
 nodes={n['name']:n for n in d['nodes']}
 assert nodes['Deck']['mesh']!=nodes['Inlay']['mesh']
 assert len(r['gaze'])==5 and .031<r['gaze'][-1]<.065
 for key in ('RR','RL','FR','FL'):
  assert nodes[key]['translation']==nodes['Upright'+key]['translation']
 assert abs(nodes['FR']['translation'][2]-nodes['FL']['translation'][2])<1e-6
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
    travelM=r['gaze'][-1],jets=r['jets'],stops=r['stops'],lamps=r['lamps'])
def clearances(high):
 """Bound the axial gap at every upright, regardless of wheel rotation.
 Compare the web's rear with the front of ALL the calliper assembly, incl.
 its fixing hardware, at common radii. The tilt of the car is irrelevant
 because suspension and steering act on both relative to the same pivot.
 """
 from details import create
 from cage import use
 b=create(5,high)
 use(b)
 result=[]
 for w in [1,2,3,4]:
  p=b.hubs[w]
  assert np.allclose(b.pivots['Upright'+('RR','FR','RL','FL')[w-1]],p)
  def rel(q):
   d=q-p
   return np.c_[np.linalg.norm(d[:,1:],axis=1),np.sign(p[0])*d[:,0]]
  arm=np.vstack([rel(q)for m,j,q,*_ in b.geo if j==w+6])
  # Take the furthest outward protrusion and any web triangles reaching
  # into the caliper's annular swept band. Include adjacent stations too.
  web=np.vstack([rel(q)[f]for m,j,q,n,uv,f in b.geo if j==w and m=='Forged'])
  rmin=arm[:,0].min();rmax=arm[:,0].max()
  mask=(web[:,:,0].max(1)>=rmin-.001)&(web[:,:,0].min(1)<=rmax+.003)
  low=web[mask,:,1].min()
  highpoint=arm[:,1].max()
  result.append(round(float((low-highpoint)*1000),2))
 return result
def features(path):
 blob=path.read_bytes()
 m=struct.unpack('<I',blob[12:16])[0]
 g=json.loads(blob[20:20+m])
 b=memoryview(blob)[28+m:]
 def data(k):
  view=g['accessors'][k]
  block=g['bufferViews'][view['bufferView']];st=block.get('byteOffset',0)
  assert view['componentType']==5126
  return np.frombuffer(b[st:st+block['byteLength']],'<f4').reshape(view['count'],-1)
 ns={v['name']:v for v in g['nodes']}
 def material(node,title):
  prim=next(p for p in g['meshes'][ns[node]['mesh']]['primitives'] if g['materials'][p['material']]['name']==title)
  q=prim['attributes']
  v=(data(q['POSITION'])+ns[node]['translation'])*[-1,1,-1]
  return v,data(q['TEXCOORD_0'])
 V=material('Shell','Side markers')[0]
 results={}
 obs=M.read('sally06.json')
 for k,row in M.read('sally06-camera.json').items():
  item=obs[k]
  sign=1 if k=='hero'else -1
  def camera(v):return M.project(v,row['camera'])-item['offset']
  record={}
  if 'wheel'in item:
   # The outboard boundary at the tyre bead is present on both versions.
   v,t=material('FL'if sign==1 else'FR','Moulded sidewall')
   band=v[t[:,1]>.999]
   projected=camera(band)
   xy=np.ptp(projected,axis=0)
   centre=.5*(projected.min(0)+projected.max(0))
   target=np.array(item['wheel'])
   record['wheel']=dict(measuredPx=[*centre.round(3),*xy.round(3)],targetPx=target.tolist(),centreErrorPx=round(float(np.linalg.norm(centre-target[:2])),2),widthErrorPx=round(float(xy[0]-target[2]),2),heightErrorPx=round(float(xy[1]-target[3]),2))
  if 'marker'in item:
   projected=camera(V[(V[:,2]>1.3)&(V[:,0]*sign>0.)])
   box=np.vstack((projected.min(0),projected.max(0)))
   q=np.array(item['marker'])
   keybox=np.vstack((q.min(0),q.max(0)))
   record['marker']=dict(measuredPx=box.round(2).tolist(),targetPx=keybox.tolist(),boxMAEPx=round(float(abs(box-keybox).mean()),2))
  if record:results[k]=record
 return dict(frontAxleSkewMM=round(abs(ns['FL']['translation'][2]-ns['FR']['translation'][2])*1000,3),views=results)
def shots(report):
 root=app/'dev/film06/sally'
 images=[]
 def pair(k,fx,w):
  a,b=[root/(fx+tag+'-'+k+'.jpg')for tag in ('live','yli')]
  for i in (a,b):
   with Image.open(i)as im:assert im.size==(w,round(.6*w)),im.size
  if a.read_bytes()==b.read_bytes():
   assert k=='badge' and not fx,(a,b)  # unchanged Carrera insert
   report['identical']=[k]
  images.append(k)
 for k in json.loads((root/'views.json').read_text()):pair(k,'',1420)
 for k in 'hero-day station-day hero-off neon calm-brake grin-off smile-jet rear-brake rear-off louvred-brake lens-off optic bulb-day amber-off amber firefly-day firefly hub-day forged-day discbrake-day pass-day exit-brake tail-day eyes-jet talk-smile smile-focus wind-blink wind-day louvred-open louvred-half louvred-day doorkey-day handle-day profile-day'.split():pair(k,'fx-web-',810)
 assert len(images)==141
 print(len(images),'pairs checked')
 for key in ['amber-off','amber','louvred-open','louvred-day','wind-day','wind-blink','handle-day','station-day','hero-day']:
  a=np.array(Image.open(root/f'fx-web-yli-{key}.jpg').convert('RGB'),float)
  assert a.std()>7
  report[key]=dict(meanRGB=a.mean((0,1)).round(1).tolist(),warmPixels=int(((a[:,:,0]>161)&(a[:,:,1]>58)&(a[:,:,2]<97)).sum()))
 assert report['amber']['warmPixels']>1000+report['amber-off']['warmPixels']
 assert report['wind-day']!=report['wind-blink']
 assert report['louvred-open']!=report['louvred-day']
if __name__=='__main__':
 dest=app/'docs/SallyMeasurement.json'
 if '--screens'in sys.argv:
  rec=json.loads(dest.read_text())
  rec['stage']={}
  shots(rec['stage'])
 else:
  hi=where/'Sally.glb';lo=where/'5.glb'
  rec={'master':check_glb(hi,4096),'race':check_glb(lo,1024)}
  for key,high in [('race',False),('master',True)]:
   rec[key]['calliperGapMM']=clearances(high)
   assert min(rec[key]['calliperGapMM'])>5
  rec['original']=features(Path('output/Sally.glb'))
  rec['candidate']=features(hi)
  assert rec['candidate']['frontAxleSkewMM']<.01
  for k in rec['original']['views']:
   print(k)
   for m in ['original','candidate']:
    q=rec[m]['views'][k]
    print(m,q.get('wheel',{}).get('heightErrorPx'),q['marker']['boxMAEPx'])
 if '--save'in sys.argv:dest.write_text(json.dumps(rec,indent=1)+'\n')
