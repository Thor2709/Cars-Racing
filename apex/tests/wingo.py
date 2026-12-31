"""Wingo checks. Use --screens for the local browser comparison and --save to record."""
from pathlib import Path
import json,sys,struct,hashlib,os,io
import numpy as np
from PIL import Image
app=Path(__file__).resolve().parents[1]
where=Path(os.getenv('APEX_CHECK_DIR',app/'cars/revision06')).resolve()
os.chdir(app/'cars')
sys.path.insert(0,'src')
import wingo_measure as M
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
 assert set(mats).issuperset({'Eyelid assembly','Gaze','Accent LEDs','Registration','Tail and brake','Headlamps'})
 assert d['meshes'][0]['extras']['targetNames']==['Focus','Smile','Blink']
 r=d['nodes'][0]['extras']['rig']
 assert len(r['neon'])==9 and len(r['stops'])==len(r['lamps'])==2 and len(r['jets'])==1
 assert 6+3+sum(1 for x,*_ in r['neon'] if x>=.045)<=14
 for item in r['stops']+r['lamps']+r['jets']:
  assert abs(np.linalg.norm(item[3:6])-1)<.001
 assert r['lamps'][0][0]>.53 and r['lamps'][1][0]<-.53
 assert .285<r['jets'][0][1]<.359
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
 gaze=sizes[d['textures'][mats['Gaze']['pbrMetallicRoughness']['baseColorTexture']['index']]['source']]
 assert gaze==((4096,2048)if expected==4096 else (1536,768))
 return dict(path=path.name,sha256=hashlib.sha256(blob).hexdigest(),bytes=len(blob),triangles=tris,
    dimensionsM=np.ptp(np.vstack(pos),axis=0).round(6).tolist(),gaze=gaze,maxWidth=max(s[0]for s in sizes),
    neon=len(r['neon']),jets=r['jets'],stops=r['stops'],lamps=r['lamps'])
def clearances(hi):
 from form import Surface,Build
 from sculpt import sculpt
 from wingo import beams
 import wingo_layout as W
 b=Build(2,hi,sculpt(2,4096 if hi else 1024))
 _,_,v,_,_,f=b.part(0)
 glass=Surface(v,f,2,1,box=(-.88,.58,1.76,.34),step=.001,sigma=.28,hole=0)
 face=b.surface(2,1)
 beams(b)
 data={'lenses':{},'supports':[]}
 for m in ['Silvered edge','Gunmetal','Dipped','Optical black','Projector','Halo']:
  if m=='Gunmetal'and not hi:continue  # the retaining wire is master-only
  v=np.vstack([q[2]for q in b.geo if q[0]==m])
  g=glass(*v.T[:2])[:,2]-v[:,2]
  h=v[:,2]-face(*v.T[:2])[:,2]
  assert np.all(glass.sample(*v.T[:2],True)) and g.min()>.004 and h.min()>.005
  data['lenses'][m]=dict(samples=len(g),minGlassZmm=round(g.min()*1000,3),minBucketZmm=round(h.min()*1000,3))
 _,_,v,_,_,f=b.prime
 x,y,z=v[f].mean(1).T
 for s in [-1,1]:
  outer,inner=[Surface(v,f,0,d,selection=(x*s>.34)&(y>1.21)&(z< -1.33),step=.0014,hole=0)for d in [s,-s]]
  for k in range(5):
   t=np.linspace(0,np.pi,65)
   p=W.sheet(k,s*np.ones_like(t),.5-.5*np.cos(t))
   shell=np.array([p[:,0],p[:,1]+.029*np.sin(t)*(1.34-.88*(.5-.5*np.cos(t)))*(.988-.052*k),p[:,2]]).T
   p=np.r_[p,shell,2*p-shell]
   q=p[:,1:].T
   a=(outer(*q)[:,0]-p[:,0])*s
   h=(p[:,0]-inner(*q)[:,0])*s
   assert np.all(inner.sample(*q,True)) and np.all(outer.sample(*q,True))
   assert min(a.min(),h.min())>.003
   data['supports'].append(dict(side=s,blade=k+1,samples=len(p),insideMm=round(h.min()*1000,3),outsideMm=round(a.min()*1000,3)))
 return data
def screen():
 folder=app/'dev/film06/wingo'
 cam=M.read('wingo06-camera.json')['rear']['camera']
 shot=json.loads((folder/'views.json').read_text())['plate']
 x,y,w=shot['crop']
 u,v=np.meshgrid(np.linspace(-.187,.096,154),np.linspace(.473,.587,88))
 xy=M.proj(np.c_[u.ravel(),v.ravel(),np.full(u.size,-1.837)],cam)
 def sample(k):
  rgb=np.array(Image.open(folder/('fx-web-wc-plate'+k+'.jpg')).convert('RGB'))
  q=np.rint((xy-[x,y])*len(rgb[0])/w).astype(int)
  pix=rgb[q[:,1],q[:,0]].astype(float)
  return np.percentile(pix@[.2126,.7152,.0722],[10,50,90]).round(2).tolist()
 result={'plateOn':sample(''),'plateOff':sample('-off')}
 assert result['plateOn'][1]-result['plateOff'][1]>32
 assert np.ptp(result['plateOn'])>46
 for name in ['head','rearbank','press','span']:
  imgs=[np.array(Image.open(folder/('fx-'+tag+'-wc-'+name+'.jpg')).convert('RGB')).astype(float)for tag in ['web','fast']]
  a,b=imgs
  assert a.shape==b.shape and np.ptp(a)>100 and np.ptp(b)>100
  def lit(p):
   r,g,b=p.transpose(2,0,1)
   if name=='rearbank':return (r>186)&(g>69)&(r>1.35*b)
   if name=='head':return p.min(2)>225
   return (g>104)&(g>1.4*r)&(g>1.27*b)
  n,m=int(lit(a).sum()),int(lit(b).sum())
  assert min(n,m)>50
  result[name]=dict(masterPixels=n,racePixels=m,coverage=round(m/n,4),meanAbsRGB=round(float(abs(a-b).mean()),4))
 return result
if __name__=='__main__':
 results={name:check_glb(where/name,sz)for name,sz in [('Wingo.glb',4096),('2.glb',1024)]}
 study=M.read('../docs/WingoMeasurement.json')
 assert M.evaluate()==study['views']
 assert all(e['meanPx'][0]>e['meanPx'][1] for e in study['views'].values() if e['meanPx'][0] is not None)
 for key in ['front left','front right','quarter right','near rear','far rear']:
  assert study['jitter'][key]['improve']==study['jitter'][key]['n']
 results['masterGeometry']=clearances(True)
 results['raceGeometry']=clearances(False)
 print([(k,v['triangles'])for k,v in results.items()if 'triangles'in v])
 if '--screens'in sys.argv:
  results['screens']=screen()
  print(results['screens'])
 if '--save'in sys.argv:
  (app/'docs/WingoChecks.json').write_text(json.dumps(results,indent=1)+'\n')
