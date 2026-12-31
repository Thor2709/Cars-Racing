import numpy as np,json
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter1d as filt, distance_transform_edt
from trace import xy
from pathlib import Path
# Smooth the traced line, resample at close to 1 m intervals
p=np.array(xy)*2.
def length(p):return np.r_[0,np.linalg.norm(np.diff(p,axis=0),axis=1).cumsum()]
s=length(p)
p=CubicSpline(s,p,bc_type='periodic')(np.linspace(0,s[-1],4400)[:-1])
# constrain long straight to observed trace
print('straight',p[300])
def smooth(a,s):return filt(a,s,axis=0,mode='wrap')
p=smooth(p,6)
p=np.vstack((p,p[0]));s=length(p);L=s[-1]
p=CubicSpline(s,p,bc_type='periodic')(np.arange(4096)*L/4096)
p=np.roll(p,-320,axis=0)
d=np.roll(p,-1,0)-np.roll(p,1,0);d/=np.linalg.norm(d,axis=1)[:,None]
right=d[:,::-1]*[-1,1]
curv=(np.gradient(d,axis=0)*right).sum(1)*4096/L
# robust plane samples from AHN6
with open('../Zandvoort/Circuit.ply','rb') as f:
 while f.readline().strip()!=b'end_header':pass
 a=np.fromfile(f,dtype='3f4,4u1')
v=a['f0'][a['f1'][:,3]==2];v[:,1]=1600-v[:,1]
tree=cKDTree(v[:,:2])
q=p[:,None,:]+right[:,None,:]*np.arange(-5,6)[None,:,None]
dist,ix=tree.query(q,k=13,workers=4)
h=np.median(v[ix,2],2)
H=smooth(np.median(h,axis=1),3)
B=smooth(np.clip(np.median((h[:,6:]-h[:,4::-1])/np.arange(2,11,2),1),-.34,.34),5)
print('length',L,'height',H.min(),H.max(),'bank',B.min(),B.max(),'max grade',abs(np.gradient(H)).max(),'max k',abs(curv).max())
# Terrain relief, cut back around the swept asphalt mesh
dtm=np.fromfile('/tmp/ground.bin','<f4').reshape(3200,3200)[::8,::8]
bad=dtm>100;dtm=dtm[tuple(distance_transform_edt(bad,return_distances=False,return_indices=True))]
g=np.stack(np.meshgrid(np.arange(400)*4,np.arange(400)*4),axis=2)
near=cKDTree(p);r,j=near.query(g)
bed=H[j]+(right[j]*(g-p[j])).sum(2)*B[j]
dtm=np.minimum(dtm,bed-.6+np.maximum(r-11,0)*.55)
dtm.astype('f').tofile('terrain.bin')
# 3DBAG footprints and roof elevations
bag=json.load(open('../Zandvoort/Buildings.city.json'))
v=np.array(bag['vertices'])*.001;v[:,1]=1600-v[:,1];build=[]
for ob in bag['CityObjects'].values():
 if ob['type']!='Building':continue
 a=ob['attributes'];pts=v[ob['geometry'][0]['boundaries'][0][0],:2]
 z=a.get('b3_h_dak_70p')
 if z and near.query(pts)[0].min()>18:build.append([round(z,2),pts.round(2).tolist()])
json.dump(dict(L=L,road=np.c_[p,H,B,curv].round(6).tolist(),build=build),open('circuit.json','w'))
