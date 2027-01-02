"""Measure signed curvature on the *exported* road car rather than on its controls.

The plane is normal to x (longitudinal), y (up) or z (transverse).
Sweep along the second axis and measure the furthest visible point along
the third axis. Prefix the third axis with '-' to inspect the other side.
By default only the painted shell contributes. Select areas of intact skin.
"""
import argparse
from dataclasses import dataclass
import json
from pathlib import Path

import numpy as np

from trace import HERE, glb, select


@dataclass
class Section:
    station: np.ndarray
    skin: np.ndarray
    normals: np.ndarray

    def summary(self):
        x,y,n=self.station,self.skin,self.normals
        valid=np.isfinite(y)
        report={'samples':len(x),'misses':int((~valid).sum())}
        if not valid.any():
            return report
        dots=np.sum(n[1:]*n[:-1],axis=1)
        angles=np.degrees(np.arccos(np.clip(dots,-1,1)))
        report.update(minimum=float(np.nanmin(y)),maximum=float(np.nanmax(y)))
        if np.isfinite(angles).any():
            j=np.nanargmax(angles)
            report.update(max_step_deg=float(angles[j]),at=float((x[j]+x[j+1])*.5))
        if valid.all():
            # Positive means the skin bows out above the straight chord.
            d=y-np.interp(x,x[::len(x)-1],y[::len(y)-1])
            report.update(mid_mm=float(np.interp((x[0]+x[-1])*.5,x,d)),
                          high_mm=float(d.max()),low_mm=float(d.min()))
        return {k:round(v,3) if isinstance(v,float) else v for k,v in report.items()}


def section(triangles,normals,axes,station,start,end,count=101):
    """Intersect rays with triangles by barycentric interpolation in the
    projection plane. Ignore edge-on faces and report missing intersections.
    No smoothing or interpolation across gaps. All positions are in mm.
    """
    order=axes.replace('-','')
    if sorted(order)!=list('xyz') or axes not in (order,order[:2]+'-'+order[2:]):
        raise ValueError('Choose three distinct axes, e.g. xzy or yz-x')
    if count<2 or start>=end:
        raise ValueError('Sample an increasing interval at two or more stations')
    a,b,c=['xyz'.index(d) for d in order]
    sign=-1 if '-' in axes else 1
    u=np.linspace(start,end,count)
    z=np.full(count,-np.inf)
    n=np.full((count,3),np.nan)
    keep=((triangles[:,:,a].min(1)<=station)&(triangles[:,:,a].max(1)>=station)&
          (triangles[:,:,b].min(1)<=end)&(triangles[:,:,b].max(1)>=start))
    tri=triangles[keep].astype(float)
    norm=normals[keep]
    q=tri[:,0]
    d=tri[:,1]-q
    e=tri[:,2]-q
    den=d[:,a]*e[:,b]-d[:,b]*e[:,a]
    for i in np.flatnonzero(np.abs(den)>1e-10):
        left,right=np.searchsorted(u,[tri[i,:,b].min()-1e-7,tri[i,:,b].max()+1e-7])
        if right<=left:continue
        dx=station-q[i,a]
        dy=u[left:right]-q[i,b]
        s=(e[i,b]*dx-e[i,a]*dy)/den[i]
        t=(d[i,a]*dy-d[i,b]*dx)/den[i]
        depth=sign*(q[i,c]+s*d[i,c]+t*e[i,c])
        good=(s>=-1e-7)&(t>=-1e-7)&(s+t<=1.0000001)&(depth>z[left:right])
        if good.any():
            take=np.flatnonzero(good)
            z[left+take]=depth[take]
            weights=np.stack((1-s-t,s,t),axis=1)[take]
            n[left+take]=weights@norm[i]
    z[~np.isfinite(z)]=np.nan
    n/=np.maximum(1e-8,np.linalg.norm(n,axis=1,keepdims=True))
    return Section(u,z,n)


def surface(path,slot,material='paint'):
    panels=json.loads((HERE/'panels.json').read_text())
    poses=json.loads((HERE/'poses.json').read_text())
    axis,={poses[key]['axis'] for key,p in panels.items() if p['id']==slot and key in poses}
    xyz,ns=[],[]
    for name,m,pos,n,_,f in glb(path):
        if name!='Shell' or not select([(name,m['name'])],material)[0]:continue
        xyz.append((pos[:,::-1]*1000.+np.float64([axis,0,0]))[f])
        ns.append(n[:,::-1][f])
    if not xyz:raise ValueError(f'No shell triangles for {material}')
    return np.concatenate(xyz),np.concatenate(ns)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mesh',type=Path)
    parser.add_argument('slot',type=int)
    parser.add_argument('axes',help='fixed, sweep and depth axes')
    parser.add_argument('start',type=float)
    parser.add_argument('end',type=float)
    parser.add_argument('planes',type=float,nargs='+')
    parser.add_argument('--material',default='paint')
    parser.add_argument('--count',type=int,default=101)
    parser.add_argument('--csv',type=Path)
    args=parser.parse_args()
    mesh=surface(args.mesh,args.slot,args.material)
    rows=[]
    for plane in args.planes:
        result=section(*mesh,args.axes,plane,args.start,args.end,args.count)
        print(plane,json.dumps(result.summary(),allow_nan=False))
        if args.csv:
            rows.append(np.column_stack([np.full(args.count,plane),result.station,result.skin,result.normals]))
    if rows:
        np.savetxt(args.csv,np.concatenate(rows),delimiter=',',fmt='%.5f',header='plane,station,depth,nx,ny,nz',comments='')

if __name__=='__main__':
    main()
