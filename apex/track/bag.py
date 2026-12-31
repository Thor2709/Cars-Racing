"""3DBAG LoD 2.2 roof and wall surfaces, changed to the track reference."""
from field import *
from scipy.spatial import ConvexHull
from shapely import Polygon,oriented_envelope,get_coordinates
import json
def load():
 data=json.load(open('../../Zandvoort/Buildings.city.json'))
 xyz=(np.array(data['vertices'])*data['transform']['scale']+data['transform']['translate']-[97000,490200,0])[:,[0,2,1]]*[1,1,-1]
 objects={}
 for k,a in data['CityObjects'].items():
  if a["type"]!="BuildingPart":continue
  geos=a['geometry']
  if not geos:continue
  geo=max(geos,key=lambda x:float(x['lod']))
  parent=a['parents'][0]
  props=data['CityObjects'][parent]['attributes']
  area=props.get('b3_opp_grond')or 0
  sem=geo['semantics']
  typ=[t['type'] for t in sem['surfaces']]
  faces=[];ids=[]
  for solid,info in zip(geo['boundaries'],sem['values']):
   for poly,label in zip(solid,info):
    faces.append(([xyz[ring] for ring in poly],typ[label]))
    for ring in poly:ids+=ring
  allv=xyz[np.unique(ids)];mid=allv.mean(0)
  try:rect=get_coordinates(oriented_envelope(Polygon(allv[:,::2][ConvexHull(allv[:,::2]).vertices])))
  except:continue
  st,x=station(mid[::2])
  entry=dict(area=area,props=props,v=allv,faces=faces,mid=mid,rect=rect,s=st,x=x,version=geo['lod'])
  objects[k[-8:]]=entry
 return objects
def info():
 obj=load()
 print("records",len(obj))
 for k,v in sorted(obj.items(),key=lambda a: -a[1]['area']):
  if abs(v['x'])>100 or v['area']<28:continue
  rec=v['rect'];st,x=station(rec)
  print('%s %5.1f %5.1f %5.1f area%6d in s %4d..%4d, x %4.1f..%4.1f, height %.1f..%.1f'%(k,*v['mid'],v['area'],min(st),max(st),min(x),max(x),v['v'][:,1].min(),v['v'][:,1].max()))
  if v['area']>1700:print(rec.round(2).tolist())
if __name__=="__main__":info()

