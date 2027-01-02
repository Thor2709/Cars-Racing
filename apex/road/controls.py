"""Driver controls, drawn in the body coordinate system.
The hub and needle pivots are separate, unscaled nodes parented to Shell.
Forward is -x during modelling and -Z after the glTF axis conversion.
"""
from forms import *
from transfer import layouts
from panels import squircle
import json
clusters=json.loads((root/'cluster.json').read_text())

def graphic(b,key,ctr,u,v,normal,mat='Art'):
 # The artwork is right-reading from the seat in the finished GLB.
 x,y,w,h=layouts[key]
 if key in ('dial','rotor'):
  crop=min(h,w)
  x+=(w-crop)/2;y+=(h-crop)/2;w=h=crop
 q,t=uvgrid(2,2)
 xyz=np.asarray(ctr)+(q-.5)[...,None]*u+(t-.5)[...,None]*v
 b.sheet(mat,xyz,normal,uv=P(x+w*q,y+h*(1-t))/4096.)
def quad(b,mat,c,u,v,n):
 q,t=uvgrid(1,1)
 b.sheet(mat,c+(q-.5)[...,None]*u+(t-.5)[...,None]*v,n)
def polar(n):
 a=np.linspace(0.,2*pi,n+1)
 return np.c_[np.sin(a),np.cos(a)]
def outer(v,r):
 return v*np.asarray(r)[...,None]
def frame(p,n):
 R=P(0,0,1.)
 V=unit(np.cross(R,n))
 return R,V,lambda u,v,h=0:p+outer(R,u)+outer(V,v)+outer(n,h)
def outline(b,mat,c,n,w,h,r,e=.72):
 R,V,f=frame(c,n)
 path=squircle(0,0,w,h,32,e)
 b.tube(mat,f(*path.T),r,6,True,n)
def dial(b,p,n,radius,kind):
 i=b.slot;R,V,f=frame(p,n)
 old=i in (10,11);virtual=i>=13
 frameMetal='Bright' if old or i==12 else 'Gunmetal' if virtual else 'Rubber'
 r=radius
 if not virtual:
  b.lathe('Gloss',p,n,[(-23.,r-.87),(1.,r),(3.,r-.81),(4.,r-3.),(-4.,r-4.),(-4.,.01)],42)
  b.lathe(frameMetal,p,n,[(.48,r),(3.,r),(5.,r-1.6),(5.53,r-3.5),(4.53,r-4.1),(2.,r-4.7)],46)
  r-=4.1
 else:
  b.rod('Gloss',p-n*3,p+n*.2,r,40)
 # Instrument face and moving pointer. The centre bore and pivot axis
 # are the only inputs required by the viewer. Angles come from the art.
 isTach=kind=='tach'
 name='TachHand' if isTach else 'SpeedHand'
 maximum,inc,unitName,first,last,*red=clusters[b.a][kind]
 dialC=p+n*(1.3 if virtual else .86)
 graphic(b,'rotor'if isTach else'dial',dialC,2*r*R,2*r*V,n,'Gauges')
 depth=1.66 if virtual else 3.36
 pos=dialC+n*depth
 b.part=name;b.origins[name]=pos
 a=first*pi/180.
 d=R*np.sin(a)+V*np.cos(a)
 s=R*np.cos(a)-V*np.sin(a)
 mat='Ivory' if old or i==12 else 'Needle'
 if virtual:
  b.tube(mat,[pos+d*radius*.52,pos+d*r*.92],1.56,5,axis=n)
 else:
  b.tube(mat,[pos-d*radius*.217,pos,pos+d*r*.89],[2.,1.9,.612],6,axis=n)
  b.rod('Satin'if i==12 else 'Well',pos-n*2.1,pos+n*2.7,7.87,14)
  b.rod('Steel'if old else 'Shadow',pos+n*2.6,pos+n*3.4,6.04,13)
 b.part='Shell'
 b.rig['cockpit'][kind]=[float(maximum),np.deg2rad(last-first),unitName]
def auxiliary(b,p,n,r,angle,accent=False):
 # Small pressure, fuel, temperature and clock movements. Decorative.
 R,V,f=frame(p,n)
 old=b.slot in (10,11)
 b.lathe('Bright' if old else 'Rubber',p,n,[(-13.,r-.6),(1.,r),(3.7,r-2.),(1.77,r-4.)],25)
 b.rod('Gloss',p-n*2,p+n*1.63,r-3.4,23)
 for j in range(11):
  a=(j-5.)*.258
  T=R*np.sin(a)+V*np.cos(a)
  c=p+n*1.93+T*r*.691
  quad(b,'Needle'if j>8 and accent else 'Ivory',c,(R*np.cos(a)-V*np.sin(a))*1.19,T*(6 if j%2==0 else 3.),n)
 b.tube('Ivory' if old else 'Needle',[p+n*2.4,f(r*.635*np.sin(angle),r*.635*np.cos(angle),2.51)],1.,5)
 b.rod('Rubber',p+n*2.25,p+n*4.1,4.,9)
def panel(b,deck,H,z):
 i=b.slot
 theta=np.deg2rad([17,15,13,13,17,13,15][b.a])
 n=P(np.cos(theta),np.sin(theta),0.)
 c=P(deck,H,z)
 R,V,f=frame(c,n)
 b.rig['cockpit']['needleAxis']=n[::-1].tolist()
 # The hood of the panel is open on the driver's side.
 wid=[439.,467.,504.,499.,398.,373.,439.][b.a]
 tall=[164.,167.,188.,191.,174.,175.,176.][b.a]
 if i in (8,9,10,11,12,14):
  sx=np.linspace(-1.,1.,41);q=np.linspace(0.,1.,6)[:,None]
  roll=1.-np.abs(sx)**(5. if i in (8,11)else 3.5)
  rise=-.03+(roll**.5)*.57
  brow=f(.54*wid*sx,tall*rise-57.*(1.-q)**2,-87.+q*105.)
  b.sheet('Dash',brow,[0,1,0])
  b.tube('Leather',brow[-1],7.52,7,axis=n)
  b.tube('Suede',brow[-1]-V*6.,1.77,5,axis=n)
 b.ball('Gloss' if i>=13 else 'Dash',c-n*39,[69,tall,wid],24,12,rot(2,theta),.402 if i>=12 else .588)
 if i==13:
  b.box('Gloss',c-n*10,[16,tall+21,wid+20],7,rot(2,theta))
  outline(b,'Gunmetal',c,n,wid+8.,tall+12.,3.1,.266)
  outline(b,'Halo',c,n,wid,tall,1.13,.27)
 if i==9:
  # 930 has the larger tachometer in the middle and the speedometer
  # on the right. Smaller units wrap around both sides of the binnacle.
  dial(b,f(107.,-3.),n,49.,'speed')
  dial(b,c,n,58.,'tach')
  for k,x in enumerate([-188.,-104.,193.]):auxiliary(b,f(x,-14.,x*x*.0004),n,38.5 if k!=1 else 45,[.26,-.41,.84][k],k==1)
 else:
  r=[58.,59.,62.,61.,66.,59.,61.][b.a]
  sep=[63.,0.,72.,75.,69.,69.,74.][b.a]
  if i in (10,11):
   for sg in (-1.,1.):
    for j in range(2):auxiliary(b,f(sg*(174.-j*9.),-32.+j*75.),n,35.5,sg*(j-.37),j)
  if i==12:
   for sg in (-1.,1.):
    auxiliary(b,f(sg*160.,-14.,6.),n,25.,sg*.54,sg==1)
    b.rod('Well',f(sg*159.,32.,3.),f(sg*159.,32.,5.),13.42,18)
  if i in (8,14):
   for sg in (-1.,1.):auxiliary(b,f(sg*167.,-8.),n,39.,sg*.479,sg==1)
  if i==10 or i==11:
   # Pair of separate warning telltales between the large instruments.
   for a,mat in [(-18.,'Amber'),(12.,'Flag'),(42.,'Bead')]:
    p=f(0.,a,0.)
    b.rod('Bright',p-n*9.,p+n*2.,6.1,10);b.rod(mat,p+n*1.7,p+n*2.9,4.2,10)
  dial(b,f(-sep,2.),n,r,'speed')
  dial(b,f(sep,2.),n,r,'tach')
  if i>=13:
   for j in (-1.,1.):quad(b,'Halo',f(j*sep,70.,1.2),R*36,V*1.41,n)
 return n
def wheel(b,ctr,z,deck):
 i=b.slot;old=i in (10,11)
 data=clusters[b.a]
 tilt=np.deg2rad([19.,18.,22.,18.,18.,17.,21.][b.a])
 axis=P(np.cos(tilt),np.sin(tilt),0.)
 b.rig['cockpit'].update(steeringAxis=axis[::-1].tolist(),ratio=data['ratio'])
 R,V,f=frame(ctr,axis)
 radius=data['diameter']*.5-[15.,15.,11.,14.,17.,18.,17.][b.a]
 # Fixed column and stalks.
 end=ctr-axis*54.
 b.rod('Well',P(deck-45.,end[1]-(111. if i==9 else 86.),z),end,31. if i==9 else 38.,18)
 b.lathe('Gloss',end,axis,[(-52.,43.),(-16.,51.),(-7.,51.),(0.,45.),(.5,25.)],24)
 for sg in (-1,1):
  if i==10 and sg<0:continue
  path=[f(40*sg,0,-89),f(71*sg,7,-89),f(139*sg,34,-76)]
  b.tube('Bright' if old else 'Dash',path,4. if old else 8.,8)
  b.ball('Gloss',path[-1],[16,22,46],10,6,pow=.712)
  if i>=13:
   b.ball('Alloy',f(116*sg,7,-42),[17.,129.,31.],11,7,rot(2,tilt),.6)
   quad(b,'Gloss',f(116*sg,48,-31.),R*13.,V*1.65,axis)
   if sg==1:quad(b,'Gloss',f(116*sg,48,-30.85),R*1.65,V*12.,axis)
 b.origins['Steering']=ctr
 b.part='Steering'
 # Leather wrap, heel flat on the modern Vantage, and a thinner wooden
 # DB5 rim with metal rivets at both halves of its circumference.
 a=np.linspace(0.,2*pi,73 if b.detail>1 else 57)
 d=V*np.cos(a[:,None])+R*np.sin(a[:,None])
 stem=13. if i==10 else 15. if i<12 else 18.
 grip=stem+(0 if old else 2.9)*np.exp(-((abs(np.cos(a))-.381)/.19)**2)
 loop=ctr+d*radius
 if i==13:
  loop+=V*outer(P(1.,1.,1.),np.maximum(0.,-radius*.885-np.cos(a)*radius))
 b.tube('Oak' if i==10 else 'Leather',loop,grip,10,True,axis)
 if i==10:
  b.tube('Wood',loop-9.*d+axis*8.,1.52,6,True,axis)
  for a0 in np.linspace(0.,2*pi,24,endpoint=False):
   p=ctr+radius*(R*np.sin(a0)+V*np.cos(a0))
   b.rod('Bright',p+axis*11.67,p+axis*13.88,2.88,7)
 else:
  cord='Gold' if i==13 else 'Suede' if i!=14 else 'Gunmetal'
  b.tube(cord,loop-outer(d,grip*.84)+outer(axis,grip*.544),1.11,5,True,axis)
  if i>=12 and b.detail>1:
   for k in range(2,len(loop)-2):
    p=loop[k]-d[k]*grip[k]*.892+axis*grip[k]*.427
    side=R*np.cos(a[k])-V*np.sin(a[k])
    b.tube('Bead',[p-3.*side,p+2.7*axis+2.*d[k]+2.*side],.54,4)
 # Wheel spokes use curved sections with a genuinely narrower waist.
 spokeAngles=[-75.,75.,180.] if i==10 else [-75.,75.,-113.,113.] if i<10 else [-91.,91.,180.]
 for angle in spokeAngles:
  t=np.deg2rad(angle);U=V*np.cos(t)+R*np.sin(t);L=R*np.cos(t)-V*np.sin(t)
  w=13.4 if old else 18. if i<10 else 27.
  if i==10:w=10.7
  cross=polar(10);U0=ctr-axis*6.
  g=[]
  for u,s,x in [(.134,1.64,-11),(.42,1.37,-5),(.59,1.,-1),(.815,.846,1.),(.986,1.18,3.)]:
   g.append(U0+U*(radius*u)+axis*x+outer(L,w*s*cross[:,0])+outer(axis,(6. if old else 12.)*cross[:,1]))
  g=np.stack(g)
  b.sheet('Alloy' if i==11 else 'Dash' if old else 'Leather',g,g-g[:,:-1].mean(1)[:,None,:],loop=[1])
  if old:
   b.tube('Shadow' if i==11 else 'Gloss',[U0+axis*6.+U*r for r in [41.,92.,143.]],2.,6)
   if i==11:
    for k in (-1.,1.):b.tube('Steel',[U0+axis*6.+U*r+L*6.7*k for r in [41.,82.,149.]],1.12,5)
  elif i>=12:
   def facet(x,y,h):return U0+L*x+U*y+axis*h
   b.tube('Gunmetal'if i==13 else 'Alloy',[facet(w*x,y,h)for x,y,h in [(.81,58.,10.),(.76,106.,11.),(.69,127.,11.),(.73,154.,12.)]],3.61,6)
   if abs(angle)<100 and i>=13:
    b.ball('Gloss',facet(0,109.,12.),[14,38,66],12,5,rot(2,tilt),.527)
    for j in range(3):
     q=facet(2,92.+j*16,19.4)
     quad(b,'Ink',q,R*7,V*1.54,axis)
     quad(b,'Suede',q+L*8.,R*12,V*4.,axis)
 if old:
  b.lathe('Bright' if i==10 else 'Alloy',ctr,axis,[(-46.,36.),(-25.,43.),(6.,42.),(9.,41.),(10.,30.)],36)
  b.rod('Gloss',ctr+axis*8.,ctr+axis*11.,34.,26)
  if i==10:
   for j in range(6):
    p=f(38.*np.sin(j*pi/3),38.*np.cos(j*pi/3),8.)
    b.rod('Steel',p,p+axis*2.7,2.1,6)
  graphic(b,'crest',ctr+axis*11.8,R*50.,V*32.,axis)
 else:
  w,h=[(199,111),(190,113),(0,0),(0,0),(162,137),(142,134),(141,139)][b.a]
  b.ball('Leather',ctr+axis*1.,[77,h,w],23,11,rot(2,tilt),.56 if i<10 else .78)
  outline(b,'Suede'if i!=14 else'Gunmetal',ctr+axis*22.,axis,w*.893,h*.877,2.78,.56 if i<10 else .903)
  if i==12:
   b.lathe('Bright',ctr,axis,[(25.,66.),(38.,62.),(39.,60.),(37.,59.)],45)
   b.rod('Leather',ctr+axis*27.,ctr+axis*39.9,59.,39)
  u=88. if i<10 else 64. if i==12 else 84. if i<14 else 72.
  graphic(b,'crest',ctr+axis*40.03,R*u,V*u*.64625,axis)
 b.part='Shell'
def vent(b,x,y,z,w,h,bright):
 n=P(1.,0,0)
 c=P(x,y,z)
 b.box('Well',c,[18.,h,w],6.)
 outline(b,'Satin'if bright else'Shadow',c+P(9.,0,0),n,w,h,2.61,.391)
 for j in np.linspace(9.,h-10.,max(3,int(h/12.))):
  b.box('Gunmetal'if bright else'Suede',c+P(9.4,j-.5*h,0),[9.,2.4,w-14.],.63)
 for j in [-.29,.0,.29]:
  b.box('Shadow',c+P(8.,0,j*w),[5.,h-6.,3.16],.7)
 b.box('Satin',c+P(12.5,0,0),[7.,9.,22.],2.)
def display(b,c,R,V,n,width,height):
 # Mesh UVs are 0..1. In the race the instrument layer drives this
 # panel directly from the car state and measured centre line.
 u,v=uvgrid(1,1)
 b.sheet('Driver display',c+outer(R,(u-.5)*width)+outer(V,(v-.5)*height),n,uv=P(u,1.-v))
def tunnel(b,x0,H,w,seat):
 # Shape of the console. The gear lever (or selector) has its own foot,
 # gaiter, shift pattern and input drum. Switches follow the console slope.
 i=b.slot
 old=i in (10,11)
 z=np.linspace(-1,1,7)[None,:]
 mats=('Hide','Russet','Leather','Leather','Steel','Gloss','Wood')
 top=mats[b.a]
 a=P(x0-46,H+41,0);j0=P(x0+206,649,0)
 def slider(t):return lerp(a,j0,np.asarray(t)[...,None])+P(-25.,-21.,0.)*np.asarray(4*t*(1.-t))[...,None]
 t=np.linspace(0,1.,11)[:,None]
 width=146. if i>=12 else 117.
 edge=width*(1.-t*.215)
 line=slider(t)+P(0,-z**6*8.,z*edge)
 b.sheet(top,line,[.844,.557,0])
 for sg in (-1,1):
  side=line[:,0 if sg<0 else -1]
  b.tube('Bright'if i>=11 else 'Gloss',side,4.,6)
  below=side.copy();below[:,1]=468
  b.sheet('Leather',np.stack([side,below]),[0,0,sg])
 if i==13:
  # Current AM6 has a wide central display below a single horizontal
  # opening. The flat display is dark until its controls receive power.
  axis=unit(P(1.,.71,0.));R,V,f=frame(slider(.435)+axis*33.,axis)
  b.box('Gloss',f(0,0),[15.,141.,271.],6,rot(2,.619))
  outline(b,'Satin',f(0,0,7.9),axis,267.,137.,2.,.231)
  display(b,f(0,0,8.41),R,V,axis,251.,117.)
 else:
  for j in range(3):
   p=slider(.46+j*.173)
   n=unit(P(1.,.551,.0))
   for sg in (-1,1):
    q=p+P(0.,0.,sg*width*.552)
    b.rod('Gloss',q-n*11.,q+n*14.,15.,11)
    b.rod('Steel' if j!=1 else 'Satin',q+n*12.,q+n*16.,12.,11)
    b.tube('Ivory',[q+n*16.,q+n*16.+P(-3.,6.,.5)],.9,4)
   b.box('Shadow',p,[29,21,79.],6.,rot(2,.503))
   b.tube('Bead',[p+P(13.,8.,-34.),p+P(13.,8.,27.)],1.17,5)
 point=min(x0+328.,seat-295.)
 base=P(point,639.,0)
 b.box(top,base+[77.,-34.,0],[496.,83.,width*1.63],21.)
 if i<=12:
  b.box('Steel'if old else'Gloss',base+[0.,5.,0.],[149,29,127],12.)
  b.lathe('Leather',base,P(0,1,0),[(12.,57.),(26.,61.),(30.,47.),(40.,50.),(45.,34.),(56.,36.),(59.,19.),(67.,13.)],19)
  head=base+P(18.,128. if old else 117.,0.)
  b.rod('Bright',base+[0.,44.,0],head,8.4,10)
  b.ball('Oak'if i==10 else 'Gloss',head,[57,59,53],14,7)
  b.rod('Shadow',head+P(0,23.,0),head+P(0,28.,0),19.,18)
  graphic(b,'hand',head+P(0.,28.8,0.),P(0,0,89),P(-24,0,0),P(0,1,0))
 else:
  b.box('Gloss',base+P(48.,13.,0),[222.,23.,172.],9.)
  b.ball('Satin',base+P(-38.,54.,-28.),[84.,69.,48.],13,7,pow=.52)
  b.ball('Gloss',base+P(-29.,61.,-27.),[62.,59.,42.],13,7,pow=.578)
  graphic(b,'hand',base+P(-25.,91.8,-26.),P(0,0,39.),P(-11.,0,0),P(0,1,0))
  p=base+P(23.,26.,41.)
  b.lathe('Alloy',p,P(0,1,0),[(-8.,29.),(3.,34.),(17.,32.),(18.,28.)],24)
  b.rod('Shadow',p+[0,14,0],p+[0,19.,0],27.6,18)
  for j in range(4):b.box('Steel',base+[31.+j*24.,26.,-26.],[18.,7.,44.],2.)
def dashboard(b,seat,centre):
 i=b.slot;old=i in (10,11)
 col=centre if i in (10,11,12) else -centre
 bl=b.sash(b.wind[0])
 eye=P(seat-[123.,100.,89.,121.,122.,140.,136.][b.a],b.H-[161,160,171,171,147,149,189][b.a],col)
 b.rig['cockpit']=dict(eye=((eye-b.origins['Shell'])[::-1]*.001).round(6).tolist(),rightHand=bool(col>0))
 clusterX=b.wind[0]+[273.,248.,253.,335.,377.,427.,416.][b.a]
 if getattr(b,'tail951',False):clusterX=1802.
 height=bl+[-13.,-11.,-2.,-9.,4.,4.,14.][b.a]
 top=height+21.
 cut=b.rail0*.951
 x=np.linspace(b.wind[0]+38.,clusterX-56.,13)[:,None]
 z=np.linspace(-1.,1.,43)[None,:]
 rise=soften((x-b.wind[0])/(clusterX-b.wind[0]))
 skin=P(x+(89.-33.*rise)*z*z,lerp(np.minimum(b.bon(x)-24.,bl-41.),top+6.*(1.-z*z),rise)-33.*z**4,z*cut)
 b.sheet('Dash',skin,[0,1,0])
 b.tube('Dash',skin[-1],22.,9,axis=[0,1,0])
 b.tube('Suede',skin[-1]+[12.,18.7,0],.99,5)
 if b.detail>1:
  for k in range(1,42,2):b.tube('Bead',[skin[-1,k]+[12.,19.,0],skin[-1,k+1]+[12.,19.,0]],.44,4)
 b.box('Dash',[clusterX-95.,height-44.,0],[102.,109.,cut*1.948],25.)
 lowerMat=['Hide','Russet','Cognac','Leather','Leather','Dash','Hide'][b.a]
 b.box(lowerMat,[clusterX-92.,height-142.,0],[216.,157.,cut*1.969],31.)
 strip='Wood'if i==14 else'Gunmetal'if i>=12 else'Leather'
 b.box(strip,[clusterX-35.,height-57.,0],[21.,41.,cut*1.974],8.)
 if i>=12:
  b.tube('Bright',[P(clusterX-22,height-73.,-cut*.967),P(clusterX-22,height-73.,cut*.967)],3.52,7)
  if i>=13:b.tube('Halo',[P(clusterX-19,height-79,-cut*.923),P(clusterX-19,height-79,cut*.923)],1.8,6)
 for sg in (-1,1):
  if i in (10,11):continue
  vent(b,clusterX-24.,height-44.,sg*(cut-57.),94.,72.,i>=12)
 if i in (8,12,13,14):
  if i==13:vent(b,clusterX-15.,height-19.,0.,304.,48.,True)
  else:
   for sg in [-1,1]:vent(b,clusterX-14.,height-18.,sg*64.,119.,58.,i>=12)
 if i in (9,10,11):
  for z0 in np.linspace(-104.,104.,6):
   p=P(clusterX-27.,height-24.,z0)
   b.rod('Bright',p-P(16.,0,0),p+P(6.,0,0),10.5,11)
   b.rod('Gloss',p,p+P(19.,0,0),7.7,11)
 if i==14:
  p=P(clusterX-131.,height+74.,0.)
  b.box('Gloss',p,[27.,131.,307.],12.)
  outline(b,'Gunmetal',p+P(14.,0,0),P(1.,0.,0.),302.,126.,2.68,.24)
  display(b,p+P(14.33,0.,0.),P(0,0,1.),P(0.,1.,0),P(1.,0.,0.),286.,114.)
 if i==12:auxiliary(b,P(clusterX+2.,height-20.,0),P(1.,0.,0.),24.,1.)
 panel(b,clusterX,height,col)
 ctr=P(eye[0]-[447.,361.,432.,457.,388.,402.,421.][b.a],height-[41.,10.,31.,19.,16.,15.,5.][b.a],col)
 wheel(b,ctr,col,clusterX)
 tunnel(b,clusterX,height,cut,seat)
 # Coordinate references for the visibility test.
 b.rig['cockpit']['sight']=dict(panel=[float(clusterX),float(height)],wheel=ctr.round(3).tolist())

