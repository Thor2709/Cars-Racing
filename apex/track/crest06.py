"""Measure the Slotemaker and crest views using the local survey cache.
The temporary equipment marks are visual estimates for a particular race.
Run from track using the same cache as camera_match.py and city.py.
"""
import struct
from scipy.interpolate import LinearNDInterpolator
from camera_match import *
from safety import wall
def aim(t,x,y,t2,x2,f,roll=0.):
 c=around(t,x); c[1]=y
 d=around(t2,x2)-c
 return [*c,np.arctan2(d[2],-d[0]),np.arctan2(d[1],np.linalg.norm(d[::2])),roll,f]
def wallpts(t,sign,y=0.):
 xy=interp(t,wall(sign)[0])
 a,b=signed(xy).T
 return np.stack([a,height(t,sign*interp(t,road[:,5]))+y,b],-1)
def slot(c):
 # e008 at 955 x 636. Keep image scale fixed for the residuals.
 a=Camera(955,636,c)
 a.line('left white',edge(np.arange(1005,1223,.6),1,-.074),[[8,346],[133,334],[267,325],[489,300],[610,288],[706,265],[901,229],[948,218]])
 a.line('kerb',edge(np.arange(1110,1265,.4),-1,-.074),[[648,331],[522,361],[409,386],[353,404],[342,417],[353,431],[388,447],[422,457],[745,524],[871,546],[951,562]])
 a.line('wall',wallpts(np.arange(1015,1156,.6),1),[[541,277],[668,249],[767,230],[902,205]],.35)
 a.bind('corner',edge(np.array([1196.7]),-1,-.074),[[352,404]],.38)
 a.prior=lambda v:(v-a.c0)/np.array([4.,.5,4.,.019,.011,.005,490.])
 return a
def rise(c):
 # e010, behind the slope. The unconstrained solution is obstructed.
 a=Camera(955,636,c)
 a.line('left',edge(np.arange(1257,1435,.6),-1,-.07),[[262,440],[170,396],[105,364],[34,321],[3,289],[7,209],[115,178],[211,162],[310,155],[431,150],[657,147],[910,145]])
 a.line('kerb',edge(np.arange(1277,1435,.5),1,-.07),[[709,416],[542,375],[441,342],[375,309],[341,271],[344,243],[378,225],[465,200],[539,191],[678,172],[793,164]])
 a.bind('corner',edge(np.array([1319.94,1349.0]),1,-.07),[[437,342],[340,253]],.32)
 a.prior=lambda v:(v-a.c0)/np.array([9.,.56,9.,.09,.015,.005,760.])
 return a

def roof():
 # Recover the building from the original 3DBAG triangulation before
 # mesh compression, using the same quantisation scales as build/tiles.js.
 city=Path('cache/city.bin').read_bytes()
 start=0;points=[]
 while start<len(city):
  x,z,n,m=struct.unpack_from('<iiII',city,start)
  start+=16
  data=np.frombuffer(city,dtype=np.uint8,count=n*12,offset=start).reshape(n,12)
  pos=data[:,:6].copy().view('<u2')/[250,2000,250]+[x,0,z]
  valid=(pos[:,0]>606)&(pos[:,0]<710)&(pos[:,2]>925)&(pos[:,2]<980)&(data[:,10]==29)&(pos[:,1]>10.)
  if valid.any():points.append(pos[valid])
  start+=n*12+2*m
 return np.unique(np.vstack(points),axis=0)
def project(aa,world):
 w=np.asarray(world)
 st=signed(w[:,::2])
 return aa.uv(aa.a,np.stack([st[:,0],w[:,1],st[:,1]],1))
def fixed(c,weight=1.):
 a=slot(c)
 q=roof()
 k=q[[5,7,9,11]]
 st=signed(k[:,::2])
 a.bind('upper roof',np.stack([st[:,0],k[:,1],st[:,1]],1),[[551,29],[315,33],[548,26],[317,32]],weight)
 return a
C=[76.59557,6.53763,485.73985,-1.06545,-.01502,-.02677,5453.71538]

def errors(a):
 details={}
 for name,p,q,w in a.wire:
  v=a.uv(a.a,p);d=np.diff(v,axis=0)
  ab=q[:,None,:]-v[:-1]
  u=np.clip((d*ab).sum(-1)/np.maximum((d*d).sum(-1),1.e-8),0,1)
  gap=np.linalg.norm(ab-u[...,None]*d,axis=2).min(axis=1)
  details[name]=[len(q),round(float(np.median(gap)),3),round(float(np.max(gap)),3)]
 for name,p,q,w in a.ties:
  v=a.uv(a.a,p)
  delta=v-q
  details[name]=dict(count=len(q),offsets=delta.round(2).tolist(),rms=round(float(np.sqrt(np.mean(np.sum(delta**2,axis=1)))),3))
 return dict(camera=a.args(),errors=details)
raw=np.load("cache/land.npz")['v']
elev=LinearNDInterpolator(raw[:,::2],raw[:,1])
def worldpose(w,h,params):
 x,y,z,x2,y2,z2,field,angle=params
 a,b=signed(np.array([[x,z],[x2,z2]]))
 tilt=np.arctan2(y2-y,np.linalg.norm(b-a));az=np.arctan2((b-a)[1],(a-b)[0])
 l=Camera(w,h,[a[0],y,a[1],az,tilt,angle,.5*h/np.tan(np.radians(field)*.5)])
 l.a=l.c0
 return l

def nearest(cam,station,sign,target,guess):
 def position(t,o):
  k=interp(t,road)
  q=point(t,sign*(k[5]+o))
  x,z=signed(q)
  return np.array([x,elev(q[None])[0],z])
 def err(p):
  return cam.uv(cam.a,position(*p)[None])[0]-np.array(target)
 m=least_squares(err,[station,guess],max_nfev=100)
 t,o=m.x;pt=position(t,o)
 dp=np.stack([pt,pt+[0,1.,0],position(t,o+1)])
 a,b,c=cam.uv(cam.a,dp)
 return dict(pixel=target,station=round(float(t),3),margin=round(float(o),3),height_nap_m=round(float(pt[1]),3),
  rail_margin_m=round(float(interp(t,wall(sign)[1])),3),up=(b-a).round(2).tolist(),side=(c-a).round(2).tolist())
def main():
 a=slot([79.87884,6.94379,493.54197,-1.076,-.01622,-.01328,5629.728]).solve(False)
 b=fixed(C,.56).solve(False)
 c=rise([54.853,14.92,422.843,2.333,-.066,0,4550.])
 c.c0=np.array([-70.0677,7.44,329.31583,2.39548,-.00517,.02939,11626.8])
 c.prior=lambda v:(v-c.c0)/[6.,.005,6.,.026,.023,.01,400]
 c.solve(False)
 active=worldpose(955,636,[752.1374,9.03,959.511,900.65235,5.508,893.162,4.744,.025])
 raised=rise(active.c0);raised.a=raised.c0
 coords=roof()
 frame=(coords-[678.76,10.61,940.38])
 frame[:,[0,2]]=frame[:,[0,2]]@np.array([[.11781,-.99304],[.99304,.11781]])/np.hypot(.11781,.99304)
 def down(v):
  q=toWorld(v.a[:3]);return round(float(q[1]-elev(q[None,::2])[0]),3)
 obs={'description':'e008 and e010 in 955 x 636 working pixels. Each line reports number of traces, median and maximum normal offset in pixels. Roof ties use 3DBAG corners. Both the plate and the road were used to fit the camera. Only relative differences are significant.',
  'building':'National 3DBAG 2.2 shell on the east side of the club. Columns follow the building edge, height above NAP 10.61 m and depth into the club.',
  'building_points':frame.round(3).tolist(),'high_roof_minus_low_roof_m':round(float(np.ptp(coords[:,1])),3),
  'line_only':errors(a),'line_and_roof':errors(b),'roof_camera_clearance_m':down(b),
  'reverse_of_terrace':dict(pixel_centres=[nearest(b,1114,1,[x,y],7.1)for x,y in [[474,279],[485,278],[502,279],[393,291],[548,274]]]),
  'rise_behind_barrier':errors(c),'obstructed_camera_clearance_m':down(c),
  'rise_raised':errors(raised),'raised_camera_clearance_m':down(raised),
  'near_board':nearest(active,1321,1,[697,343],5.18)}
 print(obs['line_and_roof'],obs['rise_raised'],obs['near_board'])
 print('Camera clearance',down(a),down(b),down(c),down(raised))
 Path('../docs/Crest06Survey.json').write_text(json.dumps(obs,indent=1)+'\n')
if __name__=='__main__':main()
