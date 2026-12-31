"""Match unseated spectator areas to the 2026 circuit visitor map and the slope of the TIN."""
from venuefit import Venue
from field import *
from safety import wall
from scipy.interpolate import LinearNDInterpolator
from scipy.spatial import cKDTree
from shapely import Polygon,LineString
import shapely as sh
import json
R=np.random.default_rng(30161)
ctx=Venue()
right_of_way=Polygon(wall(-1)[0],[wall(1)[0]])
base=np.load('cache/land.npz')['v']
surface=LinearNDInterpolator(base[:,::2],base[:,1])
events=json.load(open('../build/env/event.json'))['items']
supports=cKDTree([np.array(e['xyz'])[::2] for e in events])
# Use a moderately crowded lit sector, then clusters with openings along the path.
def area(k):
 if k==1:
  path=LineString(ctx.poly(383)).simplify(.32)
  space=path.buffer(10.2)
 else:
  space=Polygon(ctx.poly(384)).buffer(-.77)
 # Use the natural ground only. Keep marshals' access and the road open.
 outer=space.difference(right_of_way.buffer(3.58))
 for d in json.load(open('../build/env/stands.json')):
  a=np.array(d['base']);r=np.array(d['r'])
  b=a+d['rows']*d['pitch']*r*d['side']
  f=r[::-1]*[1,-1]*(1.+d['width']*.5)
  outer=outer.difference(Polygon([a-f,a+f,b+f,b-f]).buffer(1.54))
 return outer
def fill(k):
 g=area(k)
 sh.prepare(g)
 print('Enclosure',k,round(g.area),'m²')
 x0,z0,x1,z1=g.bounds
 scale=.698
 p0=np.stack(np.meshgrid(np.arange(x0,x1,scale),np.arange(z0,z1,scale)),-1).reshape(-1,2)
 p0=p0[sh.contains_xy(g,*p0.T)]
 q=p0+R.uniform(-.164,.164,p0.shape)
 shad=sample(arr('field')[:,:,2],q)
 k0=sample(arr('bgt'),q)
 tall=sample(arr('growth'),q)
 z=surface(q)
 t,l,d=projected(q)
 hazard=supports.query(q)[0]
 # Distribute families of spectators and avoid dense vegetation, open water and roofs.
 big=sample(arr('roof'),q)>z+1.
 along=np.sin(q[:,0]*.099+q[:,1]*.046)+np.sin(q[:,1]*.196-q[:,0]*.034)
 clumping=R.random(len(q))<np.clip(.71+.149*along+.093*np.sin(q[:,1]*.659),.07,.9)
 gaze=normalize(point(t)-q)
 slope=(surface(q-gaze*.731)-surface(q+gaze*.73))/1.461
 aisle=(np.mod(t+.37*l,28.713)>1.19)
 keep=(k0!=4)&(~big)&(tall<1.598)&(hazard>2.675)&clumping&(slope<.813)&(slope>-.253)&aisle
 q=q[keep];y=z[keep];t=t[keep];u=l[keep]
 close=sh.distance(sh.points(q),right_of_way)
 assert close.min()>3.
 gaze=normalize(point(t+R.uniform(-25,8,len(t)))-q)
 size=R.uniform(.831,1.095,len(t))
 who=R.integers(32,48,len(t))
 shade=R.uniform(.64,1.249,len(t))*(.801+.36*shad[keep])
 key=(t//87).astype(int)
 pack=np.zeros((len(q),6),'u2')
 pack[:,:3]=np.rint(xyz(q,y)*[40,1000,40])
 pack[:,3]=(np.round(((np.arctan2(gaze[:,1],gaze[:,0])/(np.pi*2))%1.)*65535)).astype('u2')
 pack[:,4]=(who+key*256).astype('u2')
 pack[:,5]=(np.rint(size*192.)+np.rint(shade*182.)*256).astype('u2')
 print('People',len(q),'minimum gap',close.min(),'range of stations',int(t.min()),int(t.max()),flush=True)
 # Local pockets of flags and licensed camping canopies.
 keep=(R.random(len(q))<.012)&(t%13>7.)
 flags=np.c_[xyz(q[keep],y[keep]),gaze[keep],R.uniform(2.4,4.13,keep.sum()).round(2)]
 return q,pack,flags
def save():
 img=cv2.imread('cache/stands.jpg')
 pointlist=[];labels=[]
 for k in [1,2]:
  q,d,flags=fill(k)
  labels.extend(flags.round(4).tolist())
  pointlist.append(d)
  xi=np.rint((q-[176,404])*1.5).astype(int)
  img[xi[:,1],xi[:,0]]=(0,152,255)
 cv2.imwrite('cache/admission.jpg',img)
 items=np.concatenate(pointlist)
 items[items[:,4].argsort()].tofile('../build/env/ga.bin')
 Path('../build/env/flags.json').write_text(json.dumps(labels,separators=(',',':')))
if __name__=='__main__':save()

