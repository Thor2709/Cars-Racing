"""A tiny original parametric seated audience. Four views per person rendered into a WebGL impostor atlas."""
import math,os,random
import numpy as np,moderngl as gl
import cv2
from scipy.spatial.transform import Rotation as Rot
vec=np.asarray
norm=np.linalg.norm
def c(hex):
 return vec(bytes.fromhex(hex).hex() if False else list(bytes.fromhex(hex)))/255.
R=random.Random(358)
def sphere(n,m):
 v=np.linspace(.0001,np.pi-.0001,m)
 u=np.arange(n+1)*2*np.pi/n
 x=np.sin(v)[:,None]*np.cos(u)
 y=np.cos(v)[:,None]*np.ones_like(u)
 z=np.sin(v)[:,None]*np.sin(u)
 P=np.stack((x,y,z),-1).reshape(-1,3)
 k=np.arange(n)[None,:]+(n+1)*np.arange(m-1)[:,None]
 F=np.stack((k,k+1,k+n+1,k+n+1,k+1,k+n+2),-1).ravel()
 return P,F
P,F=sphere(13,11)
Q,G=sphere(8,7)
def ball(x,r,col,axis=None,big=False):
 v,f=(P,F)if big else (Q,G)
 x=vec(x);p=v*r
 n=v/r
 if axis is not None:
  axis=vec(axis)/norm(axis)
  a=np.array([1,0,0]) if abs(axis[0])<.8 else np.array([0.,0.,1.])
  b=np.cross(a,axis);b/=norm(b)
  m=np.stack([np.cross(axis,b),axis,b])
  p=p@m;n=n@m
 lines.append(np.c_[x+p,n/norm(n,axis=-1,keepdims=True),np.broadcast_to(col,p.shape)][f])
def limb(a,b,r,col):
 d=vec(b)-vec(a)
 if norm(d)<.001:return
 ball((vec(a)+vec(b))*.5,[r,.5*norm(d)+r*.5,r],col,d)
def rand(a,b):return R.uniform(a,b)
def body(i):
 global lines
 lines=[]
 shirt=c(R.choice(['ff6b0c','f05308','ff7b0d','ff5505','ed6520','f57428','f15c05','12172a','2a314b','e5e6dd','161920','243151','105f9c','f58519','ff5a08','c21914','fad6be','ed7825','f59431','373743','f8780b','f95801','e87516','ff7f21','f36812']))
 skin=c(R.choice(['eeb289','e4a37c','f6c49c','d99464','e1aa82','d9aa88','a16851','fac19e','794838']))
 hair=c(R.choice(['34251f','161515','47392d','633c27','c69b58','977c4c','6e5035','b1a18a']))
 pants=c(R.choice(['2d405c','515458','272627','131e35','22405d','b09d83','b8b19a','444758']))
 cap=c(R.choice(['ff8209','fa7608','fb6010','171a32','303553','ecf0e7','1973a4']))
 shoe=c(R.choice(['191c21','b0b1b6','e9e8de']))
 official=i>=48
 seated=i<32
 crew=i>=52
 crouch=56<=i<60
 shorts=R.random()<.47
 if official:
  cap=c(['f2f1eb','fc5f01','ea580c','202b43'][i%4])
  shirt=c('ff5a0a') if i<52 else c(['21599d','f91e24','333f52','192741'][i%4])
  pants=shirt*.91;shorts=False
  shoe=c('292d31')
 hx=rand(-.042,.042);hz=rand(-.08,.095)
 if crew:
  cap=shirt*.77
  hx=rand(-.061,.061)
  hz=rand(.198,.248) if crouch else rand(.07,.155)
 hip=.48 if seated else .538 if crouch else .888
 for side in [-1,1]:
  a=[.1*side,hip,0]
  b=[side*rand(.122,.171),.50,.35] if seated else [side*.109,.509,.07]
  d=[side*.161,.126,.359] if seated else [side*.143,.11,.03]
  if crouch:
   b=[-.152,.11,.067] if side<0 else [.146,.527,.351]
   d=[-.157,.119,-.309] if side<0 else [.164,.112,.287]
  elif crew:
   b=[side*.132,.492,.123+side*.073]
   d=[side*.166,.112,side*.212]
  limb(a,b,.093,pants);limb(b,d,.062,skin if shorts else pants)
  ball([d[0],.067,d[2]+.037],[.064,.065,.128],shoe)
  ball([d[0],.021,d[2]+.054],[.066,.021,.12],shoe*.61)
  if official and not crew:
   limb([side*.129,.265,.051],[side*.126,.297,.054],.068,c('e8e8d9'))
   limb([side*.127,.321,.055],[side*.126,.337,.055],.068,c('e8e8d9'))
  if shorts:limb([d[0],d[1]*.71,d[2]],[d[0],.171,d[2]],.055,shoe)
 ball([0,hip+.031,0],[.186,.116,.148],pants)
 w=rand(.161,.19)
 ball([hx*.44,hip+.266,hz*.49],[w,.313,.128],shirt,[hx*.84,.51,hz*.8],True)
 ball([hx*.88,hip+.439,hz*.79],[w+.034,.109,.118],shirt)
 if official:
  ball([0,hip+.087,0],[.195,.039,.146],c('353744'))
  ball([0,hip+.339,0],[.207,.028,.135],c('dedfdc'))
  ball([.089,hip+.426,.092],[.049,.062,.034],c('1e2229'))
 ball([hx,hip+.314,.111+hz*.59],[.07,.03,.009],.61*c('fdf2ef'))
 limb([hx,hip+.508,hz*.91],[hx,hip+.587,hz],.063,skin*.888)
 a=rand(-.39,.39);M=Rot.from_euler('y',a).as_matrix()
 pos=np.array([hx,hip+.665,hz+.026])
 def local(a):return pos+M@a
 ball(pos,[.093,.125,.102],skin,big=True)
 ball(local([0,-.047,.064]),[.078,.069,.048],skin*.954)
 ball(local([0,-.019,.099]),[.016,.024,.026],skin*.91)
 ball(local([0,-.054,.109]),[.026,.007,.006],skin*.498)
 ball(local([0,.049,-.024]),[.104,.091,.104],hair,big=True)
 if R.random()<.32:ball(local([0,-.046,-.064]),[.115,.178,.068],hair)
 specs=R.random()<.59
 for side in (-1,1):
  ball(local([side*.093,-.015,0]),[.017,.032,.019],skin)
  if specs:ball(local([side*.042,.007,.094]),[.044,.026,.015],c('141e29'))
  else:ball(local([side*.033,.012,.097]),[.014,.007,.006],c('2d2624'))
 if crew:
  # Full helmet, dark visor, radio, lower chin cover and glove cuffs.
  ball(local([0,.015,.0]),[.137,.16,.146],shirt*.741,big=True)
  ball(local([0,.019,.068]),[.135,.078,.113],c('0f1926'),big=True)
  ball(local([0,.042,.101]),[.131,.027,.084],c('475b73'))
  ball(local([0,-.071,.059]),[.112,.052,.103],shirt*.92)
  ball(local([0,-.074,.152]),[.066,.017,.023],c('171d29'))
  for sign in (-1,1):
   ball(local([sign*.128,.0,.007]),[.019,.044,.056],c('1a2231'))
   ball(local([sign*.14,.0,.008]),[.012,.024,.027],c('c5c9cc'))
  limb([-.109,hip+.446,-.024],[-.133,hip+.548,.035],.018,c('262f38'))
 elif R.random()<.696 or official:
  ball(local([0,.088,-.006]),[.116,.072,.117],cap)
  ball(local([0,.055,.097]),[.102,.009,.087],cap*.844)
  ball(local([0,.094,.10]),[.031,.016,.007],c('f7f3dd'))
 for side in (-1,1):
  shoulder=[.188*side+hx,hip+.426,hz*.94]
  if crouch:
   elbow=[side*.243,hip+.216,.337]
   hand=[side*.099,hip+.099,.574]
  elif crew:
   elbow=[side*.237,hip+.208,.113]
   hand=[side*.086,hip+.189,.327]
  elif R.random()<(.26 if seated else .62) and not official:
   elbow=[rand(.238,.33)*side,hip+rand(.545,.67),.086]
   hand=[rand(.129,.386)*side,hip+rand(.832,.953),.027]
  elif R.random()<.26:
   elbow=[.245*side,hip+.211,.165]
   hand=[.123*side,hip+.502,.254]
  elif seated:
   elbow=[.219*side,hip+.158,.117]
   hand=[.123*side,hip+.099,.355]
  else:
   elbow=[.227*side,hip+.153,.048]
   hand=[.229*side,hip-.111,.106]
  limb(shoulder,elbow,.052,shirt if official else skin)
  limb(shoulder,np.array(shoulder)*.41+np.array(elbow)*.59,.076,shirt)
  limb(elbow,hand,.045,shirt if official else skin)
  ball(hand,[.049,.061,.048],c('191e26') if crew else skin)
 if crouch:
  limb([0,hip+.126,.454],[0,hip+.126,.692],.068,c('555c69'))
  limb([0,hip+.126,.689],[0,hip+.126,.783],.033,c('27292d'))
  limb([0,hip+.139,.528],[0,hip-.041,.497],.033,c('121521'))
 return np.concatenate(lines).astype('f')
def build():
 ctx=gl.create_standalone_context(backend='egl')
 prog=ctx.program(vertex_shader="""#version 330
 in vec3 P,N,C;
 out vec3 normal,shade;
 out float y;
 uniform vec2 rot;
 void main(){
 mat3 r=mat3(rot.x,0.,-rot.y, 0.,1.,0., rot.y,0.,rot.x);
 vec3 p=r*P;
 normal=r*N;
 shade=C;y=P.y;
 gl_Position=vec4(p.x*1.97,P.y-.989,-p.z,1.);
 }""",fragment_shader="""#version 330
 in vec3 normal,shade;
 in float y;
 out vec4 rgba;
 void main(){
 vec3 n=normalize(normal);
 float ambient=.714+.11*n.y;
 float sun=.344*max(0.,dot(n,normalize(vec3(-.345,.668,.58))));
 float ao=.551+.45*smoothstep(.12,.93,y);
 rgba=vec4(shade*(ambient+sun)*ao,1.);
 }""")
 width=128
 pix=width*2
 fb=ctx.simple_framebuffer((pix,pix*2),components=4)
 ctx.enable(gl.DEPTH_TEST)
 grid=np.zeros((width*2*16,width*16,4),'u1')
 for i in range(64):
  mesh=body(i)
  gpu=ctx.buffer(mesh)
  obj=ctx.vertex_array(prog,[(gpu,'3f 3f 3f','P','N','C')])
  for k in range(4):
   theta=k*math.pi/3
   prog['rot']=(math.cos(theta),math.sin(theta))
   fb.use();fb.clear(0,0,0,0)
   obj.render(gl.TRIANGLES)
   a=np.frombuffer(fb.read(components=4),'u1').reshape(pix*2,pix,4)[::-1]
   tile=cv2.resize(a,(width,width*2),interpolation=cv2.INTER_AREA)
   j=i*4+k;r,c=divmod(j,16)
   grid[r*width*2:(r+1)*width*2,c*width:(c+1)*width]=tile[:,:,[2,1,0,3]]
  obj.release();gpu.release()
 grid[:,:,3]=np.maximum(grid[:,:,3],1)
 cv2.imwrite('../build/env/supporters.webp',grid,[cv2.IMWRITE_WEBP_QUALITY,88])
 print('Parametric audience atlas',grid.shape)
if __name__=='__main__':build()

