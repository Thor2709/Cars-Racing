"""Export source glTF, including wheel origins, surface coatings and
occlusion from the project Rust tracer. Units change only here.
"""
from pathlib import Path
import io,json,struct,os,ctypes
from collections import defaultdict
from forms import *
from scipy.sparse import csr_matrix
from PIL import Image
MATS={
'Pinstripe':('adc728',.268,.326,.695),
'Moulded letters':('ee1722',.151,.273,.98),
'Fog well':('460207',.18,.52,.88),
'Ruby':('8a030d',.196,.413,.83),
'Ruby facets':('ec0d19',.189,.397,.8),
'Anodized':('302d2c',.493,.82,.143),
'Charcoal':('141415',.698,.09,.094),
'Cobalt':('0c378b',.244,.42,.36),'Plate yellow':('ebac20',.38,.16,.24),
'Red calliper':('bf2417',.313,.233,.413),
'Gloss':('14171b',.204,.34,.48),
'Rubber':('222328',.737,.02),
'Tyre':('232327',.65,.045),
'Well':('0b0c0e',.77,.02),
'Lime':('b4cf1e',.37,.25),
'Cognac':('52291c',.57,.0),'Wood':('69331e',.25,.0,.42),
'Leather':('262328',.608,.03),
'Suede':('3b3a3e',.735,.02),
'Hide':('cbb9a0',.586,.032),'Russet':('6a4230',.622,.011),
'Dash':('17181c',.69,.014),'Oak':('985b30',.299,.026,.63),
'Needle':('fa602a',.31,.21),'Ivory':('f5eed0',.31,.04),
'Halo':('73b3fc',.32,.12),
'Driver display':('141e26',.277,.15,.72),
'Glass':('334b50',.119,.21,.94,.565),
'Oxblood':('4d090e',.19,.24,.57),
'Garnet cover':('76080e',.137,.25,.83,.417),
'Projector glass':('91a9bf',.081,.12,.56,.212),
'Privacy':('1b2b32',.128,.235,.96,.765),
'Bright':('f5f5f4',.142,.943,.121),
'Alloy':('c3c5c8',.216,.811,.206),
'Gunmetal':('66676b',.25,.781,.152),
'Steel':('69696b',.32,.75),
'Disc':('98969a',.375,.76),
'Silvered':('c6cfd3',.071,.979,.146),
'Satin':('8a878a',.225,.825,.265),
'Bead':('a4a5a9',.325,.57),
'Heater':('854035',.55,.4),
'Light':('e2e3e7',.186,.36,.48),
'Shadow':('131416',.49,.17),
'Gold':('b78536',.262,.69),
'Ink':('f6f6ee',.376,.16),
'Flag':('ac1812',.279,.24,.67),
'Lens':('811612',.16,.26,.86),
'Reflector':('9b1714',.18,.38,.79),
'Dual':('931714',.15,.28,.86),
'Brake':('9e1210',.164,.27,.87),
'Rear guides':('ba1316',.167,.27,.79),
'Daylight':('e5edf9',.15,.44,.67),
'Position':('e2dfd6',.174,.46,.47),
'Full beam':('ccd5de',.161,.418,.73),
'Fog lamp':('d7dadd',.157,.38,.61),
'Reverse':('d4d7dc',.156,.353,.48),
'Plate lamp':('dedcc9',.192,.34,.43),
'Amber':('f57a11',.163,.43,.77),
'Lamp':('c7d4df',.17,.39,.74),
'Clear':('c9d1dc',.084,.16,.86,.36),
'Amber glass':('fa6606',.106,.29,.94,.31),
'Red glass':('dc1016',.149,.22,.84,.55),
}
def diffuse(hex):
 return np.maximum(np.array(list(bytes.fromhex(hex)),float)/255,.0001)**2.2
def visibility(parts,b):
 groups={};offset=0;triangles=[]
 for j,(name,m,v,n,uv,f) in enumerate(parts):
  if m not in ('Glass','Privacy','Clear','Projector glass','Garnet cover','Red glass','Amber glass','Art','Letters','Gauges'):triangles.append(f+offset)
  groups[j]=slice(offset,offset+len(v));offset+=len(v)
 P=np.vstack([a[2] for a in parts])*.001;N=np.vstack([a[3] for a in parts])
 p=np.ascontiguousarray(P,'f');n=np.ascontiguousarray(N,'f')
 f=np.ascontiguousarray(np.vstack(triangles),'u4')
 runs=int(os.environ.get("RAYS",64 if b.detail>1 else 30))
 if runs<=0:return {}
 shade=ctypes.CDLL(str(root.parent/"cars/tmp/visibility.so")).visibility
 A=ctypes.c_void_p;Z=ctypes.c_size_t
 shade.argtypes=[A,A,Z,A,Z,Z,Z,A];shade.restype=None
 out=np.empty(len(p),'f');threads=int(os.environ.get("THREADS","2"))
 shade(p.ctypes.data,n.ctypes.data,len(p),f.ctypes.data,len(f),runs,threads,out.ctypes.data)
 l,r=f[:,[0,1,1,2,2,0]].reshape(-1,2).T
 ds=p[l]-p[r]
 wt=clamp((dot(n[l],n[r])-.17)*1.466)/(1.+dot(ds,ds)/.0018)
 M=csr_matrix((np.r_[wt,wt],(np.r_[l,r],np.r_[r,l])),shape=(len(p),len(p)))
 S=M.sum(1).A1
 for k in range(3):out=(M@out+out*(S*.24+1.81))/(S*1.24+1.81)
 return {j:np.uint8(clamp(1-(1-out[sl])*(.72 if parts[j][0]=='Shell' else .55),.26,1)*255+.5) for j,sl in groups.items()}

def export(b,path):
 d=dict(asset=dict(version='2.0',generator='Apex Run • coachwork',extras=dict(title=b.spec['title'],colour=b.spec['paint'],units='metres',dimensions_mm=b.spec['dimensions'],wheels=b.spec['tyres'])),scene=0,scenes=[dict(nodes=[],name=b.spec['name'])],meshes=[],nodes=[],materials=[],textures=[],images=[],accessors=[],bufferViews=[],extensionsUsed=['KHR_materials_clearcoat','KHR_materials_emissive_strength'])
 # A private geometry review gets the *same* fully fitted mesh. Neither
 # the light bake nor the decals influence projected material boundaries.
 review=os.getenv('APEX_SHAPE_OUTPUT')==str(Path(path).resolve())
 if review:d['asset']['extras']['inspectionOnly']=True
 meshes=defaultdict(list);data=bytearray();mats={};images={}
 def add(key,obj):
  d[key].append(obj);return len(d[key])-1
 def view(bytestring):
  o=len(data);data.extend(bytestring);data.extend(bytes(-len(data)%4))
  return add('bufferViews',dict(buffer=0,byteLength=len(bytestring),byteOffset=o))
 def att(a,typ):
  if typ=='SCALAR':t,code=('<u2',5123) if np.max(a)<65535 else ('<u4',5125)
  elif typ=='VEC4':t,code='u1',5121
  else:t,code='<f4',5126
  raw=np.ascontiguousarray(a,dtype=t)
  assert np.isfinite(raw).all()
  obj=dict(bufferView=view(raw.tobytes()),componentType=code,type=typ,count=len(raw))
  if code==5126:obj.update(min=raw.min(axis=0).tolist(),max=raw.max(axis=0).tolist())
  if code==5121:obj.update(normalized=True)
  return add('accessors',obj)
 def texture(filename,sz):
  key=(str(filename),sz)
  if key in images:return images[key]
  pic=Image.open(filename)
  if sz and pic.width>sz:pic=pic.resize((sz,round(pic.height*sz/pic.width)),Image.Resampling.LANCZOS)
  raw=io.BytesIO()
  if 'A'in pic.mode:mime='image/png';pic.save(raw,'PNG',compress_level=7)
  else:mime='image/jpeg';pic.save(raw,'JPEG',quality=95,subsampling=0)
  ix=add('images',dict(name=filename.stem,bufferView=view(raw.getvalue()),mimeType=mime))
  images[key]=dict(index=add('textures',dict(source=ix)))
  return images[key]
 def material(mat):
  if mat in mats:return mats[mat]
  name=mat
  if mat=='Paint':
   # Solid Guards Red differs from the metallic silver, greys and deep green.
   # Store both layers in the exported master so other glTF viewers can use them.
   finish={8:(.303,.012,.921),9:(.315,.018,.907),10:(.34,.612,.816),
           11:(.323,.573,.842),12:(.29,.634,.933),13:(.242,.697,.983),14:(.269,.669,.96),
           15:(.282,.588,.964),16:(.287,.015,.951)}
   if getattr(b,'nose06',False):finish[9]=(.297,.008,.843)
   if getattr(b,'db5press',False):finish[10]=(.285,.61,.915)
   if getattr(b,'am6',False):finish[13]=(.295,.651,.926)
   val=(b.spec['colour'],*finish[b.slot])
   name="Pearl base and lacquer"
  elif getattr(b,'db5press',False) and mat=='Glass':val=('21313a',.123,.111,.874,.61)
  elif getattr(b,'db5press',False) and mat=='Clear':val=('c9d9e6',.089,.144,.889,.18)
  elif getattr(b,'db5press',False) and mat=='Lamp':val=('bdbfc0',.198,.713,.489)
  elif getattr(b,'db5press',False) and mat=='Bright':val=('ebedee',.128,.944,.282)
  elif getattr(b,'db5press',False) and mat=='Position':val=('dbd8c6',.174,.57,.25)
  elif getattr(b,'lift06',False) and mat=='Bead':val=('d4d1cc',.233,.623,.351)
  elif getattr(b,'tail951',False) and mat=='Amber':val=('df6908',.219,.447,.84)
  elif getattr(b,'tail951',False) and mat=='Amber glass':val=('ee6e07',.129,.266,.89,.253)
  elif getattr(b,'tail951',False) and mat=='Fog well':val=('990811',.172,.507,.79)
  elif getattr(b,'tail951',False) and mat=='Privacy':val=('092437',.087,.172,.925,.845)
  elif getattr(b,'tail951',False) and mat=='Brake':val=('b30a14',.171,.485,.81)
  elif getattr(b,'tail951',False) and mat=='Lens':val=('ae0913',.163,.477,.811)
  elif getattr(b,'tail951',False) and mat=='Red glass':val=('c50710',.102,.04,.53,.314)
  elif getattr(b,'lift06',False) and mat=='Glass':val=('152d39',.116,.183,.841,.681)
  elif getattr(b,'lift06',False) and mat=='Lamp':val=('979fa5',.156,.776,.576)
  elif getattr(b,'lift06',False) and mat in ('Full beam','Fog lamp'):val=('b7b8af',.157,.781,.498)
  elif getattr(b,'lift06',False) and mat=='Clear':val=('abbbc4',.095,.123,.842,.154)
  elif getattr(b,'lift06',False) and mat=='Amber':val=('e46f0d',.203,.47,.674)
  elif getattr(b,'nose06',False) and mat=='Glass':val=('112831',.11,.151,.876,.692)
  elif getattr(b,'nose06',False) and mat=='Lamp':val=('b9bdbe',.156,.72,.66)
  elif getattr(b,'nose06',False) and mat=='Fog lamp':val=('a6a6a0',.205,.68,.61)
  elif b.slot==9 and b.revision>=6 and mat=='Lens':val=('ba0512',.172,.391,.94)
  elif b.slot==9 and b.revision>=6 and mat=='Red glass':val=('c70a12',.105,.212,.97,.201)
  elif b.slot==9 and b.revision>=6 and mat=='Amber glass':val=('f68a09',.12,.259,.91,.227)
  elif b.slot==9 and b.revision>=6 and mat=='Clear':val=('becacf',.103,.149,.927,.138)
  elif b.slot==9 and b.revision>=6 and mat=='Amber':val=('ef7912',.215,.524,.77)
  elif b.slot==9 and b.revision>=6 and mat=='Dual':val=('a9000e',.18,.312,.95)
  elif b.slot==9 and b.revision>=6 and mat=='Reverse':val=('d9dfdf',.173,.513,.676)
  elif getattr(b,'vh43',False) and mat in ('Lamp','Full beam'):val=('4c5261',.102,.73,.68)
  elif getattr(b,'vh43',False) and mat=='Projector lens':val=('476585',.075,.286,.94,.342)
  elif getattr(b,'vh43',False) and mat=='Clear':val=('bdc8d4',.066,.072,.92,.128)
  elif getattr(b,'vh43',False) and mat=='Garnet cover':val=('ce0416',.115,.173,.957,.39)
  elif getattr(b,'vh43',False) and mat=='Reverse':val=('ebe7d9',.137,.543,.824)
  elif getattr(b,'am6',False) and mat=='Carbon edge':val=('16191f',.297,.43,.418)
  elif getattr(b,'am6',False) and mat=='Privacy':val=('121b27',.161,.127,.78,.87)
  elif getattr(b,'am6',False) and mat=='Glass':val=('121e39',.134,.167,.853,.741)
  elif getattr(b,'am6',False) and mat=='Clear':val=('697fa0',.078,.094,.963,.12)
  elif getattr(b,'am6',False) and mat=='Daylight':val=('fbfffc',.126,.284,.71)
  elif getattr(b,'am6',False) and mat=='Garnet cover':val=('e30814',.134,.116,.824,.51)
  elif getattr(b,'am6',False) and mat=='Bright':val=('eeeef6',.159,.867,.52)
  elif mat in ('Lamp','Full beam') and b.slot==13:val=('131528',.114,.58,.51)
  elif mat=='Glass' and b.slot in (10,11):val=('496469',.126,.19,.85,.445)
  elif b.slot==16 and mat=='Bead':val=('d2cfca',.135,.64,.52)
  elif b.slot==16 and mat=='Lens':val=('6a080c',.156,.41,.95)
  elif b.slot==16 and mat=='Reflector':val=('d31115',.207,.49,.82)
  elif b.slot==16 and mat=='Rear guides':val=('ef2924',.151,.21,.91)
  elif b.slot==16 and mat=='Brake':val=('d10911',.169,.252,.9)
  elif b.slot==14 and mat in ('Lamp','Full beam'):val=('223144',.094,.49,.82)
  elif b.slot==14 and mat=='Clear':val=('ccd7dd',.052,.11,.96,.117)
  elif b.slot==14 and mat=='Projector glass':val=('253b51',.072,.276,.956,.32)
  elif b.slot==16 and mat=='Daylight':val=('999b9c',.141,.611,.49)
  elif b.slot==16 and mat=='Amber':val=('bc690d',.245,.411,.53)
  elif b.slot==16 and mat=='Clear':val=('aab9c7',.083,.154,.91,.146)
  elif b.slot==16 and mat=='Red glass':val=('bc0917',.128,.171,.89,.337)
  elif b.slot==16 and mat=='Lamp':val=('47516e',.114,.582,.83)
  elif b.slot==16 and mat=='Gloss':val=('191a1e',.211,.422,.81)
  elif b.slot==15 and mat=='Clear':val=('b5c1ca',.093,.067,.86,.154)
  elif b.slot==15 and mat=='Red glass':val=('a70610',.143,.194,.95,.37)
  elif b.slot==15 and mat=='Position':val=('fbdea8',.193,.273,.55)
  elif b.slot==15 and mat=='Lamp':val=('5e5d5f',.163,.77,.41)
  elif b.slot==15 and mat=='Full beam':val=('c5b9a1',.173,.626,.18)
  elif b.slot==15 and mat=='Fog lamp':val=('e7c695',.244,.58,.196)
  elif mat in ('Art','Letters','Gauges'):val=('ffffff',.307,.29,.41)
  else:val=MATS[mat]
  colour,r,metal,*extra=val
  alpha=extra[1] if len(extra)>1 else 1
  p=dict(baseColorFactor=[*diffuse(colour),alpha],metallicFactor=metal,roughnessFactor=r)
  m=dict(name=name,pbrMetallicRoughness=p,doubleSided=True)
  ex={}
  if extra:
   coat=.093 if mat=='Glass' else .133
   if mat=='Paint':coat=(.119,.117,.152,.145,.114,.097,.106,.105,.111)[b.slot-8]
   ex['KHR_materials_clearcoat']=dict(clearcoatFactor=extra[0],clearcoatRoughnessFactor=coat)
  if alpha<1:m.update(alphaMode='BLEND')
  if not review and mat in ('Art','Letters','Gauges'):
   p.update(baseColorTexture=texture(root/'textures'/f'{getattr(b,"atlas",b.slot)}.png',4096 if b.detail>1 else 2048))
   m.update(alphaMode='MASK',alphaCutoff=.43)
  if not review and mat=='Gauges':
   m.update(emissiveFactor=[1.,.98,.89],emissiveTexture=p['baseColorTexture'])
   ex['KHR_materials_emissive_strength']=dict(emissiveStrength=.14)
  if mat in ('Needle','Ivory','Halo'):
   m['emissiveFactor']=p['baseColorFactor'][:3]
   ex['KHR_materials_emissive_strength']=dict(emissiveStrength=.16)
  # Keep the lacquer on the backing plates. They must stay dark under braking.
  # The same backing also carries the large reflective lettering across the 930.
  if mat=='Lens':m['name']='Tail and brake'
  if mat=='Lamp':m['name']='Headlamps'
  stop=mat in ('Brake','Dual','Rear guides') or (mat=='Lens' and b.slot in (8,10,11,13))
  if stop or mat in ('Lamp','Full beam','Reverse','Plate lamp','Position','Daylight','Fog lamp'):
   # Halogen filaments, the 4.3's gas-discharge dipped light and contemporary LED optics.
   if stop:rgb=[1.,.006,.002]
   elif b.slot in (8,9,10,11) or b.slot==12 and mat!='Lamp':
    rgb=[1.,.681,.321] if b.slot!=10 else [1.,.565,.228]
   elif b.slot==12:rgb=[1.,.951,.878]
   else:rgb=[.768,.892,1.]
   m.update(emissiveFactor=rgb)
   ex['KHR_materials_emissive_strength']=dict(emissiveStrength=0.)
  if ex:m.update(extensions=ex)
  mats[mat]=add('materials',m);return mats[mat]
 parts=list(b.flatten())
 if getattr(b,'vh43',False):d['asset']['extras']['series']='VH43-manual'
 if getattr(b,'am6',False):d['asset']['extras']['series']='AM6-V8'
 if getattr(b,'nose540',False):d['asset']['extras']['series']='V540-manual'
 if hasattr(b,'glass_mm'):d['asset']['extras']['windows']=b.glass_mm
 if hasattr(b,'rolling'):d['asset']['extras']['rollingAssembly']=b.rolling
 if hasattr(b,'rig'):
  from closures import zipper
  zipper(b,parts)
  if hasattr(b,'zipJoints'):d['asset']['extras']['panelJoints']=b.zipJoints
  from envelope import calibrate
  calibrate(b,parts)
  if hasattr(b,'mounts'):
   from contact import fit
   fit(b,parts)
  d['asset']['extras']['originalDeviationsMm']=b.before_mm
  if hasattr(b,'quarterPatches'):d['asset']['extras']['quarterPatches']=b.quarterPatches
  if hasattr(b,'fittings'):d['asset']['extras']['fittingsMM']=b.fittings
  if hasattr(b,'press') or hasattr(b,'sideCuts'):
   def opening(info):
    obj=info.copy();token=obj.pop('returnMaterial')
    batches=b.geo['Shell',token]
    obj['firstVertex']=sum(len(r[0])for r in batches[:obj.pop('batch')])
    obj['material']='Pearl base and lacquer' if token=='Paint' else token
    if obj.get('floorMaterial')=='Paint':obj['floorMaterial']='Pearl base and lacquer'
    return obj
   if hasattr(b,'sideCuts'):d['asset']['extras']['wingVents']=[opening(x)for x in b.sideCuts]
   if hasattr(b,'press'):d['asset']['extras']['openings']=[[opening(x) for x in p.inspection] for p in b.press]
  if hasattr(b,'inlays'):
   labels=d['asset']['extras']['inlays']=[]
   for entry in b.inlays:
    data0=entry.copy();j=data0.pop('batch')
    groups=b.geo[data0['part'],data0['material']]
    data0['first']=sum(len(k[0])for k in groups[:j])
    labels.append(data0)
  if hasattr(b,'windowJoints'):
   groups=b.geo['Shell','Rubber'];d['asset']['extras']['windowJoints']=[]
   for joint in b.windowJoints:
    j=joint.copy();idx=j.pop('batch')
    j['start']=sum(len(row[0])for row in groups[:idx])
    d['asset']['extras']['windowJoints'].append(j)
  if hasattr(b,'rails'):
   base=sum(len(batch[0])for batch in b.geo['Shell','Paint'][:b.railBatch])
   d['asset']['extras']['roofRailJoin']=[[base+i,k,g]for i,k,g in b.rails]
 shade={} if review else visibility(parts,b)
 tri=0
 for j,(node,mat,p,n,uv,indices) in enumerate(parts):
  v=(p-b.origins[node])[:,[2,1,0]]*.001
  u=n[:,[2,1,0]]
  f=indices[:,::-1]
  nonzero=mag(np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]))>1.e-11
  f=f[nonzero]
  if not len(f):continue
  tri+=len(f)
  a=dict(POSITION=att(v,'VEC3'),NORMAL=att(u,'VEC3'),TEXCOORD_0=att(uv,'VEC2'))
  if j in shade:
   oc=shade[j];a.update(COLOR_0=att(np.c_[oc,oc,oc,np.full_like(oc,255)],'VEC4'))
  meshes[node].append(dict(attributes=a,material=material(mat),indices=att(f.ravel(),'SCALAR')))
 for node,o in b.origins.items():
  if not meshes[node]:continue
  mesh=add('meshes',dict(primitives=meshes[node],name=node))
  t=((o-b.origins['Shell'])[[2,1,0]]*.001).tolist()
  ix=add('nodes',dict(name=node,mesh=mesh,translation=t))
  if node=='Shell' and hasattr(b,'rig'):d['nodes'][ix]['extras']={'rig':b.rig}
  if node.startswith(('Upright','Pod','Aerial','Mirrors','Fittings','Steering','SpeedHand','TachHand')):d['nodes'][0].setdefault('children',[]).append(ix)
  else:d['scenes'][0]['nodes'].append(ix)
 d['buffers']=[dict(byteLength=len(data))]
 if not images:del d['textures'],d['images']
 js=json.dumps(d,separators=(',',':')).encode();js+=b' '*(-len(js)%4)
 raw=struct.pack('<4sIII4s',b'glTF',2,28+len(js)+len(data),len(js),b'JSON')+js+struct.pack('<I4s',len(data),b'BIN\0')+data
 path=Path(path);path.parent.mkdir(exist_ok=True,parents=True);tmp=path.with_suffix('.glb.building');tmp.write_bytes(raw);tmp.replace(path)
 print(path,tri,'triangles',len(raw),'bytes',flush=True)
