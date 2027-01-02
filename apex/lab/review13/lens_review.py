"""Produce an offline focus and perspective comparison from the same GLB.

No source photo is written to the repository. The diagnostic PNGs go to
a caller-provided local folder. The game is never textured with a photo.
"""
from pathlib import Path
import argparse
import json
from hashlib import sha256
import cv2
import numpy as np
import shapely
from optics import Profile,load
from camera import HERE
from trace import glb,raster,shader,select


def line(mask,ss,side=None):
    if side:
        b=mask.shape[1]//2
        if side<0:mask[:,b:]=0
        else:mask[:,:b]=0
    loops=cv2.findContours(mask.astype('uint8'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]
    q=max(loops,key=cv2.contourArea)[:,0,:]/ss+.5/ss
    return cv2.approxPolyDP(q.astype('f'),.36,True)[:,0,:].round(2).tolist()


def band(poly,axis,coord):
    path=shapely.LineString([*poly,poly[0]])
    a=shapely.LineString([[-50,coord],[3000,coord]]if axis==0 else [[coord,-50],[coord,2000]])
    inter=path.intersection(a)
    if inter.is_empty:return []
    return [round(float(inter.bounds[j]),2) for j in (axis,axis+2)]


def measures(poly,mirrors,glass):
    a,b=np.array(mirrors[0]),np.array(mirrors[1])
    top=round(min(p[1] for p in poly),2)
    def width(p,y):
        span=band(p,0,y)
        if not span or min(span)<1 or max(span)>678:return None
        return round(float(np.ptp(span)),2)
    return dict(span=round(b[:,0].max()-a[:,0].min(),2),
        roof=top if top>1 else None,shoulders=width(poly,top+32) if top>1 else None,
        lower=width(poly,335),glass=width(glass,85))


def frame_data(mesh,cam,box,ss,output,key):
    frame,groups,mats=raster(mesh,cam,box,ss)
    ids=frame[:,:,1].astype('i2')
    mask=lambda material:select(groups,material)[ids]
    body=line(cv2.morphologyEx(np.uint8(mask('outline')),cv2.MORPH_OPEN,np.ones((1,ss*8+1),'uint8')),ss)
    mirrors=[line(mask('mirror'),ss,i) for i in [-1,1]]
    wind=line(mask('glass'),ss)
    dims=measures(body,mirrors,wind)
    render=shader(frame,mats,11)
    file=key+'.png'
    cv2.imwrite(str(output/file),cv2.resize(render,tuple(np.array(box[2:])*2),interpolation=cv2.INTER_AREA))
    return dict(image=file,stats=dims,edges=[body,*mirrors,wind])


def audit(root,images,out,stage,ss=3):
    data=load()['14']
    fit=Profile(data,data['hold'])
    first=json.loads((stage/'view14.json').read_text())
    detail=json.loads((stage/'view14-features.json').read_text())
    model=root/'16.glb'
    image=images/'14.avif'
    out.mkdir(parents=True,exist_ok=True)
    assert sha256(image.read_bytes()).hexdigest()==first['photoHash']
    source=first['parts'][0]['source']
    wind=first['parts'][1]['source']
    mirrors=[p['source'] for p in detail['parts']if p['name']in ('Left mirror','Right mirror')]
    photo=stage/'view14-source.png'
    (out/'photo.png').write_bytes(photo.read_bytes())
    dims=measures(source,mirrors,wind)
    entries=dict(width=first['sourceSize'][0],size=first['size'],photo='photo.png',
        photoHash=first['photoHash'],glbHash=sha256(model.read_bytes()).hexdigest(),
        shapes=[source,*mirrors,wind]+[q['source']for q in first['parts'][2:6]],stats=dims,
        trials=[],fixed=[],fit=[name for name in fit.names if name not in data['hold']],hold=data['hold'])
    mesh=list(glb(model))
    best=fit.profile()
    review=Profile(data,data['reviewHold']).profile()
    # The optical check must project precisely the same frozen view as
    # the comparison grid. Retain the old front-only fit as a stress test.
    np.testing.assert_allclose(review.cam,first['cam'],rtol=1.e-5,atol=1.e-4)
    print('Source',dims)
    def store(cam,label,key,row):
        result=frame_data(mesh,cam,first['crop'],ss,out,key)
        result.update(camera=np.asarray(cam).round(6).tolist(),label=label,
            focal=round(cam[3]*cam[4],2),fov=round(np.degrees(2*np.arctan(.5*data['grid'][0]/(cam[3]*cam[4]))),2))
        print(key,round(cam[3]*cam[4]),result['stats'])
        entries[row].append(result)
        return result
    old=data['previous']
    store(old,'First camera','old','trials')
    for f in sorted([*data['trials'],best.f,review.f]):
        # Very long lenses are retained for numeric tests only.
        if f>2300:continue
        sol=review if f==review.f else fit.at(f)
        label='Review camera' if f==review.f else 'Front fit' if f==best.f else 'Trial'
        row=store(sol.cam,label,'lens'+str(round(f)),'trials')
        # Compare the same 19 front landmarks in every row of the table.
        row['errors']=fit.scores(sol)
        row['cost']=round(float(sol.cost),2)
    for ratio in [.73,.86,1.,1.08,1.16]:
        cam=review.cam.copy()
        cam[4]*=ratio
        cam[5:7]=cam[7:9]+ratio*(cam[5:7]-cam[7:9])
        row=store(cam,'Fixed viewpoint','focal'+str(round(ratio*100)),'fixed')
    (out/'samples.json').write_text(json.dumps(entries,indent=1,allow_nan=False)+'\n')


if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    for tag in ['root','images','out','stage']:
        a.add_argument(tag,type=Path)
    a.add_argument('--ss',type=int,default=3)
    args=a.parse_args()
    audit(**vars(args))
