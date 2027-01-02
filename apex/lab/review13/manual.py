"""Pair the owner's individually annotated shots with a rigid projection.

A photo seen in the conversation is not necessarily available on disk.
In that case keep the hand observations, label all extra stations as such
and never call them image observations. If the exact source is subsequently
provided as a file, rerun --images with the reviewed key as basename.
Framing and identity must be checked first. A matching size alone cannot
establish that two pictures are the same.
"""
import argparse
from pathlib import Path
from hashlib import sha256
import json

import cv2
import numpy as np
from scipy.optimize import least_squares

import camera
import details
import features
import optics
from measure_uploads import read_photo
from study import little
from trace import HERE, glb, raster, shader

VIEWS=json.loads((features.FOLDER/'views.json').read_text())
PANELS=json.loads((HERE/'panels.json').read_text())
POSES=json.loads((HERE/'poses.json').read_text())
CREDITS=json.loads((HERE/'credits.json').read_text())


def spec(view,size):
    # World landmarks are reused, but the image coordinates, effective
    # focal length, principal point, camera distance and attitude may differ.
    source=POSES[view['pose']]
    start=view['start']
    ratio=start[4]/source['start'][4]
    anchors={}
    for name,xy in view['targets'].items():
        row=source['anchors'][name]
        anchors[name]=[*row[:3],*xy,*(max(1.35,s*ratio) for s in row[5:])]
    if view.get('flip'):
        for row in anchors.values():row[2]*=-1
    # Extra landmarks are already on the side visible in this shot.
    anchors.update(view.get('extra',{}))
    prior=source['prior'][:4]+[x*ratio for x in source['prior'][4:]]
    return dict(start=start,prior=prior,axis=source['axis'],anchors=anchors,
                grid=list(size),principal=view.get('principal',(np.asarray(size)/2).tolist()))


def calibrate(row,size):
    if row.get('fixed'):
        cam=PANELS[row['fixed']]['cam']
        return np.float64(cam),dict(mode='Original pose',focalPx=cam[3]*cam[4])
    s=spec(row,size)
    if not s['start'][3]:
        return camera.solve(s),dict(mode='Orthographic guide')
    profile=optics.Profile(s,row.get('hold',[]))
    # A weak distance prior regularises almost planar side shots. Optimise
    # focal length *and* distance through log distance and log image scale.
    start=np.array(s['start'],float)
    std=np.array(s['prior'],float)
    scale=std/start.clip(1.e-6)
    std[3]=np.clip(scale[3],.2,.6)
    std[4]=np.clip(scale[4],.1,.35)
    def decode(x):
        v=start+x*std
        v[3:5]=start[3:5]*np.exp((x*std)[3:5])
        return np.r_[v,profile.centre]
    def loss(x):
        z=(profile.errors(decode(x))/profile.sigma)[profile.good]
        return np.r_[optics.huber(z),x]
    low=np.full(7,-4.)
    high=np.full(7,4.)
    low[3]=max(-4.,np.log(profile.minimum/start[3])/std[3])
    high[3]=min(4.,np.log(profile.maximum/start[3])/std[3])
    opt=least_squares(loss,np.zeros(7),bounds=(low,high),ftol=1.e-10)
    if not opt.success:raise RuntimeError(opt.message)
    cam=decode(opt.x)
    sol=optics.Solution(cam[3]*cam[4],cam,profile.errors(cam),2*opt.cost)
    # Lens-only plausibility checks. A nearly flat curve across a wide
    # range of focal lengths is weak evidence about depth.
    fit=profile.at(sol.f)
    trials=[profile.at(sol.f*t)for t in (.7,1.4)]
    shift=lambda r: np.linalg.norm(r.err-sol.err,axis=1)
    return cam,dict(mode='Independent pose',focalPx=round(sol.f,2),
        rms=profile.scores(sol),hold=row.get('hold',[]),
        costAtLens=round(fit.cost,3),
        lensTests=[dict(focalPx=round(r.f,2),distance=round(r.cam[3],3),
                      deltaCost=round(r.cost-fit.cost,3),
                      maxShift=round(float(np.nanmax(shift(r))),2),
                      rms=profile.scores(r)) for r in trials])


def reference(images,key,size,source):
    if images is None:return None,None
    name='77' if key.startswith('77') else key
    files=[p for p in images.iterdir() if p.stem==name and
           p.suffix.lower() in ['.png','.jpeg','.avif','.jpg','.webp']]
    if not files:return None,None
    if len(files)>1:raise ValueError('Multiple files for '+key)
    img=read_photo(files[0])
    x,y,w,h=source
    if tuple(img.shape[1::-1])!=(w,h):raise ValueError('Verify the original framing of '+name)
    return img[y:y+size[1],x:x+size[0]],sha256(files[0].read_bytes()).hexdigest()


def run(models,out,key,images=None,show=False):
    row=VIEWS[key]
    size,curves=features.read(key)
    w,h=map(int,size)
    view=row['pose']
    slot=PANELS[view]['id']
    cam,settings=calibrate(row,size)
    print(key,slot,len(curves),cam[:7].round(2),settings.get('rms',''),flush=True)
    if show:return
    frame=row.get('frame',[0,0,w,h])
    photo,source_hash=reference(images,key,size,frame)
    b=models/(str(slot)+'.glb')
    raised=bool(row.get('raised'))
    mesh=list(glb(b,raised=raised))
    # Keep small montage portraits sharp enough to zoom. The supersampled
    # raster coordinates always convert to the native reference pixel grid.
    ss=max(1,min(5,int(np.sqrt(6800000./(w*h)))))
    z,groups,mats=raster(mesh,cam,[0,0,w,h],ss)
    scale=max(w/1000.,.35)
    if row.get('exclude'):
        edges=None
    else:
        edges=details.Edges(z,groups,ss,scale)
    parts=details.inspect(curves,edges,photo,scale)
    if row.get('exclude'):
        for part in parts:part['reason']='Comparison only'
    path=out/('guide'+key)
    path.parent.mkdir(parents=True,exist_ok=True)
    if photo is not None:cv2.imwrite(str(path)+'-source.png',photo)
    model=shader(z,mats,11)
    if model.shape[1]>2*w:
        model=cv2.resize(model,(2*w,2*h),interpolation=cv2.INTER_AREA)
    cv2.imwrite(str(path)+'-model.png',model)
    credit=CREDITS[int(view[:2])-1][3] if key[:2]==view[:2] else 'Owner-supplied reference'
    if key=='08moving':credit='YJ65 ZYZ · owner-supplied moving shot'
    if key=='13p3':credit='NetCarShow · AD09 XCN · P3'
    if key in ('14alt','15crop'):credit='CARBIDS · earlier VF wagon'
    result=dict(car=slot,cam=cam,centre=650,scale=scale,size=[w,h],parts=parts,raised=raised,
        photoHash=source_hash,manual=photo is None,glbHash=sha256(b.read_bytes()).hexdigest(),
        ref=key,title=row['title'],credit=credit,note=row['note'],sourceFrame=frame,supersample=ss,
        registration=settings,exclude=row.get('exclude',False))
    path.with_suffix('.json').write_text(json.dumps(result,default=little,separators=(',',':'),allow_nan=False))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('models',type=Path)
    ap.add_argument('out',type=Path)
    ap.add_argument('keys',nargs='*')
    ap.add_argument('--images',type=Path)
    ap.add_argument('--poses',action='store_true')
    opt=ap.parse_args()
    for key in opt.keys or VIEWS:
        run(opt.models,opt.out,key,opt.images,opt.poses)


if __name__=='__main__':main()
