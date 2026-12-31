"""Concave, five-lobe Carrera wheels, reflective optic housings and body furniture."""
from optics import *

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
 b.spec('Beacon','e98321',.23,.29,'ff7c13',.72)
 b.spec('Amber ridge','f4b152',.18,.376)
 b.spec('Projector','94a4be',.152,.271,'edf4ff',3.491)
 b.spec('Dipped','e5e9fb',.203,.56,'ffe3af',.44)
 b.spec('Cut glass','c0ccdc',.106,.62)
 b.spec('Lustre','deeafe',.253,.279)
 b.spec('Pearl bowl','e1ebff',.222,.278)
 b.spec('Warm silver','e3dbd2',.321,.38)
 b.spec('Aluminised','ecedf8',.224,.67)
 m,w,V,N,T,G=b.part(5)
 D=Surface(V,G,2,1,box=(-.811,.52,1.622,.363),step=.0013,hole=0)
 # Keep the OEM lens shape and add a faceted inner reflector and a compliant perimeter bead
 P=V-F*.052-U*.011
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
  # Two circular projector elements and a shared moulded lower cup.
  # The conventional lower bulb cast a third dark circle over the return.
  for j,(x0,y0,r,tilt) in enumerate([(.669,.771,.063,.587),(.626,.65,.046,1.032),(.492,.683,.034,.913)]):
   x=x0*s-.002
   a=unit(F+R*(x0-.407)*s*1.356+U*tilt)
   p=D(x,y0)-a*(.014 if j else .017)
   if not j:b.head(D(x,y0)+a*.048,a,.082)
   hr,up,a=frame(a)
   # The chrome bezel has a rolled edge and a slim shadow line
   def shell(label,profile):b.lathe(label,p,a,np.array(profile)*r,60)
   if j==1:
    cup(b,p,a,r,hr,up,s)
    continue
   shell('Pearl bowl',[(1.22,-.501),(1.15,-.018),(1.01,.081),(.96,.086),(.926,.056),(.92,.021),(.664,-.037),(.472,-.089),(0,-.087)])
   shell('Aluminised',[(.899,.019),(.839,.022),(.734,-.008),(.624,-.063),(.568,-.103)])
   b.ring('Cut glass',p+a*.081*r,a,.979*r,.027*r,57,sides=6)
   if j==0:b.ring('Aluminised',p+a*.048*r,a,r*1.078,.02*r,57,sides=6)
   kind='Dipped' if j==2 else 'Projector'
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
  # Flexible amber insert inside the fitted fender lens
  _,_,q,n0,t,g=b.prime
  p=q[g].mean(1)
  mark=(s*p[:,0]>.785)&(p[:,2]>1.453)&(p[:,2]<1.69)&(p[:,1]>.546)&(p[:,1]<.635)
  S=Surface(q,g,0,s,selection=mark,step=.0009,hole=.002)
  # On the uploaded skin the marker bends down towards the bumper.
  # Interpolate its lower and upper outlines per YZ station. The old
  # vertical strips were a constant height, including on the blue paint.
  marker(b,S,s)

def cup(b,p,a,r,hr,up,s):
 # The lower part of the shared reflector is elongated and has a
 # returned lip. Ripple the edge mildly where the prisms meet the bowl.
 p=p+a*.008
 q=np.linspace(-1.,1.,41 if b.hi else 25)
 h=np.sqrt(.0001+1.-q*q)
 t=np.linspace(-1.,1.,23 if b.hi else 13)[:,None]
 u=q[None,:]
 v=t*h
 px=1.535*u+s*.098*v
 py=v*.89+u*u*.225-.249
 z=-.254+.297*(.62*u*u+v*v)-.018*np.cos(q*23)*v*v
 bowl=p+r*(px[...,None]*hr+py[...,None]*up+z[...,None]*a)
 b.sheet('Pearl bowl',bowl)
 for k in range(2,len(q)-2,3 if b.hi else 4):
  b.tube('Aluminised',bowl[:,k]+a*.00031,.00065,sides=4)
 b.tube('Aluminised',bowl[0],.0023,sides=6)
 b.tube('Dipped',bowl[3],.00154,sides=6)
 b.tube('Cut glass',bowl[4],.0013,sides=6)
 if b.hi:b.tube('Warm silver',bowl[6],.00132,sides=5)
def marker(b,S,s):
 z=np.array([1.501,1.514,1.521,1.536,1.558,1.58,1.606,1.624,1.638,1.649,1.652])
 ymin=np.array([.622,.604,.598,.596,.594,.591,.587,.586,.587,.593,.599])
 ymax=np.array([.631,.631,.63,.628,.625,.621,.619,.616,.613,.61,.606])
 def point(u,v,d=0.):
  t=1.501+u*.151
  l=np.interp(t,z,ymin)
  h=np.interp(t,z,ymax)
  return S(l+(h-l)*v,t,.00185+d)
 # Make a jointed sheet, with the individual pyramid reflectors formed
 # into the front. The real-time version retains the same flexible outline.
 columns=24 if b.hi else 16
 rows=5 if b.hi else 4
 u,v=np.meshgrid(np.linspace(0.,1.,columns+1),np.linspace(0.,1.,rows+1))
 p=point(u,v)
 b.sheet('Beacon',p,flip=s==1)
 for j in range(rows):
  for k in range(columns):
   q=point((k+.5)/columns,(j+.55)/rows,.00089)
   poly=np.array([p[j,k],p[j+1,k],p[j+1,k+1],p[j,k+1],p[j,k]])
   b.sheet('Beacon',np.array([poly,np.tile(q,(5,1))]),closed=True,flip=s==-1)
 if b.hi:
  for j in range(1,rows):
   u=np.linspace(.014,.991,48)
   b.tube('Amber ridge',point(u,j/rows,.00087),.00039,sides=4)
