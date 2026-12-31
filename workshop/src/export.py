from sculpt import *
from bake import source
from fit import *
import struct,sys
axis=np.array([-1,1,-1])
extras={"Brow":("273862",.26,.23),"Liner":("0f1823",.41,.1),"Depth":("140811",.58,0),"Enamel":("dbd8d5",.28,0),"Lowlight":("6b4046",.56,0),"Shade":("b4a9ae",.37,0),"Tread":("202026",.71,.035),"Sidewall":("29272c",.53,.02),"Bead":("e8edf9",.17,.88),"Steel":("54545b",.29,.74),"Coach":("ebe6dc",.48,0),"Stripe":("991e18",.48,0)}
def export(i,sz):
 a,get=source(i)
 credit=json.load(open('../grid8/models/credits.json'))[i]
 d=dict(asset=dict(version="2.0",generator="Grid 8 | silhouette workshop",copyright=' | '.join(credit.values()),extras=dict(source=credit,changes="Body reprofile, resurfacing, procedural eye/finish maps, independent wheel hubs, trim.")),scenes=[dict(nodes=list(range(5)),name=names[i])],scene=0,nodes=[],meshes=[],materials=[],textures=[],images=[],bufferViews=[],accessors=[],extensionsUsed=['KHR_materials_clearcoat'])
 data=bytearray()
 def push(key,val):
  d[key].append(val);return len(d[key])-1
 def view(b):
  o=len(data);data.extend(b);data.extend(bytes(-len(b)%4))
  return push('bufferViews',dict(buffer=0,byteOffset=o,byteLength=len(b)))
 def accessor(ar,typ):
  dims=typ=='SCALAR'
  A=ar.astype('<u4' if dims else '<f4')
  assert np.isfinite(A).all()
  params=dict(bufferView=view(A.tobytes()),componentType=5125 if dims else 5126,type=typ,count=len(A))
  if not dims:params.update(min=A.min(0).tolist(),max=A.max(0).tolist())
  return push('accessors',params)
 tex={}
 def texture(k,t='base'):
  path=f'cache/{i}-{k}-{sz}.{t}'
  if path in tex:return tex[path]
  b=Path(path).read_bytes()
  im=push('images',dict(mimeType='image/png' if b[:1]==b'\x89' else 'image/jpeg',name=f'{names[i]} {k} {t}',bufferView=view(b)))
  tex[path]=dict(index=push('textures',dict(source=im)))
  return tex[path]
 def mat(name,r,m,coat=0):
  z=dict(name=name,doubleSided=True,pbrMetallicRoughness=dict(roughnessFactor=r,metallicFactor=m))
  if coat:z['extensions']=dict(KHR_materials_clearcoat=dict(clearcoatFactor=coat,clearcoatRoughnessFactor=.114))
  return z
 for j,item in enumerate(a['materials']):
  P=item['pbrMetallicRoughness'];k=P.get('baseColorTexture',{}).get('index')
  if k==paint[i]:z=mat("Pearl base and lacquer",1,1,.8)
  elif k==rim[i]:z=mat("Machined alloy and sidewall",1,1,.083)
  elif k==eyes[i]:z=mat("Windshield portrait",.4,0,.07)
  elif k==None or max(get(k).size)<=8 or (i,j) in [(2,0),(6,3)]:
   z=mat("Glass",.193,.12,.47) if "baseColorFactor" in P and (i,j)!=(7,0) or item.get('alphaMode')=='BLEND' else mat("Ceramic",.37,.0,.29)
  elif i==3 and k==1:z=mat("Intake",.225,.73,.34)
  else:z=mat("Lens and trim",.24,.18,.44)
  Q=z['pbrMetallicRoughness']
  if k!=None and max(get(k).size)>8:Q['baseColorTexture']=texture(k)
  if k in [paint[i],rim[i]]:Q['metallicRoughnessTexture']=texture(k,"metal")
  if 'baseColorFactor' in P:Q['baseColorFactor']=P['baseColorFactor']
  if z['name']=="Glass" and not (i==6):Q['baseColorFactor']=[.045,.078,.115,P.get('baseColorFactor',[0,0,0,1])[-1]] if not (i==2) else [.51,.72,.88,.78]
  if item.get('alphaMode') and (i,j)!=(4,4):z['alphaMode']=item['alphaMode']
  if (i,j) in [(0,2),(2,2),(1,1),(0,1),(1,2),(2,4)]:
   z.update(emissiveFactor=[.62,.68,.73] if j==2 and i!=1 or j==1 and i==1 else [.33,.06,.04],emissiveTexture=texture(k))
  push("materials",z)
 ids={}
 for label,(c,r,m) in extras.items():
  z=mat(label,r,m)
  z['pbrMetallicRoughness']['baseColorFactor']=[(x/255)**2.2 for x in bytes.fromhex(c)]+[1]
  ids[label]=push("materials",z)
 geo=sculpt(i,sz)
 cfg=json.load(open(f'fit/{i}.json'))
 mask=trace(i);out=np.zeros_like(mask)
 total=0;coords=[]
 for part,label in enumerate(['Shell','RR','FR','RL','FL']):
  ar=[o for o in geo if o[1]==part];primitives=[]
  if part:
   sourceV=next(v for m,w,v,*_ in ar if type(m)!=str)
   c=(sourceV.min(0)+sourceV.max(0))/2
  else:c=np.zeros(3)
  for m,w,v,n,uv,f in ar:
   coords.append(v);total+=len(f)
   out|=raster(project(v,cfg['camera']),f,mask.shape)
   k=ids[m] if type(m)==str else m
   pos=accessor((v-c)*axis,'VEC3')
   N=n*axis;N[np.linalg.norm(N,axis=1)<.001]=[0,1,0]
   attrs=dict(POSITION=pos,NORMAL=accessor(unit(N),'VEC3'))
   if type(m)!=str:attrs['TEXCOORD_0']=accessor(uv,'VEC2')
   primitives.append(dict(attributes=attrs,indices=accessor(f.flatten(),'SCALAR'),material=k))
  mesh=push("meshes",dict(name=label+" geometry",primitives=primitives))
  push("nodes",dict(name=label,mesh=mesh,translation=(c*axis).tolist()))
 d['buffers']=[dict(byteLength=len(data))]
 j=json.dumps(d,separators=(',',':')).encode();j+=b' '*(-len(j)%4)
 path=Path('models/'+names[i]+'.glb' if sz==4096 else '../revised/models/%d.glb'%i)
 with path.open('wb') as file:
  file.write(struct.pack('<4sIII4s',b'glTF',2,28+len(j)+len(data),len(j),b'JSON'));file.write(j);file.write(struct.pack('<I4s',len(data),b'BIN\0'));file.write(data)
 if sz==4096:
  Image.fromarray(out).save(f'fit/render{i}.png')
  v0=np.vstack([v for m,w,v,*_ in items(i)])
  report=dict(name=names[i],source=np.ptp(v0,0).tolist(),revised=np.ptp(np.vstack(coords),0).tolist(),before=cfg['base'],after=float(iou(out,mask)),triangles=total)
  json.dump(report,open(f'fit/result{i}.json','w'),indent=2)
 print(i,sz,total,len(data),round(iou(out,mask),3),flush=True)
if __name__=='__main__':
 import multiprocessing
 with multiprocessing.Pool(3) as pool:pool.starmap(export,[(i,int(sys.argv[1])) for i in (range(8) if len(sys.argv)==2 else map(int,sys.argv[2:]))])
