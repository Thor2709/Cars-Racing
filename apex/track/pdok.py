"""Separate active Kadaster polygons from historical records. Clip to the 1600 m project square."""
from orthogonal import *
from collections import Counter
from shapely.geometry import shape,box
import shapely
def pts(v,res=2):
 a=np.asarray(v)[:,:2]
 return np.rint(((a-[97000,490200])*[res,-res])-.5).astype(np.int32)
def features(kind):
 p=Path('../refs/pdok/'+kind+'.json')
 for f in json.load(open(p))['features']:
  prop=f['properties']
  if prop.get('termination_date') or prop.get('eind_registratie'):continue
  geom=shape(f['geometry'])
  yield prop,geom
def ring(im,g,value,res):
 for p in shapely.get_parts(g):
  if p.geom_type=='Polygon':
   cv2.fillPoly(im,[pts(b.coords,res) for b in [p.exterior,*p.interiors]],value)
def mosaic(label):
 path='../refs/pdok/'+label+'%d%d.jpg'
 return np.vstack([np.hstack([cv2.imread(path%(i,j)) for i in range(4)])for j in range(3,-1,-1)])
def bgt():
 out=np.zeros((3200,3200),np.uint8)
 colors=[[38,39,39],[58,94,120],[64,86,44],[80,156,119],[177,142,38],[120,120,120],[161,168,169],[207,217,235]]
 for key in ['begroeidterreindeel','onbegroeidterreindeel','ondersteunendwegdeel','wegdeel','waterdeel']:
  c=Counter()
  for p,g in features(key):
   f=p.get('fysiek_voorkomen',p.get('type'))
   c[(f,p.get('plus_fysiek_voorkomen'))]+=1
   i=1 if f=='duin' else 2 if f in ('bos','struiken','houtwal') else 3 if key.startswith('begro') or f in ('groenvoorziening','grasland overig') else 4 if key=='waterdeel' else 5 if f in ('gesloten verharding','open verharding','erf') else 6 if f in ('half verhard','onverhard') else 7
   ring(out,g,i,2)
  print(key,c.most_common(8))
 np.save('cache/bgt.npy',out)
 im=np.array(colors,'uint8')[out]
 for p,l in features("scheiding_lijn"):
  for g in shapely.get_parts(l):cv2.polylines(im,[pts(g.coords)],False,(40,11,248),3)
 d=np.load('cache/game.npz')
 cv2.polylines(im,[(d['road'][:,:2]*2).astype('i')],True,(229,229,172),4)
 cv2.imwrite('cache/bgt.jpg',cv2.resize(im,(925,925)))
if __name__=='__main__':
 bgt()
 for k in ['rgb','ir']:
  a=mosaic(k)
  print(k,a.shape,a[3200:3250,1600:1650].mean((0,1)))
  cv2.imwrite('cache/'+k+'.jpg',cv2.resize(a,(1000,1000)))

