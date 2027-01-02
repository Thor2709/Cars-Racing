"""Optional, deterministic native kernels. Set TRACE_PYTHON=1 for the control."""
import ctypes as ct
import math
import os
from pathlib import Path
import numpy as np

P=ct.c_void_p
U=ct.c_size_t
def load():
    path=Path(__file__).with_name('fast.so')
    if not path.exists() or os.getenv('TRACE_PYTHON')=='1':
        return None
    lib=ct.CDLL(str(path))
    for func,args in [
        (lib.follow_path,[P,P,P,U,U,ct.c_bool,ct.c_double,P]),
        (lib.walk_rim,[P,P,U,P,P,U,P,ct.c_int64,U,P]),
        (lib.bands,[P,U,P,U,ct.c_float,ct.c_float,P])]:
        func.argtypes=args
        func.restype=ct.c_bool
    return lib

NATIVE=load()


def chain(cost,states,steps,closed,k):
    n,m=cost.shape
    if states.shape!=cost.shape or steps.shape!=(n,):raise ValueError('Incompatible states')
    a,b,c=[np.require(x,'<f8',requirements=['C','ALIGNED']) for x in (cost,states,steps)]
    answer=np.empty(n,'i4')
    if not NATIVE.follow_path(a.ctypes.data,b.ctypes.data,c.ctypes.data,n,m,closed,k,answer.ctypes.data):
        raise ValueError('Unresolved trace')
    return answer.astype(np.intp)


def rim(a,ta,b,tb,base,phase,half):
    a,ta,b,tb=[np.require(x,'<f8',requirements=['C','ALIGNED']) for x in (a,ta,b,tb)]
    base=np.require(base,'<i8',requirements=['C','ALIGNED'])
    n,m=len(a),len(b)
    if (a.shape!=ta.shape or b.shape!=tb.shape or a.shape!=(n,2) or
        b.shape!=(m,2) or base.shape!=(n+1,)):
        raise ValueError('Incompatible boundary arrays')
    indices=np.empty(n,'<i8')
    if not NATIVE.walk_rim(a.ctypes.data,ta.ctypes.data,n,b.ctypes.data,tb.ctypes.data,m,
                           base.ctypes.data,int(phase),half,indices.ctypes.data):
        raise ValueError('Unresolved rim')
    return indices


def shade(frame,mats,angle):
    frame=np.require(frame,'<f4',requirements=['C','ALIGNED'])
    mats=np.require(mats,'<f4',requirements=['C','ALIGNED'])
    h,w,attr=frame.shape
    if attr!=6 or mats.shape!=(len(mats),5):raise ValueError('Invalid shader attributes')
    out=np.empty((h,w,3),'u1')
    a=math.radians(angle)
    if not NATIVE.bands(frame.ctypes.data,w*h,mats.ctypes.data,len(mats),
                        math.cos(a),math.sin(a),out.ctypes.data):
        raise ValueError('Missing material')
    return out


def ids(frame,groups):
    return frame[:,:,1].astype('u1' if len(groups)<=256 else 'i4')


def select(flags,ids):
    """Small material tables can use OpenCV's vectorized byte lookup."""
    import cv2
    if ids.dtype==np.uint8 and len(flags)<=256:
        lut=np.zeros(256,'u1')
        lut[:len(flags)]=flags
        return cv2.LUT(ids,lut)
    return np.asarray(flags,dtype='u1')[ids]
