"""Convert fitted survey lines to regular support intervals and tag trackside equipment.
Structures and the event dressing are interpreted from operator photos and the FIA diagram."""
from field import *
from scipy.ndimage import gaussian_filter1d
from shapely import LineString
def wall(sign):
 f=np.load('cache/wall%d.npz'%sign)
 return f['q'],f['d']
# 0 double-wave steel, 1 pit parapet, 2 tyre bundle, 3 concrete, 4 energy-absorbing block, 5 low divider
# ad keys defined in signage.js. Height describes nominal top of fence above grade, in metres.
design={
-1:[
 (0,0,4.36,1),(30,0,4.36,0),(92,0,4.36,1),(132,0,4.36,0),(205,0,4.36,17),(254,0,4.36,0),
 (274,4,4.2,0),(304,2,4.2,4),(413,2,4.2,0),(466,0,4.2,0),(516,0,4.2,3),
 (620,0,4.2,0),(640,2,3.8,2),(687,4,3.7,0),(738,0,0.,0),(848,0,0,0),
 (934,0,0,0),(988,0,4.12,5),(1129,0,4.12,12),(1219,0,4.12,12),(1258,0,0,0),
 (1324,0,3.98,5),(1356,0,4.13,5),(1492,0,4.13,0),(1559,2,4.12,5),
 (1657,2,3.85,0),(1764,2,3.85,6),(1860,0,3.96,0),(1946,0,0,0),
 (1970,4,4.,0),(1991,2,4.,4),(2088,0,4.05,4),(2179,2,3.8,0),
 (2225,2,3.8,3),(2288,0,4.2,0),(2390,0,4.2,4),(2428,0,0,0),(2502,0,3.8,0),
 (2540,0,4.38,5),(2620,0,4.38,6),(2765,0,4.38,0),(2805,0,4.38,7),(2967,0,4.38,0),
 (3037,3,4.1,5),(3071,4,0,0),(3119,2,0,0),(3180,0,0,0),(3247,0,4.17,3),
 (3384,0,4.17,0),(3424,2,4.17,3),(3538,2,4.,2),(3585,2,4.,0),(3628,3,4.62,6),
 (3731,3,4.62,1),(3887,3,4.62,0),(3933,0,4.25,0),(3953,3,4.25,7),
 (3989,0,4.25,7),(4060,0,4.25,5),(4150,0,4.33,1),(4238,0,4.33,0),(4248,0,4.36,1)],
1:[
 (0,1,3.52,17),(125,1,3.52,1),(131,1,0,16),(189,1,0,16),(195,0,4.05,0),(227,0,4.05,17),
 (339,0,3.93,0),(397,0,0,0),(423,0,3.95,3),(490,0,3.95,3),(553,0,3.95,0),
 (585,0,3.95,3),(698,0,3.95,0),(721,4,4.6,0),(743,3,4.65,6),
 (816,3,4.64,6),(870,3,4.35,0),(919,0,4.,0),(1014,0,4.,12),(1084,0,4.,12),
 (1120,0,0,12),(1207,0,0,0),(1243,0,0,0),(1285,0,0,0),
 (1321,0,0,0),(1404,0,0,0),(1500,0,0,5),(1577,0,0,0),(1799,0,0,0),
 (1887,0,0,0),(1973,0,0,0),(2025,0,0,0),(2244,0,0,0),(2346,0,0,0),
 (2406,4,0,0),(2431,2,0,0),(2508,2,0,0),(2565,0,0,0),(2611,0,0,0),
 (2725,0,0,0),(2800,0,0,0),(2873,0,4.16,7),(2946,0,4.16,0),
 (2993,3,4.36,0),(3023,0,0,0),(3079,0,4.25,4),(3183,0,4.25,0),(3258,0,4.25,2),
 (3337,0,0,0),(3408,0,0,0),(3492,0,0,0),(3541,0,0,0),(3606,0,4.45,0),
 (3650,0,0,0),(3750,0,0,0),(3840,0,0,0),(3902,3,4.65,1),
 (3992,3,4.65,6),(4088,3,0,0),(4098,4,0,0),(4104,1,3.65,1),(4191,1,3.51,1)]}
gaps={-1:[(622,626),(868,875),(974,980),(1257,1265),(1504,1510),(1851,1855),(1951,1957),
 (2594,2598),(3072,3078),(3253,3257),(3931,3936),(4245,4252)],
 1:[(191,195),(402,414),(582,586),(705,709),(847,852),(1110,1116),(1241,1250),(1397,1402),
 (1544,1551),(1820,1825),(1948,1953),(2032,2037),(2595,2600),(2711,2717),(2833,2838),(3022,3027),
 (3164,3168),(3372,3382),(3630,3635),(3834,3838),(4092,4098)]}
def artwork(ad,kind,u):
 # Art intervals repeat an integral number of panels so no lettering is cropped.
 cuts=np.r_[0,np.flatnonzero(np.diff(ad))+1,len(u)]
 base=np.zeros_like(u);span=np.zeros_like(u)
 for i,j in zip(cuts,cuts[1:]):
  if not ad[i]:continue
  end=min(len(u)-1,j)
  size=u[end]-u[i]
  count=max(1,round(size/(8.22 if ad[i]==16 else 6.14 if kind[i]==0 else 5.07)))
  if size<3.9:ad[i:j]=0;continue
  uv=(u[i:end+1]-u[i])*count/size
  base[i:end]=uv[:-1];span[i:end]=np.diff(uv)
 return base,span
def prepare(q,t,sign,flags=None):
 xy=np.vstack([q,q[0]]) if flags is None else q
 T=np.r_[t,L] if flags is None else t
 D=np.r_[0,np.cumsum(np.linalg.norm(np.diff(xy,axis=0),axis=1))]
 length=D[-1]
 u=np.linspace(0,length,int(np.rint(length/4.03))*2+1)
 xz=np.stack([np.interp(u,D,h)for h in xy.T],1)
 v=np.interp(u,D,T)
 # Only spatial tangents are used here. A barrier may be oblique to the local track heading.
 tangent=np.gradient(xz,axis=0)
 if flags is None:tangent[0]=tangent[-1]=(xz[1]-xz[-2])*.5
 out=normalize(tangent)[:,::-1]*[-1,1]*sign
 y=ground(xz)
 smooth=gaussian_filter1d(y,1.21,mode='nearest')
 err=np.abs(y-smooth)
 y=smooth*.77+y*.23
 if flags is None:
  y[0]=y[-1]=(y[0]+y[-1])*.5
  # The barrier on the bank is supported just outside the painted edge.
  inner=xz-out*.31
  close=projected(inner)
  w=ramp(close[2],1.65,.54)
  y=(1-w)*y+w*height(close[0],close[1])
  records=np.array(design[sign])
  sel=np.searchsorted(records[:,0],v,'right')-1
  kind,net,ad=records[sel,1:].copy().T
  # Use mid-station to label end openings between successive posts.
  closed=inside_zone((v+np.r_[v[1:],v[-1]])/2,gaps[sign])
  kind[closed]=-1
  ad[closed]=0
 else:
  kind,net,ad=np.broadcast_to(flags,(len(u),3)).astype(float).T
 # Shield the net from vertical discontinuities at start/end markers.
 netH=gaussian_filter1d(np.where(net>0,net,4.3),1.4,mode='nearest')
 post=(np.arange(len(u))%2==0).astype('f')
 base,span=artwork(ad,kind,u)
 control=np.stack([xz[:,0],y,xz[:,1],out[:,0],out[:,1],u,kind,np.where(net>0,netH,0),ad,base,span,post*sign],1)
 print('Support samples',len(control),'max grade change %.3f'%err.max(),'elevation residual p95 %.3f'%np.percentile(err,95))
 return control.astype('<f4')
def split(data):
 # Preserve a duplicate joint between adjacent mesh chunks.
 last=len(data)-1
 for i in range(0,last,44):yield data[i:min(i+45,last+1)]
def make():
 import struct
 sectors=[]
 walls=[]
 for sign in (-1,1):
  q,d=wall(sign)
  assert LineString(np.vstack([q,q[0]])).is_simple
  buf=prepare(q,s,sign)
  walls.append(d)
  sectors.extend(split(buf))
 # Pit exit median and the rear parapet at the lane entrance.
 for index,series in enumerate(([[189,7.07],[243,7.14],[252,7.43],[269,8.56],[292,9.89],[306,10.03],[317,9.08],[323,8.29]],
                [[4091,18.23],[4097,18.39],[4126,16.83],[4160,15.94],[4190,16.31]])):
  t,x=np.array(series).T;T=np.arange(t[0],t[-1]+.1)
  q=point(T,np.interp(T,t,x))
  sectors.extend(split(prepare(q,T,1,[5,0,16 if index==0 else 0])))
 print('Sectors',len(sectors))
 assert all(np.isfinite(z).all()for z in sectors)
 Path('../build/env/rails.bin').write_bytes(b''.join(struct.pack('<I',len(z))+z.tobytes()for z in sectors))
 # Clearance, in centimetres beyond the edge, clipped for the vehicle guard in Rust.
 extra=np.stack(walls,1)
 extra[:,1]=np.where((s>=182)&(s<=243),.484,extra[:,1])
 a=np.rint(np.clip(extra*100,0,255)).astype('uint8')
 Path('../build/env/safe.bin').write_bytes(a.tobytes())
if __name__=='__main__':make()
