"""Inspect the current real GLBs in the surviving study cameras.

These cameras use the old studio origin. Keep each original marking grid
and centre, even when a different photo or view of the same model exists.
No observed pixels can be inferred from a saved coordinate list.
"""
import argparse
from pathlib import Path
from collections import Counter
from hashlib import sha256
import json
import cv2
import numpy as np
from trace import glb,raster,shader
from edgefit import sample,path
from study import little


def assemble(rows):
    # A few of the estate pictures have one sheet of picked edges and
    # another of camera anchors on the very same photo grid.
    for row in rows:
        for i,view in enumerate(row['views']):
            same=[v for v in row['views'] if v.get('camera') and v['size']==view['size']]
            if view.get('camera'):continue
            if len(same)==1:
                view['camera']=same[0]['camera']
                view['cameraFrom']=same[0]['study']


def expand(v):
    # Preserve boxes from old studies as boxes, never as real curves.
    result=[]
    for name,line in v['lines']:
        try:p,loop=path(line)
        except ValueError:continue
        if name.endswith(' bounds'):continue
        q,loop,marks,*_=sample(line,spacing=max(1.5,v['size'][0]*.004),factor=4)
        result.append([name,np.round(q,2),marks,loop])
    return result


def views(row):
    for v in row['views']:
        if 'camera' not in v:continue
        yield v,expand(v)


def make(models,dataset,out,slots):
    rows=json.loads(dataset.read_text())
    assemble(rows)
    counts=Counter()
    out.mkdir(parents=True,exist_ok=True)
    bundles=[]
    for slot in slots:
        model=models/(str(slot)+'.glb')
        stamp=sha256(model.read_bytes()).hexdigest()
        meshes={}
        cache={}
        for row in sorted((r for r in rows if r['id']==slot),key=lambda q:q['photo']!='reviewVF-003.jpg'):
            for v,expanded in views(row):
                cam=v['camera']
                w,h=v['size']
                # The historic 944 study used raised lamps only in its
                # primary studio view. Retain explicit evidence in the caption.
                raised=slot==8 and ('raised' in (row.get('view','')+' '+str(v.get('note',''))).lower()
                                   or v['study']=='observations.json')
                if raised not in meshes:
                    mesh=list(glb(model,raised=raised))
                    for _,_,p,*_ in mesh:p[:,1]-=.2
                    meshes[raised]=mesh
                key=(raised,w,h,*cam)
                if key not in cache:
                    ss=2 if w*h<850000 else 1
                    frame,groups,mats=raster(meshes[raised],cam,[0,0,w,h],ss)
                    mask=frame[:,:,1]>0
                    if not np.any(mask):raise ValueError((slot,row['photo'],cam))
                    ys,xs=np.nonzero(mask)
                    box=[int(np.floor(xs.min()/ss)),int(np.floor(ys.min()/ss)),
                         int(np.ceil(xs.max()/ss)),int(np.ceil(ys.max()/ss))]
                    cover=round(float(mask.mean()),4)
                    image=shader(frame,mats,9)
                    target=cv2.resize(image,(w,h),interpolation=cv2.INTER_AREA)
                    filename=f'{slot}-{len(cache):03}.webp'
                    if not cv2.imwrite(str(out/filename),target,[cv2.IMWRITE_WEBP_QUALITY,90]):raise OSError(filename)
                    cache[key]=dict(model=filename,box=box,cover=cover)
                data=dict(slot=slot,photo=row['photo'],identity=row.get('sha256'),grid=v['size'],
                          study=v['study'],status=row['status'],camera=cam,raised=raised,
                          cameraFrom=v.get('cameraFrom'),paths=expanded,glbHash=stamp,
                          **cache[key])
                bundles.append(data)
                counts['grids']+=1
                counts['marks']+=sum(len(m)for _,q,m,loop in expanded)
                counts['samples']+=sum(len(q)for _,q,m,loop in expanded)
        counts['renders']+=len(cache)
        print(slot,len(cache),'distinct poses',flush=True)
    (out/'index.json').write_text(json.dumps(bundles,default=little,separators=(',',':'),allow_nan=False))
    print(dict(counts))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('models',type=Path)
    p.add_argument('dataset',type=Path)
    p.add_argument('out',type=Path)
    p.add_argument('slots',type=int,nargs='*')
    a=p.parse_args()
    make(a.models,a.dataset,a.out,a.slots or [16,15,10,13,8,9,11,12,14])
