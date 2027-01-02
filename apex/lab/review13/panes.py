"""Recover a projected glass boundary underneath wipers and other hardware."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
import shapely

from camera import project, view
from edgefit import length


def boundaries(pos, triangles):
    """Get perimeter loops of separate glass sheets after welding UV seams."""
    _, index, compact = np.unique(np.rint(pos*100000),axis=0,return_index=True,return_inverse=True)
    v = pos[index]
    f = compact[triangles]
    edges = np.sort(np.c_[f.ravel(), np.roll(f,-1,axis=1).ravel()],axis=1)
    edges, counts = np.unique(edges,axis=0,return_counts=True)
    ext = edges[(counts==1)&(edges[:,0]!=edges[:,1])]
    graph = coo_matrix((np.ones(len(ext)),ext.T),shape=(len(v),len(v)))
    _, parts = connected_components(graph,directed=False)
    groups = parts[ext[:,0]]
    for tag in np.unique(groups):
        adjacency = {}
        for a,b in ext[groups==tag]:
            adjacency.setdefault(a,[]).append(b)
            adjacency.setdefault(b,[]).append(a)
        if len(adjacency) < 8 or any(len(x)!=2 for x in adjacency.values()):
            continue
        loop = [min(adjacency)]
        while len(loop)<len(adjacency):
            a,b = adjacency[loop[-1]]
            loop.append(b if len(loop)>1 and loop[-2]==a else a)
        if len(set(loop)) == len(loop):
            yield v[loop]


def project_panes(mesh, cam, offset, frame, ss):
    """The diagnostic camera records depth z/(1-z/D) for sorting."""
    for node, mat, pos, _, _, faces in mesh:
        if mat['name'] not in ('Glass','Privacy'):
            continue
        for loop in boundaries(pos,faces):
            p = loop - [0.,.65,0.]
            xy = project(cam,p)-offset
            z = p@view(cam)[2]
            if cam[3]:
                z /= 1-z/cam[3]
            if np.ptp(xy,axis=0).min()<4:
                continue
            poly = shapely.Polygon(xy)
            if not poly.is_valid or poly.area<55:
                continue
            visible = exposed(frame,ss,xy,z)
            if np.mean(visible)>.15:
                yield poly,xy,z


def exposed(frame, ss, xy, depth):
    """Exclude samples hidden by a nearer surface. Allow seal thickness."""
    x,y = np.floor(xy*ss).astype(int).T
    h,w = frame.shape[:2]
    inside = (x>=0)&(x<w)&(y>=0)&(y<h)
    return inside & (frame[y.clip(0,h-1),x.clip(0,w-1),0] < depth+.027)


def find_pane(panes, reference):
    shape = shapely.Polygon(reference)
    if not shape.is_valid:
        return None
    accepted = []
    for poly,xy,z in panes:
        iou = poly.intersection(shape).area / poly.union(shape).area
        if iou>.32:
            accepted.append((iou,xy,z))
    accepted.sort(key=lambda a:-a[0])
    if not accepted or (len(accepted)>1 and accepted[0][0]-accepted[1][0]<.09):
        return None
    return accepted[0][1:]


def check_occlusions(frame, ss, xy, z, target):
    """Linear depth on the projected segment containing each target."""
    delta = np.roll(xy,-1,axis=0)-xy
    diff = target[:,None]-xy[None,:]
    frac = np.clip((diff*delta).sum(axis=2)/np.maximum((delta*delta).sum(axis=1),1e-9),0.,1.)
    ii = length(diff-frac[:,:,None]*delta).argmin(axis=1)
    depth = z[ii] + frac[np.arange(len(target)),ii]*(np.roll(z,-1)[ii]-z[ii])
    return exposed(frame,ss,target,depth)
