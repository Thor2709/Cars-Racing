from shape import *
from PIL import Image
import os,sys
def project3(v,c):
 A,B,R=np.deg2rad(c[:3]);D,s,u,v0=c[3:7]
 x,y,z=v.T;X=x*np.cos(A)+z*np.sin(A);Z=z*np.cos(A)-x*np.sin(A);Y=y-.85
 d=1-(Z*np.cos(B)+Y*np.sin(B))/D
 a=X/d;b=(Z*np.sin(B)-Y*np.cos(B))/d
 if len(c)==9:
  # Aim relative to the actual photo centre, not a shift after projection.
  u,v0=c[7]+(u-c[7])/d,c[8]+(v0-c[8])/d
 return np.c_[u+s*(a*np.cos(R)-b*np.sin(R)),v0+s*(a*np.sin(R)+b*np.cos(R))]

import moderngl as gl,io,time
from PIL import ImageFile
ctx=gl.create_standalone_context(backend='egl')
W=int(os.getenv('PX','1000'));H=round(W*.6)
fb=ctx.simple_framebuffer((W,H),components=4,samples=4)
dest=ctx.simple_framebuffer((W,H),components=4)
def studio_shader():
 src=Path("src/studio.glsl").read_text()
 folder=os.environ.get('OPTICS_STUDIO')
 if not folder:return src
 # Resolve the game's cameraPosition and viewMatrix in studio space. The
 # uniform transforms flip x and z from the inspection frame to glTF.
 inputs="""
 uniform mat3 mat;
 uniform vec4 screen;
uniform vec2 pupil;
 uniform int newOptics;
 #define cameraPosition (vec3(0.,.85,0.)+vec3(-pupil,screen.w)*mat)
 #define viewMatrix mat
 """
 inputs+='\n'.join((Path(folder)/(version+'.glsl')).read_text()for version in ('before','after'))
 src=src.replace('void main(){',inputs+'\nvoid main(){')
 sample="""
 lit*=.234;
 lit+=newOptics==1?lampReturn(Eye,N,a,m,rough):reflectedLamps(Eye,N,a,m,rough);
 """
 return src.replace('lit+=emiss*',sample+'lit+=emiss*')
# A 2.56 m fixed near plane clipped the bumpers in wide-angle shots.
# Use the same depth range for floor and body. Respect a 3 m envelope
# around the model. Retain the previous precision for distant cameras.
prog=ctx.program(vertex_shader="""#version 330
in vec3 p,n;
in vec2 uv;
in float occ;
out float visibility;
out vec2 tex;
out vec3 norm,Eye;
out float altitude;
uniform mat3 mat;
uniform vec4 screen;
uniform vec2 pupil;
void main(){
 vec3 v=mat*(p-vec3(0,.85,0));
 v.xy+=pupil;
 float d=screen.w-v.z;
 gl_Position=vec4(v.xy*screen.z*vec2(.004, .00666666667)+screen.xy*d,d*.95-clamp(1.40*(screen.w-3.),.10,5.),d);
 tex=uv;norm=mat*n;visibility=occ;Eye=vec3(-v.xy,d);altitude=p.y;
}
""",fragment_shader=studio_shader())
prog['base']=0;prog['orm']=1;prog['emit']=2
white=ctx.texture((1,1),4,b'\xff'*4)
def load(i,after,switches=None,comparison_indices=None,geometry=None):
 raw_input=after==-1
 after=after>0
 path=Path('../grid8/models/%d.glb'%i if raw_input else ('output/'+names[i]+'.glb' if os.getenv('HI') and i<8 else '../build/models/%d.glb'%i) if after else '../../workshop/models/'+names[i]+'.glb')
 if i<8 and after and os.getenv("APEX_CANDIDATE_DIR"):path=Path(os.environ["APEX_CANDIDATE_DIR"])/path.name
 if i>=8 and os.getenv("COACHWORK"):path=Path(os.environ["COACHWORK"])
 b=path.read_bytes();z=int.from_bytes(b[12:16],'little');d=json.loads(b[20:z+20]);memo={}
 def read(j):
  v=d['bufferViews'][j];offset=v.get('byteOffset',0)+z+28;return b[offset:offset+v['byteLength']]
 def tex(key):
  if not key:return white
  k=d['textures'][key['index']]['source']
  accept_short=i==1 and raw_input and k==5
  
  if k not in memo:
   tolerant=ImageFile.LOAD_TRUNCATED_IMAGES
   try:
    if accept_short: ImageFile.LOAD_TRUNCATED_IMAGES=True
    pic=Image.open(io.BytesIO(read(d['images'][k]['bufferView']))).convert("RGBA")
   finally: ImageFile.LOAD_TRUNCATED_IMAGES=tolerant
   t=ctx.texture(pic.size,4,pic.tobytes());t.build_mipmaps();t.anisotropy=1;memo[k]=t
  return memo[k]
 def get(j):
  e=d['accessors'][j];return np.frombuffer(read(e['bufferView']),dtype={5121:'uint8',5123:'uint16',5125:'uint32',5126:'float32'}[e['componentType']])
 def geo():
  if not raw_input:
   for node in d['nodes']:
    pod=0.
    if i==8 and node['name'] in ('PodL','PodR'):
     travel=d['nodes'][0]['extras']['rig'].get('podTravel')
     opening=float(os.getenv('POD_RISE',0. if os.getenv('PODS_DOWN')=='1' else 1.))
     if not travel and opening<=.004:continue
     pod=-(travel or .931)*(1.-opening*opening*(3.-2.*opening))
    if i==6 and after and len(d['scenes'])>1:
     k=int(os.getenv('HERITAGE',0))
     name=node['name']
     if (name in ('RR','FR','RL','FL') and k)or(name.startswith('Red') and not k)or(name=='Fabulous'and k<2)or(name=='Headset' and k!=3):continue
    for ordinal,part in enumerate(d['meshes'][node['mesh']]['primitives']):
     a=part['attributes'];ax=[-1,1,-1]
     v=(get(a['POSITION']).reshape(-1,3)+node['translation'])*ax;n=get(a['NORMAL']).reshape(-1,3)*ax
     r=pod
     if i==3 and after and node['name']=='Butterflies' and os.getenv('GAS'):
      r=float(os.environ['GAS'])*1.411
     if i==5 and after and os.getenv('WING'):
      t=float(os.environ['WING'])
      r={'Deck':.718*(1.-t),'Inlay':-1.14*(1.-t**1.26)}.get(node['name'],0)
     if r:
      co=np.cos(r);si=np.sin(r)
      mat=np.array([[1,0,0],[0,co,-si],[0,si,co]]);o=np.asarray(node['translation'])*ax
      v=(v-o)@mat+o;n=n@mat
     turn={5:'SALLY_TURN',6:'DOC_TURN'}.get(i)
     if turn and after and os.getenv(turn) and node['name']in ('FR','FL','UprightFR','UprightFL','RedFR','RedFL'):
      # Apply the same local roll, steering and track shift as the player car.
      side=int(node['name'].endswith('FL'))
      _,delta,roll,shift=json.loads(os.environ[turn])[side]
      co=np.cos(delta);si=np.sin(delta);cr=np.cos(roll);sr=np.sin(roll)
      mat=np.array([[co,0,-si],[0,1,0],[si,0,co]])@np.array([[cr,-sr,0],[sr,cr,0],[0,0,1]])
      v=(((v*ax-node['translation'])@mat.T)+node['translation']+[shift,0,0])*ax
      n=((n*ax)@mat.T)*ax
     uv=get(a['TEXCOORD_0']).reshape(-1,2) if 'TEXCOORD_0' in a else np.zeros((len(v),2))
     if os.getenv('POSE') and 'targets' in part:
      for key,weight in zip(part['targets'],map(float,os.environ['POSE'].split(','))):
       a0=d['accessors'][key['POSITION']].get('sparse')
       if not a0 or not weight:continue
       ind=np.frombuffer(read(a0['indices']['bufferView']),dtype='<u4')
       val=np.frombuffer(read(a0['values']['bufferView']),dtype='<f4').reshape(-1,3)
       v[ind]+=val*weight*ax
       if 'NORMAL'in key:
        q=d['accessors'][key['NORMAL']].get('sparse')
        if q:
         ind=np.frombuffer(read(q['indices']['bufferView']),dtype='<u4')
         val=np.frombuffer(read(q['values']['bufferView']),dtype='<f4').reshape(-1,3)
         n[ind]+=val*weight*ax
     c=get(a['COLOR_0']).reshape(-1,4)[:,0].astype('f')/255 if 'COLOR_0'in a else np.ones(len(v),'f')
     ids=get(part['indices'])
     if comparison_indices:
      # A/B test an actual decoded race index stream against its full mesh.
      override=comparison_indices.get(str(node['mesh'])+'.'+str(ordinal))
      if override is not None:
       ids=np.asarray(override,dtype=np.uint32)
       assert len(ids)>0 and len(ids)%3==0 and np.max(ids)<len(v)
     yield part['material'],v,n,uv,c,ids
  else:
   for m,w,v,n,uv,f in items(i):yield m,v,n,uv,np.ones(len(v)),f
 batches=[];resources=[];verts=[];faces=[];start=0
 for j,v,n,uv,occ,f in geo():
  faces.append(f.astype(np.int32).reshape(-1,3)+start);start+=len(v)
  verts.append(v)
  m=d['materials'][j];p=m['pbrMetallicRoughness'];blend={'MASK':1,'BLEND':2}.get(m.get('alphaMode'),0)
  met=p.get('metallicFactor',1);rough=p.get('roughnessFactor',1)

  coat=m.get("extensions",{}).get('KHR_materials_clearcoat',{}).get('clearcoatFactor',0.)
  settings=[p.get('baseColorFactor',[1.]*4),[met,rough,coat,blend],np.array(m.get('emissiveFactor',[0.]*3))*m.get('extensions',{}).get('KHR_materials_emissive_strength',{}).get('emissiveStrength',1.)*float(os.getenv('GLOW',.55))]
  if switches is not None:
   # Keep a reference to the radiance of every physical piece (including
   # both pop-up housings) so a switch test need only load the mesh once.
   switches.setdefault(m.get('name'),[]).append(settings[2])
  vb=ctx.buffer(np.c_[v,n,uv,occ].astype('f').tobytes());ix=ctx.buffer(f.astype('u4').tobytes())
  vao=ctx.vertex_array(prog,[(vb,'3f 3f 2f 1f','p','n','uv','occ')],ix)
  resources.extend([vao,vb,ix])
  batches.append((blend,vao,tex(p.get('baseColorTexture')),tex(p.get('metallicRoughnessTexture')),tex(m.get('emissiveTexture')),settings,m.get('name')=='Gaze'))
 from mat import shadow
 if geometry is not None:geometry.update(vertices=np.vstack(verts),faces=np.vstack(faces))
 mat=shadow(verts,faces);room=ctx.texture((mat.shape[1],mat.shape[0]),1,mat.tobytes());room.repeat_x=room.repeat_y=False
 room.build_mipmaps();resources.append(room)
 return (sorted(batches,key=lambda k:k[0]),room,i),resources+list(memo.values()),np.vstack(verts)
ground=ctx.program(vertex_shader="""#version 330
in vec2 pt;
out vec2 X;
uniform mat3 mat;
uniform vec4 screen;
uniform vec2 pupil;
void main(){
 vec3 v=mat*vec3(pt.x,-.85,pt.y);X=pt;
 v.xy+=pupil;
 float d=screen.w-v.z;
 gl_Position=vec4(v.xy*screen.z*vec2(.004,.00666666667)+screen.xy*d,d*.95-clamp(1.40*(screen.w-3.),.10,5.),d);
}
""",fragment_shader="""#version 330
in vec2 X;
uniform sampler2D footprint;
out vec4 color;
void main(){
 float f=texture(footprint,.5+X/7.5).r;
 vec3 c=vec3(.856,.874,.9)*pow(f,.66);
 color=vec4(c,1.);
}""")
ground['footprint']=3
plane=ctx.simple_vertex_array(ground,ctx.buffer(np.float32([[-6,-7],[6,-7],[-6,7],[6,7]]).tobytes()),'pt')

def draw(model,c,floor):
 batches,room,i=model
 room.use(3)
 A,B,R=np.deg2rad(c[:3]);D,s,u,v=c[3:7]
 pupil=(0.,0.)
 if len(c)==9:
  pupil=(float((u-c[7])/s),float((c[8]-v)/s))
  u,v=c[7:9]
 prog['pupil']=pupil;ground['pupil']=pupil
 ca,cb,cr=np.cos([A,B,R]);sa,sb,sr=np.sin([A,B,R])
 M=np.array([[cr,sr,0],[-sr,cr,0],[0,0,1]])@np.array([[1,0,0],[0,cb,-sb],[0,sb,cb]])@np.array([[ca,0,sa],[0,1,0],[-sa,0,ca]])
 prog['mat'].write(M.T.astype('f').tobytes());prog['screen']=(u/250-1,1-v/150,s*D,D)
 fb.use();fb.clear(*((0,0,0,0) if os.getenv("CARD") else (.856,.874,.9,1)));ctx.disable(gl.DEPTH_TEST);ctx.disable(gl.BLEND)
 if floor:
  ground["mat"].write(M.T.astype("f").tobytes());ground["screen"]=(u/250-1,1-v/150,s*D,D);plane.render(gl.TRIANGLE_STRIP)
 ctx.enable(gl.DEPTH_TEST)
 tilt=1.-np.clip(np.sin(A)**2,.0,.99)*.52
 rake=[1.66,.463,1.45,.646,.904,1.16,.668,.857][i] if i<8 else 0
 bias=.003 if not os.getenv('EYES') else float(os.getenv('EYES'))
 prog['roadCar'].value=int(i>=8)
 prog['eyeShift'].value=(bias,sa*tilt*rake*.445,1.+rake*sb*.86)
 for mode,vao,d,mr,em,settings,portrait in batches:
  prog['gaze'].value=int(portrait)
  if mode==2:ctx.enable(gl.BLEND)
  d.use(0);mr.use(1);em.use(2)
  for key,value in zip(['factor','surf','emiss'],settings):prog[key].value=tuple(value)
  vao.render()
 ctx.copy_framebuffer(dest,fb)
 if os.getenv("CARD"):return Image.frombytes("RGBA",(W,H),dest.read(components=4)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
 return Image.frombytes('RGB',(W,H),dest.read(components=3)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
def make(i,test=False):
 start=time.time();poses=json.load(open('poses.json'))
 ar=[load(i,False),load(i,True)]
 geo=np.vstack([a[2] for a in ar])
 # cover both versions with one lens, no stretching
 def angle(yaw,el,margin=.90):
  base=[yaw,el,0,12.7];p=project3(geo,[*base,1,0,0])
  s=min(np.array([500,300])/np.ptp(p,0))*margin
  return [*base,s,*([250,150]-(p.max(0)+p.min(0))*s/2)]
 def close(c,x,y,zoom):
  A,B,R,D,s,u,v=c
  return [A,B,R,D,s*zoom,250-(x-u)*zoom,150-(y-v)*zoom]
 def save(name,c):
  for k,(parts,res,verts) in enumerate(ar):
   destpath=Path(str(i),('After' if k else 'Before'),name+'.jpg');destpath.parent.mkdir(parents=True,exist_ok=True)
   draw(parts,c,name!="Film").save(destpath,quality=92,subsampling=0)
 save('Film',shotpose(i))
 save('Print',campaign(i))
 if test:
  save('Test',angle(42,8))
 else:
  for a in range(0,360,15):
   c=angle(a,7)
   save(f'Orbit-{a:03}',c)
   if a%30==0:
    # each detail centers a point in the near surface at its azimuth
    A=np.deg2rad(a)
    if a in [0,180]:focus=[0,[.72,.91,.84,.86,.92,.79,1.,.73][i],(1 if a==0 else -1)*1.94]
    elif a in [30,330,150,210]:focus=[-.69*np.sign(np.sin(A)),.66,1.73*np.sign(np.cos(A))]
    elif a in [60,300,120,240]:focus=[-.93*np.sign(np.sin(A)),.51,1.27*np.sign(np.cos(A))]
    else:focus=[-.91*np.sign(np.sin(A)),.81,0]
    x,y=project3(np.array([focus]),c)[0]
    z=[1.7,2.16,2.95,2.11,2.85,2.06,1.78,2.06,2.85,2.11,2.95,2.16][a//30]
    if i in [1,2]:z*=1.16
    save(f'Detail-{a:03}',close(c,x,y,z))
  save('Roof',angle(90,89.99))
  c=angle(0,1);x,y=project3(np.array([[0,[.98,1.18,1.15,1.25,1.24,1.07,1.3,1.1][i],.68]]),c)[0]
  save('Eyes',close(c,x,y,2.1 if i in [1,2] else 1.91))
  c=angle(145,15);x,y=project3(np.array([[0,[1.36,1.81,1.95,1.,1.28,1.05,1.1,1.74][i],-1.62]]),c)[0]
  save('Tail',close(c,x,y,1.65))
 for parts,res,verts in ar:
  for o in res:o.release()
 print(i,'seconds',time.time()-start,flush=True)

def campaign(i):
 path=Path(f'align/match{i}.json')
 if path.exists():return json.load(open(path))['art']
 w,h=Image.open(f'fit/art{i}.png').size
 A,B,D,s,u,v=json.load(open(f'fit/{i}.json'))['camera']
 f=min(500/w,300/h)
 return [A,B,0,D,s*f,250+(u-w/2)*f,150+(v-h/2)*f]
def shotpose(i):
 path=Path(f'align/match{i}.json')
 if path.exists():return json.load(open(path))['film']
 return json.load(open('poses.json'))[i]
def check(i,angles):
 parts,res,verts=load(i,True)
 for a in angles:
  if a=='film':c=shotpose(i)
  elif a=='art':c=campaign(i)
  else:
   arg=list(map(float,a.split(':')))
   yaw=arg[0];pitch=arg[1] if len(arg)>1 else 7
   base=[yaw,pitch,0,12.7];p=project3(verts,[*base,1,0,0])
   s=min(np.array([500,300])/np.ptp(p,0))*.92
   c=[*base,s,*([250,150]-(p.max(0)+p.min(0))*s/2)]
   if len(arg)>2:
    s=500/arg[2]
    focus=project3(np.array([arg[3:6]]),[*base,s,0,0])[0]
    c=[*base,s,*([250,150]-focus)]
  if os.getenv('CARD'):
   draw(parts,c,False).save('../build/packed/%d.webp'%i,quality=93)
   continue
  draw(parts,c,a not in ('film','art')).save(f'tmp/{i}-{a}'+os.getenv('TAG','')+'.jpg',quality=95,subsampling=0)
 for x in res:x.release()
if __name__=='__main__':
 for i in ([int(sys.argv[1])] if os.getenv('COACHWORK') else sys.argv[1]):
  if 'FULL' in os.environ:make(int(i))
  else:check(int(i),sys.argv[2:] or ['film','0','90','180','225'])
