"""Cache photo-only evidence. No camera or car can affect the cached points.

This is a content-addressed store of plain numeric arrays without Python
pickles. Keys include the pixels after orientation and cropping, every mark,
settings, implementation and numerical versions. Writes are atomic.
"""
from hashlib import sha256
from pathlib import Path
from collections import Counter
import json
import os
import tempfile
import zipfile
import cv2
import numpy as np
import edgefit
import native13

HERE=Path(__file__).resolve().parent
stats=Counter()


def fingerprint():
    h=sha256()
    for f in ('evidence.py','edgefit.py','study.py','details.py','features.py','native13.py','fast.rs'):
        h.update((HERE/f).read_bytes())
    if native13.NATIVE:h.update((HERE/'fast.so').read_bytes())
    h.update(f'{cv2.__version__}/{np.__version__}'.encode())
    return h.digest()

VERSION=fingerprint()


def _file(photo,marks,settings):
    root=os.environ.get('APEX_REVIEW_CACHE')
    if not root:return None
    h=sha256(VERSION)
    def update(a):
        a=np.ascontiguousarray(a)
        h.update(str((a.shape,a.dtype.str)).encode())
        h.update(a)
    if photo is not None:update(photo)
    h.update(json.dumps(settings,sort_keys=True,allow_nan=False).encode())
    for tag,pts in marks:
        h.update(json.dumps(tag,allow_nan=False).encode())
        update(pts)
    return Path(root)/'fits'/f'{h.hexdigest()}.npz'


def _write(path,rows):
    path.parent.mkdir(parents=True,exist_ok=True)
    parts=[]
    for fit,repeat in rows:
        n=len(fit.xy)
        mark=np.zeros(n,dtype='u1')
        mark[fit.marked]=1
        parts.append(np.column_stack((fit.seed,fit.xy,mark,fit.station,fit.support,fit.strength,
                                   fit.distinct,repeat[0] if repeat else np.full(n,-1.))))
    index=np.array([[len(fit.xy),int(fit.loop),repeat[1] if repeat else 0] for fit,repeat in rows],dtype='i8')
    arrays=np.vstack(parts)
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:
        np.savez(f,index=index,arrays=arrays)
    Path(f.name).replace(path)


def _read(path,count):
    with np.load(path,allow_pickle=False) as d:
        index,arr=d['index'],d['arrays']
    if (index.shape!=(count,3) or arr.shape!=(index[:,0].sum(),10) or
            (index[:,0]<2).any() or not np.isfinite(arr).all()):raise ValueError('Bad photo fit cache')
    records=[]
    offset=0
    for n,closed,repeats in index:
        a=arr[offset:offset+n]
        offset+=n
        fit=edgefit.Fit(a[:,:2].copy(),a[:,2:4].copy(),np.flatnonzero(a[:,4]),a[:,5].copy(),
                        a[:,6].astype(bool),a[:,7].copy(),a[:,8].copy(),bool(closed))
        records.append((fit,(a[:,9].copy(),int(repeats)) if repeats else None))
    return records


def get(photo,marks,options,compute):
    marks=list(marks)
    path=_file(photo,marks,options)
    if path is not None and path.is_file():
        try:
            result=_read(path,len(marks))
            stats['reused']+=len(result)
            return result
        except (OSError,ValueError,KeyError,zipfile.BadZipFile,EOFError):
            stats['invalid']+=1
    result=list(compute())
    if len(result)!=len(marks):raise ValueError('Incorrect number of photo features')
    stats['measured']+=len(result)
    if result and path is not None:_write(path,result)
    return result
