"""Project part boundaries that are ambiguous in a flat paint mask.

The turned walls have the same paint as both the tailgate and the back of
the opening. A visible paint mask measures some other edge. Isolate the
full-depth returns in the actual exported mesh, select the outside edges
and require a single plate-sized loop before comparing to the photograph.
For the small Holden bonnet vent, extract the top of its actual surround.
"""
from collections import Counter, defaultdict
from pathlib import Path
import argparse
import json
import numpy as np
from scipy.spatial import cKDTree

from camera import project
from trace import glb,line,HERE


def recover(path, *, cooler=False,mesh=None):
    walls=[]
    for node,m,pos,n,oc,indices in (glb(path) if mesh is None else mesh):
        if node!='Shell' or m['name']!=('Gloss' if cooler else 'Pearl base and lacquer'):continue
        if cooler:
            # VF II lower intake has a 98 mm return. Side ducts are shallower.
            keep=(np.abs(pos[:,0])<.58)&(pos[:,1]>.11)&(pos[:,1]<.543)&(pos[:,2]<-1.93)
        else:
            keep=(np.abs(pos[:,0])<.435)&(pos[:,1]>.575)&(pos[:,1]<.94)&(pos[:,2]>2.)
        tri=pos[indices[keep[indices].all(axis=1)]]
        walls.append(tri[np.ptp(tri[:,:,2],axis=1)>(.075 if cooler else .034)])
    tri=np.vstack(walls)
    # Each quad has two triangles. Only one has two front vertices.
    z=tri[:,:,2]*(-1 if cooler else 1)
    front=z>z.max(axis=1)[:,None]-.012
    front[front.sum(axis=1)!=2]=False
    edges=tri[front].reshape(-1,2,3)
    links={}
    for a,b in edges.round(6):
        a,b=tuple(a),tuple(b)
        if a!=b:
            links.setdefault(a,set()).add(b)
            links.setdefault(b,set()).add(a)
    if len(links)<40 or any(len(v)!=2 for v in links.values()):
        raise ValueError(f'{path} does not contain an isolated registration lip')
    if cooler:
        candidates=[loop for loop in loops(links) if np.ptp(loop[:,0])>1.0 and np.ptp(loop[:,1])>.30]
        if len(candidates)!=1:raise ValueError('Expected one VF II intake')
        return candidates[0]
    return registration_loop(links)


def loops(links):
    if any(len(v)!=2 for v in links.values()):
        raise ValueError('Incomplete or branched boundary')
    available=set(links)
    while available:
        loop=[min(available)]
        prev=None
        while True:
            available.remove(loop[-1])
            q=min(links[loop[-1]]-{prev})
            prev=loop[-1]
            loop.append(q)
            if q==loop[0]:break
        yield np.array(loop)


def registration_loop(links):
    # The painted handle over the P2 well is another complete return.
    # A registration opening must accommodate a 520 x 110 mm plate.
    candidates=[]
    for loop in loops(links):
        span=np.ptp(loop,axis=0)
        if span[0]>=.52 and span[1]>=.11:
            candidates.append(loop)
    if len(candidates)!=1:raise ValueError('Expected a unique plate-sized return')
    return candidates[0]


def vf_vent(path, side=1, *, mesh=None):
    # Take the exterior boundary of the upward-facing Gloss cap. Its
    # ribs, rolled edge and corner trims belong to separate components.
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import connected_components
    candidates=[]
    for node,m,pos,n,_,indices in (glb(path) if mesh is None else mesh):
        if node!='Shell' or m['name']!='Gloss':continue
        x,h,z=pos.T
        x=x*side
        keep=(x>.35)&(x<.83)&(z>-1.55)&(z<-.78)&(h>.78)&(n[:,1]>.81)
        tri=indices[keep[indices].all(axis=1)]
        if not len(tri):continue
        ids,f=np.unique(tri,return_inverse=True)
        pairs=f.reshape(-1,3)[:,[0,1,1,2,2,0]].reshape(-1,2)
        a,b=pairs.T
        count,groups=connected_components(csr_matrix((np.ones(len(a)),(a,b))),directed=False)
        for j in range(count):
            size=np.ptp(pos[ids[groups==j]],axis=0)
            if size[2]<.18 or size[0]<.06:continue
            edges=Counter(tuple(sorted(p)) for p in pairs[groups[a]==j])
            graph=defaultdict(set)
            for (i,k),uses in edges.items():
                if uses==1:
                    graph[i].add(k)
                    graph[k].add(i)
            rings=list(loops(graph))
            if len(rings)==1:
                candidates.append(pos[ids[rings[0]]])
    if len(candidates)!=1:raise ValueError('Expected one VF bonnet vent cap')
    return candidates[0]


def measure(path,spec,part):
    rim=vf_vent(path) if part=='vents' else recover(path)
    target=line(spec['trace'][part][1:])
    # GLB axes already match the game. The camera aims 650 mm above ground.
    curve=line(project(spec['cam'],rim-[0.,.65,0.]))
    d,j=cKDTree(curve).query(target)
    reverse=cKDTree(target).query(curve)[0]
    bias=(curve[j]-target).mean(axis=0)
    return dict(vertices=len(rim)-1,mean=round(float(d.mean()),3),
                p95=round(float(np.quantile(d,.95)),3),reverse=round(float(reverse.mean()),3),
                bias=bias.round(3).tolist())


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder',type=Path)
    p.add_argument('slots',type=int,nargs='*',default=[15,16])
    a=p.parse_args()
    views=json.loads((HERE/'panels.json').read_text())
    for slot in a.slots:
        name,part={15:('11-rear','recess'),16:('16-rear','plate')}[slot]
        print(slot,json.dumps(measure(a.folder/f'{slot}.glb',views[name],part)))
        if slot==16:
            print(slot,'vent',json.dumps(measure(a.folder/'16.glb',views['14-front'],'vents')))
