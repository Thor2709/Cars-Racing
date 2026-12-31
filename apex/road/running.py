"""Four rig-local hubs. Tyres, beads, castings, knock-offs, valve
stems and rotors rotate. Caliper geometry is parented to the uprights.
"""
from forms import *
def running(b):
 for j,k in enumerate(['FL','FR','RL','RR']):wheel(b,k,j)
 b.part='Shell'
def wheel(b,key,n):
 sign=1 if n%2 else -1;j=n//2;axle=P(0.,0.,sign)
 idx=b.slot;O=b.origins[key];b.part=key
 r=b.rad[j];w=b.tyres[j,0]*.5;rim=b.rim[j]
 full=b.detail>1;N=112 if full else 64
 def ring(mat,path,num=N,**opts):b.lathe(mat,O,axle,path,num,**opts)
 def face(length,radius,t):return O+P(radius*np.sin(t),radius*np.cos(t),sign*length)
 def rod(mat,l,r,d,t,rho,k=9):
  b.rod(mat,face(l,r,t),face(l+d,r,t),rho,k)
 # Rounded section with circumferential rain channels. Leave straight
 # tread at the crown. The simulator reads this actual rolling radius.
 path=[(-w*.927,rim-4),(-w,rim+33),(-w*.96,r-32),(-w*.91,r-11),(-w*.85,r-4),(-w*.74,r-.95)]
 for a in ([-.43,0,.43] if idx<12 else [-.53,-.19,.19,.53]):
  h=a*w;e=4.5 if idx!=10 else 3.
  path+= [(h-e-1,r),(h-e,r-.98),(h-e*.69,r-6.9),(h+e*.69,r-6.9),(h+e,r-1),(h+e+1,r)]
 path+=[(w*.74,r-.95),(w*.85,r-4),(w*.91,r-11),(w*.964,r-23),(w*.988,r-37),(w,r-53),(w*.994,rim+22),(w*.971,rim+14),(w*.951,rim+7),(w*.889,rim-4)]
 ring('Tyre',path)
 for length,radius in [(.988,r-33),(.996,r-42),(.977,rim+17),(.963,rim+12)]:
  ring('Rubber',[(w*length-2,radius+1.7),(w*length+1,radius+.85),(w*length+1,radius-.52),(w*length-3,radius-1.3)])
 # Embossed markings on the arc of the outboard sidewall. Size
 # comes from the fitted axle, including the staggered rear fitment.
 if hasattr(b,'art'):
  outer=np.array(path[-10:])
  for label,phi,aspect,dy in [('rearTyre' if j else 'frontTyre',0.,6.523,18.),('spec',pi,3.42,24.)]:
   centre=r-63 if r-rim>85 else rim+(r-rim)*.408
   h=min(dy,(r-rim)*.195)
   u,v=uvgrid(27,6)
   radius=centre+(v-.5)*h
   theta=phi+(u-.5)*(aspect*h/centre)
   thick=np.interp(radius,outer[::-1,1],outer[::-1,0])+.96
   vv=face(thick,radius,theta)
   b.art(label,vv,axle)
 # Additional tyre cuts in the high resolution version only.
 if full:
  for sg in [-1,1]:
   part=64 if idx!=10 else 54
   arc=np.linspace(0,2*pi,part,endpoint=False)
   t=np.stack([arc-.011,arc+.011],axis=1).ravel()
   # Separate polygon bands for the small lateral tread grooves.
   ts=np.repeat(t[None,:],5,axis=0)+np.array([0,.008,.014,.02,.022])[:,None]*sg*.86
   rad=r-np.array([.1,.4,1.89,8.55,17])[:,None]
   zz=w*np.array([.48,.75,.85,.916,.970])[:,None]*sg
   patch=face(zz,rad,ts)
   d=np.concatenate([np.arange(part)*2+i*part*2 for i in range(4)])
   ix=(d[:,None]+[0,1,2*part,2*part,1,2*part+1]).reshape(-1,3)
   b.add('Shadow',patch,unit(patch-O),ix)
 # Outer lip, dark barrel and stepped mounting point.
 lip='Bright' if idx in (9,10,11) else 'Gunmetal' if idx==13 else 'Alloy'
 finish='Gloss' if idx in (9,13) else 'Alloy'
 z=w*.91
 ring('Steel',[(-w*.94,rim-16),(-w*.94,rim),(z,rim+1),(z,rim-11),(-w*.84,rim-13),(-w*.94,rim-16)])
 ring(lip,[(z-18,rim+3),(z-4,rim+9),(z+1,rim+9),(z+2,rim+6),(z+2,rim+2),(z-2,rim-1),(z-6,rim-5),(z-13,rim-7),(z-26,rim-11)])
 ring(finish,[(z-29,rim-7),(z-10,rim-3),(z-9,rim-6),(z-14,rim-14),(z-21,rim-17),(z-32,rim-17)])
 rotor=b.spec['discs'][j]*.5
 hat=min(88.,rotor*.51);piston=z-(74 if idx in (9,10) else 54)
 ring('Steel',[(piston-26,hat),(piston-26,rotor-1),(piston-23,rotor),(piston-19,rotor),(piston-17,rotor-4),(piston-7,rotor-4),(piston-6,rotor),(piston-1,rotor),(piston,rotor-1),(piston,hat)])
 ring('Gunmetal',[(piston-6,hat),(piston+4,hat+1),(piston+9,hat-6),(piston+13,hat-8),(piston+14,.1)],40)
 if full:
  for dist in [rotor-2,rotor-8,rotor-16,rotor-20,rotor-31,hat+5]:
   ring('Bead',[(piston+.5,dist+.37),(piston+.5,dist-.37)])
  if idx in (8,9,12,13):
   for k in range(21):
    t=2*pi*k/21.
    for kk in range(3):
     a=t-.052*kk
     b.ball('Well',face(piston+.52,rotor-11-kk*12,a),[5.3,5.3,.81],6,3)
 # A fixed caliper lives in the local upright, not in the rotating rim.
 b.part='Upright'+key;b.origins[b.part]=O
 mat='Paint' if idx==13 else 'Flag' if idx==12 else 'Gloss' if idx in (8,9) else 'Gunmetal'
 track=rotor-19
 for off in [-.24,0,.24]:
  a=[1.34,-1.57][j]+off
  b.box(mat,face(piston-9,track,a),[46,51,58],8,R=rot(2,pi/2-a))
 b.part=key

 def spoke(mat,a,rad,width,depth,bend=None,height=23.):
  # Ruled hull with radiused shoulder around the front face of a spoke.
  R=np.asarray(rad)[:,None];g=np.asarray(width)[:,None];d=np.asarray(depth)[:,None]
  shift=np.zeros_like(d) if bend is None else np.asarray(bend)[:,None]
  ed=np.array([[-.825,0],[.825,0],[1,-.17],[.96,-.78],[.72,-1],[-.72,-1],[-.96,-.78],[-1,-.17],[-.825,0]])
  theta=a+shift+g*ed[:,0]/np.maximum(12.,R)
  vv=face(d+ed[:,1]*height,R,theta)
  b.sheet(mat,vv,loop=[1],flip=sign==1)
  for h,sg in [(0,-1),(-1,1)]:
   p=vv[h];q=np.tile(p[:-1].mean(0),(len(p),1))
   b.sheet(mat,np.stack([p,q]),(p[0]-O)*sg)
 if idx==10:
  # 72 chrome wires cross on two planes. The knock-off is independent.
  ring('Bright',[(z-84,41),(z-59,54),(z-37,56),(z-32,48),(z-8,44),(z-3,38),(z+1,38),(z+4,35),(z+5,.1)])
  ring('Bright',[(z-64, rim-9),(z-63,rim-12),(z-54,rim-14),(z-41,rim-14),(z-11,rim-9)])
  for k in range(24):
   q=2*pi*k/24
   for t in range(3):
    a=q+t*2*pi/72;h=a+[.797,-.836,.577][t]
    p=face(z-[52,37,16][t],48 if t!=2 else 42,h);end=face(z-[17,34,49][t],rim-10,a)
    b.tube('Bright',[p,end],1.75,6 if full else 4)
    if full:b.rod('Bright',end+(p-end)*.079,end,3.9,6)
  for theta in [-.8,pi-.8]:
   b.ball('Bright',face(z+9.,49.,theta),[94,26,21],14,7,rot(2,pi/2-theta))
  ring('Bright',[(z,24),(z+14,32),(z+18,31),(z+22,27),(z+24,0.1)],34)
  ring('Alloy',[(z+24,21),(z+25,17),(z+25,14)],28)
  b.badge('hub',face(z+25.5,0,0),[30*sign,0,0],[0,30,0])
  return
 # Five bolts, alloy boss and recessed emblem carrier.
 z0=z-[13,41 if not j else 55,0,14,26,17,16][idx-8]
 radius=[84,71,0,87,72,74,69][idx-8]
 hub=finish if idx not in (11,14) else 'Gunmetal'
 ring(hub,[(piston-2,radius*.72),(piston+9,radius),(z0-4,radius),(z0,radius-4),(z0+1,radius*.83),(z0+2,radius*.72),(z0+3,37),(z0+1,30),(z0+1,.01)],42)
 # Formed rim vents on the transaxle Porsche.
 if idx==8:
  ring('Alloy',[(z-37,89),(z-6,114),(z-5,123),(z-7,131),(z-7,160),(z-5,174),(z-7,183),(z-24,189)])
  ring('Alloy',[(z-22,72),(z-10,76),(z-5,98),(z-6,116)])
  for k in range(7):
   t=2*pi*k/7
   for mm,d,tail in [('Steel',z-6,1),('Shadow',z-4,.887)]:
    b.ball(mm,face(d,144,t),np.array([68,51,6])*tail,18,6,rot(2,-t),.79)
  hole=66
 elif idx==9:
  # Dark Fuchs centres set back inside the machined outer lip.
  for k in range(5):
   t=k*2*pi/5.
   spoke('Gloss',t,[47,78,114,146,rim-14],[49,38,33,32,44],[z0-2,z0+3,z0+6,z0+1,z0-5],height=29)
  ring('Gloss',[(z0-25,rim-11),(z0-8,rim-16),(z0-5,rim-17),(z0+8,rim-13),(z0+15,rim-12)])
  ring('Bright',[(z0+9,rim-13),(z0+13,rim-16),(z-8,rim-6),(z,rim-1)])
  hole=65.0
 elif idx==11:
  # GKN Kent pressed radial slots.
  ring('Gunmetal',[(z-37,79),(z-18,103),(z-16,124),(z-26,161),(z-21,182)])
  ring('Alloy',[(z-26,180),(z-11,172),(z-14,161),(z-25,153)])
  for k in range(20):
   t=2*pi*k/20.
   spoke('Alloy',t,[65,90,120,157,172],[9.,8.,7.,9.,10.],[z-16,z-9,z-6,z-12,z-17],height=11.)
   b.ball('Well',face(z-15.,129.,t+pi/20.),[20,63,8],10,5,rot(2,-t),.72)
  hole=60.
 elif idx==12:
  for k in range(7):
   t=2*pi*k/7
   spoke('Steel',t,[49,86,149,rim-14],[26,21,17,21],[z0,z0-1,z-9,z-8])
   spoke('Alloy',t,[54,79,119,rim-37,rim-11],[23,19,16,14,18],[z0+1,z0+5,z-8,z-2,z-6],height=13.)
  hole=57
 elif idx==13:
  for k in range(5):
   t=2*pi*k/5.
   spoke('Gloss',t,[56,89,127,149],[23,18,15,17],[z0+1,z-8,z-5,z-4])
   for sg in [-1.,1.]:
    spoke('Gloss',t,[95,130,163,227,rim-11],[12,9,7,7,10],[z-9,z-4,z-3,z-1,z-4],np.array([.014,.026,.069,.18,.213])*sg)
    spoke('Gunmetal',t,[121,163,225,rim-11],[1.9,1.9,1.55,2.1],[z-3,z-2,z,z-3],np.array([.036,.084,.189,.218])*sg,height=3.3)
  hole=58.
 elif idx==14:
  for k in range(5):
   t=2*pi*k/5
   for sg in [-1.,1.]:
    arc=np.array([.033,.095,.124,.143,.145])*sg
    spoke('Gloss',t,[43,83,128,177,rim-7],[23,21,14,13,15],[z0-1,z-11,z-9,z-4,z-10],arc)
    spoke('Alloy',t,[54,84,130,176,rim-6],[6,6,4,4,5],[z0,z-9,z-5,z-1,z-8],arc+sg*.025,height=8.)
  hole=56.
 for k in range(5):
  a=k*2*pi/5+pi/5
  rod('Gloss',z0-3,hole,6.9,a,13)
  rod('Steel' if idx in (8,9,14) else 'Bright',z0+2,hole,9,a,8.8,6)
 ring('Bright' if idx not in (9,13) else 'Steel',[(z0,34),(z0+4,34),(z0+6,31),(z0+6,29)],28)
 ring('Gloss' if idx!=8 else 'Alloy',[(z0+3,31),(z0+6,30),(z0+7,.01)],28)
 rod('Gloss',z-21,rim-22,18,.53,4.3)
 rod('Bead',z-6,rim-22,6,.53,3.)
 if hasattr(b,'badge'):
  b.badge('hub',face(z0+7.6,0,0),[54*sign,0,0],[0,54,0])

