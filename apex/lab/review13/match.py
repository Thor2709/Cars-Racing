"""Check a candidate photograph against a named comparison's left panel.
Emit the transformation of pixel coordinates, never change the source,
target, calibration or trace. Inspect trim and identity before re-marking.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import cv2
import numpy as np

HERE=Path(__file__).resolve().parent


def load(path):
    photo=cv2.imread(str(path),cv2.IMREAD_GRAYSCALE)
    if photo is None:
        raise ValueError(f'Cannot read {path}')
    return photo


def match(panel,photo,box):
    x,y,w,h=box
    # Restrict support to the area around the car. Exclude the right panel
    # and captions, which often match several items from a single gallery.
    crop=panel[y:y+h,x:x+w]
    if crop.shape!=(h,w):
        raise ValueError('Supply the full comparison in its original coordinate system')
    sift=cv2.SIFT_create(nfeatures=9000)
    p,desc=sift.detectAndCompute(crop,None)
    q,other=sift.detectAndCompute(photo,None)
    if min(len(p),len(q))<12:
        raise ValueError('Too few distinctive features')
    matcher=cv2.BFMatcher(cv2.NORM_L2)
    def pairs(a,b):
        return {(m.queryIdx,m.trainIdx) for m,n in matcher.knnMatch(a,b,k=2)
                if m.distance<.76*n.distance}
    matches=sorted(pairs(desc,other)&{(j,i) for i,j in pairs(other,desc)})
    if len(matches)<12:
        raise ValueError('Too few mutual matches to verify an exposure')
    dst=np.float64([p[i].pt for i,_ in matches])+[x,y]
    src=np.float64([q[j].pt for _,j in matches])
    # Robust threshold is in original screenshot pixels at every resolution.
    mat,good=cv2.estimateAffinePartial2D(src,dst,method=cv2.RANSAC,
        ransacReprojThreshold=1.8,maxIters=3000,confidence=.999,refineIters=16)
    if mat is None:
        raise ValueError('No consistent similarity transform')
    ok=good.ravel().astype(bool)
    delta=np.linalg.norm(src[ok]@mat[:,:2].T+mat[:,2]-dst[ok],axis=1)
    span=np.ptp(dst[ok],axis=0)/[w,h]
    area=cv2.contourArea(cv2.convexHull(dst[ok].astype('f')))/(w*h)
    roll=np.degrees(np.arctan2(mat[1,0],mat[0,0]))
    if (ok.sum()<12 or ok.mean()<.50 or area<.12 or span.min()<.40 or
            abs(roll)>3 or np.quantile(delta,.95)>1.9):
        raise ValueError('Insufficient agreement or coverage across the car')
    return dict(inliers=int(ok.sum()),pairs=len(ok),areaFraction=round(area,3),
                p95Px=round(float(np.quantile(delta,.95)),3),rollDegrees=round(float(roll),4),
                sourcePxPerPanelPx=round(1/float(np.linalg.norm(mat[:,0])),5),
                sourceToPanel=mat.tolist(),panelToSource=cv2.invertAffineTransform(mat).tolist())


def main():
    panels=json.loads((HERE/'panels.json').read_text())
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('view',choices=panels)
    p.add_argument('comparison',type=Path)
    p.add_argument('candidate',type=Path)
    a=p.parse_args()
    r=match(load(a.comparison),load(a.candidate),panels[a.view]['box'])
    r.update(view=a.view,comparison=sha256(a.comparison.read_bytes()).hexdigest(),
             candidate=sha256(a.candidate.read_bytes()).hexdigest())
    print(json.dumps(r,indent=2))

if __name__=='__main__':
    main()
