"""Measure photo landmarks with the same projection used by the game.
Run in apex/ after the WebGL geometry test. The second photograph is a crop from a
different event. The fit transfers approximate pixel scale, NOT the physical depth.
"""
import json, pathlib
import numpy as np
from scipy.optimize import least_squares
root=pathlib.Path(__file__).resolve().parents[1]
def get(p):return json.loads((root/p).read_text())
study=get('docs/Straight06Study.json')
poses=get('docs/Straight06Cameras.json')
p=np.array([float(q)for q in poses['tarzan'].split('=')[-1].split('/')])
eye=p[:3]
ray=p[3:6]-eye
ray/=np.linalg.norm(ray)
side=np.cross(ray,[0.,1.,0.])
side/=np.linalg.norm(side)
up=np.cross(side,ray)
roll=p[9]
c,s=np.cos(roll),np.sin(roll)
axes=np.stack([side*c+up*s,side*s-up*c,ray])
def uv(coords):
 a=np.array(coords)-eye
 cam=a@axes.T
 return cam[...,:2]/cam[...,2:]*319.5/np.tan(np.deg2rad(p[6])*.5)+[482.5,319.5]
wheel=study['wheel']
center=[wheel['x'],wheel['y']+wheel['axis'],wheel['z']]
hub=uv(center)
assert np.linalg.norm(hub-np.array(study['ties'][0]['render']))<.01
# e003 at 1280x853 and n003 resampled to 1274x850. Use skyline and fixed roof corners.
# Gantry fascia positions can change with advertiser. Keep them out of the fit.
ties=[
 ['roof crest',[935,110],[569,103]],
 ['roof tip',[894,122],[520,116]],
 ['rear of blue fascia',[1162,148],[819,151]],
 ['upper corner of white building',[1187,81],[845,72]],
 ['base of high-rise head',[1159,108],[809,104]],
 ['left building corner',[1166,81],[814,72]],
]
a,b=np.asarray([t[1:]for t in ties],float).transpose((1,0,2))
def project(src,x):
 mat=np.array([[x[0],x[1]],[-x[1],x[0]]])
 return src@mat+x[2:]
def residual(x):return (project(a,x)-b).flatten()
sol=least_squares(residual,[1.11,0.,-467,-17],loss='soft_l1',f_scale=3.)
res=np.linalg.norm(residual(sol.x).reshape((-1,2)),axis=1)
def transfer(x):
 return project(np.array(x)*[1280./965,848./639]+[0,2],sol.x)
check=[495,125]
before=transfer(study['old_wheel_px'])
after=transfer(hub)
out=dict(reference='n003 at 1274 x 850. 2025 Dutch GP. Transfer from e003 fixed structures.',anchors=ties,
        coefficients=sol.x.round(6).tolist(),tie_error_px=res.round(3).tolist(),
        median_anchor_error_px=round(float(np.median(res)),2),observed_hub=check,
        before=before.round(2).tolist(),after=after.round(2).tolist(),
        before_error_px=round(float(np.linalg.norm(before-check)),2),after_error_px=round(float(np.linalg.norm(after-check)),2))
# These use the original survey cache when checking a candidate against the terrain.
def terrain():
 from scipy.spatial import cKDTree
 f=root/'track/cache/land.npz'
 if not f.exists():return
 v=np.load(f)['v']
 d,index=cKDTree(v[:,::2]).query(np.array(center)[::2],4)
 shape=v[index,1]
 out['nearest_vertices_m']=dict(distance=d.round(2).tolist(),height=shape.round(2).tolist())
 out['estimated_ground_m']=round(float(np.average(shape,weights=1./(d+.01))),3)
terrain()
print(json.dumps(out,indent=1))
