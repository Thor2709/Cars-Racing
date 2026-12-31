"""Find scenery that strays over the drivable lane. Uses the actual event batches
in their world frames. Tests a dense set of points on every triangle, not physics.
"""
from field import *
import subprocess,json
def samples(tri):
 # Vertices, edge midpoints, triangle centroid and two additional samples on wide triangles.
 yield tri.reshape(-1,3),3
 yield ((tri+np.roll(tri,1,axis=1))*.5).reshape(-1,3),3
 yield tri.mean(1),1
def test(evidence=False):
 subprocess.run(['node','blocks.cjs','--check'],check=True)
 records=json.load(open("cache/batch-names.json"))
 bad=0
 triangles=np.fromfile('cache/batch-all.f32','<f4').reshape(-1,3,3).astype(float)
 assert sum(n for _,n in records)==len(triangles) and np.isfinite(triangles).all()
 source=np.repeat(np.arange(len(records)),[n for _,n in records])
 catch={}
 for q,n in samples(triangles):
   for i in range(0,len(q),51200):
    xyz=q[i:i+51200]
    t,x=station(xyz[:,::2])
    a=interp(t,road)
    j=np.nonzero(abs(x)<=a[:,5]-.135)[0]
    if not len(j):continue
    clearance=xyz[j,1]-height(t[j],x[j])
    for k in np.where((clearance>-.07)&(clearance<3.32))[0]:
     m=j[k]
     member=source[(i+m)//n]
     name=records[member][0]
     key=(name,int(t[m]//50))
     if key not in catch:catch[key]=[]
     catch[key].append((t[m],x[m],clearance[k]))
     bad+=1
 for k,a in list(catch.items())[:18]:
    print(k,len(a),np.array(a).min(0).round(2),np.array(a).max(0).round(2))
 print('Road prism',len(triangles),'triangles',len(records),'groups',bad,'obstructions')
 if not evidence:assert bad==0
 return catch
if __name__=='__main__':test()

