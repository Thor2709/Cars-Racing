"""Trace the supplied photographs directly in their native image grids.

map = [uniform factor, left, top, optional -1 for mirrored comparison].
This converts the screenshot view into the retrieved image. It does not
stretch either car to force agreement. The 'grid' is the marking grid.
"""
from hashlib import sha256
from pathlib import Path
import argparse
import json

import cv2
import numpy as np
from PIL import Image, ImageOps

from trace import HERE,glb,raster,shader
from study import pairs,make_mesh,publish,record
from panes import project_panes
from camera import project
from recess import recover, vf_vent
from warp import homologous


def read_photo(file):
    with Image.open(file) as image:
        return cv2.cvtColor(np.asarray(ImageOps.exif_transpose(image).convert('RGB')),cv2.COLOR_RGB2BGR)


def register(spec,original,size):
    factor = size[0]/spec['grid'][0]
    if abs(size[1]-spec['grid'][1]*factor)>1.6:
        raise ValueError('Unexpected aspect. Check crop of '+spec['key'])
    bounds = np.rint(np.float64(spec['box'])*factor).astype(int)
    x,y,w,h = bounds
    if x<0 or y<0 or w+x>size[0] or h+y>size[1]:
        raise ValueError('Incorrect crop')
    ratio,dx,dy,*direction = spec['map']
    sign = direction[0] if direction else 1
    assert sign in (1,-1) and ratio>0
    mult = np.array([sign,1])*ratio*factor
    bias = np.array([dx,dy])*factor
    cam = np.float64(spec.get('camera',original['cam'])).copy()
    if 'camera' in spec:
        cam[4:] *= factor
    else:
        cam[0] *= sign
        cam[2] *= sign
        cam[4] *= factor*ratio
        cam[5:7] = cam[5:7]*mult+bias
        if len(cam)==9:cam[7:9] = cam[7:9]*mult+bias
    old = {name:np.float64(points).reshape(-1,2)*mult+bias-[x,y]
           for name,(_, *points) in original['trace'].items()}
    traces = {name:(key,np.float64(points).reshape(-1,2)*factor-[x,y])
              for name,(key,*points) in spec['parts'].items()}
    for name in spec.get('reuse',[]):
        traces[name] = (original['trace'][name][0],old[name])
    return bounds.tolist(),cam.tolist(),traces,old


def inspect(models, out, file, number, spec, original, max_ss=4, density=1., *, details=False):
    image=read_photo(file)
    box,cam,traces,old = register(spec,original,image.shape[1::-1])
    x,y,w,h = box
    photo = image[y:y+h,x:x+w]
    idx = original['id']
    model = models/f'{idx}.glb'
    mesh = list(glb(model,raised=spec.get('raised',False)))
    ss=max(1,min(max_ss,int(np.sqrt(8800000./(w*h)))))
    frame,groups,mats = raster(mesh,cam,box,ss)
    panes = list(project_panes(mesh,cam,[x,y],frame,ss))
    scale = w/1000.
    cfg = dict(spacing=max(2.25,4.7*scale),step=max(.30,.27*scale),cutoff=.014/max(1.,scale**.6),
               radius=max(3.35,6*scale),tolerance=max(.12,.23*scale))
    cfg.update(spec.get('config',{}))
    if density!=1:
        if density<1 or density>4:raise ValueError('Use 1 to 4 times the normal point density')
        cfg.update(spacing=cfg['spacing']/density,factor=cfg.get('factor',4)*density,
                   tolerance=cfg['tolerance']/density**2)
    items = list(pairs(traces,photo,frame,groups,ss,scale,panes,**cfg))
    for row in items:
        if (idx==15 and row['name']=='Plate well') or (
                idx==16 and row['name'] in ('Plate well','Lower grille','Vent','Opposite vent')):
            name=row['name']
            if name.lower().endswith('vent'):
                rim=vf_vent(model,1 if name=='Vent' else -1,mesh=mesh)
            else:
                rim=recover(model,cooler=name=='Lower grille',mesh=mesh)
            curve=project(cam,rim[:-1]-[0.,.65,0.])-[x,y]
            row.update(target=homologous(row['fit'].xy,curve,band=25*scale,quantum=.4*scale),
                       full=curve, reason=None, gap=0)
    tri = make_mesh(items,scale)
    result=record(items,tri,scale)
    result['registration']=dict(mode='Fixed photo pose' if 'camera' in spec else 'Comparison pose in native frame',
                                focalPx=round(cam[3]*cam[4],2))
    result.update(car=idx, size=[w,h], cam=cam, centre=650,crop=box, supersample=ss,
                  old=list(old.values()) if spec.get('same',True) else [], view=spec['key'],
                  photoHash=sha256(file.read_bytes()).hexdigest(),glbHash=sha256(model.read_bytes()).hexdigest(),
                  credit=spec.get('credit','Supplied view '+number),ref=number, note=spec['note'],
                  config=cfg,sourceSize=list(image.shape[1::-1]),mapping=spec['map'])
    publish(out,'view'+number,result,photo,shader(frame,mats,11))
    if details:
        from details import analyse_frame
        analyse_frame(out,'view'+number,result,photo,frame,groups)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('models',type=Path)
    ap.add_argument('images',type=Path)
    ap.add_argument('out',type=Path)
    ap.add_argument('views',nargs='*')
    ap.add_argument('--details',action='store_true')
    ap.add_argument('--ss',type=int, default=4)
    ap.add_argument('--density',type=float,default=1.,help='multiply probes along the contour only')
    opts=ap.parse_args()
    data=json.loads((HERE/'uploads.json').read_text())
    panels=json.loads((HERE/'panels.json').read_text())
    for number in opts.views or data:
        spec=data[number]
        files=[p for p in opts.images.iterdir() if p.stem==spec.get('file',number) and p.suffix.lower() in
               ('.avif','.jpeg','.jpg','.png','.webp')]
        if len(files)!=1:
            raise ValueError('Expected one file for '+number)
        inspect(opts.models,opts.out,files[0],number,spec,panels[spec['key']],opts.ss,opts.density,details=opts.details)


if __name__=='__main__':
    main()
