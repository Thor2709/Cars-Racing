"""Check footprints against the continuous guide lines, in plan. Run from track.
Unmodelled walkways and body clearances above ground are outside this test.
"""
from safety import *
from shapely.geometry import Polygon
import json,sys
def box(pos,r,left,right,back,front):
 f=r[::-1]*[1,-1]
 return Polygon([pos+r*x+f*y for x,y in [(left,back),(left,front),(right,front),(right,back)]])
rails={k:LineString(np.vstack([wall(k)[0],wall(k)[0][0]])) for k in [-1,1]}
def check(pos,r,l,h,b,f):
 a=box(pos,r,l,h,b,f)
 pts=np.asarray(a.exterior.coords)[:-1]
 x,d,delta=projected(pts)
 return [*map(lambda u:round(u,3),[min(rail.distance(a) for rail in rails.values()),float(delta.min())])]
def equipment(path):
 obj=next(x for x in json.loads(path.read_text())['items'] if x['type']=='crane' and x['id']==0)
 pos,r=np.asarray(obj['xyz'])[::2],np.array(obj['r'])
 return dict(position=pos.tolist(),centre_m=check(pos,r,-.001,.001,-.001,.001),outriggers_m=check(pos,r,-2.665,2.665,-2.6,2.6))
def run():
 out={'units':'m in plan. Each pair gives the smallest distance from the footprint to either continuous barrier guide, then the smallest corner distance from the road edge. Rail thickness is excluded. The wall support is mounted to the barrier. Only the case must clear the guide.','lift':{},'Gerlach':{}}
 folder=Path('../build/env')
 out['lift']['D']=equipment(folder/'event.json')
 earlier=Path('../dev/circuit06/sourceC/event.json')
 if earlier.exists():out['lift']['C']=equipment(earlier)
 for name,t,d,l,h,b,f in [
   ('far board',541.68,3.078,-.608,.608,-.233,.233),
   ('near board',584.59,3.391,-.625,.625,-.233,.233),
   ('suspended case',580.12,4.274,-.462,.462,-.163,.206),
   ('wall support',580.12,4.274,-.774,-.692,-.041,.041),
   ('pad and locker',515.25,7.01,-.843,.843,-2.001,.929),
   ('loudspeaker post',503.87,6.33,-.093,.488,-.279,.31),
   ('shelter',492.41,7.671,-1.244,1.244,-1.582,1.582)]:
  centre,r=line(t)
  pos=centre-r*(interp(t,road[:,5])+d)
  out['Gerlach'][name]=check(pos,r,l,h,b,f)
 print(json.dumps(out,indent=1))
 if '--save' in sys.argv:
  Path('../docs/Bowl06Footprints.json').write_text(json.dumps(out,indent=1)+'\n')
 assert min(out['lift']['D']['outriggers_m'])>7
 for name,(rail,edge) in out['Gerlach'].items():
  if name=='wall support':
   assert edge>4 and rail<.09,(name,rail,edge)
  else:
   assert edge>2.1 and rail>.115,(name,rail,edge)
if __name__=='__main__':run()
