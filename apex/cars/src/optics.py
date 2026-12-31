from form import *
def lamp(b,c,a,r,name='Projector',base='Chrome',halo='Halo',long=1,top=U,flute=False):
 # Recessed polished bowl, annular light guide and convex multi-element projector
 x,y,a=frame(a,top);c=np.array(c,float)
 n=int(np.clip(16+400*r,26,74))
 def shell(mat,prof):
  b.lathe(mat,c,a,np.array(prof)*r,n,aspect=long,up=top)
 shell('Void',[(1.18,-.51),(1.165,-.14),(1.132,0),(.96,.012),(.91,-.09),(0,-.09)])
 shell(base,[(1.093,-.075),(1.068,.03),(1.006,.078),(.98,.051),(.84,-.031),(.58,-.073),(.4,-.079)])
 shell('Gunmetal',[(.829,-.027),(.817,.04),(.724,.047),(.666,.01),(.54,.015)])
 if halo:b.ring(halo,c+a*.043*r,a,.893*r,.055*r,n,sides=6,aspect=long,up=top)
 shell(name,[(.69,.014),(.677,.08),(.53,.163),(.364,.212),(.225,.23),(0,.235)])
 if b.hi or r>.088:
  b.ring('Chrome',c+a*.056*r,a,.688*r,.024*r,n,sides=5,aspect=long,up=top)
  if flute:
   for u in np.linspace(-.58,.58,11):
    s=np.linspace(-np.sqrt(.45-u*u),np.sqrt(.45-u*u),7)
    b.tube(base,c+r*(u*x*long+s[:,None]*y+(.24-.44*(s[:,None]**2+u*u))*a),r*.0095,sides=4)
def projectors(b,m,tint='Projector',halo='Halo',amber=False):
 _,_,v,n,uv,f=next(p for p in raw(b.i) if p[0]==m and p[1]==0)
 lamps=[]
 for k,faces,j in chunks(v,f):
  V=v[j];mid=(V.max(0)+V.min(0))*.5
  if mid[2]<.5:continue
  p=mid.copy();p[2]=V[:,2].max()+.003
  r=np.mean(np.ptp(V,0)[:2])*.461
  a=unit(np.array([.135*np.sign(p[0]),.097,1]))
  mark=amber and abs(p[0])>.79 and r<.025
  lamp(b,p,a,r,'Diode' if mark else tint,halo='Gunmetal' if mark else halo)
  lamps.append((p,a,r))
  if r>.033 and b.i!=0:b.head(p+a*.024,a,r)
 return lamps
def exhaust(b,c,a,r,L,ratio=1,shape=1,lip='Chrome',color='Gunmetal',throat='Void',back=.84):
 a=unit(np.asarray(a,float));c=np.array(c,float)
 n=60 if r>.085 else 36
 def parts(name,profile):b.lathe(name,c,a,np.array(profile)*r,n,aspect=ratio,shape=shape)
 parts(color,[(.956,-back),(1,-back*.7),(1,-.11),(.978,-.039),(.953,-.018)])
 parts(lip,[(1.018,-.18),(1.021,-.058),(1.006,-.008),(.979,.012),(.92,.012),(.901,-.02),(.882,-.19)])
 parts(throat,[(.89,-.125),(.877,-.22),(.803,-back*.98),(0,-back)])
 b.ring('Alloy',c-.045*a*r,a,.817*r,.014*r,n,sides=5,aspect=ratio,shape=shape)
 if r>.1:
  b.ring('Carbon',c-.24*a*r,a,1.002*r,.019*r,n,aspect=ratio,shape=shape)
  if b.hi:b.ring('Gold',c-.27*a*r,a,1.001*r,.009*r,n,aspect=ratio,shape=shape)
 if L:b.jet(c-.032*r*a,a,r*.83,L,ratio)
def stopdots(b,c,a,r,number=11,levels=1,trim='Gunmetal',outside='Brake',inside='Stop',backing=True):
 c=np.asarray(c,float);x,y,a=frame(a)
 if backing:b.disc('Red acrylic',c-a*.002,a,r*1.085,r*.34,38)
 if trim:b.ring(trim,c,a,r*1.03,r*.046,40,sides=5)
 def pip(p,s,label):
  # tiny LED with a domed primary optic
  if b.hi:b.lathe(label,p,a,[(s,0),(s*.7,s*.43),(0,s*.54)],8)
  else:b.disc(label,p,a,s,0,6)
 for j in range(levels):
  m=max(5,number-j*6)
  for angle in np.arange(m)*tau/m:
   pip(c+(.918-j*5.63/number)*r*(x*cos(angle)+y*sin(angle)),2.13*r/number,outside if j==0 else inside)
 if b.hi and levels==1:b.disc('Red acrylic',c-a*.0005,a,r*.52,0,23)
def turn(b,c,a,r=.023,aspect=1,up=U):
 b.disc('Gunmetal',c,a,r*1.1,.01,30,aspect=aspect,up=up)
 b.lathe('Beacon',c,a,[(r,0),(.97*r,.004),(.87*r,.006),(0,.008)],34,aspect=aspect,up=up)
def stripe(b,path,tint,r=.005,steps=None,back=False):
 if back:b.tube('Gunmetal',path,r*1.73,steps)
 b.tube(tint,path,r,steps,sides=6)

