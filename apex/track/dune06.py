"""Grounded meadow and dune clumps for two banks visible in e008, e012 and e013.
The photos select the planting zones. The individual roots are generated, not measured.
Start in apex/track with the revised terrain cache. No external images are used here.
"""
from field import *
import struct,json
from scipy.interpolate import LinearNDInterpolator
raw=np.load('cache/land.npz')['v']
elev=LinearNDInterpolator(raw[:,::2],raw[:,1])
rng=np.random.default_rng(841739)
groups=[];names=[]
def cover(name,box,pitch):
 a,b,c,d=box
 xy=np.mgrid[a:c:pitch,b:d:pitch].reshape(2,-1).T
 xy+=rng.uniform(-.488,.488,xy.shape)*pitch
 xy=np.round(xy*40)/40
 x,z=xy.T
 t,u,m=projected(xy)
 h=elev(xy)
 q=len(x)
 phase=np.cos(.712*x-1.01*z)+.455*np.sin(1.716*x+1.261*z)+.703*np.sin(.317*z-.233*x)
 grains=rng.uniform(-.092,.118,q)
 if name=='Club':
  ok=(h>5.934)&(h<10.52)&(t>1082.)&(t<1124.)&(u>0)&(m>9.4)&(m<28.4)
  # Keep the service path and the paved deck open. Cover the east-facing
  # part of the bank, which projects to the left of the service opening.
  crowd=(x>701.531)&(z>938.2)&(m>12.)
  hedge=ramp(h,6.022,7.132)*ramp(h,10.534,10.071)
  prob=(.42+.187*phase+.156*crowd)*(.732+.387*hedge)
  scale=rng.uniform(.264,.738,q)*(.854+.136*phase+.263*hedge)
  brown=np.clip(.804+grains+.071*phase,.471,.966)
  lum=np.clip(.42+grains*.75+.114*phase,.291,.735)
  width=rng.uniform(1.045,1.742,q)
  plant=rng.integers(17,25,q)
  plant[(rng.random(q)<.147)&(phase<.761)]=15
 else:
  ok=(u>0)&(t>2112)&(t<2351)&(m>9.45)&(m<39.)&(h>4.261)
  # Avoid the two low tracks behind the rail and the foot of the crane.
  ok &= ((m>10.364)|((z<1115)&(h>4.79)))&(z<1162.)&(x<1001.)
  prob=.314+.172*phase
  scale=rng.uniform(.234,.54,q)*(.939+.266*phase)
  brown=np.clip(.673+grains+.164*np.cos(.471*z+.227*x)+.114*phase,.176,.936)
  lum=np.clip(.736+grains+.058*phase,.415,.949)
  width=rng.uniform(.81,1.647,q)
  plant=rng.integers(17,25,q)
  plant[(rng.random(q)<.251)&(phase<.522)]=15
  shrub=rng.random(q)<.012
  scale[shrub]*=2.36
  plant[shrub]=rng.integers(5,10,np.sum(shrub))
 ok&=(rng.random(q)<prob)
 idx=np.flatnonzero(ok)
 height=np.clip(scale[idx],.14,1.761)
 code=np.rint(np.c_[x[idx]*40,h[idx]*1000-17,z[idx]*40,height*1000,
                      plant[idx]+np.rint(width[idx]*100)*256,
                      np.rint(brown[idx]*255)+np.rint(lum[idx]*164)*256])
 assert np.all(code<65536) and np.all(code>=0)
 code=code.astype('<u2')
 groups.append(struct.pack('<I',len(idx))+code.tobytes())
 gap=elev(code[:,[0,2]]*.025)-code[:,1]*.001
 assert np.min(gap)>.0164 and np.max(gap)<.0176
 return dict(name=name,roots=len(idx),shortest=round(float(height.min()),3),tallest=round(float(height.max()),3),
   nearest_edge=round(float(m[idx].min()),4),max_root_depth_mm=round(float(gap.max()*1000),4))
if __name__=='__main__':
 for args in [('Club',(682.,934.,718.,956.5),.166),('Turn 9 west',(902.,1103.,939.,1159.),.318),
   ('Turn 9 east',(939.,1094.,1001.,1122.),.324)]:
  a=cover(*args);print(a);names.append(a)
 out=Path('../build/env/strand06.bin')
 out.with_suffix('.next').write_bytes(b''.join(groups))
 out.with_suffix('.next').replace(out)
 Path('../docs/TurnNine06Roots.json').write_text(json.dumps(names,indent=1)+'\n')
