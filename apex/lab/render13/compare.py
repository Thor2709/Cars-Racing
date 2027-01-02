"""Evaluate original and reduced shell surfaces in locked views.

Inputs are the records from shells.cjs, with optional Blender alternatives
from decimate.py. No real photograph enters this renderer comparison.
"""
from pathlib import Path
import argparse
import time
import sys
import json
import numpy as np
import cv2
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'review13'))
from trace import raster,shader

ANGLES=[(0,3),(90,0),(180,3),(0,89),(39,10),(139,7),(-65,23),(-158,17)]
MATERIAL=dict(name='Shell',pbrMetallicRoughness=dict(baseColorFactor=[.445,.03,.021,1.],
              metallicFactor=.36,roughnessFactor=.28))

def read(root,slot,key):
    def buf(field,cols,dtype='<f'):
        return np.fromfile(root/f'{slot}-{field}.bin',dtype).reshape(-1,cols)
    prefix=key+'-' if (root/f'{slot}-{key}-pos.bin').exists() else ''
    pts,norm,uv=[buf(prefix+k,d) for k,d in [('pos',3),('norm',3),('uv',2)]]
    idx=buf(key,3,'<u4')
    assert len(pts)==len(norm)==len(uv) and idx.max()<len(pts)
    return pts,norm,uv,idx

def draw(data,cam,w,h):
    p,n,uv,idx=data
    def project(a,b):
        return raster([('Shell',MATERIAL,p,a,b,idx)],cam,[0,0,w,h],1)
    frame,_,m=project(n,uv[:,0:1])
    # Rasterizer uses perspective-correct attributes. A separate channel
    # stores the second texture coordinate. Do not interpolate across gaps.
    frame2,_,_=project(n,uv[:,1:2])
    z=frame[:,:,0]
    mask=frame[:,:,1]>0
    normals=frame[:,:,2:5]/np.maximum(1.e-7,np.linalg.norm(frame[:,:,2:5],axis=2,keepdims=True))
    fields=np.stack([frame[:,:,5],frame2[:,:,5]],axis=2)
    frame[:,:,5]=1.
    return dict(z=z/(1.+z/cam[3]),mask=mask,normals=normals,uv=fields,pix=frame,mats=m)

def test(a,b):
    x,y=a['mask'],b['mask']
    visible=x&y
    miss=x^y
    # At a contour only one side can be missing. Counting the symmetric
    # difference includes the openings as well as the outside silhouette.
    area=int(x.sum())
    if not area:raise ValueError('Invisible reference')
    dist=abs(a['z'][visible]-b['z'][visible])*1000.
    angle=np.rad2deg(np.arccos(np.clip(np.einsum('ij,ij->i',a['normals'][visible],b['normals'][visible]),-1.,1.)))
    drift=np.linalg.norm(a['uv'][visible]-b['uv'][visible],axis=1)*2048.
    # Reject discontinuous changes in depth only for the local normal and
    # texture measurements. Preserve the count of these separate failures.
    smooth=dist<=15.
    return dict(pixels=area,mismatch=int(miss.sum()),silhouettePercent=100.*float(miss.sum())/area,
         depthP95mm=float(np.percentile(dist,95)),depthOver15Percent=100.*float((~smooth).sum())/area,
         angleP95deg=float(np.percentile(angle[smooth],95)),
         angleOver5Percent=float(100.*np.count_nonzero(angle[smooth]>5.)/area),
         uvP95px=float(np.percentile(drift[smooth],95)),
         uvOver1Percent=float(100.*np.count_nonzero(drift[smooth]>1.)/area))

def show(out,name,a,b):
    frame=shader(b['pix'],b['mats'],24)
    cv2.imwrite(str(out/(name+'.png')),frame)
    same=a['mask']&b['mask']
    depth=np.abs(a['z']-b['z'])
    delta=np.rad2deg(np.arccos(np.clip(np.sum(a['normals']*b['normals'],axis=-1),-1.,1.)))
    err=np.zeros_like(frame)
    err[:]=[26,19,16]
    err[same]=[57,45,36]
    err[same&(delta>2.)]=[150,171,66]
    err[same&(delta>5.)]=[73,184,251]
    err[same&(depth>.015)]=[126,74,238]
    err[a['mask']^b['mask']]=[246,238,237]
    cv2.imwrite(str(out/(name+'-error.png')),err)

def compare(root,slot,options):
    full=read(root,slot,'full')
    w=options.width
    h=int(w*.61)
    out=root/f'comparison-{slot}'
    out.mkdir(exist_ok=True)
    methods=options.methods
    data={item:read(root,slot,item) for item in methods}
    p=full[0]-[0.,.65,0.]
    cams=[]
    series={key:dict(faces=len(v[-1]),views=[])for key,v in data.items()}
    for yaw,pitch in ANGLES:
        from camera import project
        # Centre each shot once on the full model. Never recenter the LODs.
        cam=[yaw,pitch,0,12.,1.,0.,0.]
        q=project(cam,p)
        scale=min(np.array([w,h])*.933/np.ptp(q,axis=0))
        c=(np.array([w,h])-(q.max(0)+q.min(0))*scale)/2.
        cam[4:]=[float(scale),*c.tolist()]
        cams.append(cam)
        ref=draw(full,cam,w,h)
        save=options.images and yaw in (39,139,90)
        if save:show(out,f'{yaw}-full',ref,ref)
        for key,records in data.items():
            new=draw(records,cam,w,h)
            series[key]['views'].append(test(ref,new))
            if save:show(out,f'{yaw}-{key}',ref,new)
    for key,r in series.items():
        r['mean']={k:float(np.mean([v[k] for v in r['views']]))for k in r['views'][0]}
        print(slot,key,r['faces'],' '.join('%s=%.4g'%(k,r['mean'][k]) for k in (
            'silhouettePercent','angleP95deg','depthP95mm','uvP95px','depthOver15Percent')),flush=True)
    (out/options.report).write_text(json.dumps(dict(slot=slot,width=w,height=h,original=len(full[-1]),
        views=cams,results=series),indent=1,allow_nan=False)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('root',type=Path)
    p.add_argument('cars',type=int,nargs='+')
    p.add_argument('--methods',nargs='+',default=[f'{key}{i}' for i in (1,2) for key in
        ('old','form','shine','uv','blender','weighted')])
    p.add_argument('--report',default='summary.json')
    p.add_argument('--width',type=int,default=800)
    p.add_argument('--images',action='store_true')
    args=p.parse_args()
    for car in args.cars:compare(args.root,car,args)
