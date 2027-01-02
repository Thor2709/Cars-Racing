"""Fine structure inspection for actual photographs and annotated projections.

Coarse full apertures can drive a common triangulation. Partial trim, lamps
inside lamps, thin seams or several repeated ribs often cannot. Trace them
separately, show only visible stretches of plausible part-specific matches
and score only uniquely identified visible closed components.
"""
import argparse
from pathlib import Path
from hashlib import sha256
import json
import math

import cv2
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.spatial import cKDTree
import shapely

import edgefit
import native13
import evidence
import features
import warp
from trace import glb, raster, shader
from study import little, describe
from camera import project

PAINT='Pearl base and lacquer'
DARK=('Shadow','Well','Rubber','Gloss','Charcoal','Carbon edge','Fog well')
METAL=('Bright','Satin','Steel','Silvered','Bead','Gunmetal','Alloy')
LIGHT=('Headlamps','Red glass','Clear','Amber glass','Garnet cover','Rear guides',
       'Projector glass','Dual','Brake','Tail and brake','Reverse','Reflector',
       'Fog lamp','Position','Daylight','Amber','Oxblood','Full beam','Ruby','Ruby facets','Light')
CATS=dict(s=(),p=(PAINT,),l=LIGHT,g=('Glass','Privacy'),t=('Tyre',),
          w=('Alloy','Steel','Satin','Silvered','Bright'),r=('Rubber','Heater','Shadow','Gloss'),
          b=DARK,d=('Shadow','Rubber','Ink','Well'),m=METAL+('Pinstripe',),
          h=METAL+DARK+('Heater','Art','Ink'),a=('Art','Ink','Gold','Plate yellow','Silvered'),
          z=LIGHT+('Silvered','Bead'))
BLOCK={'f':'Surface check','x':'Variant only','i':'Interior check'}
# Some decorative parts have no independent material boundary, e.g. paint
# beside paint. Do not label a highlight as a physical part.
MIN_PIXELS=5


def model_frame(root,d):
    path=root/(str(d['car'])+'.glb')
    if d.get('glbHash') and sha256(path.read_bytes()).hexdigest()!=d['glbHash']:
        raise ValueError('Frame and model differ. Rerun the core projection first.')
    mesh=list(glb(path,raised=d.get('raised',d['car']==8 and d['centre']==850)))
    if d['centre']!=650:
        for _,_,p,*_ in mesh:p[:,1]-=(d['centre']-650)/1000.
    box=d.get('crop',[0,0,*d['size']])
    return raster(mesh,d['cam'],box,d['supersample'])


class Edges:
    def __init__(self,frame,groups,ss,scale):
        self.ids=native13.ids(frame,groups)
        self.groups=groups
        self.ss=ss
        self.scale=scale
        self.mask=None
        self.kind=None

    def select(self,kind):
        if kind==self.kind:return
        self.kind=kind
        flags=np.uint8([bool(node) and (kind=='s' or mat in CATS[kind]) and
                          (kind!='w' or node in ('FL','FR','RL','RR')) for node,mat in self.groups])
        self.mask=native13.select(flags,self.ids)
        contours=cv2.findContours(self.mask,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)[0]
        pts=[];directions=[];tags=[]
        for j,loop in enumerate(contours):
            if len(loop)<max(7,round(self.ss*self.scale*5)):continue
            q=(loop[:,0,:]+.5)/self.ss
            q=gaussian_filter1d(q,max(.8,.5*self.ss),axis=0,mode='wrap')
            # A little less than a pixel between candidates after filtering.
            q=q[::max(1,int(self.ss*.6))]
            if len(q)<4:continue
            direction,_=edgefit.tangent(q,True)
            pts.append(q);directions.append(direction);tags.append(np.full(len(q),j))
        self.tree=None
        if pts:
            self.q=np.vstack(pts)
            self.dir=np.vstack(directions)
            self.tags=np.concatenate(tags)
            self.tree=cKDTree(self.q)

    def closed(self,fit):
        if not fit.loop or self.kind in 'szdh':return
        shape=shapely.Polygon(fit.xy)
        if not shape.is_valid or shape.area<max(15.,16.*self.scale**2):return
        # Crop only for speed. A clipped contour touching the local frame
        # is rejected by warp.contour, not closed across its ends.
        h,w=self.ids.shape
        margin=self.ss*max(15*self.scale,8)
        x,y=np.maximum(0,np.floor(fit.xy.min(0)*self.ss-margin).astype(int))
        X,Y=np.minimum([w,h],np.ceil(fit.xy.max(0)*self.ss+margin).astype(int))
        if X<=x or Y<=y:return
        origin=np.array([x,y])/self.ss
        uv=warp.contour(self.mask[y:Y,x:X],fit.xy-origin,self.ss)
        if uv is None:return
        uv+=origin
        # Require one isolated, simple boundary. Reject big distortions and
        # nested rings that would require jumping from one trim to another.
        if len(uv)<6 or not shapely.LinearRing(uv).is_simple:return
        if abs(warp.signed_area(uv))<.01:return
        proj=warp.homologous(fit.xy,uv,band=12*self.scale,quantum=max(.28,.44*self.scale))
        if (np.quantile(edgefit.length(fit.xy-proj),.95)>max(4.,10*self.scale)
                or not shapely.LinearRing(proj).is_simple):return
        return proj

    def stretches(self,fit):
        """Visual candidates only. Never join a jump across the image."""
        if self.tree is None:return []
        p=fit.xy
        v,_=edgefit.tangent(p,fit.loop)
        radius=np.clip(8.*self.scale,4.,18.)
        # Find close, tangent-compatible *contiguous* edge runs. These
        # guide visual checks. They are never used as point errors.
        dist,idx=self.tree.query(p,k=min(24,len(self.q)))
        match=abs((self.dir[idx]*v[:,None,:]).sum(2))
        slide=abs(((self.q[idx]-p[:,None])*v[:,None,:]).sum(2))
        cost=dist+slide*1.6+radius*(1.-match)
        valid=(dist<=radius)&(slide<=max(1.3,1.3*self.scale))&(match>.84)
        choice=np.argmin(np.where(valid,cost,1.e6),axis=1)
        at=idx[np.arange(len(p)),choice]
        good=np.any(valid,axis=1)
        q=self.q[at]
        tags=self.tags[at]
        walks=[]
        last=None
        for j in range(len(p)+int(fit.loop)):
            i=j%len(p)
            if not good[i]:
                last=None
                continue
            if last is not None and tags[last]==tags[i]:
                da=p[i]-p[last]
                db=q[i]-q[last]
                if (db@da>.35*(da@da) and db@db<3.5*(da@da) and
                    abs((db-da)@np.array([-v[i,1],v[i,0]]))<max(1.7,self.scale*1.8)):
                    walks[-1].append(q[i])
                else:
                    last=None
            else:
                last=None
            if last is None:walks.append([q[i]])
            last=i
        return [np.asarray(a) for a in walks if len(a)>=3 and np.sum(edgefit.length(np.diff(a,axis=0)))>=MIN_PIXELS*self.scale]


def observe(f,scale,field,mult):
    raw=f.points*mult
    p,loop=edgefit.path(raw)
    # Keep strong manual structure while avoiding jumps from a slat to
    # a neighbouring slat. Small features get a short normal search.
    diag=np.linalg.norm(np.ptp(p,axis=0))
    if field is None:
        # Keep the actual picks separate from display and correspondence
        # stations. A dense chord has zero image support without its photo.
        q,loop,marked,station,_=edgefit.sample(raw,spacing=max(1.55,3.35*scale),
            tolerance=max(.12,.19*scale),factor=1 if f.ellipse else 4)
        zero=np.zeros(len(q))
        return edgefit.Fit(q,q,marked,station,zero.astype(bool),zero,zero,loop),None
    spacing=max(1.6,3.35*scale)
    radius=np.clip(.065*diag,1.45,4.15*scale+1.25)
    cfg=dict(spacing=spacing,factor=4 if not f.ellipse else 1,
        sigma=max(.75,.71*scale),step=max(.22,.25*scale),radius=radius,
        cutoff=.013/max(1.,scale**.57),tolerance=max(.14,.19*scale))
    fit=edgefit.follow(field,raw,**cfg)
    fine=edgefit.repeated_fit(field,raw,**cfg)
    return fit,(edgefit.repeat_distances(fit,fine),len(fine.xy))


def inspect(paths,edges,photo,scale,mult=1.):
    def observe_all():
        field=None if photo is None else edgefit.image_field(photo,sigma=max(.75,.71*scale))
        for f in paths:yield observe(f,scale,field,mult)
    observations=evidence.get(photo,(((f.name,f.kind,f.ellipse),f.points) for f in paths),
                              ['details',scale,mult],observe_all)
    result=[None]*len(paths)
    for j,f in sorted(enumerate(paths),key=lambda pair:pair[1].kind):
        fit,repeat=observations[j]
        entry=dict(name=f.name,material=f.kind,fit=fit,gap=0.,reason=BLOCK.get(f.kind,'Visual check'))
        if repeat is not None:
            entry.update(repeat=repeat[0],repeats=repeat[1])
        partial=[]
        if f.kind in CATS and edges is not None:
            edges.select(f.kind)
            target=edges.closed(fit)
            if target is not None:
                entry.update(target=target,reason=None)
                if photo is not None and np.count_nonzero(fit.support)<max(4,.40*len(fit.xy)):
                    entry['reason']='Weak photo edge'
            else:
                partial=edges.stretches(fit)
                if partial:entry['reason']='Partial edge'
        row=describe(entry,scale)
        row.update(kind=features.CODES[f.kind],detail=True,strokes=partial,
                   anchors=f.marks,ellipse=f.ellipse)
        result[j]=row
    return result


def analyse(root,folder,out,key):
    d=json.loads((folder/(key+'.json')).read_text())
    photo=None if d.get('manual') else cv2.imread(str(folder/(key+'-source.png')))
    if photo is None and not d.get('manual'):raise ValueError('Missing photo')
    frame,groups,mats=model_frame(root,d)
    analyse_frame(out,key,d,photo,frame,groups)


def analyse_frame(out,key,d,photo,frame,groups):
    """Reuse projection, depth and visibility from the core fit."""
    grid,paths=features.read(key)
    scale=d['scale']
    mult=d['size'][0]/grid[0]
    if abs(d['size'][1]-grid[1]*mult)>1:
        raise ValueError('Wrong grid for '+key)
    edges=Edges(frame,groups,d['supersample'],scale)
    rows=inspect(paths,edges,photo,scale,mult)
    out.mkdir(parents=True,exist_ok=True)
    data=dict(key=key,glbHash=d['glbHash'],photoHash=d.get('photoHash'),cam=d['cam'],parts=rows)
    (out/(key+'-features.json')).write_text(json.dumps(data,default=little,separators=(',',':'),allow_nan=False))
    print(key,*summary(rows),flush=True)


def summary(rows):
    return (len(rows),'features',sum(p['reason'] is None for p in rows),'closed pairs',
        sum(bool(p.get('strokes'))for p in rows),'partial',sum(p['anchors'] for p in rows),'marks',
        sum(len(p['source']) for p in rows),'points',sum(np.count_nonzero(p['measured']) for p in rows),'supported')


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('models',type=Path)
    ap.add_argument('records',type=Path)
    ap.add_argument('out',type=Path)
    ap.add_argument('views',nargs='+')
    args=ap.parse_args()
    for v in args.views:
        analyse(args.models,args.records,args.out,v)
