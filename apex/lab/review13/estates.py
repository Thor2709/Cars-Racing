"""Same camera and panel coordinates as trace.py. Directly marked estates.

Optional image inputs are the *comparison screenshots* at the indicated
dimensions, not a random unregistered crop from another source.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import cv2
import numpy as np

from study import make_mesh, pairs, publish, record
from panes import project_panes
from trace import HERE, glb, raster, shader


def estates(models,out,pictures=None):
    panels = json.loads((HERE/'panels.json').read_text())
    marks = json.loads((HERE/'estate_marks.json').read_text())
    reference = json.loads((HERE/'credits.json').read_text())
    for key, lines in marks.items():
        panel = panels[key]
        idx = panel['id']
        box = panel['box']
        cam = panel['cam']
        mesh = list(glb(models/f'{idx}.glb'))
        ss=4
        frame,groups,mats = raster(mesh,cam,box,ss)
        source = None
        image_hash = None
        if pictures:
            matches = [p for p in pictures.iterdir() if p.stem==key[:2] and p.suffix.lower() in ('.png','.jpg','.jpeg','.webp')]
            if len(matches)>1:
                raise ValueError('More than one match for '+key)
            if matches:
                file=matches[0]
                image_hash=sha256(file.read_bytes()).hexdigest()
                img=cv2.imread(str(file))
                w,h=reference[int(key[:2])-1][-2:]
                if abs(img.shape[0]*w/img.shape[1]-h)>2:
                    raise ValueError('Check framing of '+key)
                x,y,width,height=box
                source=cv2.resize(img,(w,h),interpolation=cv2.INTER_AREA)[y:y+height,x:x+width]
        poses = {name:(mat,np.float64(points).reshape(-1,2)-box[:2]) for name,(mat,*points) in lines.items()}
        panes = list(project_panes(mesh,cam,box[:2],frame,ss))
        scale=box[2]/1000.
        items=list(pairs(poses,source,frame,groups,ss,scale,panes,spacing=4.5,cutoff=.015,radius=4.5))
        tri=make_mesh(items,scale)
        result=record(items,tri,scale)
        raw=panel['trace']
        result.update(car=idx,size=box[2:],cam=cam,centre=650,crop=box,supersample=ss,
                      old=[np.float64(raw[part][1:]).reshape(-1,2)-box[:2] for part in
                           (['roof','windscreen'] if idx==15 else ['roof','glass'])],
                      photoHash=image_hash,glbHash=sha256((models/f'{idx}.glb').read_bytes()).hexdigest(),
                      credit=reference[int(key[:2])-1][3],ref=key,manual=source is None)
        publish(out,'car'+str(idx),result,source,shader(frame,mats,8))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('models',type=Path)
    parser.add_argument('out',type=Path)
    parser.add_argument('--pictures',type=Path)
    args=parser.parse_args()
    estates(args.models,args.out,args.pictures)
