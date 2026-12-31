"""Physical studio portraits of our actual exports, at two fitted lens positions.
Run from cars via scripts in ../tools.  No image planes or background photographs.
"""
import os,sys,json
import bpy
from mathutils import Vector,Quaternion, Matrix
from math import sin,cos,sqrt,pi,radians
import numpy as np

names=['Boost','DJ','Wingo','Snot Rod','Lightning McQueen','Sally','Doc Hudson','The King']
vec=Vector
params=os.environ
def set_pose(i,mode,source,c,stance):
 A,B=map(radians,c[:2])
 k=mode=='film'
 night=k and i<=3
 focus=([.594,.573,.039,.39,.82,.05,.17,.85] if k else [.56,.21,.129,.761,0,0,.08,.14])[i]
 smile=([.326,.911,.034,.351,0,0,.2,0] if k else [.137,.187,.4,.122,1,.305,.26,.126])[i]
 dx=([-.027,-.012,.109,-.029,.083,-.014,.054,-.046] if k else [.002,.007,.012,.031,-.002,.001,.008,.009])[i]
 if 'POSE' in params:focus,smile,dx=map(float,params['POSE'].split(','))
 dy=0.
 h,p,r,a=stance
 # Swap axes from the body design frame into Blender's Z-up space.
 rot=Matrix.Rotation(-p,4,'X')@Matrix.Rotation(r,4,'Y')
 pivot=Vector((0,0,.43))
 off=pivot-rot.to_3x3()@pivot+Vector((0.,0.,h))
 tor=Matrix.Translation(off)@rot
 steer=Matrix.Rotation(a,4,'Z')
 for o in list(bpy.context.scene.objects):
  if o.name=="Shell":o.matrix_world=tor@o.matrix_world
  if o.name in ('FR','FL','RedFR','RedFL'):
   o.matrix_world=o.matrix_world@steer
  if o.name.startswith('Upright'):
   q=Matrix.Translation(o.location.copy());o.parent=None
   if o.name[-2]=='F':q=q@steer
   o.matrix_world=q
 bpy.context.view_layer.update()
 for o in bpy.context.scene.objects:
  if o.type!='MESH':continue
  if i==6 and ((o.name in ('RR','RL','FR','FL') and k) or (o.name.startswith("Red") and not k) or o.name in ('Fabulous','Headset')):
   o.hide_render=True
   continue
  if o.name in ('RR','RL','FR','FL') and k and i not in (5,6) and 'FREEZE' not in params:
   sc=bpy.context.scene
   sc.render.use_motion_blur=True
   sc.render.motion_blur_shutter=.833
   o.rotation_mode='QUATERNION'
   ori=o.matrix_basis.to_quaternion()
   spin=[1.171,1.14,.866,1.078,.472,0.,0.,.753][i]*.397/max(.25,o.location.z)
   for frame in [1,2,3]:
    o.rotation_quaternion=ori@Quaternion((1.,0.,0.),spin*(2.-frame))
    o.keyframe_insert(data_path="rotation_quaternion",frame=frame)
  if o.name in ('Deck','Inlay'):
   o.rotation_mode='QUATERNION'
   o.rotation_quaternion=Quaternion((1.,0.,0.),.718 if o.name=='Deck' else -1.14)
  if o.data.shape_keys:
   for key in o.data.shape_keys.key_blocks:
    if key.name=="Focus":key.value=focus
    if key.name=="Smile":key.value=smile
  me=o.data
  # Stabilise the apparent roundness of the eyes on the raked windshields.
  idx=me.materials.find('Gaze')
  if idx<0:continue
  uv=me.uv_layers.active.data
  ids=np.empty(len(me.polygons),dtype=np.int32)
  me.polygons.foreach_get('material_index',ids);assert all(p.loop_total==3 for p in me.polygons)
  a=np.empty(2*len(uv),np.float32)
  uv.foreach_get("uv",a)
  v=a.reshape(-1,3,2)
  rake=[1.66,.463,1.45,.646,.904,1.16,.668,.857][i]
  q=v[ids==idx]
  z=.5-q[:,:,1]
  q[:,:,0]+=dx+z*(1.-.52*sin(A)**2)*sin(A)*rake*.445
  q[:,:,1]=.5-z*(1.+rake*sin(B)*.86)-dy
  v[ids==idx]=q
  uv.foreach_set('uv',a)
 bpy.context.scene.frame_set(2)
 for mat in list(bpy.data.materials):
  if not mat.use_nodes:continue
  graph=mat.node_tree
  bs=next((n for n in graph.nodes if n.type=='BSDF_PRINCIPLED'),None)
  if bs is None:continue
  if mat.name=='Glass' and k and i in (5,6,7):
   # Warm horizon reflected in the side windows.
   bs.inputs['Coat Weight'].default_value=.251
   bs.inputs['Roughness'].default_value=.196
   bs.inputs['Emission Color'].default_value=(.34,.33,.257,1.) if i!=7 else (.274,.353,.388,1.)
   bs.inputs['Emission Strength'].default_value=2.53
  if mat.name=='Gaze':
   bs.inputs['Roughness'].default_value=.45
   bs.inputs['Specular IOR Level'].default_value=.155
   bs.inputs['Coat Weight'].default_value=0
  if mat.name=='Pearl base and lacquer':
   bs.inputs['Coat Weight'].default_value=(.331 if k and i in (4,7) else .413 if k and i in (0,1) else .533)
   bs.inputs['Coat Roughness'].default_value=.134
   if k and i in (4,7):
    from pickup import spray
    spray(bs,graph,i)
  if mat.name in ('Tail at roof','Tail on deck','Tail and brake','Side markers'):bs.inputs['Emission Strength'].default_value=.67 if night else 0
  if mat.name=='Headlamps':
   bs.inputs['Emission Strength'].default_value=(10.67 if i==0 else 18.) if night else ([6.,4.,9.,8.][i] if i<4 else .015)
   if night and i==0:
    dest=bs.inputs['Emission Color']
    if dest.is_linked:
     source=dest.links[0].from_socket
     hue=graph.nodes.new('ShaderNodeMixRGB');hue.blend_type='MULTIPLY'
     hue.inputs[0].default_value=1.;hue.inputs[2].default_value=(1.,.005,.621,1.)
     graph.links.new(source,hue.inputs[1]);graph.links.new(hue.outputs[0],dest)
  if mat.name=='Carbon twill':
   bs.inputs['Coat Weight'].default_value=.268
   bs.inputs['Coat Roughness'].default_value=.171
  if mat.name in ('Equalizer','Acoustic trim','Cabinet lights','Accent LEDs'):
   gain=(9.45 if i==0 else 8.971)
   if i==1:gain={'Equalizer':.865,'Acoustic trim':6.331,'Cabinet lights':7.64,'Accent LEDs':7.342}[mat.name]
   bs.inputs['Emission Strength'].default_value=gain if night else .442
  # Cycles will supply the secondary occlusion component.
  for n in list(graph.nodes):
   if n.type not in ['VERTEX_COLOR','ATTRIBUTE']:continue
   sockets=list(n.outputs[0].links)
   if not sockets:continue
   mx=graph.nodes.new("ShaderNodeMixRGB")
   mx.inputs[0].default_value=.75
   mx.inputs[2].default_value=(1.,1.,1.,1.)
   for conn in sockets:graph.links.new(mx.outputs[0],conn.to_socket)
   graph.links.new(n.outputs[0],mx.inputs[1])

def setup(i,mode):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 sc=bpy.context.scene
 sc.render.engine='CYCLES'
 sc.render.threads_mode="FIXED";sc.render.threads=int(params.get('CPU',3))
 sc.cycles.samples=int(params.get('N',10))
 sc.cycles.use_denoising=params.get('DENOISE','1')=='1'
 try:sc.cycles.denoiser="OPENIMAGEDENOISE"
 except TypeError:sc.cycles.use_denoising=False
 sc.cycles.max_bounces=4
 sc.cycles.diffuse_bounces=2
 sc.cycles.glossy_bounces=3
 sc.cycles.transparent_max_bounces=5
 sc.cycles.use_adaptive_sampling=True
 sc.cycles.adaptive_threshold=float(params.get('ADAPT','.045'))
 sc.cycles.adaptive_min_samples=int(params.get('MINSPP','4'))
 sc.cycles.sample_clamp_indirect=8.2
 sc.cycles.use_light_tree=True
 sc.view_settings.view_transform=params.get('DISPLAY_MAP','AgX')
 if sc.view_settings.view_transform=='AgX':sc.view_settings.look='AgX - Medium High Contrast'
 sc.view_settings.exposure=float(params.get('EV',(-1.71 if i==3 else -1.22) if mode=='film' and i<4 else -2.071))
 sc.render.resolution_percentage=100
 sc.render.resolution_x=int(params.get("PX",800))
 sc.render.resolution_y=round(.6*sc.render.resolution_x)
 sc.render.image_settings.file_format='JPEG'
 sc.render.image_settings.quality=97
 sc.render.film_transparent=False
 source=os.path.abspath(f'output/{names[i]}.glb' if 'HI' in params else f'../build/models/{i}.glb')
 if i==6 and mode=='film':
  # Third-party importers handle a second glTF scene differently. Make an in-memory
  # selection with the alternate nodes linked to the main scene for this plate.
  import struct,tempfile
  with open(source,'rb') as model:
   data=model.read()
  end=20+struct.unpack_from('<I',data,12)[0]
  contents=json.loads(data[20:end])
  red=[j for j,n in enumerate(contents['nodes']) if n['name'] in ('RedRR','RedFR','RedRL','RedFL')]
  assert len(red)==4
  contents['scenes']=[dict(nodes=[0]+red)]
  contents['scene']=0
  txt=json.dumps(contents,ensure_ascii=False,separators=(',',':')).encode()
  txt+=b' '*(-len(txt)%4)
  with tempfile.NamedTemporaryFile(suffix='.glb')as tmp:
   tmp.write(struct.pack('<4sIII4s',b'glTF',2,20+len(txt)+len(data)-end,len(txt),b'JSON')+txt+data[end:])
   tmp.flush()
   bpy.ops.import_scene.gltf(filepath=tmp.name)
  assert sum(o.name.startswith('Red') and o.type=='MESH' for o in sc.objects)>=4
 else:
  bpy.ops.import_scene.gltf(filepath=source)
 c=json.load(open(f'align/match{i}.json'))[mode]
 poseCfg=json.load(open(f'align/attitude{i}.json'))[mode]
 stance=[0.]*4
 if 'BASE' not in params and poseCfg['posed']>=poseCfg['base']:
  c=poseCfg['camera'];stance=poseCfg['stance']
 set_pose(i,mode,source,c,stance)
 A,B,R=map(radians,c[:3]);D,s,u,v=c[3:]
 front=vec((sin(A),cos(A),0.))
 right=vec((-cos(A),sin(A),0.))
 up=vec((0.,0.,1.))
 origin=.85*up
 def at(x,y,z):
  return right*x-front*y+up*z
 data=bpy.data.cameras.new('Fitted lens')
 cam=bpy.data.objects.new('Lens',data);sc.collection.objects.link(cam)
 cam.location=origin+D*(front*cos(B)+up*sin(B))
 cam.rotation_mode='QUATERNION'
 cam.rotation_quaternion=(origin-cam.location).to_track_quat('-Z','Y')@Quaternion((0,0,1),R)
 data.sensor_fit='HORIZONTAL';data.sensor_width=36;data.lens=36*D*s/500
 data.shift_x=(250-u)/500;data.shift_y=(v-150)/500
 sc.camera=cam
 night=mode=='film' and i<4
 world=bpy.data.worlds.new('Dome');world.use_nodes=True;sc.world=world
 bg=world.node_tree.nodes['Background']
 bg.inputs[0].default_value=(.028,.021,.052,1.) if night else (.247,.282,.342,1)
 bg.inputs[1].default_value=.8
 def area(name,x,y,z,w,h,p,c=(1.,1.,1.),aim=(0,0,.8)):
  lamp=bpy.data.lights.new(name,'AREA');lamp.shape='RECTANGLE';lamp.size=w;lamp.size_y=h;lamp.energy=p;lamp.color=c
  obj=bpy.data.objects.new(name,lamp);sc.collection.objects.link(obj);obj.location=at(x,y,z)
  obj.rotation_euler=(at(*aim)-obj.location).to_track_quat('-Z','Y').to_euler()
  return obj
 # seamless cyclorama
 profile=[(-23.,-.007),(5.,-.007)]
 for j in range(1,33):
  r=j*pi/64
  profile.append((5.+2.5*sin(r),2.493-2.5*cos(r)))
 profile.append((7.5,19.))
 floor=bpy.data.meshes.new("Backdrop")
 floor.from_pydata([at(x,y,z) for y,z in profile for x in (-32.,32.)],[],[(j,j+1,j+3,j+2) for j in range(0,len(profile)*2-2,2)])
 backdrop=bpy.data.objects.new("Infinity sweep",floor);sc.collection.objects.link(backdrop)
 for p in floor.polygons:p.use_smooth=True
 surface=bpy.data.materials.new('Ceramic');surface.use_nodes=True;floor.materials.append(surface)
 bs=surface.node_tree.nodes['Principled BSDF']
 bs.inputs['Base Color'].default_value=(.068,.065,.089,1) if night else (.621,.653,.71,1)
 bs.inputs['Roughness'].default_value=.463 if night else .552
 if mode=='film' and i>=4:
  # A neutral daylight stage with directional track or desert illumination.
  stock=i in (4,7)
  backdrop.visible_shadow=False
  sc.view_settings.exposure=-1.775 if stock else -2.073
  bs.inputs['Base Color'].default_value=(.165,.132,.171,1.) if stock else (.352,.194,.114,1.)
  bs.inputs['Roughness'].default_value=.782
  bg.inputs[0].default_value=(.157,.204,.413,1.) if stock else (.321,.401,.624,1.)
  bg.inputs[1].default_value=2.48
  area('Upper sky',.92,-1.07,7.31,8.73,5.31,275,(.549,.677,1.))
  area('Reflected sky',-1.75,1.8,5.14,5.83,.71,72 if stock else 185,(.556,.687,1.))
  area('Ground bounce',1.26,-5.46,1.77,6.49,3.61,159 if stock else 115,(.74,.543,.729) if stock else (1.,.767,.52))
  area('Blue sky',4.54,-1.23,3.92,4.18,1.36,106 if stock else 717,(.614,.78,1.))
  area('Horizon',-5.44,1.85,1.42,4.57,.327,178,(1.,.846,.662))
  area('Low clouds',2.18,4.1,4.06,4.62,.41,66 if stock else 274,(1.,.791,.672))
  area('Distance',-1.26,4.23,4.32,11.58,2.28,350 if stock else 1250,(1.,.875,.751),(0,7.42,1.7))
  key=bpy.data.lights.new('Sun','SUN')
  key.energy=16.515 if stock else 12.3
  key.angle=.119 if stock else .057
  key.color=(1.,.773,.579) if stock else (1.,.726,.468)
  obj=bpy.data.objects.new('Sun',key);sc.collection.objects.link(obj)
  pos={4:(-4.116,3.76,2.46),5:(4.031,.72,2.712),6:(4.057,1.31,2.341),7:(-4.452,-.474,3.036)}[i]
  obj.rotation_euler=(-at(*pos)).to_track_quat('-Z','Y').to_euler()
 elif not night:
  area('North bank',-3.44,-3.47,5.91,5.08,2.11,1101,(1.,.91,.778))
  area('Daylight',4.62,-.891,4.915,5.84,.679,417,(.754,.843,1.))
  area('Skylight',-.03,1.31,5.476,5.03,.811,399,(.833,.919,1.))
  area('Sill',-4.2,.52,1.67,3.12,.382,227,(.811,.876,1))
  area('Bounce',1.3,-5.27,1.83,3.86,2.45,316,(1.,.83,.742))
  area('Kicker',1.58,4.72,4.35,4.22,.785,773,(1.,.86,.73))
  area('Sweep',0,3.3,4.27,9.1,2.2,1742,(.92,.96,1.),(0,6.91,2.11))
 else:
  area('Stripe',-3.2,-3.7,5.6,5.,.3,143,(.244,.319,1.))
  area('Traffic',4.28,2.11,2.54,2.46,1.63,[263,25,158,292][i],[(1.,.033,.213),(1.,.513,.272),(.941,.689,.288),(1.,.395,.163)][i])
  hues=[(.677,.067,.913),(.034,.158,.991),(.472,.049,.967),(1.,.532,.231)]
  area('Reflected beam',.18,-2.94,.156,3.27,.454,[31,72,28,19][i],hues[i])
  area('Near kerb',-3.28,-.21,1.372,3.37,.462,[69,104,63,43][i],hues[i])
  area('Cabin fill',-1.28,-5.1,2.253,2.61,2.85,87,(.534,.445,.877))
  if i==1:
   area('Cold horizon',3.46,2.18,2.254,2.9,1.02,145,(.149,.265,1.))
   area('Blue ramp',-.736,-3.18,.334,1.434,.093,18,(.027,.162,1.))
  if i==2:
   area('Wing rim',1.8,-.146,3.37,2.43,.722,118,(.241,1.,.644),(0,1.5,2.39))
   area('Crown',-.15,-1.2,2.038,.541,.314,13,(.051,.91,.334),(0,1.03,2.15))
   area('Splitter wash',1.98,-1.,.717,2.736,.663,85,(.525,.058,.86))
  if i==0:
   area('Wing glow',4.38,-.151,1.54,1.75,.5,64,(.937,.063,.84),(1.54,.517,1.13))
   area('Chrome',-3.61,1.531,2.75,2.58,.603,137,(.21,.074,.67))
  area('Moon',-1.,2.,5.1,2.,2.,213,(.392,.411,1.))
  area('Fill',1.4,-5.1,.819,4.6,.39,66,(.432,.208,.533))
  area('Wall',1.5,4.65,2.,6.,1.,93,(.267,.117,.402),(0,7,2))
  # Real light sources mounted below chassis rails.
  color=[(.632,.008,1.),(.013,.497,1.),(.033,1.,.183),(1.,.187,.006)][i]
  for j in [-1.,1.]:
   led=area('Neon',0,0,.065,.12,2.97,38.,color)
   led.location=(.819*j,0,.072);led.rotation_euler=(0,-.35*j,0)
  led=area("Skirt",0,0,.062,2.,.138,25.,color)
  led.location=(0.,1.73,.065);led.rotation_euler=(.19,0,0)
  if i==3:
   led.data.energy=0.
   for x in sc.objects:
    if x.name.startswith('Neon'):x.data.energy=3.8
 from lamps_cycles import accents,diffusion
 accents(i,mode,source)
 if night:diffusion(sc)
 sc.render.filepath=os.path.abspath(f"tmp/{i}-{mode}"+params.get("TAG","-cycles")+'.jpg')
 bpy.ops.render.render(write_still=True)
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 for ch in args[0]:
  for mode in args[1:] or ['art']:
   output=f"tmp/{ch}-{mode}"+params.get("TAG","-cycles")+'.jpg'
   if 'SKIP' in params and os.path.isfile(output) and os.path.getsize(output)>8000:
    with open(output,'rb')as f:
     f.seek(-2,2)
     if f.read()==b'\xff\xd9':continue
   setup(int(ch),mode)

