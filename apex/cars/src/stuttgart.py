"""Concave, five-lobe Carrera wheels, reflective optic housings and body furniture."""
from optics import *

def forged(b,c,a,r):
 x,y,a=frame(a)
 b.spec('Forged','c7c2b9',.256,.829)
 b.spec('Blast','858180',.39,.743)
 # Ring of asymmetric closed-profile spokes with a pressed channel down the centre.
 for j in range(5):
  angle=pi/2+j*tau/5
  rows=[]
  for rr,w,z,d,sweep in [(.229,.184,-.068,.006,-.03),(.313,.194,-.057,.021,-.026),(.383,.149,-.038,.027,-.02),(.447,.115,-.021,.032,-.008),(.516,.087,-.007,.031,.002),(.612,.075,-.003,.028,.014),(.711,.078,.003,.023,.024),(.784,.092,.01,.019,.032),(.845,.122,.004,.013,.036),(.889,.167,-.013,.007,.041),(.934,.206,-.032,0,.043)]:
   ang=angle+sweep
   rad=x*cos(ang)+y*sin(ang)
   side=np.cross(a,rad)
   # The outer lip is high. The inner channel is recessed and darkened.
   section=np.array([[-.772,-.131],[-.969,-.114],[-1.,-.054],[-.96,-.021],[-.85,-.005],[-.731,.003],[-.60,0],[-.45,-d*.5],[0,-d],[.45,-d*.5],[.60,0],[.731,.003],[.85,-.005],[.96,-.021],[1.,-.054],[.969,-.114],[.772,-.131],[-.772,-.131]])
   rows.append(c+r*(rr*rad+w*section[:,0:1]*side+(z+section[:,1:])*a))
  b.sheet('Forged',np.array(rows),flip=True,closed=True)
  ang=angle+pi/5;vec=x*cos(ang)+y*sin(ang)
  b.disc('Blast',c+vec*.337*r-.047*a*r,a,.064*r,.077*r,26)
  b.disc('Seal',c+vec*.337*r-.045*a*r,a,.049*r,0,24)
  b.ring('Chrome',c+vec*.337*r-.044*a*r,a,.049*r,.005*r,28,sides=4)
def shield(b,c,a,h):
 x,y,a=frame(a);p=c+.016*h*a
 b.lathe('Bright satin',p,a,np.array([(.14,-.02),(.148,0),(.145,.01),(.128,.014),(0,.014)])*h,56)
 b.ring('Chrome',p+h*.013*a,a,h*.138,.001,52)
 # Reuse the supplied hood crest on the centre cap, projected without stretching
 u,t=np.meshgrid(np.linspace(-1,1,21 if b.hi else 12),np.linspace(0,1,24))
 w=np.sqrt(np.maximum(0,1-(1.-np.minimum(t/.611,1.))**1.08))
 v=t-.048*t*u*u
 A=p+x*(u*w*.075*h)[...,None]+y*((v-.48)*.195*h)[...,None]+a*(.019*h)
 tc=np.stack([873.+149.*u*w,500.+396.*v],axis=-1)/4096.
 b.sheet(0,A,tc)
def fenders(b):
 # Open up the high shoulder above the front tyres, keeping it smooth by
 # applying a continuous displacement over the outer 11 cm of the fender.
 from fairing import blend
 m,w,v,n,uv,f=b.prime
 x,y,z=v.T
 def offset(x,y,z):
  d=np.hypot(y-.356,z-1.173)
  return .032*blend(d,.599,.382)*blend(abs(x),.686,.841)*blend(y,.325,.644)
 d=offset(x,y,z);I=np.where(d>0)[0]
 p=v[I]
 J=np.stack([(offset(*(p+e).T)-offset(*(p-e).T))/.002 for e in np.eye(3)*.001],1)
 n[I]=unit(n[I]-J*(n[I,1]/(1.+J[:,1]))[:,None])
 v[:,1]+=d
 b.panels.clear()
def lenses(b):
 # Light axes sit on the curved section of the clear cover. Deep reflector
 # bowls set the focal spot behind the cover rather than on its outer surface.
 b.spec('Projector','758598',.138,.71,'f5f9ff',4.88)
 b.spec('Dipped','d0ccd2',.19,.72,'ffe3af',3.24)
 b.spec('Cut glass','c0ccdc',.106,.62)
 b.spec('Lustre','b7bac1',.276,.497)
 b.spec('Aluminised','d7d6d7',.18,.87)
 m,w,V,N,T,G=b.part(5)
 D=Surface(V,G,2,1,box=(-.811,.52,1.622,.363),step=.0013,hole=0)
 # Keep the OEM lens shape and add a faceted inner reflector and a compliant perimeter bead
 P=V-F*.058-U*.008
 b.add('Lustre',P,N,G)
 # A single continuous moulded seal around each lens (welded over UV splits).
 _,ids,idx=np.unique(np.round(V,5),axis=0,return_index=True,return_inverse=True)
 E=idx[G][:,[0,1,1,2,2,0]].reshape(-1,2)
 e,cnt=np.unique(np.sort(E,axis=1),axis=0,return_counts=True)
 adj=defaultdict(list)
 for r,s in ids[e[cnt==1]]:
  adj[r].append(s);adj[s].append(r)
 visited=set()
 for start in adj:
  if start in visited:continue
  loop=[start];visited.add(start)
  while True:
   k=next((p for p in adj[loop[-1]] if p not in visited),None)
   if k is None:break
   visited.add(k);loop.append(k)
  if len(loop)<20:continue
  loop.append(start)
  b.tube('Gunmetal',V[loop],.0027,closed=True,sides=7)
  b.tube('Alloy',V[loop]+N[loop]*.002,.00127,closed=True,sides=6)
 for s in (-1,1):
  # Three distinct optical elements per housing, one with a fluted glass section.
  for j,(x0,y0,r,tilt) in enumerate([(.658,.764,.063,1.18),(.625,.651,.046,1.06),(.482,.681,.034,1.24)]):
   x=x0*s-.002
   a=unit(F+R*(x0-.407)*s*1.356+U*tilt)
   p=D(x,y0)-a*(.014 if j else .017)
   if not j:b.head(D(x,y0)+a*.048,a,.082)
   hr,up,a=frame(a)
   # The chrome bezel has a rolled edge and a slim shadow line
   def shell(label,profile):b.lathe(label,p,a,np.array(profile)*r,60)
   shell('Alloy',[(1.22,-.501),(1.15,-.018),(1.01,.081),(.96,.086),(.926,.056),(.92,.021),(.664,-.037),(.472,-.089),(0,-.087)])
   shell('Aluminised',[(.899,.019),(.839,.022),(.734,-.008),(.624,-.063),(.568,-.103)])
   b.ring('Cut glass',p+a*.081*r,a,.979*r,.027*r,57,sides=6)
   if j==0:b.ring('Gunmetal',p+a*.048*r,a,r*1.078,.02*r,57,sides=6)
   if j==1:
    for u in np.linspace(-.69,.69,15):
     w=np.sqrt(.544-u*u)
     b.tube('Chrome',[p+r*(u*hr-w*up+.014*a),p+r*(u*hr+w*up+.014*a)],.00054,sides=5)
   kind='Dipped' if j==1 else 'Projector'
   shell(kind,[(.58,-.053),(.54,-.033),(.51,.036),(.435,.077),(.39,.098),(.271,.129),(0,.148)])
   b.ring('Cut glass',p+a*r*.074,a,r*.435,.00115,39,sides=5)
   # Fine lenticular cuts around the main reflector
   for k in range(26 if j==0 else 16):
    theta=tau*k/(26 if j==0 else 16)
    d=cos(theta)*hr+sin(theta)*up
    b.tube('Cut glass',[p+r*(.579*d-.026*a),p+r*(.781*d+.024*a),p+r*(.913*d+.038*a)],.00052,sides=5)
  # Parabolic flutes pressed into the shared reflector. Each one bends from the
  # glass side to the aluminium bowl and runs between the three lens openings.
  for row,points in enumerate([[(.545,.788),(.552,.744),(.586,.713),(.64,.698),(.697,.715),(.738,.744)],[(.511,.64),(.518,.671),(.537,.697),(.56,.711),(.598,.721)],[(.468,.644),(.538,.643),(.558,.651),(.57,.674),(.605,.686),(.642,.688),(.69,.673),(.716,.648)]]):
   path=[]
   for x0,y0 in points:
    x=x0*s-.002
    if not D.sample(x,y0,True):continue
    p=D(x,y0)-F*.033
    path.append(p)
   q=spline(path,b.seq(49))
   c=np.array([q+.009*U-F*.019,q+.003*U-F*.008,q,q-.003*U+F*.003,q-.005*U,q-U*.009-F*.021])
   b.sheet('Aluminised',c,flip=s==1)
   b.tube('Platinum',q+F*.003,.0013,sides=4)
  for j in range(8):
   p=[]
   for x0,y0 in [(.69,.676),(.699,.698),(.707,.712),(.711,.73)]:
    px=(x0+j*.0037)*s-.002
    if D.sample(px,y0,True):p.append(D(px,y0)-F*(.032-.001*j))
   if len(p)>1:b.tube('Cut glass',p,.0012,9,sides=6)
  # Ribbed amber reflector with a rounded nose and a subtle fastener
  _,_,q,n0,t,g=b.prime
  p=q[g].mean(1)
  mark=(s*p[:,0]>.785)&(p[:,2]>1.453)&(p[:,2]<1.69)&(p[:,1]>.546)&(p[:,1]<.635)
  S=Surface(q,g,0,s,selection=mark,step=.0009,hole=.002)
  for j in range(17):
   z=1.518+j*.0062
   y=np.linspace(.584,.595,6)
   b.tube('Beacon',S(y,z,.001),.0012,sides=6)
  b.bolt(S(.592,1.531,.002),S.normal(.592,1.531),.0025)

