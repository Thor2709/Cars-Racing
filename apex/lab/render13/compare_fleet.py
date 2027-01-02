"""Compare full and reduced driving GLBs at fixed poses and resolution.

Checks the neutral rig with the same shaders and materials, plus the 944
with the pods raised. Use the game tests separately for electrical states.
"""
from pathlib import Path
import argparse
import json
import hashlib
import sys
import numpy as np
import cv2

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'review13'))
from trace import glb,raster,shader
from camera import project

def camera(mesh,angle,width,height):
    points=np.concatenate([v[2] for v in mesh])-[0.,.65,0.]
    yaw,pitch=angle
    cam=[yaw,pitch,0,12.,1.,0.,0.]
    uv=project(cam,points)
    span=np.ptp(uv,axis=0)
    scale=float(np.min([width,height]/span)*.905)
    center=([width,height]-(uv.max(axis=0)+uv.min(axis=0))*scale)*.5
    return [*cam[:4],scale,*center.tolist()]


def delta(a,b):
    (im0,first),(im1,last)=a,b
    interior=first&last
    region=first|last
    assert interior.any()
    change=np.abs(im0.astype(np.int16)-im1)
    common=change[interior]
    return dict(silhouettePct=float((first^last).sum()*100/region.sum()),
        rgbMean=float(change[region].mean()),rgbP95=float(np.percentile(common,95)),
        over16Pct=float(100.*(common.max(axis=1)>16).mean()),
        occupied=int(first.sum()),edgeDifference=int((first^last).sum()))


def draw(model,cam,w,h):
    frame,_,m=raster(model,cam,[0,0,w,h],1)
    return shader(frame,m,-24),frame[:,:,1]>0


def evaluate(src,dest,out,record,width):
    slot=record['id']
    paths=[p/f'{slot}.glb'for p in (src,dest)]
    for key,p in zip(('source','result'),paths):
        if hashlib.sha256(p.read_bytes()).hexdigest()!=record[key]:
            raise ValueError(f'Rebuild {p} before comparing')
    w,h=width,round(width*.54)
    scores={}
    pictures=[]
    for pods in ([False,True] if slot==8 else [False]):
        models=[list(glb(p,raised=pods))for p in paths]
        counts=[sum(len(v[-1])for v in mesh)for mesh in models]
        assert counts==[record['before'],record['after']],counts
        views={'pods':(28,10)} if pods else {'front':(0,3),'approach':(-38,10),'side':(90,1.6),
                                              'rear':(180,3),'departure':(139,10),'roof':(-90,65)}
        for name,angle in views.items():
            cam=camera(models[0],angle,w,h)
            a,b=(draw(model,cam,w,h)for model in models)
            scores[name]=dict(cam=cam,**delta(a,b))
            if name in ('approach','departure') and slot>=8:
                pictures.append(np.hstack([a[0],b[0]]))
    if pictures:
        top=np.full((56,2*w,3),[37,27,18],dtype='u1')
        for i,(label,count) in enumerate([('Original',record['before']),('Reduced',record['after'])]):
            cv2.putText(top,f'{label}   {count:,} triangles',(25+i*w,35),cv2.FONT_HERSHEY_SIMPLEX,
                        .68,(240,240,240),1,cv2.LINE_AA)
        assert cv2.imwrite(str(out/f'{slot}.png'),np.vstack([top,*pictures]))
    print(slot,record['before'],record['after'],*[round(max(d[k] for d in scores.values()),4)
          for k in ('silhouettePct','rgbMean','rgbP95','over16Pct')],flush=True)
    return dict(id=slot,views=scores)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('original',type=Path)
    ap.add_argument('reduced',type=Path)
    ap.add_argument('out',type=Path)
    ap.add_argument('--width',type=int,default=768)
    args=ap.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    records=json.loads((args.reduced/'statistics.json').read_text())
    report=[]
    for row in sorted(records,key=lambda r:(r['id']<8,-r['id'])):
        report.append(evaluate(args.original,args.reduced,args.out,row,args.width))
        (args.out/'fleet.json').write_text(json.dumps(dict(width=args.width,scores=report),indent=1)+'\n')
