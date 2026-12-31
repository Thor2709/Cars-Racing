"""A low-detail layer for the Zandvoort beachfront and the town south of the track.
Extrude current Kadaster footprints to robust DSM/ground percentiles. Only visible
for distant horizons and the higher photographic cameras.
"""
from coast import *
import shapely
import collections
def structures():
 seen=set()
 for file in sorted(root.glob('town*.json')):
  for f in json.load(open(file))["features"]:
   info=f['properties']
   key=info['lokaal_id']
   if key in seen or info.get('termination_date') or info.get('eind_registratie'):continue
   seen.add(key)
   if int(info.get('relatieve_hoogteligging',0))<0:continue
   for piece in get_parts(shape(f['geometry'])):
    if piece.geom_type!='Polygon' or piece.area<42:continue
    xz=(np.array(piece.exterior.coords)[:-1,:2]-[97000.,490200.])*[1.,-1.]
    center=xz.mean(0)
    if (center>0.).all() and (center<1600.).all() and tree.query(center)[0]<466.:continue
    yield key,shapely.Polygon(xz)
def geometry():
 layers=np.load('cache/coast.npz')
 dt,ds=layers['dt'],layers['dsm']
 roofs=image('')
 rng=np.random.default_rng(957)
 classes=collections.defaultdict(list)
 mass=[];zones=collections.defaultdict(list)
 for key,g in structures():
  q=np.array(g.exterior.coords)[:-1]
  p=(q+2399.)*.5
  a,b=np.floor(p.min(0)).astype(int);c,d=1+np.ceil(p.max(0)).astype(int)
  if a<0 or b<0 or c>=3200 or d>=3200:continue
  mask=np.zeros((d-b,c-a),'uint8')
  cv2.fillPoly(mask,[np.int32(np.rint((p-[a,b])*16))],1,shift=4)
  use=mask>0
  if use.sum()<6:continue
  ground=dt[b:d,a:c][use];surface=ds[b:d,a:c][use]
  z=np.median(ground)
  roof=np.percentile(surface,79.)
  H=roof-z
  if H<2.64 or z<-.35:continue
  if H<8 and g.area<61:continue
  shape=g.simplify(.62 if H>12. else .87)
  if H<8 and g.area<118.:shape=oriented_envelope(shape)
  xy=np.array(shape.exterior.coords)[:-1];n=len(xy)
  if n<3:continue
  center=xy.mean(0)
  roof_color=np.median(roofs[b:d,a:c][use],0)
  roof_color=np.clip(roof_color,54,217)
  tint=rng.uniform(.947,1.041)
  A=np.array([194,187,171])if H>10.24 else np.array([[182,158,141],[159,124,94],[213,208,192],[122,111,103],[178,135,102]])[rng.integers(5)]
  A=A*tint
  floor=min(z-1.02,ground.min()-.67)
  inds=earcut.triangulate_float64(xy,np.uint32([n])).reshape(-1,3)
  coords=xyz(xy,roof);plinth=xyz(xy,floor)
  points=coords[inds]
  facet=np.empty((len(points)+2*n,3,3),'f')
  facet[:len(points)]=points
  facet[len(points):]=np.stack([coords,np.roll(coords,-1,0),plinth,plinth,np.roll(coords,-1,0),np.roll(plinth,-1,0)],axis=1).reshape(-1,3,3)
  a,b,c=facet.transpose(1,0,2)
  normal=np.cross(c-a,b-a)
  midpoints=facet.mean(1)
  inner=np.sum((midpoints[:,::2]-center)*normal[:,::2],1)<0.
  normal[inner]*=-1.
  normal[:len(points)]=[0.,1.,0.]
  ok=np.linalg.norm(normal,axis=1)>.005
  normals=normalize(normal[ok])
  pos=facet[ok].reshape(-1,3);nr=np.repeat(normals,3,axis=0)
  color=np.where(nr[:,1:2]>.5,roof_color,A)
  floors=max(1,round(float(H)/3.108))
  q=np.empty((len(pos),14),'u1')
  q[:,:6]=np.rint((pos+[2400.,10.,2400.])*[10,100,10]).astype('<u2').view('u1')
  q[:,6:9]=np.rint(nr*127).astype('i1').view('u1')
  q[:,9:12]=np.rint(color).astype('u1')
  q[:,12]=np.rint(np.clip((roof-pos[:,1])/H*floors*8,0,255)).astype('u1')
  q[:,13]=rng.integers(256)
  zone=(int((center[0]+1600)//647),int((center[1]+600)//638))
  zones[zone].append(q)
  mass.append([*center,z,roof,H,g.area])
 summary=np.array(mass)
 print('Beachfront and town',len(summary),'above 12 m',np.count_nonzero(summary[:,4]>12.),'tower bases and ground/top/height/area',flush=True)
 print(summary[np.argsort(-summary[:,4])[:10]].round(1))
 pack=[]
 for zone,tile in zones.items():
  data=np.concatenate(tile)
  pack.extend([struct.pack('<I',len(data)),data.tobytes()])
 (dest/'town.bin').write_bytes(b''.join(pack))
 print('batches',len(zones),'data',sum(len(x)for x in pack))
if __name__=='__main__':geometry()

