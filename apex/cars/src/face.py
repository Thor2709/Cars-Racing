"""Fitted, movable eyes and a continuous bumper recess for seven cars with lip lines."""
from form import *
from PIL import Image
# eye center height, x half spacing, look offset, iris width / 2 and vertical radius
eyes=[
 (.932,.208,.011,.095,.071),
 (1.143,.238,-.011,.11,.099),
 (1.057,.201,-.020,.1045,.0735),
 (1.213,.231,-.043,.138,.129),
 (1.15,.201,-.019,.104,.076),
 (.996,.205,-.039,.115,.077),
 (1.283,.25,.011,.100,.081),
 (1.045,.216,-.016,.103,.087)]
tones=['9b8d9f','1062ac','7fbe0f','ee6924','bb1215','76a8d7','25366b','14b6e1']
eye_color=['5076ad','4058a7','7a491c','3b9858','2879a5','389580','4684a5','94461c']
def eyeprint(b,i,h,span,bias,rx,ry):
 # rectangular projection from vehicle front to keep the irises circular even on raked panels
 W=4096 if b.hi else 1536;H=W//2
 img=np.empty((H,W,3),'uint8')
 x=((np.arange(W,dtype='f')+.5)/W-.5)*2.25
 color=np.array(list(bytes.fromhex(eye_color[i])),dtype='f')
 for j in range(0,H,128):
  y=((np.arange(j,min(j+128,H),dtype='f')+.5)/H-.5)*1.125
  white=249-24*np.clip(abs(x)/.94,0,1)**3-8*np.clip(abs(y[:,None])/.25,0,1)**2
  bg=white[...,None]+np.float32([0,2,4])
  if min(abs(y))<ry*1.12:
   Y=y[:,None]/ry;X=(abs(x-bias)-span)/rx
   X=X*np.where(x>bias,1.,-1.).astype('f')
   d=np.hypot(X,Y);az=np.arctan2(Y,X)
   cl=lambda x:np.clip(x,0,1)
   phi=az+.009*np.sin(az*17+3*d)+.004*np.sin(az*86-d*13)
   strands=(np.sin(141*phi+7*d)*.17+np.sin(207*phi-6*d)*.125+np.cos(284*phi+15*d)*.065+np.cos(45*az+3*d)*.105)
   bright=(.85+.63*Y)*(1.+strands)*np.maximum(.18,1-.89*cl((d-.84)*7))
   if i==6:bright*=np.clip(.649+.438*Y-.322*X,.189,1.44)
   col=np.float32([4,6,10])+bright[...,None]*color
   col+=np.exp(-((d-.599-.017*np.sin(phi*35))/.038)**2)[...,None]*[34,23,12]
   col+=np.exp(-((d-.899)/.023)**2)[...,None]*[6,8,15]
   pupil=.565 if i!=3 else .52
   u=cl((pupil+.012-d)*61)[...,None]
   col=col*(1-u)+u*np.float32([5,4,11])
   catches=[(.539,-.214,.094,1),(.57,-.244,.039,.86)] if i==6 else [(-.295,-.464,.11,1),(-.179,-.562,.047,.83),(.389,-.127,.023,.8)]
   for bx,by,r,k in catches:
    dist=np.hypot(X-bx,Y-by)
    w=cl((r-dist)*62+.5)*k
    col+=np.exp(-np.square(dist/(r*1.65)))[...,None]*[20,24,29]
    col+=w[...,None]*(255-col)
   q=cl((1.004-d)*101)[...,None]
   bg=bg*(1-q)+col*q
  img[j:j+len(y)]=np.clip(bg,0,255)
 b.decals['Gaze']=(Image.fromarray(img),dict(rough=.3,metal=0,coat=.04))
def edge(i,x):
 # leading edge in metres. The lid controls expression, independently of gaze.
 t=x/.72;z=abs(t)
 f=[.951+.013*z-.013*t*t-.005*t,
    1.187+.021*z-.044*z**3-.014*t-.025*np.exp(-np.abs(x-.022)*51),
    1.066-.008*z-.012*z*z-.003*t-.002*np.exp(-abs(x+.01)*28),
    1.238+.061*z-.027*z*z+.002*t-.023*np.exp(-np.abs(x)*31),
    1.251+.014*np.sin(z*2.53)-.059*z**3-.009*t-.009*np.tanh(132*(x+.021)),
    1.064+.033*np.sin(z*3.49)-.064*z**3-.013*t-.016*np.exp(-abs(x-.041)*23),
    1.33-.046*z**2.87-.009*t,
    1.078+.026*z-.009*z**3+.001*t+.036*np.exp(-((x+.006)/.028)**2)][i]
 return f
def portrait(b,i):
 # retain the exact windshield aperture from the uploaded meshes
 eh,span,bias,rx,ry=eyes[i]
 eyeprint(b,i,eh,span,bias,rx,ry)
 old=[(5,),(6,),(1,),(4,),(1,),(1,2,3),(1,5,2,6),(0,2)][i]
 panes=[p for p in b.geo if p[0] in ((1,5) if i==6 else old[:1]) and p[1]==0]
 b.geo=[p for p in b.geo if p[1] or p[0] not in old]
 b.spec('Eyelid',tones[i],.328 if i==7 else .244,.179 if i==7 else .32)
 b.blink={}
 b.spec('Brow underside','180e1c',.43,.18)
 b.spec('Brow bead','d9dee4',.19,.94)
 b.spec('Lid edge','321521' if i==4 else '151428',.24,.15)
 for m,w,v,n,uv,f in panes:
  # Each broad pane has its own depth field for continuous fitted lids and a dark lower bead.
  P=Surface(v,f,2,1,step=.0015,sigma=.42,hole=0)
  v=v.copy()
  f=f.copy()
  if np.sum(n[:,2])<0:n=-n
  tex=np.c_[.5+v[:,0]/2.25,.5+(eh-v[:,1])/1.125]
  b.add('Gaze',v,n,f,tex)
  width=v[:,0].ptp() if hasattr(v[:,0],"ptp") else np.ptp(v[:,0])
  steps=int(129*width) if b.hi else int(77*width)
  x=np.linspace(v[:,0].min()+.003,v[:,0].max()-.003,steps)
  y=edge(i,x)
  u=(x-P.offset[0])/P.step
  h=P.valid.shape[0]-1-P.valid[::-1].argmax(axis=0)
  roof=np.interp(u,np.arange(len(h)),h)*P.step+P.offset[1]-.0007
  floor=P.valid.argmax(axis=0)
  sill=np.interp(u,np.arange(len(h)),floor)*P.step+P.offset[1]
  ok=(roof>sill+.004)
  x,y,roof,sill=x[ok],y[ok],roof[ok],sill[ok]
  y=np.clip(y,sill+.001,roof-.002)
  if i==6:
   # Return the narrow lower eyelid inside the split glass. The upper
   # eyelid slides forward on blink to meet it without exposing the sclera.
   lid=sill+np.clip(.024+.016*(x/.72)**2,0,np.maximum(0.,y-sill-.007))
   ts=np.array([0.,.058,.208,.765,.96,1.])[:,None]
   b.spec('Lower lid',tones[i],.398,.143)
   b.spec('Eyelid',tones[i],.398,.143)
   b.sheet('Lower lid',P(x,sill+ts*(lid-sill),.0074+.003*np.sin(ts*pi)))
   b.tube('Lid sill',P(x,lid,.009),.0027,sides=6)
   b.spec('Lid sill','0d182c',.348,.112)
   b.tube('Platinum',P(x,sill+.002,.009),.005,sides=6)
  close=sill-.004
  def edgeMotion():
   q=b.geo[-1][2]
   point=np.interp(q[:,0],x,y)
   dest=np.interp(q[:,0],x,close)
   m=P(q[:,0],dest,.005)-P(q[:,0],point)
   b.blink[id(q)]=(m,None)
  # rolled edge casts a narrow shadow on the eye white
  t=np.array([0,.014,.04,.09,.17,.32,.5,.72,.9,.98,1.])[:,None]
  q=y+t*(roof-y)
  V=P(x,q,.005+.008*np.sin(t*pi)+.007*np.exp(-t*23))
  b.sheet('Eyelid',V)
  shut=P(x,close+t*(roof-close),.012+.017*np.sin(t*pi)+.006*np.exp(-t*16))
  new=unit(np.cross(np.gradient(shut,axis=1),np.gradient(shut,axis=0)))
  b.blink[id(b.geo[-1][2])]=((shut-V).reshape(-1,3),new.reshape(-1,3))
  if i==2:
   # The narrow horizontal crease is part of the moving eyelid.
   ref=V[6]+F*.00065
   b.tube('Brow underside',ref,.0018,sides=6)
   arr=b.geo[-1][2]
   b.blink[id(arr)]=(np.repeat(shut[6]-V[6],len(arr)//len(x),axis=0),None)
  rad=.009 if i in (4,5) else (.0027 if i==2 else .005)
  b.tube('Lid edge',P(x,y,.012),rad,sides=8);edgeMotion()
  b.tube('Brow underside',P(x,y-.004,.005),rad*.8,sides=6);edgeMotion()
  if i in (4,5,6):
   b.tube('Lid edge',P(x,roof-.007,.007),.009 if i!=6 else .005,sides=7)
  if i==6:b.tube('Brow bead',P(x,y+.006,.016),.0018,sides=6);edgeMotion()
  if i==5:
   for s in (-1,1):
    for k in range(3):
     xx=s*(.53+k*.034)
     yy=np.interp(xx,x,y)
     p=P(xx,yy,.013)
     b.tube('Lid edge',[p,p+R*.017*s+F*.012+U*.008,p+R*.032*s+F*.018+U*(.036-.006*k)],np.linspace(.0065,.0006,8),8,sides=6)
     edgeMotion()
 b.extra['gaze']=[bias,eh,2.25,1.125]
 if i==4:b.extra['gaze'].append(.061)
 if i==5:b.extra['gaze'].append(.046)
def setup(b):
 portrait(b,b.i)

 if b.i==4:
  from lips import replace
  from fairing import speedy
  speedy(b)
  replace(b)
 elif b.i in [0,1,2,3,5]:
  from fascia import rebuild
  rebuild(b)
 elif b.i!=6:smile(b,b.i)
# aperture half extent, vertical center of old slit, upper arc, opening, curl, bias, enamel height, enamel width
specs=[(.414,.314,.329,.061,.047,.014,.41,.81),
      (.47,.498,.53,.074,.019,.007,.48,.89),
      (.426,.395,.444,.099,.049,.006,.278,.807),
      (.394,.409,.48,.137,-.116,.004,.019,.871),
      (.428,.500,.525,.058,.016,-.015,.42,.82),
      (.268,.39,.414,.014,.046,-.006,.025,.823),None,
      (.493,.4,.454,.016,.006,.0003,.0,.823)]
def smile(b,i):
 if i==7:
  from fairing import king
  king(b)
  from reface import rebuild
  fair=rebuild(b)
 m,_,v,n,uv,f=b.prime
 a,H,T,h,curl,bias,teeth,ew=specs[i]
 P=Surface(v,f,2,1,box=(-.885,H-.24,1.77,.49),step=.0018,hole=.008)
 # Build a fair surface across the original narrow slit. Exclude the cavity triangles.
 D=cv2.morphologyEx(P.D,cv2.MORPH_CLOSE,np.ones((59,1),'uint8'))
 if i in [3,5,7]:
  y=np.arange(len(D))[:,None]*P.step-.24
  x=np.arange(D.shape[1])*P.step-.885
  transition=np.clip((.109-np.abs(y))/.072,0,1)*np.clip((.528-np.abs(x))/.206,0,1)
  interp=D[69]+(D[188]-D[69])*((y+.116)/.214)
  maxdelta=.07 if i in [5,7] else .028
  D+=np.clip(interp-D+.011,0,maxdelta)*transition
 P.D=cv2.GaussianBlur(D,(0,0),11,13)
 if i==7:P.sample=lambda x,y:fair(*np.broadcast_arrays(x,y))
 def rows(x):
  t=x/a
  q=np.clip(1.-t*t,0,1)
  u=T+curl*t*t+bias*t
  if i==4:u+=.014*np.sin(3.1*t)
  if i==7:u-=.003*np.cos(4.*t)
  return u,h*q**.77
 # Upper gutter, curved cheeks and a rolled lower bumper. The old panel is pushed into a recess.
 def sculpted(x,y):
  u,d=rows(x)
  t=x/a;w=np.clip((1.09-abs(t))*5.7,0,1)
  delta=np.minimum(u-y,y+d-u)
  t1=np.clip((delta+.055)/.067,0,1)
  rad=np.sqrt(((np.abs(x)-a)*.72)**2+(y-u)**2)
  crease=.0125*np.exp(-(rad/.037)**2)
  roll=.012*np.exp(-((y+d-u+.05)/.048)**2)+.007*np.exp(-((y-u-.035)/.045)**2)
  if i==7:roll=roll*.172
  return P.sample(x,y)+w*(roll-(.051*t1*t1*(3-2*t1)))-crease
 x,y,z=v.T
 u,gap=rows(x)
 mask=(np.abs(x)<a+.164)&(abs(y-H)<.209)&(z>P.sample(x,y)-.125)
 blend=np.minimum(np.clip((a+.12-abs(x))/.105,0,1),np.clip((.148-abs(y-H))/.077,0,1))
 if i==7:blend=np.clip((.547-abs(x))/.063,0,1)*np.clip((.096-abs(y-H))/.03,0,1)
 if i in (4,3):blend*=np.clip((H+.141-y)/.053,0,1)
 blend*=mask*np.clip((z-P.sample(x,y)+(.045 if i in [0,1,2] else .106))/.035,0,1)
 k=np.flatnonzero(blend>0)
 X=x[k];Y=y[k];alpha=blend[k]
 depth=sculpted(X,Y)
 z[k]+=alpha*(depth-z[k])
 eps=.0015
 gradx=(sculpted(X+eps,Y)-sculpted(X-eps,Y))/(2*eps)
 grady=(sculpted(X,Y+eps)-sculpted(X,Y-eps))/(2*eps)
 face=unit(np.c_[-gradx,-grady,np.ones(len(k))])
 n[k]=unit(n[k]+(face-n[k])*alpha[:,None])
 # Convex, shaded tooth band with recessed sides and a curved dark gum edge.
 def band(name,lower,upper,span,lift,bulge=0,shift=0,count=7,taper=0):
  t,s=np.meshgrid(np.linspace(-span,span,115 if b.hi else 71),np.linspace(0,1,count))
  x=a*(t+shift);y0,d=rows(x)
  ramp=1.-taper*(t/span)**4
  y=y0-d*(upper+(lower-upper)*s*ramp)
  offset=lift+bulge*np.sin(np.pi*s)-.005*(t/span)**6
  z=P.sample(x,y)+offset
  V=np.stack((x,y,z),2)
  b.sheet(name,V,flip=True)
 b.spec('Throat','120915',.64,.015)
 b.spec('Gum','482031',.56,.04)
 b.spec('Ivory','f0ecdc',.34,.02)
 b.spec('Dentin','b1a6a5',.37,.05)
 b.spec('Bounce','622d41',.67,.0)
 band('Throat',1.38,-.305,1.01,-.031,-.012,count=8)
 band('Throat',1.01,-.007,.998,-.005,-.005,count=11)
 band('Gum',.14,.015,.939,-.004)
 if teeth>.08:
  band('Dentin',teeth+.036,.046,ew,-.002,.001,shift=.004,taper=.58)
  band('Ivory',teeth,.039,ew-.018,.0002,.0026,shift=.004,taper=.6)
 if i in [0,1,2,4,5]:
  band('Bounce',.973,.818,.785,-.004,.002,taper=.97)
