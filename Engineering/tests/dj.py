"""DJ geometry, raw glTF and independent source-space reprojection tests.
Run python tests/dj.py [folder] from apex/. Geometry samples in metres.
"""
from pathlib import Path
import json,sys,struct,hashlib,os,io
import numpy as np
from PIL import Image
app=Path(__file__).resolve().parents[1]
where=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else app/'cars/revision06'
os.chdir(app/'cars')
sys.path.insert(0,'src')
import dj_measure as M
from form import Build,Surface
from sculpt import sculpt
import dj,acoustics
def inspect(hi):
 b=Build(1,hi,sculpt(1,4096 if hi else 1024))
 # The bay has the same projection and the same seal mesh as the export.
 dj.bay(b)
 def items(s):return [p for p in b.geo if p[0]==s]
 glass=items('Printed glass')[0]
 seal=items('Carbon')
 back=next(p for p in seal if len(p[2])==len(b.part(5)[2]))
 def mapped(g):
  _,_,v,_,_,f=g
  return M.aligned(v),f
 def surface(piece,d,s):
  verts,f=mapped(piece)
  return Surface(verts,f,d,s,step=.00125,hole=0,sigma=0)
 # Use the actual vertices of the two colours of light pipes on both
 # quarter panels. Check in the deformed rest shape, after shell matching.
 def cloud(keys):
  return M.aligned(np.vstack([g[2]for name in keys for g in items(name)]))
 side=cloud(['Cone lamp','Neon purple'])
 gaps=[]
 for s in [-1,1]:
  p=side[side[:,0]*s>.40]
  cover=surface(glass,0,s)
  ok=cover.sample(*p[:,1:].T,True)
  dx=s*(cover.sample(*p[:,1:].T)-p[:,0])
  gaps.append(dict(side=s,counts=len(p),inside=int(sum(ok)),minGapMm=round(float(min(dx[ok]))*1000,4)))
  assert np.all(ok) and min(dx)>.001, gaps[-1]
 # Pale light pipes sit behind the clear hatch and in front of the
 # acoustic carpet. The original material remains alpha blended.
 p=cloud(['Frosted dome','Rear violet','Rib','Copper band','Spectrum','Acoustic green','Rear trace','Mesh grille'])
 cover=surface(b.part(5),2,-1)
 backing=surface(back,2,-1)
 def depths(layer,mesh):
  ok=layer.sample(*p[:,:2].T,True)
  out=layer.sample(*p[:,:2].T)
  # Subpixel slivers at the frame edge can be missed by the raster.
  # For those samples, test local triangle membership in double precision.
  v,f=mapped(mesh)
  a,b,c=v[f].transpose(1,0,2)
  q=b-a;r=c-a;det=q[:,0]*r[:,1]-r[:,0]*q[:,1]
  safe=abs(det)>1e-12
  for k in np.where(~ok)[0]:
   u,w=(p[k]-a)[:,:2].T
   alpha=(u*r[:,1]-w*r[:,0])/np.where(safe,det,1.)
   beta=(w*q[:,0]-u*q[:,1])/np.where(safe,det,1.)
   legal=safe&(alpha>=-1.e-6)&(beta>=-1.e-6)&(alpha+beta<=1.000001)
   if legal.any():
    out[k]=np.min((a[:,2]+alpha*q[:,2]+beta*r[:,2])[legal]);ok[k]=True
  return ok,out
 k,glassZ=depths(cover,b.part(5));m,backZ=depths(backing,back)
 ok=k&m;dz=p[:,2]-glassZ;dz2=backZ-p[:,2]
 hatch=dict(counts=len(p),inside=int(sum(ok)),backingMm=round(float(min(dz2[ok]))*1000,4),paneMm=round(float(min(dz[ok]))*1000,4))
 print('gaps',gaps,hatch,flush=True)
 # The accordion and the rack are intentionally inset into the panel.
 # Check separately that its visible speaker lenses clear both surfaces.
 lenses=cloud(['Frosted dome','Rear violet'])
 clearance=backing.sample(*lenses[:,:2].T)-lenses[:,2]
 hatch['speakerBackingMm']=round(float(min(clearance))*1000,4)
 hatch['unresolved']=np.round(p[~ok],5).tolist()
 assert hatch['paneMm']>0 and min(clearance)>0,hatch
 # Each speaker owns rubber, paper and an inner dustcap on the bass channel.
 count=len(b.voice)//3
 assert count==21 and len(b.voice)==3*count and len(items('Frosted dome'))==13
 assert np.allclose(acoustics.contour_path()[0],acoustics.contour_path()[-1])
 return dict(side=gaps,hatch=hatch,drivers=count,animatedSections=len(b.voice),contourSamples=len(acoustics.contour_path())-1)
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
 mat={v['name']for v in d['materials']}
 assert mat.issuperset({'Printed glass','Cabinet lights','Accent LEDs','Acoustic trim','Equalizer','Cone stock','Mesh grille'})
 assert d['meshes'][0]['extras']['targetNames']==['Focus','Smile','Bass','Blink']
 r=d['nodes'][0]['extras']['rig']
 assert len(r['neon'])==17 and len(r['stops'])==len(r['lamps'])==len(r['jets'])==2
 assert len([p for p in r['neon']if p[0]>.045])+5<=14
 tris=0;voice=0;pos=[]
 for j,mesh in enumerate(d['meshes']):
  for p in mesh['primitives']:
   ix=array(p['indices']).reshape(-1,3)
   v=array(p['attributes']['POSITION']);norm=array(p['attributes']['NORMAL'])
   assert np.all(np.isfinite(v)) and np.max(abs(np.linalg.norm(norm,axis=1)-1))<1e-4 and ix.max()<len(v)
   tris+=len(ix)
   pos.append(v+np.array(d['nodes'][j]['translation']))
   if not j:
    data0=d['accessors'][p['targets'][2]['POSITION']]
    if 'sparse'in data0:
     assert data0['count']==len(v)
     voice+=data0['sparse']['count']
 assert voice>1000
 sizes=[Image.open(io.BytesIO(section(im['bufferView']))).size for im in d['images']]
 assert any(s==(expected,expected)for s in sizes)
 return dict(path=path.name,sha256=hashlib.sha256(blob).hexdigest(),bytes=len(blob),triangles=tris,
    dimensionsM=np.ptp(np.vstack(pos),axis=0).round(6).tolist(),maxWidth=max(s[0]for s in sizes),
    bassVertices=voice,neon=len(r['neon']),rigLights=len([p for p in r['neon']if p[0]>.045])+5)
if __name__=='__main__':
 results={}
 for name,sz in [('DJ.glb',4096),('1.glb',1024)]:
  if not (where/name).exists() and os.getenv('GEOMETRY')!='1':raise FileNotFoundError(name)
  result=inspect(sz==4096)
  if (where/name).exists():result['mesh']=check_glb(where/name,sz)
  results[name]=result
 print(json.dumps(results,indent=1))
 if os.getenv('GEOMETRY')!='1':
  study=M.evaluate(False)
  for ob in study['observations']:assert ob['proposed']['meanPx']<ob['live']['meanPx']
  assert json.loads((app/'docs/DJMeasurement.json').read_text())==study
  (app/'docs/DJClearance.json').write_text(json.dumps(results,indent=1)+'\n')
