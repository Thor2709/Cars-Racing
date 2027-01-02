"""Quick local feedback for an edited GLB. The full pass remains authoritative.

From apex after the first detailed pass, e.g.
 python lab/review13/spot.py /tmp/new /tmp/reference/view14.json /tmp/review 'Left lamp'
 python lab/review13/spot.py /tmp/new /tmp/reference/guide09.json /tmp/review 'Rear quarter'

Coordinates and supersampling stay in the original photo frame. All parts
of the model can occlude the selected feature. Cut contours fail closed.
"""
import argparse
from pathlib import Path
from hashlib import sha256
import json
import re
from time import perf_counter
import numpy as np
import cv2

import native13
import edgefit
import warp
import details
import trace
from study import little,describe
from camera import project
from recess import vf_vent,recover


def window(src,grid,margin):
    low=np.maximum(0,np.floor(src.min(axis=0)-margin).astype(int))
    end=np.minimum(grid,np.ceil(src.max(axis=0)+margin).astype(int))
    return [int(v) for v in (*low,*(end-low))]


def physical(mesh,d,path,name):
    if d['car']==16 and name in ('Vent','Opposite vent'):
        rim=vf_vent(path,1 if name=='Vent' else -1,mesh=mesh)
    elif d['car'] in (15,16) and name in ('Plate well','Lower grille'):
        rim=recover(path,cooler=name=='Lower grille',mesh=mesh)
    else:return None
    return project(d['cam'],rim[:-1]-[0.,.65,0.])-d.get('crop',[0,0])[:2]


def feature(d,row,mesh,path):
    xy=np.array(row['source'])
    ss=d['supersample']
    scale=d['scale']
    key=row['key']
    margin=max(18.,32.*scale)
    if row.get('game'):margin=max(margin,np.max(np.abs(xy-np.asarray(row['game'])))+10)
    tile=window(xy,d['size'],margin)
    ox,oy,w,h=tile
    frame,groups,mats=trace.raster(mesh,d['cam'],d.get('crop',[0,0,*d['size']]),ss,window=tile)
    origin=np.array([ox,oy])
    fit=edgefit.Fit(np.asarray(row['seed']),xy,np.asarray(row['original']),np.asarray(row['station']),
        np.array(row['measured'],bool),None,None,row['closed'])
    item=dict(fit=fit,name=row['name'],material=key,reason='Visual only',gap=0.)
    if 'repeat' in row:item.update(repeat=np.array(row['repeat']),repeats=row['repeats'])
    if row.get('detail'):
        # Partial strokes stay visual. Only unique, isolated loops are measured.
        if key in details.CATS and row['closed']:
            edges=details.Edges(frame,groups,ss,scale)
            edges.select(key)
            local=edgefit.Fit(fit.seed-origin,xy-origin,fit.marked,fit.station,fit.support,None,None,True)
            target=edges.closed(local)
            if target is not None:
                item.update(target=target+origin,reason=None)
                if not d.get('manual') and fit.support.sum()<max(4,.40*len(xy)):
                    item['reason']='Weak photo edge'
    elif row['closed']:
        rim=physical(mesh,d,path,row['name'])
        if rim is None and key!='glass':
            mask=native13.select(trace.select(groups,key),native13.ids(frame,groups))
            for gap in (0,.8,2.):
                half=round(gap*scale*ss)
                cand=mask if not half else cv2.morphologyEx(mask,cv2.MORPH_CLOSE,
                          cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*half+1,)*2))
                rim=warp.contour(cand,xy-origin,ss,external=key=='full',offset=origin)
                if rim is not None:
                    item['gap']=half/ss
                    break
        if rim is not None:
            target=warp.homologous(xy,rim,band=25*scale,quantum=.4*scale)
            if np.quantile(edgefit.length(xy-target),.95)<=(50 if key=='full' else 35)*scale:
                item.update(target=target,reason=None)
    # Glass occlusions and coupled constraints require a full-view test.
    if row.get('reason') not in (None,'no unique visible rim') or d.get('exclude'):
        item['reason']=row.get('reason') or 'Comparison only'
    result=describe(item,scale)
    img=trace.shader(frame,mats,11)
    clean=img.copy()
    for tag,colour in [('game',(229,235,39)),('source',(44,184,255))]:
        if tag not in result:continue
        p=np.int32(np.rint((result[tag]-origin)*ss))
        cv2.polylines(img,[p],fit.loop,colour,max(1,round(ss*.45)),cv2.LINE_AA)
        for i,v in enumerate(p):
            if tag=='game' or fit.support[i] or i in fit.marked:
                cv2.circle(img,v,max(1,round(ss*.74)),colour,-1,cv2.LINE_AA)
    result.update(tile=tile,supersample=ss,priorMedian=row.get('median'),priorP95=row.get('p95'))
    return result,clean,img


def run(models,record,out,names):
    start=perf_counter()
    d=json.loads(record.read_bytes())
    key=record.stem
    items=d['parts']
    extra=record.with_name(key+'-features.json')
    if extra.is_file():
        ext=json.loads(extra.read_bytes())
        if any(d.get(k)!=ext.get(k) for k in ('glbHash','photoHash','cam')):raise ValueError('Stale feature sheet')
        items=items+ext['parts']
    wanted=[]
    for name in names:
        match=[r for r in items if r['name'].casefold()==name.casefold()]
        if len(match)!=1:
            raise ValueError(f'Expected one match for {name}. Choices: '+', '.join(r['name'] for r in items))
        wanted.extend(match)
    source=models/(str(d['car'])+'.glb')
    mesh=list(trace.glb(source,raised=d.get('raised',d['car']==8 and d['centre']==850)))
    if d['centre']!=650:
        for _,_,p,*_ in mesh:p[:,1]-=(d['centre']-650)/1000.
    out.mkdir(parents=True,exist_ok=True)
    photo_path=record.with_name(key+'-source.png')
    photo=None
    if d.get('photoHash') and photo_path.is_file():
        photo=cv2.imread(str(photo_path))
        if photo is None or list(photo.shape[1::-1])!=d['size']:raise ValueError('Reference grid differs')
    spans=[]
    for name,row in zip(names,wanted):
        part,clean,marked=feature(d,row,mesh,source)
        x,y,w,h=part['tile']
        images=[clean,marked]
        if photo is not None:images.insert(0,cv2.resize(photo[y:y+h,x:x+w],clean.shape[1::-1],interpolation=cv2.INTER_CUBIC))
        picture=np.hstack(images)
        title=key+'-'+re.sub(r'[^a-zA-Z0-9]+','-',name).strip('-')
        if not cv2.imwrite(str(out/(title+'.png')),picture):raise OSError('Could not save crop')
        print(name,'median',part.get('priorMedian'),'->',part.get('median'),part['reason'] or '',flush=True)
        spans.append(part)
    report=dict(car=d['car'],source=key,photoHash=d.get('photoHash'),cam=d['cam'],
                model=sha256(source.read_bytes()).hexdigest(),grid=d['size'],parts=spans,
                seconds=perf_counter()-start,scope='Provisional local check. Confirm on the full view.')
    (out/(key+'-local.json')).write_text(json.dumps(report,default=little,allow_nan=False))
    print('Seconds',round(report['seconds'],3),flush=True)
    return report

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('models',type=Path)
    parser.add_argument('record',type=Path)
    parser.add_argument('out',type=Path)
    parser.add_argument('parts',nargs='+')
    a=parser.parse_args()
    run(a.models,a.record,a.out,a.parts)
