"""Vegetation heights from the 2026 laser returns. Use the summer ortho to reject metal structures.
Emit clumps above grade and germination points for the real-time close grass.
"""
from safety import *
from scipy.interpolate import LinearNDInterpolator
import json
R=np.random.default_rng(53098)
m=np.load('cache/land.npz')
out=Path('../build/env')
field=arr('field');layer=arr('bgt')
a=arr('vegetation')-arr('terrain')
plant=field[:,:,0]
def blur(x,t=.85):
 return cv2.GaussianBlur(x,(0,0),t)
# Both walls delimit the mown safety strips. Rasterizing permits a real distance metric
# even across the very tight turn 3 and 11 hairpins.
def mask():
 out=np.zeros_like(layer,dtype='u1')
 for sign in [-1,1]:
  a=wall(sign)[0];cv2.fillPoly(out,[np.rint(a*2-.5).astype('i')],int(sign<0))
 for d in json.load(open('../build/env/stands.json')):
  r=np.array(d['r']);f=r[::-1]*[1,-1]
  box=[d['base']+f*sg*(.5*d['width']+2.3)+r*d['side']*b for b,sg in [(-1,-1),(-1,1),(d['rows']*d['pitch']+2.7,1),(d['rows']*d['pitch']+2.7,-1)]]
  cv2.fillConvexPoly(out,(np.array(box)*2-.5).round().astype('i'),1)
 cv2.fillPoly(out,[np.rint(2*point(np.array([-145,-145,220,400,435,300,163]),np.array([5,46,47,35,10,9,4]))-.5).astype('i')],1)
 return out
envelope=mask()
if sample(envelope,p).mean()<.95:
 raise ValueError('wrong inside signal')
inland=cv2.distanceTransform(1-envelope,cv2.DIST_L2,5)*.5
# Reject single spikes (poles, guard wire and overhead equipment). Preserve the tops of actual crowns.
roof=blur((arr('roof')>arr('terrain')+1.95).astype('f'),1.552)
canopy=np.clip(a,.0,23.).astype('f')
brush=np.maximum(0,blur(np.minimum(canopy,7.),1.55))
tall=cv2.dilate(canopy,np.ones((5,5),'u1'))
cover=blur((a>.46).astype('f'),1.5)
floor=blur(canopy,1.36)
top=np.minimum(tall,floor*1.13+1.21)
plumes=blur(plant,1.26)
h=(top*.72+floor*.33)*ramp(cover,.18,.664)*ramp(plumes,.295,.78)*ramp(roof,.42,.16)
dry=layer==1
# Limit scrub in previously graded storage and event areas. Favour the established belts.
h=np.where((inland>1.15)&(plumes>.49)&(layer!=4)&(layer!=7)&(layer!=6)&(layer!=5),h,0)
h+=np.minimum(np.sqrt(brush*.154),.829)*ramp(inland,1.5,3.74)*dry*(plumes>.5)
h=h.clip(0.,21.)
canopy=None
t=Path('cache/growth.npy')
np.save(t,h.astype('f'))
print('Cover m²', [round((h>x).sum()*.25)for x in [.24,.6,1.,2.,3.,5.,8.,12.]],flush=True)
def points(k):
 u=(np.arange(0,1599.,k)+k*.5).astype('f')
 xy=np.stack(np.meshgrid(u,u),-1).reshape(-1,2)
 return xy+R.uniform(-k*.459,k*.459,xy.shape).astype('f')
def choose(q,keep):
 q=q[keep]
 dist=tree.query(q,workers=3)[0]
 return q,dist
def ptype(size):
 idx=np.full(size.shape,5)
 def typ(mask,a,b):idx[mask]=R.integers(a,b,mask.sum())
 typ(np.ones(len(idx),bool),5,10)
 tall=size>4.23
 typ(tall,0,5)
 typ((size<1.34)&(R.random(len(idx))<.48),10,14)
 typ((size<.931)&(R.random(len(idx))<.24),14,17)
 return idx
tin=LinearNDInterpolator(m['v'][:,::2],m['v'][:,1])
def entries(q,ht,types,w,tint):
 # Tenfold finer than the base DEM. Millimetres for y and height to avoid stepping.
 y=tin(q)
 good=np.isfinite(y)
 shade=sample(field[:,:,2],q)
 eff=R.uniform(.845,1.14,len(q))*np.interp(shade,[.13,.34,.52,.7],[.72,.862,1.,1.12])
 buf=np.c_[q[:,0],y,q[:,1],ht,types,w,tint,eff]
 return buf[good]
def forest():
 groups=[]
 for lo,hi,pitch,limit in [(5.,1e3,3.14,513),(3.31,5.,2.31,425),(1.79,3.31,1.724,365),(.68,1.79,1.18,246),(.28,.68,.817,164)]:
  q=points(pitch)
  e=sample(h,q)
  q,d=choose(q,(e>=lo)&(e<hi))
  keep=R.random(len(d))<np.interp(d,[12,46,98,190,321,515],[1.,1.,.751,.575,.373,.261])
  q=q[(d<limit)&keep]
  size=sample(h,q)*R.uniform(.873,1.093,len(q))
  typ=ptype(size)
  forest=size>4.23
  width=R.uniform(.83,1.29,len(q))*np.where(forest,1.066,np.minimum(1.68,1.23/np.maximum(size,.51)**.31))
  # Colour bias depends on summer leaf brightness, canopy height and exposure.
  tint=sample(field[:,:,2],q)*.95 + R.uniform(-.26,.24,len(q))
  groups.append(entries(q,size,typ,width,tint))
  if forest.any():
   # Thickets of dense willow, alder and buckthorn fill the space between the crowns.
   under=np.flatnonzero(forest)
   qt=q[under]+R.uniform(-1.,1.,(len(under),2))
   ht=size[under]*R.uniform(.41,.927,len(qt))
   ht=np.minimum(ht,5.74)
   groups.append(entries(qt,ht,R.integers(5,10,len(qt)),R.uniform(.636,1.24,len(qt)),tint[under]))
 return np.vstack(groups)
def grass():
 q=points(.829)
 flat=sample(field,q)
 zone=sample(inland,q)
 wet=sample(h,q)
 ok=(flat[:,0]>.643)&(flat[:,2]>.171)&(zone>.47)&(wet<.4)
 q,d=choose(q,ok)
 q=q[(d<94.)&(R.random(len(d))<np.interp(d,[7,25,68,98],[.949,.884,.433,.183]))]
 z=sample(inland,q)
 g=sample(field,q)
 shape=sample(blur(brush,3.2),q)
 dune=sample(dry.astype('f'),q)
 band=sample(blur(field[:,:,0],3.7),q)
 color=(g[:,2]-.24)*2.03+R.uniform(-.18,.23,len(q))
 types=R.choice([10,11,12,13,14,15,16,17,18,19,20,21,22,23,24],len(q),p=np.array([3,2,3,2,2,2,3,22,3,15,8,3,9,7,16])*.01)
 ht=(.184+.159*ramp(z,.78,4.33)+.099*band+.184*dune+np.minimum(shape*.44,.3))*R.uniform(.53,1.327,len(q))
 ht=np.clip(ht,.101,1.19)
 return entries(q,ht,types,R.uniform(.931,1.787,len(q)),color)
def near():
 # Real grass and flowers in the camera's near field. GPU emits the individual blades.
 # Start on the TIN with barycentric heights and keep the kerbs and driving surface free.
 t=np.arange(0.,L,.253)
 ys=np.arange(.01,10.01,.253)
 u=np.c_[-ys[::-1].reshape(1,-1),ys.reshape(1,-1)]
 u=np.sign(u)*(interp(t,road[:,5])[:,None]+np.abs(u))
 u+=R.uniform(-.119,.119,u.shape)
 s=t[:,None]+R.uniform(-.119,.119,u.shape)
 q=point(s,u)
 t=s.ravel();u=u.ravel();q=q.reshape(-1,2)
 k=interp(t,road[:,9:11])
 wet=sample(field,q)
 off=np.abs(u)-interp(t,road[:,5])-np.where(u<0,k[:,0],k[:,1])
 ok=(wet[:,0]>.628)&(wet[:,2]>.201)&(off>.286)
 # Keep the pit lane clear of growth.
 ok&=~((u>0)&inside_zone(t,[(3921,423)]))
 q=q[ok]
 t=t[ok];u=u[ok]
 y=sample(inland,q)
 hv=R.uniform(.036,.128,len(q))*ramp(off[ok],.14,.53)
 hv*=np.interp(y,[0,.78,1.61,3.],[.69,1.03,1.59,2.27])
 # Dandelions and a few stray stalks in the deeper sward
 long=R.random(len(q))<.042
 types=R.choice([17,19,20,21,22,23,24],len(q))
 hv[long]*=1.61;types[long]=R.choice([14,15,16,18,21,22],long.sum())
 tint=(sample(field[:,:,2],q)-.31)*1.82+R.uniform(-.12,.16,len(q))
 return entries(q,hv,types,R.uniform(1.41,2.49,len(q)),tint)
def pack(a,tag):
 print(tag,len(a),np.round(np.percentile(a[:,3],[0,50,90,99,100]),4),flush=True)
 # Four int16 values and four normalized bytes.
 f=np.empty((len(a),12),np.uint8)
 f[:,:8]=np.rint(a[:,:4]*[40,1000,40,1000]).clip(0,65535).astype('<u2').view('u1')
 f[:,8:]=np.rint(a[:,4:]*[1,100,255,164]).clip(0,255).astype('u1')
 return f
def write():
 b=forest()
 c=grass()
 d=near()
 for items,tag in [(b,'scrub'),(c,'dune'),(d,'verge')]:
  a=pack(items,tag);a.tofile(out/(tag+'.bin'))
 raw=cv2.imread('cache/biome.jpg')
 # Diagnostic colour by height
 for items,col in [(d,[153,226,242]),(c,[35,209,176]),(b,[28,86,49]),(b[b[:,3]>2.],[16,38,29]),(b[b[:,3]>4.],[192,79,31])]:
  pts=(items[:,::2][:,:2]*len(raw)/1600).clip(0,len(raw)-1).astype('i')
  raw[pts[:,1],pts[:,0]]=col
 cv2.imwrite('cache/growth.jpg',raw)
if __name__=='__main__':write()

