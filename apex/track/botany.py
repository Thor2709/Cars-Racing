"""Render the actual CC0 Poly Haven leaf geometry & alpha masks, self-shaded at multiple azimuths.
Only the small WebGL atlas goes into the browser build. Species, density and colours are art directed.
"""
from pathlib import Path
import numpy as np,moderngl as gl,cv2,json
from scipy.spatial.transform import Rotation
from functools import lru_cache
from time import monotonic
cv2.setNumThreads(2)
ctx=gl.create_standalone_context(backend='egl')
env=Path('../build/env')
back=ctx.program(vertex_shader="""
#version 330
in vec3 pt;
in vec3 normal;
in vec2 uv;
uniform vec2 sight,span;
uniform vec3 zero;
uniform float high;
out vec2 coord;
out vec3 N,W;
void main(){
 vec3 v=pt-zero;
 vec2 axis=vec2(-sight.y,sight.x);
 gl_Position=vec4(2.*dot(v.xz,sight)/span.x,2.*(v.y+high*dot(v.xz,axis))/span.y,-dot(v.xz,axis)/max(span.x,span.y),1.);
 N=vec3(dot(normal.xz,sight),normal.y,dot(normal.xz,axis));
 coord=uv;
 W=gl_Position.xyz*vec3(.5,.5,-1.);
}
""",fragment_shader="""
#version 330
uniform sampler2D diff;
uniform sampler2D bark;
uniform sampler2D mask;
in vec3 N,W;
in vec2 coord;
out vec4 color;
void main(){
 float alpha=texture(mask,coord).r;
 if(alpha<.37) discard;
 vec3 n=normalize(N);
 vec3 c=texture(diff,coord).rgb;
 float ao=texture(bark,coord).r;
 float d=abs(dot(normalize(vec3(-.26,.86,.28)),n));
 // Preserve the lighter leaf backs in transmission and deepen dense foliage.
 float shell=clamp(1.57*W.z+W.y+.13,.0,1.);
 float lit=(.71+.37*d)*(.844+ao*.156)*(.844+W.y*.60+.15*shell);
 color=vec4(c*lit,1.);
}
""")
back['diff']=0;back['mask']=1;back['bark']=2
def texture(x):
 if x.ndim==2:x=x[...,None]
 im=ctx.texture((x.shape[1],x.shape[0]),x.shape[2],x.tobytes())
 im.build_mipmaps()
 im.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
 return im
def load(n):
 root=Path('../refs/haven')/n
 a=json.load(open(root/'plant.gltf'))
 raw=(root/a['buffers'][0]['uri']).read_bytes()
 def fetch(i):
  o=a['accessors'][i];v=a['bufferViews'][o['bufferView']]
  dtype={5126:np.float32,5125:np.uint32,5123:np.uint16,5121:np.uint8}[o['componentType']]
  stride=v.get('byteStride',0)
  assert not stride
  count={'VEC2':2,'VEC3':3,'SCALAR':1}[o['type']]
  return np.frombuffer(raw,dtype,count*o['count'],v.get('byteOffset',0)+o.get('byteOffset',0)).reshape(-1,count)
 def image(slot):
  return cv2.imread(str(root/a['images'][a['textures'][slot['index']]['source']]['uri']))[:,:,::-1]
 opacity=cv2.imread(str(next((root/'textures').glob('*alpha*'))),0)
 mats={}
 def material(i):
  if i in mats:return mats[i]
  m=a['materials'][i]
  al=opacity if 'alphaMode' in m else np.full((4,4),255,np.uint8)
  p=m['pbrMetallicRoughness']
  color=image(p['baseColorTexture'])
  if n.startswith('grass_'):
   dry=cv2.imread(str(next((root/'textures').glob('*dry_diff*.png'))))[:,:,::-1]
   color=cv2.addWeighted(color,.38,dry,.62,0)
  mats[i]=(texture(color),texture(al),texture(image(p['metallicRoughnessTexture'])))
  return mats[i]
 def node(j):
  node=a['nodes'][j];parts=[]
  M=Rotation.from_quat(node.get('rotation',[0,0,0,1])).as_matrix().astype('f').T
  for g in a['meshes'][node['mesh']]['primitives']:
   attr=g['attributes'];j=g['material']
   info=a['materials'][j]['pbrMetallicRoughness']['baseColorTexture']
   coord=fetch(attr['TEXCOORD_'+str(info.get('texCoord',0))])
   if 'extensions' in info:
    t=info['extensions']['KHR_texture_transform']
    coord=coord*np.array(t.get('scale',[1,1]))+np.array(t.get('offset',[0,0]))
   v=fetch(attr['POSITION'])@M
   norm=fetch(attr['NORMAL'])@M
   tri=fetch(g['indices']).astype('u4')
   parts.append((v,norm,coord,tri,material(j)))
  return parts
 return node
N=5
U=324
scale=3
K=U*scale
atlas=np.zeros((N*U,N*U,4),np.uint8)
ratios=[]
fbo=ctx.simple_framebuffer((K,K),components=4)
ctx.enable(gl.DEPTH_TEST)
fbo.use()
def clump(get,k):
 # A stand of stems, leaning outwards towards the light.
 rng=np.random.default_rng(21582+k)
 items=[]
 for j in range([28,42,36,21,39][k]):
  phi=j*2.39996323
  r=np.sqrt((j+.5)/[28,42,36,21,39][k])
  M=(Rotation.from_euler('y',phi)*Rotation.from_euler('yzx',[rng.uniform(-3.14,3.14),-.43*r,rng.uniform(-.219,.219)])).as_matrix().T
  bias=[r*np.cos(phi),0,-r*np.sin(phi)]
  scale=(1-r**3*.47)*rng.uniform(.38,.687)
  for x,n,u,f,m in get(j%4):
   mat=scale*M
   y=(x@mat+np.array(bias)*[.437,.69,.42,.61,.533][k])
   y[:,1]*=[.88,.734,1.17,.78,1.05][k]
   items.append((y,n@M,u,f,m))
 return items
def draw(node,views):
 v=np.concatenate([p[0]for p in node])
 parts=[]
 for x,n,u,faces,m in node:
  buf=ctx.buffer(np.c_[x,n,u].astype('f').tobytes())
  fi=ctx.buffer(faces.tobytes())
  vao=ctx.vertex_array(back,[(buf,'3f 3f 2f','pt','normal','uv')],fi)
  parts.append((vao,m,buf,fi))
 for view in views:
  a=np.deg2rad(view)
  pitch=.093 if len(ratios)>4 else .029
  d=np.array([np.cos(a),np.sin(a)],'f')
  R=np.array([[d[0],0,d[1]],[-pitch*d[1],1,pitch*d[0]],[-d[1],0,d[0]]],'f')
  xy=v@R.T
  lo=xy.min(0);hi=xy.max(0)
  span=(hi-lo)*1.073
  mid=np.linalg.solve(R,(hi+lo)*.5)
  back['sight'].value=tuple(d);back['span'].value=tuple(span[:2])
  back['zero'].value=tuple(mid);back['high'].value=pitch
  fbo.clear(0,0,0,0)
  for vao,m,*_ in parts:
   for j,t in enumerate(m):t.use(j)
   vao.render()
  out=np.frombuffer(fbo.read(components=4),np.uint8).reshape(K,K,4)[::-1][:,:,[2,1,0,3]].copy()
  # Filter premultiplied colour and restore unassociated alpha. Dilate into
  # fully transparent texels to prevent dark edges at lower mip levels.
  rgb=cv2.resize(out,(U,U),interpolation=cv2.INTER_AREA).astype('f')
  mask=rgb[:,:,3]
  rgb[:,:,:3]*=(255/np.maximum(mask,1))[:,:,None]
  for _ in range(3):
   holes=rgb[:,:,:3].sum(2)<.1
   rgb[holes,:3]=cv2.dilate(rgb[:,:,:3],np.ones((3,3),'u1'))[holes]
  i,j=divmod(len(ratios),N)
  atlas[U*i:U*i+U,U*j:U*j+U]=rgb.clip(0,255).astype('u1')
  ratios.append([round(float(span[0]/span[1]),4),round(float(span[1]),4),round(float(-lo[1]/span[1]+.034),4)])
 for vao,_,buf,fi in parts:
  vao.release();buf.release();fi.release()
t=monotonic()
for name,spec in [
 ('tree_small_02',[(0,[0,70,125,198,287])]),
 ('shrub_02',[(0,[19,92]),(1,[110]),(2,[119]),(3,[28])]),
 ('wild_rooibos_bush',[(0,[17,119]),(1,[14]),(2,[80])]),
 ('shrub_04',[(0,[10])]),
 ('shrub_03',[(0,[14]),(1,[102])]),
 ('grass_medium_01',[(1,[11]),(3,[85]),(9,[15])]),
 ('grass_medium_02',[(1,[25]),(2,[13]),(3,[63]),(4,[10,127])])]:
 print('Geometry',name,round(monotonic()-t,2),flush=True)
 node=load(name)
 if name=='shrub_02':
  for i in range(5):draw(clump(node,i),[i*39.7])
 else:
  for i,angles in spec:draw(node(i),angles)
 ctx.gc()
print(ratios)
(env/'clumps.json').write_text(json.dumps(ratios))
atlas[:,:,3]=np.maximum(atlas[:,:,3],2)
cv2.imwrite(str(env/'canopy.webp'),atlas,[cv2.IMWRITE_WEBP_QUALITY,93])
a=atlas[:,:,3:4].astype('f')/255
out=atlas[:,:,:3]*a+(1-a)*np.array([155,161,166])
cv2.imwrite('cache/plants.jpg',cv2.resize(out,(900,900),interpolation=cv2.INTER_AREA).astype('u1'))

