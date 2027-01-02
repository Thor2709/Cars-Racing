"""Calibrate each *reference* camera once, independently of candidate meshes.

Anchor coordinates in poses.json are [distance from nose, height, lateral]
in millimetres, followed by u,v and estimated annotation/model uncertainty
in pixels. A null observation constrains only the remaining axis. Angles
are degrees. Image coordinates are measured from the top left of the
entire comparison. No bounding-box normalisation or per-axis stretching.
"""
import argparse
import json
from pathlib import Path

import cv2
import numpy as np
from scipy.optimize import least_squares

HERE=Path(__file__).resolve().parent

def view(cam):
    a,b,r=np.deg2rad(cam[:3])
    x=np.array([-np.cos(a),0.,-np.sin(a)])
    z=np.array([np.sin(a)*np.cos(b),np.sin(b),-np.cos(a)*np.cos(b)])
    y=np.cross(x,z)
    return np.array([x*np.cos(r)-y*np.sin(r),x*np.sin(r)+y*np.cos(r),z])

def world(stations,axis):
    return (np.asarray(stations,dtype=float)-[axis,650.,0.])[:,::-1]*.001

def project(cam,points):
    q=points@view(cam).T
    f=cam[4]/(1.-q[:,2:]/cam[3]) if cam[3] else cam[4]
    if len(cam)==9:
        # u,v is the projection of the body datum, cx,cy the lens axis.
        # With an off-centre subject the two differ even on a full frame.
        origin=np.asarray(cam[7:9])
        return (q[:,:2]+(np.asarray(cam[5:7])-origin)/cam[4])*f+origin
    return q[:,:2]*f+cam[5:7]

def solve(spec,skip=None):
    seed=np.float64(spec['start'])
    # Limit weak degrees of freedom for distant or nearly planar views.
    # A crop changes the final 2D offset. It does not require the car
    # to be centred, or the left and right projected widths to agree.
    sigma=np.float64(spec['prior'])
    active=sigma>0
    anchors=[a for name,a in spec['anchors'].items() if name!=skip]
    points=world([a[:3] for a in anchors],spec['axis'])
    goal=np.float64([a[3:5] for a in anchors])
    weight=np.float64([a[5:7] if len(a)==7 else a[5:]*2 for a in anchors])
    ok=np.isfinite(goal)
    def cam(x):
        p=seed.copy()
        p[active]+=sigma[active]*x
        return p
    def loss(x):
        e=((project(cam(x),points)-goal)/weight)[ok]
        # Pseudo-Huber on measurement residuals, quadratic on pose priors.
        return np.r_[e*np.sqrt(2./(np.sqrt(1+e*e)+1)),x]
    lo=np.full(7,-4.)
    if active[3]:
        lo[3]=max(-4,(max(seed[3]*.4,3.3)-seed[3])/sigma[3])
    x=least_squares(loss,np.zeros(active.sum()),bounds=(lo[active],4.),ftol=1e-11,xtol=1e-11)
    if not x.success:raise RuntimeError(x.message)
    result=cam(x.x)
    return result

def assess(spec):
    names=list(spec['anchors'])
    points=world([a[:3] for a in spec['anchors'].values()],spec['axis'])
    goal=np.float64([a[3:5] for a in spec['anchors'].values()])
    cam=solve(spec)
    uv=project(cam,points)
    leave=np.stack([project(solve(spec,n),points) for n in names])
    rms=lambda delta:round(float(np.sqrt(np.nanmean(delta**2))),2)
    return dict(cam=cam.round(5).tolist(),seedPx=rms(project(spec['start'],points)-goal),
        fitPx=rms(uv-goal),withheldPx=rms(leave[np.arange(len(names)),np.arange(len(names))]-goal),
        spreadPx=round(float(np.quantile(np.linalg.norm(leave-uv,axis=2),.95)),2))

def test():
    # Non-coplanar synthetic landmarks photographed off-centre and rolled.
    # Check against OpenCV's +Z forward, Y down projection independently.
    points=np.random.default_rng(586).uniform([-.88,-.6,-2.1],[.88,.62,2.1],(38,3))
    actual=np.float64([176.8,4.5,-1.3,10.7,390.,445.,268.])
    rot=view(actual)
    rot[2]*=-1
    f=actual[3]*actual[4]
    K=np.array([[f,0,actual[5]],[0,f,actual[6]],[0,0,1.]])
    rvec=cv2.Rodrigues(rot)[0]
    pixels=cv2.projectPoints(points,rvec,np.array([0.,0.,actual[3]]),K,None)[0][:,0,:]
    assert np.max(abs(pixels-project(actual,points)))<1e-8
    ok,r,t=cv2.solvePnP(points,pixels,K,None,flags=cv2.SOLVEPNP_SQPNP)
    assert ok
    r,t=cv2.solvePnPRefineLM(points,pixels,K,None,r,t)
    assert np.max(abs(cv2.projectPoints(points,r,t,K,None)[0][:,0,:]-pixels))<1.e-5
    def fit(shift):
        measurements=pixels.copy()+shift
        measurements[5]+=np.array([140,-53])
        return solve(dict(start=[180,1,0,13,400,500,310],axis=2000,prior=[5,5,2,5,40,180,180],
            anchors={i:[*(p[::-1]*1.e3+[2000.,650.,0.]),*m,1.5] for i,(p,m) in enumerate(zip(points,measurements))}))
    c=fit([0,0])
    delta=np.linalg.norm(project(c,points)-pixels,axis=1)
    shift=[97.,-44.]
    d=fit(shift)
    crop_error=np.max(abs(project(d,points)-shift-project(c,points)))
    assert np.max(delta)<.65 and crop_error<.01
    print(f'38 points incl. gross outlier, max clean error {max(delta):.3f} px, crop shift error {crop_error:.4f} px')

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--test',action='store_true')
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--out',type=Path)
    args=parser.parse_args()
    if args.test:
        test()
        return
    poses=json.loads((HERE/'poses.json').read_text())
    results={key:assess(spec) for key,spec in poses.items()}
    if args.out:args.out.write_text(json.dumps(results,indent=1)+'\n')
    if args.write:
        from trace import dump
        p=HERE/'panels.json'
        panels=json.loads(p.read_text())
        for name,item in results.items():
            panels[name]['cam']=item['cam']
        dump(panels,p)
    for key,result in results.items():print(key,result)
if __name__=='__main__':main()
