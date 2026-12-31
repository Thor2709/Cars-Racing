from sculpt import *
from bake import source
from details import create
from pose import shapes
from cage import shaped,use,normal_keys
from shade import compute
from collections import defaultdict
from PIL import Image
import io,os
import struct,sys
axis=np.array([-1,1,-1])
extras={"Brow":("273862",.26,.23),"Liner":("0f1823",.41,.1),"Depth":("140811",.58,0),"Enamel":("dbd8d5",.28,0),"Lowlight":("6b4046",.56,0),"Shade":("b4a9ae",.37,0),"Tread":("202026",.71,.035),"Sidewall":("29272c",.53,.02),"Bead":("e8edf9",.17,.88),"Steel":("54545b",.29,.74),"Coach":("ebe6dc",.48,0),"Stripe":("991e18",.48,0)}
def export(i,sz):
 a,get=source(i)
 credit=json.load(open('../grid8/models/credits.json'))[i]
 d=dict(asset=dict(version="2.0",generator="Apex Run • atelier II",copyright=' | '.join(credit.values()),extras=dict(source=credit,changes="Reprofiled body and expression, refinished UV maps, independent wheel hubs, optics, running gear, trim and light rigs.")),scenes=[dict(nodes=list(range(5)),name=names[i])],scene=0,nodes=[],meshes=[],materials=[],textures=[],images=[],bufferViews=[],accessors=[],extensionsUsed=['KHR_materials_clearcoat','KHR_materials_emissive_strength'])
 data=bytearray()
 def push(key,val):
  d[key].append(val);return len(d[key])-1
 def view(b):
  o=len(data);data.extend(b);data.extend(bytes(-len(b)%4))
  return push('bufferViews',dict(buffer=0,byteOffset=o,byteLength=len(b)))
 def accessor(ar,typ):
  dims=typ=='SCALAR'
  compact=dims and ar.max()<65536
  A=ar.astype(('<u2' if compact else '<u4') if dims else '<f4')
  assert np.isfinite(A).all()
  params=dict(bufferView=view(A.tobytes()),componentType=(5123 if compact else 5125) if dims else 5126,type=typ,count=len(A))
  if not dims:params.update(min=A.min(0).tolist(),max=A.max(0).tolist())
  return push('accessors',params)
 def offsets(A):
  A=np.array(A*axis,'<f4')
  ix=np.flatnonzero(np.any(A!=0,axis=1))
  params=dict(componentType=5126,type='VEC3',count=len(A),min=A.min(0).tolist(),max=A.max(0).tolist())
  if len(ix):
   params.update(sparse=dict(count=len(ix),indices=dict(bufferView=view(ix.astype('<u4').tobytes()),componentType=5125),values=dict(bufferView=view(A[ix].tobytes()))))
  return push('accessors',params)
 tex={}
 def texture(k,t='base'):
  path=f'cache/{i}-{k}-{sz}.{t}'
  if Path(path.replace('cache/','textures/')).exists():path=path.replace('cache/','textures/')
  if path in tex:return tex[path]
  b=Path(path).read_bytes()
  im=push('images',dict(mimeType='image/png' if b[:1]==b'\x89' else 'image/jpeg',name=f'{names[i]} {k} {t}',bufferView=view(b)))
  tex[path]=dict(index=push('textures',dict(source=im)))
  return tex[path]
 def mat(name,r,m,coat=0):
  z=dict(name=name,doubleSided=True,pbrMetallicRoughness=dict(roughnessFactor=r,metallicFactor=m))
  if coat:z['extensions']=dict(KHR_materials_clearcoat=dict(clearcoatFactor=coat,clearcoatRoughnessFactor=.114))
  return z
 built=create(i,sz==4096)
 if i in [0,1,2,3,5]:
  from fascia import expressions
  expressions(built)
 use(built)
 darkness=compute(built)
 for j,item in enumerate(a['materials']):
  if j not in {m for m,*_ in built.geo}:
   push('materials',mat('Unused',1,0));continue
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
  if i==7 and k==paint[i]:
   z["extensions"]["KHR_materials_clearcoat"].update(clearcoatFactor=.456,clearcoatRoughnessFactor=.242)
   Q["metallicFactor"]=.838
  if i==6 and k==paint[i]:
   z["extensions"]["KHR_materials_clearcoat"].update(clearcoatFactor=.428,clearcoatRoughnessFactor=.219)
   Q["metallicFactor"]=.814
  if k in [paint[i],rim[i]]:Q['metallicRoughnessTexture']=texture(k,"metal")
  if 'baseColorFactor' in P:Q['baseColorFactor']=P['baseColorFactor']
  if z['name']=="Glass" and not (i==6):Q['baseColorFactor']=[.045,.078,.115,P.get('baseColorFactor',[0,0,0,1])[-1]] if not (i==2) else [.51,.72,.88,.78]
  if item.get('alphaMode') and (i,j)!=(4,4):z['alphaMode']=item['alphaMode']
  if i==2 and j==0:
   Q.pop("baseColorTexture",None);Q["baseColorFactor"]=[.52,.66,.88,.21]
  if (i,j)==(5,5):
   # A lightly pearl-tinted clear cover in front of actual reflector bowls.
   Q.pop("baseColorTexture",None)
   Q.update(baseColorFactor=[.779,.855,1.,.354],roughnessFactor=.157,metallicFactor=.09)
  if (i,j)==(5,4):Q.update(baseColorFactor=[.109,.141,.19,.692],roughnessFactor=.211)
  if (i,j) in [(0,4),(1,5)]:
   Q["baseColorFactor"]=[.31,.37,.49,.21]
  if (i,j) in [(0,1),(2,4)]:
   Q.pop("baseColorTexture",None);Q["baseColorFactor"]=[.027,.01,.023,1.]

  push("materials",z)
 def embed(im,title):
  stream=io.BytesIO()
  im.save(stream,'PNG')
  h=push('images',dict(mimeType='image/png',name=title,bufferView=view(stream.getvalue())))
  return dict(index=push('textures',dict(source=h)))
 # A single atlas swatch per finish lets us pack bolts, wire, tyre treads etc.
 # by light circuit without splitting the geometry into thousands of calls.
 palettes=defaultdict(list);ids={};coord={}
 lib={k:(*v,None,1) for k,v in extras.items()}
 lib.update(built.new)
 used={m for m,*_ in built.geo}
 for label,(c,r,m,light,powr) in lib.items():
  if label not in used:continue
  if label in ('Eyelid','Lid edge','Brow underside','Brow bead'):key='Eyelid assembly'
  elif not light:key='Metal and rubber'
  elif label=='Shaft':key='Intake spindle'
  elif label in ('Deck brake','Deck lenses'):key='Tail on deck'
  elif label=='Centre brake':key='Tail at roof'
  elif label in ('Brake','Stop'):key='Tail and brake'
  elif label in ('Projector','Halo','Dipped','Diode'):key='Headlamps'
  elif label in ('Beacon',):key='Side markers'
  elif label in ('Neon purple','Cone lamp','Rear trace','Axial','Spectrum','Frosted dome','Rear violet'):key='Cabinet lights'
  elif label in ('Trim light','Acoustic green','Rib','Copper band'):key='Acoustic trim'
  elif label.startswith('EQ '):key='Equalizer'
  else:key='Accent LEDs'
  palettes[key].append((label,c,r,m,light,powr))
 for key,ar in palettes.items():
  z=mat(key,1,1)
  a0=np.full((4,len(ar)*4,3),255,'uint8')
  mr=a0.copy();em=a0.copy()
  for j,(label,c,r,m,light,powr) in enumerate(ar):
   cols=slice(j*4,j*4+4)
   a0[:,cols]=list(bytes.fromhex(c));mr[:,cols]=[255,round(r*255),round(m*255)]
   if light:em[:,cols]=np.round(np.array(list(bytes.fromhex(light)))*(powr/5)**(1/2.2))
   ids[label]=len(d['materials']);coord[label]=((j+.5)/len(ar),.5)
  z['pbrMetallicRoughness'].update(baseColorTexture=embed(Image.fromarray(a0),key+' finishes'),metallicRoughnessTexture=embed(Image.fromarray(mr),key+' PBR'))
  if key=='Eyelid assembly':z['extensions']=dict(KHR_materials_clearcoat=dict(clearcoatFactor=.52,clearcoatRoughnessFactor=.183))
  if key=='Eyelid assembly' and i==6:z['extensions']['KHR_materials_clearcoat'].update(clearcoatFactor=.114,clearcoatRoughnessFactor=.28)
  if key not in ('Metal and rubber','Eyelid assembly'):
   z.update(emissiveFactor=[1.,1.,1.],emissiveTexture=embed(Image.fromarray(em),key+' emit'),extensions={'KHR_materials_emissive_strength':{'emissiveStrength':5.}})
  push('materials',z)
 for key,(pic,params) in built.decals.items():
  P=params.copy()
  z=mat(key,P.pop('rough',.32),P.pop('metal',.09),P.pop('coat',.3))
  z['pbrMetallicRoughness'].update(baseColorTexture=embed(pic,key))
  if 'pbr' in P:z['pbrMetallicRoughness']['metallicRoughnessTexture']=embed(P.pop('pbr'),key+' PBR')
  if key=='Butterfly lacquer' and i==3:
   z.update(emissiveFactor=[.144,.159,.088],emissiveTexture=z['pbrMetallicRoughness']['baseColorTexture'])
  if key=='Registration' and i==2:
   z.update(emissiveFactor=[.16,.529,.19],emissiveTexture=z['pbrMetallicRoughness']['baseColorTexture'])
  if key=='Registration' and i==0:
   z.update(emissiveFactor=[.294,.264,.525],emissiveTexture=z['pbrMetallicRoughness']['baseColorTexture'])
  z.update(P)
  ids[key]=push('materials',z)
 total=0;coords=[]
 for part,label in enumerate(['Shell','RR','FR','RL','FL']+list(getattr(built,'pivots',{}))):
  ar=[o for o in built.geo if o[1]==part];primitives=[]
  if part>4:c=np.array(built.pivots[label])
  elif part:c=built.hubs[part]
  else:c=np.zeros(3)
  groups=defaultdict(list)
  for m,w,v,n,uv,f in ar:
   coords.append(v)
   k=ids[m] if type(m)==str else m
   if m in coord:
    uv=np.tile(coord[m],(len(v),1)) if not m.startswith('EQ ') else np.c_[np.full(len(v),coord[m][0]),uv[:,1]]
   groups[k].append((v,n,uv,f,m))
  for k,ls in groups.items():
   v,n,uv=[np.vstack(a) for a in list(zip(*ls))[:3]]
   ofs=np.r_[0,np.cumsum([len(t[0]) for t in ls])[:-1]]
   f=np.vstack([t[3]+b for t,b in zip(ls,ofs)])
   # reject collapsed triangles in lathes and imported seams
   t=v[f];cross=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0])
   good=(cross**2).sum(1)>1e-22;f=f[good]
   if not len(f):continue
   total+=len(f)
   pos=accessor((v-c)*axis,'VEC3')
   N=n*axis;N[np.linalg.norm(N,axis=1)<.001]=[0,1,0]
   attrs=dict(POSITION=pos,NORMAL=accessor(unit(N),'VEC3'),TEXCOORD_0=accessor(uv,'VEC2'))
   if darkness:
    ink=np.concatenate([darkness[id(item[0])] for item in ls])
    if ink.min()<250:
     color=np.full((len(v),4),255,'uint8')
     color[:,:3]=ink[:,None]
     attrs['COLOR_0']=push('accessors',dict(bufferView=view(color.tobytes()),componentType=5121,normalized=True,count=len(v),type="VEC4"))
   primitives.append(dict(attributes=attrs,indices=accessor(f.flatten(),'SCALAR'),material=k))
   if not part:
    allshapes=np.concatenate([shaped(shapes,built,t[4],t[0]) for t in ls],1)
    targets=[dict(POSITION=offsets(D)) for D in allshapes]
    if hasattr(built,'mouth') or hasattr(built,'blink'):
     adjustments=[normal_keys(built,t[0],t[1]) for t in ls]
     if any(delta is not None for delta in adjustments):
      dnorm=np.concatenate([q if q is not None else np.zeros((len(targets),len(t[0]),3),'f') for q,t in zip(adjustments,ls)],1)
      for target,val in zip(targets,dnorm):target['NORMAL']=offsets(val)
    primitives[-1]['targets']=targets
  mesh=push("meshes" ,dict(name=label+" geometry",primitives=primitives))
  if not part:
   titles=["Focus","Smile"]+(["Bass"] if i==1 else [])+["Blink"]
   d["meshes"][mesh].update(weights=[0.]*len(titles),extras=dict(targetNames=titles))
  node=dict(name=label,mesh=mesh,translation=(c*axis).tolist())
  if part==0:
   ex=built.extra
   for name,ls in ex.items():
    if name not in ['jets','neon','lamps','stops','markers']:continue
    for point in ls:
     point[:3]=(np.array(point[:3])*axis).round(6).tolist()
     if name not in ['neon','markers']:point[3:6]=(np.array(point[3:6])*axis).round(6).tolist()
   node['extras']={'rig':ex}
  if i==6 and part>4:
   if len(d["scenes"])==1:d["scenes"].append(dict(name="Interchangeable hardware",nodes=[]))
   d["scenes"][1]["nodes"].append(part)
  elif part>4:d['nodes'][0].setdefault('children',[]).append(part)
  push('nodes',node)
 d['buffers']=[dict(byteLength=len(data))]
 j=json.dumps(d,separators=(',',':')).encode();j+=b' '*(-len(j)%4)
 path=Path('output/'+names[i]+'.glb' if sz==4096 else '../build/models/%d.glb'%i)
 # Keep candidate assets distinct from the playable build, which can
 # share an inode with the repository and the archive. Always replace.
 alternate=os.environ.get('APEX_CANDIDATE_DIR')
 if alternate:path=Path(alternate)/path.name
 path.parent.mkdir(exist_ok=True,parents=True)
 tmp=path.with_suffix('.building.glb')
 with tmp.open('wb') as file:
  file.write(struct.pack('<4sIII4s',b'glTF',2,28+len(j)+len(data),len(j),b'JSON'));file.write(j);file.write(struct.pack('<I4s',len(data),b'BIN\0'));file.write(data)
 tmp.replace(path)
 report=dict(name=names[i],revised=np.ptp(np.vstack(coords),0).tolist(),triangles=total,emitters={k:len(v) for k,v in built.extra.items() if type(v)==list})
 (Path(alternate or 'tmp')/f'result{i}-{sz}.json').write_text(json.dumps(report,indent=2)+'\n')
 print(i,sz,total,len(data),report['emitters'],flush=True)
if __name__=='__main__':
 import multiprocessing
 with multiprocessing.Pool(min(3,len(sys.argv)-2 or 3)) as pool:pool.starmap(export,[(i,int(sys.argv[1])) for i in (range(8) if len(sys.argv)==2 else map(int,sys.argv[2:]))])
