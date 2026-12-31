"""Road wheel detail traced from Sally's stationary 12700 and studio 010.
The tyre and upright axes share the centre. Units below are outer rim radii.
"""
from optics import *

def forged(b,c,a,h):
 from wheels import brake
 x,y,a=frame(a)
 b.spec('Forged','d6cfc1',.327,.636)
 b.spec('Wheel pocket','978b83',.41,.562)
 b.spec('Wheel flange','d9cfbe',.213,.75)
 b.spec('Wheel satin','bdb4ab',.36,.792)
 b.spec('Sleeve','4d4441',.446,.491)
 b.spec('Wheel stud','b1a294',.389,.58)
 def section(m,t,n=104):b.lathe(m,c,a,h*np.array(t),n)
 # One rolled bead and the long reflective shoulder inside the barrel.
 section('Wheel flange',[(1.008,-.051),(1.012,-.013),(1.004,.002),(.997,.009),(.982,.012),(.957,.01),(.944,.004),(.939,-.012),(.932,-.029)])
 section('Forged',[(.934,-.027),(.916,-.076),(.903,-.126),(.899,-.175),(.898,-.28)])
 section('Wheel pocket',[(.899,-.271),(.898,-.477),(.892,-.699)])
 if b.hi:b.ring('Bright satin',c+.009*h*a,a,.983*h,.00135,108,sides=4)
 brake(b,c-.412*h*a,a,h*.86)
 # A common annulus supports the five crowns. The centre cap and five
 # recessed fasteners are the only circular shapes on its face.
 section('Wheel satin',[(.369,-.203),(.355,-.177),(.344,-.123),(.332,-.106),(.293,-.083),(.245,-.075),(.183,-.058),(.162,-.054),(0.,-.054)],64)
 section('Seal',[(.194,-.063),(.189,-.047),(.18,-.04),(.15,-.039)],58)
 from stuttgart import shield
 shield(b,c-.062*h*a,a,h*1.172)
 # Symmetrical forged webs with a narrow waist, flared heel, curved
 # outer shoulder and a continuous crown. Axial position is independent
 # of the polar sweep. The inner rear face stays clear of the upright.
 profile=np.array([
   [.177,pi/5,-.053,.0,.109,.0],
   [.206,pi/5,-.052,.0,.111,.0],
   [.253,pi/5,-.051,.001,.125,.0],
   [.306,pi/5,-.049,.004,.141,-.002],
   [.343,pi/5,-.047,.009,.149,-.008],
   [.361,pi/5,-.046,.014,.152,-.011],
   [.372,.616,-.046,.022,.154,-.014],
   [.384,.565,-.046,.03,.156,-.017],
   [.404,.473,-.046,.041,.16,-.026],
   [.441,.374,-.046,.056,.167,-.041],
   [.505,.272,-.043,.065,.173,-.068],
   [.594,.201,-.038,.072,.175,-.112],
   [.668,.171,-.042,.074,.179,-.142],
   [.749,.166,-.056,.076,.175,-.161],
   [.803,.183,-.068,.079,.172,-.174],
   [.841,.211,-.077,.076,.171,-.18],
   [.872,.246,-.081,.068,.176,-.185],
   [.899,.295,-.084,.061,.18,-.188],
   [.921,.33,-.087,.04,.19,-.19]])
 # Keep a satin rolled over edge, with rounded shoulders and a slim outer chamfer.
 run=np.array([0,.27,.48,.63,.749,.818,.877,.928,.964,.99,1.,.985,.854])
 if not b.hi:run=run[[0,2,4,6,8,10,11,12]]
 u=np.r_[-run[:0:-1],run,-run[-1]]
 start=(.109 if a[0]>0 else -.402)+(0. if b.w%2==0 else .481)
 for j in range(5):
  angle=start+tau*j/5
  rows=[]
  for rr,half,z,fall,depth,twist in profile:
   v=run
   blend=np.clip((rr-.361)/.042,0.,1.)
   falloff=(1.-blend)*(.5-.5*np.cos(pi*v))+blend*(.42*v**2+.58*v**5)
   drop=fall*falloff
   drop[-3:]=[fall+.032*blend,depth*.947,depth]
   drop=np.r_[drop[:0:-1],drop,drop[-1]]
   az=angle+twist+half*u
   q=rr*(np.outer(np.cos(az),x)+np.outer(np.sin(az),y))
   rows.append(c+h*(q+np.outer(z-drop,a)))
  rows=np.array(rows)
  # At the shared radii each crown meets its neighbour. Fit the
  # differential across both surfaces instead of around the hidden
  # parting wall. The central press then reads as a single casting.
  tangent=np.gradient(rows,axis=1)
  tangent[:,0]=tangent[:,-1]=rows[:,1]-rows[:,-2]
  normal=unit(np.cross(tangent,np.gradient(rows,axis=0)))
  for k,(rr,half,z,fall,depth,twist) in enumerate(profile):
   if rr>.361:break
   for it in (2,-4):
    az=angle+twist+np.sign(u[it])*pi/5
    radial=cos(az)*x+sin(az)*y
    tangent=-sin(az)*x+cos(az)*y
    # Extend the same differential through both sides at the fork.
    sl=slice(max(0,k-1),min(k+2,6))
    dr,_,height,drop,_,_=np.diff(profile[sl][[0,-1]],axis=0)[0]
    normal[k,it]=unit(np.cross(tangent,radial*dr+a*(height-drop)))
  b.sheet('Forged',rows,flip=True,closed=True,N=normal)
  v=x*cos(angle)+y*sin(angle)
  p=c+h*(v*.298-.044*a)
  b.lathe('Wheel satin',p,a,h*np.array([(.087,-.036),(.081,-.008),(.072,.001),(.067,.003),(.062,.002),(.059,-.005)]),29)
  b.disc('Sleeve',p-.002*h*a,a,.063*h,.02*h,24)
  b.disc('Wheel stud',p+.002*h*a,a,.044*h,.015*h,6)
  b.lathe('Wheel stud',p,a,h*np.array([(.041,.001),(.036,.007),(.025,.011),(0,.012)]),18)
  if b.hi:b.ring('Wheel satin',p+.001*h*a,a,.053*h,.0008,25,sides=4)
 phase=start+.48
 v=x*cos(phase)+y*sin(phase)
 p=c+h*(.887*v-.095*a)
 b.disc('Seal',p,a,.014*h,.065*h,14)
 b.disc('Gunmetal',p+a*.003,a,.011*h,.005,10)
