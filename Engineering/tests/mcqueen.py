"""Lightning McQueen checks. Use --screens for the local browser comparison and --save to record."""
from pathlib import Path
import json,sys,struct,hashlib,os,io
import numpy as np
from PIL import Image
app=Path(__file__).resolve().parents[1]
where=Path(os.getenv('APEX_CHECK_DIR',app/'cars/revision06')).resolve()
os.chdir(app/'cars')
sys.path.insert(0,'src')
import mcqueen_measure as M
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
 assert set(mats).issuperset({'Eyelid assembly','Gaze','Rear foil Plain','Rear foil 95','Bumper ribbon','Trunk swash','Head foil 95','Head foil Plain','Moulded sidewall'})
 assert d['meshes'][0]['extras']['targetNames']==['Focus','Smile','Blink']
 r=d['nodes'][0]['extras']['rig']
 assert not any(r[k]for k in ('lamps','neon','stops','jets'))
 assert len(r['gaze'])==5 and .05<r['gaze'][4]<.08
 assert all('emissiveTexture' not in v for v in mats.values())
 # Check the wheel face and all four non-spinning calipers from the GLB.
 # Axial separation is independent of wheel rotation. The brake disc, its
 # backing plate and the inner barrel do not belong to the pressed centre.
 tex=mats['Metal and rubber']['pbrMetallicRoughness']['baseColorTexture']['index']
 texel=d['images'][d['textures'][tex]['source']]['bufferView']
 colors=np.array(Image.open(io.BytesIO(section(texel))).convert('RGB'))[0]
 def part(i,tint=None):
  result=[]
  for p in d['meshes'][i]['primitives']:
   if d['materials'][p['material']]['name']!='Metal and rubber':continue
   v=array(p['attributes']['POSITION'])
   if tint:
    q=array(p['attributes']['TEXCOORD_0'])[:,0]
    rgb=colors[(q*len(colors)).astype(int).clip(0,len(colors)-1)]
    v=v[(rgb==list(bytes.fromhex(tint))).all(axis=1)]
   if len(v):result.append(v)
  return np.vstack(result)
 gaps=[]
 for j in range(1,5):
  tyre=d['nodes'][j];upright=d['nodes'][j+4]
  assert upright['name']=='Upright'+tyre['name']
  assert np.allclose(upright['translation'],tyre['translation'])
  s=np.sign(tyre['translation'][0])
  cal=part(j+4)
  rim=part(j,'ba170e')
  radial=np.linalg.norm(rim[:,1:],axis=1)
  # Exclude the cylindrical bead outside the calliper's radial envelope.
  limit=np.linalg.norm(cal[:,1:],axis=1).max()
  face=rim[radial<limit+.002]
  assert len(face)>500 and limit<.26
  gap=(face[:,0]*s).min()-(cal[:,0]*s).max()
  assert gap>.006,(j,gap)
  gaps.append(round(float(gap)*1000.,3))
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
    caliperToWheelFaceMM=gaps,eyeTravelM=r['gaze'][4])

def scoring(obs,views,before,after):
 result={}
 for key,ob in obs.items():
  c=views[key]['camera']
  row={}
  for kind,v in before.items():
   mark=ob.get(kind,[])
   if not mark:continue
   target=np.array(mark)+ob['offset']
   def stats(values,lens):
    if key=='graphic' and kind in ['links','lamps']:values=values[1:]
    d=M.project(values,lens)-target
    return {'meanPx':round(np.linalg.norm(d,axis=1).mean(),3),'errorPx':d.round(2).tolist()}
   p=stats(v,c);q=stats(after[kind],c)
   # Probe framing without fitting to either the old or the revised details.
   count=0
   for aa in [-.5,.5]:
    for bb in [-.24,.24]:
     for rr in [-.46,.46]:
      for scale in [.984,1.016]:
       for u in [-4,4]:
        for y in [-4,4]:
         lens=np.array(c)+np.array([aa,bb,rr,0.,0.,u,y])
         lens[4]*=scale
         count+=int(stats(after[kind],lens)['meanPx']<stats(v,lens)['meanPx'])
   row[kind]=dict(before=p,after=q,improvedViews=count,probes=64)
  if row:result[key]=row
 return result

def main():
 from mcqueen_landmarks import points
 obs=M.read('mcqueen06.json')
 c=M.read('mcqueen06-camera.json')
 for key,v in M.cameras(obs).items():
  assert np.allclose(v['camera'],c[key]['camera'],rtol=.00001)
 before=M.read('mcqueen06-before.json')
 build=[check_glb(where/filename,size)for filename,size in [('Lightning McQueen.glb',4096),('4.glb',1024)]]
 print(build,flush=True)
 after=points()
 stats=scoring(obs,c,before,after)
 count=0
 for key,row in stats.items():
  for name,q in row.items():
   print(key,name,q['before']['meanPx'],q['after']['meanPx'],q['improvedViews'])
   count+=len(q['after']['errorPx'])
   if key in ('straight','opening','bank','pass','stage'):assert q['after']['meanPx']<q['before']['meanPx']
 summary={}
 for key,row in stats.items():
  v={}
  for tag in ['before','after']:
   q=np.concatenate([pair[tag]['errorPx'] for pair in row.values()])
   norm=lambda p:round(float(np.linalg.norm(p,axis=1).mean()),3)
   v[tag]=dict(meanPx=norm(q),biasPx=q.mean(0).round(2).tolist(),centredPx=norm(q-q.mean(0)))
  summary[key]=dict(**v,points=len(q))
  print(key,len(q),v['before']['meanPx'],v['after']['meanPx'])
 result=dict(candidates=build,camera=c,observations=count,after=after,groups=stats,summary=summary)
 if '--save'in sys.argv:(app/'docs/McQueenMeasurement.json').write_text(json.dumps(result,indent=1,allow_nan=False)+'\n')
 if '--screens'in sys.argv:
  import PIL.ImageChops
  base=app/'dev/film06/mcqueen'
  for key,view in json.loads((base/'views.json').read_text()).items():
   if 'photo'in view:
    w,h=Image.open(base.parent/'library'/view['photo']).size
    a,b,d=view['crop']
    assert min(a,b)>=0 and a+d<=w and b+round(d*.6)<=h,(key,w,h,view)
  for group,names,width in [('',"nose front left port rear right wide starboard roof high base rim hub sidewall gas mast neck shield pipes rearpipe side badges bonnet visor bay arc wingtip white oiland hoodpin chase tail row cap swash ribbon number start foil stays porthole print yellow tank corner turn flash speck vents straps name outer bend low lower teeth hed upper mouth catch pins conf stud vent left95 front95 wing returning mark fenders silver haul tread rimcut letter glare smallsmile entry script inside glance screen run stride pass lap sidefill slant filler",1420),('fx-web-',"chase-day start-day turn-jet bend-day teeth-jet conf-brake returning-brake stud-day foil-day yellow-day neck-day gas-day shield-day bay-day arc-day hub-day rear-brake mouth-jet sidewall-jet haul-brake tread-day entry-jet glance-day teeth-day run-day sidefill-day",810)]:
   for k in names.split():
    a,b=[Image.open(base/(group+v+'-'+k+'.jpg'))for v in ('live','mc')]
    assert a.size==b.size==(width,round(width*.6))
    # Isolated pin hardware and this local part of the bonnet were left
    # unchanged. All other cameras intersect at least one revised feature.
    changed=PIL.ImageChops.difference(a,b).getbbox() is not None
    assert changed!=(k=='hoodpin'),k
   print('Frames paired',group,len(names.split()))
  for k in 'chase-day turn-jet stud-day teeth-day run-day sidefill-day'.split():
   a,b=[Image.open(base/('fx-'+tag+'-mc-'+k+'.jpg'))for tag in ('web','fast')]
   assert a.size==b.size and PIL.ImageChops.difference(a,b).getbbox(),k
if __name__=='__main__':main()
