"""Independent pinhole check of the 2005 Vantage. Keep both original cameras frozen.
Use only the three Geneva shots from the same camera and the 19 inch wheels
and outer silhouette of the frozen checkpoint to fit extrinsics. Measurements below are on 800 x 600 reference frames.
Camera scale is calculated from the EXIF focal length, resolution and sensor size.
"""
from pathlib import Path
from PIL import Image
from scipy.optimize import least_squares
from forms import *
from running import Rolling
from audit import decode,batches
import json
# Each wheel has a centre cap and bounds on the outer edge of the silver lip.
# The 3/4 views partially hide the far rim. Allow for that below.
series={
 3:[[153.,11.,0.,6.4],[[699.,292.,684.,246.,711.,341.],[501.,411.,466.,339.,534.,485.]]],
 4:[[86.,9.,0.,6.3],[[619.,371.,572.,326.,665.,415.],[178.,363.,137.,321.,218.,405.]]],
 5:[[57.,11.,0.,5.9],[[453.,414.,404.,354.,504.,475.],[111.,331.,88.,289.,133.,373.]]],
}
def photo(key):return root.parent/'refs/real'/f'ref-w05coupe-00{key}.jpg'
def intrinsics(k):
 with Image.open(photo(k))as im:
  ex=im.getexif();info=ex.get_ifd(0x8769)
  assert ex[272]=='Canon PowerShot A95' and im.size==(2592,1944)
  assert int(info[41488])==2 and abs(float(info[41988])-1)<1.e-6
  sensor=im.width*25.4/float(info[41486])
  mm=float(info[37386])
  return [mm,sensor,mm*800/sensor]
def matrix(c):
 A,B,R=np.deg2rad(c[:3])
 ca,cb,cr=np.cos([A,B,R]);sa,sb,sr=np.sin([A,B,R])
 return np.array([[cr,sr,0],[-sr,cr,0],[0,0,1]])@np.array([[1,0,0],[0,cb,-sb],[0,sb,cb]])@np.array([[ca,0,sa],[0,1,0],[-sa,0,ca]])
def project(xyz,c):
 # Input is the coachbuilder's coordinate system in mm, (rearward, up, right).
 D,f,u,v=c[3:]
 p=(np.asarray(xyz)-[2105.,850.,0.])[...,[2,1,0]]*[-.001,.001,-.001]
 q=p@matrix(c).T
 return (q[...,:2]*[f,-f]+np.array([u,v])*D)/(D-q[...,2:3])+[400.,300.]
bounds={3:[28.,132.,716.,505.],4:[78.,199.,742.,426.],5:[75.,174.,748.,486.]}
def reference(folder):
 doc,fetch=decode(root/folder/'12.glb')
 positions=np.vstack([v[::7] for name,m,v,n,f in batches(doc,fetch)])[:,[2,1,0]]+[2105.,0,0]
 from scipy.spatial import ConvexHull
 return positions[ConvexHull(positions).vertices]
def fit(k,shell):
 b=Forms(12);mm,sensor,f=intrinsics(k)
 assert b.axis==2105.
 initial,marks=series[k]
 wheels=[]
 for j in range(2):
  q=Rolling(b,j*2+1,'FR' if j==0 else 'RR')
  hub=q.O+P(0.,0.,q.c+6.)
  rim=q.face(q.lip,254.,np.linspace(0,2*pi,181))
  wheels.append(np.vstack([hub,rim]))
 def camera(x):return [*x[:4],f,*x[4:]]
 def predict(c):
  pts=project(wheels,c)
  return np.c_[pts[:,0,:],np.min(pts[:,1:,:],axis=1),np.max(pts[:,1:,:],axis=1)]
 def residual(x):
  diff=predict(camera(x))-marks
  diff[:,0:2]*=1.63
  if k!=4:diff[int(k==5),2:]*=.71
  v=project(shell,camera(x))
  frame=np.r_[v.min(0),v.max(0)]-bounds[k]
  return np.r_[diff.ravel(),x[2]*1.22,frame*.94]
 init=[*initial,0.,0.]
 result=least_squares(residual,init,bounds=([15.,0.,-6.,4.21,-200.,-200.],[175.,24.,6.,11.,200.,200.]),loss='soft_l1',f_scale=3.)
 c=camera(result.x)
 obs=predict(c)
 v=project(shell,c)
 return dict(file=photo(k).name,focalMM=mm,sensorWidthMM=sensor,intrinsicsPx=f,
   camera=c,hubErrorPx=np.round(np.linalg.norm(obs[:,:2]-np.asarray(marks)[:,:2],axis=1),3).tolist(),
   bodyExtent=np.r_[v.min(0),v.max(0)].round(2).tolist(),marked=marks,estimated=obs.round(2).tolist(),meanAbsErrorPx=round(float(np.abs(obs-marks).mean()),3))
def mounts(stage,c):
 d,_=decode(root/stage/'12.glb')
 rig=next(z['extras']['rig']for z in d['nodes'] if z['name']=='Shell')
 return project(np.array(rig['stops'])[:,[2,1,0]]*1000.+[2105.,0,0],c)
# Hand traces on the Geneva rear three-quarter photo. The far lamp's outside
# edge is hidden by its wing. Use visible samples only on that side.
# The side view is a separate diagnostic for how far the light wraps around.
near=np.array([[243.,282.],[260.,284.],[313.,289.],[357.,294.],[391.,297.],[400.,299.],[404.,302.],[405.,309.],[403.,319.],[398.,328.],[391.,331.],[377.,333.],[350.,335.],[311.,336.],[277.,334.],[245.,332.],[223.,330.],[233.,305.]])
far=np.array([[51.,259.],[66.,261.],[76.,263.],[75.,278.],[75.,293.],[74.,307.],[59.,304.],[46.,300.],[38.,296.]])
wrap=np.array([[92.,272.],[98.,277.],[106.,281.],[109.,283.],[109.,287.],[105.,294.],[102.,296.],[98.,296.],[90.,295.],[85.,293.]])
outlet=np.array([[294.,439.],[302.,438.],[314.,441.],[324.,448.],[329.,456.],[329.,463.],[324.,468.],[316.,469.],[306.,465.],[298.,459.],[294.,450.]])
def contour(shape,points,complete):
 from shapely import LineString,Point
 poly=LineString(shape)
 gap=[poly.distance(Point(p)) for p in points]
 data=dict(trace=points.tolist(),outlinePx=np.round(shape,2).tolist(),gapPx=np.round(gap,2).tolist(),mean=float(np.round(np.mean(gap),2)),worst=float(np.round(max(gap),2)))
 if complete:
  line=LineString(np.vstack([points,points[0]]))
  distances=[line.distance(poly.interpolate(u,normalized=True))for u in np.arange(256)/256.]
  data['returnMean']=float(np.round(np.mean(distances),2))
 return data
def diagnose(stage,cams):
 doc,get=decode(root/stage/'12.glb')
 mat={m:v[:,[2,1,0]]+[2105.,0.,0.] for name,m,v,n,f in batches(doc,get)if name=='Shell'}
 rear=cams['3']['camera']
 side=cams['4']['camera']
 measurements={}
 for t in doc['asset']['extras']['openings'][1]:
  j,n=t['firstVertex'],t['edges']
  u=mat[t['material']][j:j+n+1]
  if t['assembly']=='tail lamp':
   if u[:,2].mean()>0:
    measurements['near']=contour(project(u,rear),near,True)
    measurements['side']=contour(project(u,side),wrap,False)
   else:measurements['far']=contour(project(u,rear),far,False)
  if t['assembly']=='exhaust aperture' and u[:,2].mean()>0:measurements['exhaust']=contour(project(u,rear),outlet,True)
 assert set(measurements)=={'near','side','far','exhaust'}
 extent={}
 positions=np.vstack(list(mat.values()))
 for key in cams:
  xy=project(positions,cams[key]['camera'])
  extent[key]=np.r_[xy.min(0),xy.max(0)].round(2).tolist()
 return dict(stage=stage,car=12,photoWidthPx=800,contours=measurements,shellBounds=extent,stops=mounts(stage,rear).round(2).tolist())
if __name__=='__main__':
 import sys
 if sys.argv[1]=='recalibrate':
  # Only re-run to reproduce the saved observations with the original mesh.
  # No updated mesh, seam or aperture participates in camera estimation.
  s=reference(sys.argv[2])
  print(json.dumps({i:fit(i,s)for i in series},indent=1))
 else:
  cams=json.loads((root/'geneva-cameras.json').read_text())
  for tag in sys.argv[1:]:
   folder=root.parent/'dev/road05'/tag
   data=diagnose('../dev/road05/'+tag+'/mesh',cams)
   (folder/'12/geneva.json').write_text(json.dumps(data,indent=1)+'\n')
   print(tag,[(key,q['mean'],q.get('returnMean'))for key,q in data['contours'].items()],data['stops'])
