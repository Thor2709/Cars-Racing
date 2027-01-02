"""Ordered boundary transfer and 2D mesh motion between two projections.

An interior node interpolates boundary displacement. It is not a control
point on the 3D car. Never use the interpolated field as a match score.
"""
from dataclasses import dataclass

import cv2
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.spatial import Delaunay, cKDTree
from scipy.sparse import coo_matrix, csgraph
from scipy.sparse.linalg import spsolve
import shapely
import native13

from edgefit import length, tangent, unit


def determinant(a, b):
    return a[..., 0]*b[..., 1] - a[..., 1]*b[..., 0]


def signed_area(p):
    return .5 * determinant(p, np.roll(p, -1, axis=0)).sum()


def arc(p):
    return np.r_[0., np.cumsum(length(np.diff(np.vstack([p, p[0]]), axis=0)))]


def along(p, s):
    t = arc(p)
    return np.stack([np.interp(s % t[-1], t, np.r_[a, a[0]]) for a in p.T], axis=-1)


def uniform(p, count):
    return along(p, np.arange(count)*arc(p)[-1]/count)


def contour(mask, reference, ss=1, external=False, offset=0.):
    """Only accept a unique, whole loop on the correct visible material."""
    h, w = mask.shape
    test = np.zeros_like(mask, dtype=np.uint8)
    cv2.fillPoly(test, [np.int32(np.round(reference*ss - .5))], 1)
    area = test.sum()
    if area < 24:
        return None
    candidates = []
    mode = cv2.RETR_EXTERNAL if external else cv2.RETR_LIST
    for c in cv2.findContours(mask.astype('uint8'), mode, cv2.CHAIN_APPROX_NONE)[0]:
        if not .42 * area <= cv2.contourArea(c) <= 1.9 * area:
            continue
        x, y, cw, ch = cv2.boundingRect(c)
        if min(x, y, w-x-cw, h-y-ch) == 0:
            continue
        cut = np.zeros((ch, cw), dtype='uint8')
        cv2.fillPoly(cut, [c - np.int32([x, y])], 1)
        matched = (test[y:y+ch, x:x+cw] & cut).sum()
        overlap = matched / (area + cut.sum() - matched)
        if overlap >= .49:
            candidates.append((overlap, c[:, 0, :]))
    candidates.sort(key=lambda pair: -pair[0])
    if not candidates or (len(candidates)>1 and candidates[0][0]-candidates[1][0]<.075):
        return None
    # OpenCV gives centres of the inner pixels, half a pixel in from the
    # material interface. Contours of holes have the opposite convention.
    raw = candidates[0][1]
    outside = signed_area(raw) < 0
    p = (raw+.5)/ss + offset
    if signed_area(reference)*signed_area(p) < 0:
        p = p[::-1]
    p = gaussian_filter1d(p, .55*ss, axis=0, mode='wrap')
    t, _ = tangent(p, True)
    n = t[:, ::-1] * [1., -1.] * np.sign(signed_area(p))
    return p + (.45 if outside else -.45) / ss * n


def homologous(a, b, *, band=28, quantum=.6):
    """Assign ordered nodes on a closed material rim, without changing it.

    Find phase by circular correlation, then a strictly forward minimum-cost
    path. Penalise local stretch and tangent mismatch. One full circumference
    must be traversed, including the closing edge. No independent ICP warp.
    """
    if signed_area(a) * signed_area(b) < 0:
        b = b[::-1]
    if len(a)<3 or len(b)<3 or min(abs(signed_area(a)), abs(signed_area(b))) < .01:
        raise ValueError("Degenerate boundary")
    sa, sb = arc(a), arc(b)
    m = max(96, int(round(sb[-1] / quantum)), 3 * len(a))
    aa, bb = uniform(a, m), uniform(b, m)
    fft = lambda z: np.fft.rfft(z, axis=0)
    corr = np.fft.irfft(fft(aa).conj()*fft(bb), n=m, axis=0).sum(axis=1)
    phase = int(corr.argmax())
    # Start at an unambiguous point close to its phase prediction.
    predicts = np.rint(sa[:-1] * m / sa[-1]).astype(int) + phase
    ta, _ = tangent(a, True)
    tb, _ = tangent(bb, True)
    nearest = (predicts % m)
    fit = length(a-bb[nearest]) + 6*length(ta-tb[nearest])
    start = int(np.argmin(fit))
    a = np.roll(a, -start, axis=0)
    ta = np.roll(ta, -start, axis=0)
    scale = sb[-1] / m
    # Reference arclength may have short segments. Spend one sample per
    # segment before distributing the remaining steps proportionally.
    base = np.rint(arc(a) / sa[-1] * m).astype(int)
    base = np.maximum.accumulate(base - np.arange(len(a)+1))
    base = np.minimum(base, m-len(a)) + np.arange(len(a)+1)
    at = (predicts[start] + base)
    half = min(m//5, max(4, int(np.ceil(band/scale))))
    if native13.NATIVE:
        indices=native13.rim(a,ta,bb,tb,base,predicts[start],half)
        return np.roll(bb[indices % m],start,axis=0)
    around = np.arange(-half, half+1)
    idx = (at[:, None] + around[None, :]) % m
    dist = length(np.vstack([a,a[0]])[:, None, :] - bb[idx])
    direction = length(np.vstack([ta, ta[0]])[:, None, :] - tb[idx])
    local = np.hypot(4., dist) - 4. + 1.65 * direction**2
    energy = np.full(len(around), np.inf)
    energy[half] = 0.
    history = []
    for j, stride in enumerate(np.diff(base), start=1):
        # A bounded step defeats collapse onto a neighbouring parallel edge.
        adjust = np.arange(-min(stride-1, round(stride*.78)), 1+max(1, round(stride*1.3)))
        prev = np.arange(len(around))[:, None] - adjust[None, :]
        strain = np.log1p(adjust / stride)
        costs = energy[np.clip(prev, 0, len(around)-1)] + 2.3 * strain**2
        costs[(prev<0)|(prev>=len(around))] = np.inf
        best = costs.argmin(axis=1)
        history.append(prev[np.arange(len(around)), best])
        energy = costs[np.arange(len(around)), best] + local[j]
    cursor = half
    indices = []
    for j in reversed(range(len(history))):
        cursor = history[j][cursor]
        indices.append(at[j]+around[cursor])
    indices = np.array(indices[::-1])
    assert np.all(np.diff(np.r_[indices, indices[0]+m]) > 0)
    return np.roll(bb[indices % m], start, axis=0)


def cell_stats(p, f):
    a, b, c = p[f].transpose(1, 0, 2)
    twice = determinant(b-a, c-a)
    lens = np.stack([length(b-a),length(c-b),length(a-c)], axis=1)
    quality = 2*np.sqrt(3) * twice / np.maximum((lens*lens).sum(axis=1), 1.e-12)
    return twice, quality


def harmonic(points, cells, values):
    """Solve the piecewise-linear Laplace equation for interior displacement."""
    n = len(values)
    if n == len(points):
        return values.copy()
    # Opposite half cotangent per triangle. Delaunay ensures nonnegative
    # summed weights at interior edges. Boundary nodes have prescribed motion.
    i, j, k = cells.T
    twice, _ = cell_stats(points, cells)
    if np.min(twice) <= 1e-9:
        raise ValueError("Flat reference element")
    ii, jj, ww = [], [], []
    for _ in range(3):
        w = ((points[i]-points[k])*(points[j]-points[k])).sum(axis=1) / (2*twice)
        ii.extend([i, j])
        jj.extend([j, i])
        ww.extend([w, w])
        i, j, k = j, k, i
    mat = coo_matrix((np.concatenate(ww), (np.concatenate(ii), np.concatenate(jj))),
                     shape=(len(points),)*2).tocsr()
    lap = csgraph.laplacian(mat, normed=False).tocsr()
    delta = spsolve(lap[n:, n:], -lap[n:, :n] @ (values-points[:n]))
    if not np.isfinite(delta).all():
        raise ValueError("Free interior component")
    return np.vstack([values, points[n:] + delta])


@dataclass
class Warp:
    photo: np.ndarray
    model: np.ndarray
    faces: np.ndarray
    valid: np.ndarray
    fixed: int
    jacobian: np.ndarray
    quality: np.ndarray

    def edges(self):
        f = self.faces[self.valid]
        return np.unique(np.sort(np.vstack([f[:, [0,1]], f[:, [1,2]], f[:, [2,0]]]), axis=1), axis=0)


def triangulate(loops, size=26.):
    """Conforming planar mesh for a silhouette and optional internal features.

    A protected line must be a triangle edge. Recover missing constraints by
    bisecting both corresponding edges, and keep these interpolants distinct
    from observed stations. Use graded bands and a coarse triangular core.
    """
    if not loops or not (size>0 and np.isfinite(size)):
        raise ValueError("Need a silhouette and a positive cell size")
    curves = [(np.array(a,dtype=float), np.array(b,dtype=float)) for a,b in loops]
    for x,y in curves:
        if (x.shape!=y.shape or x.ndim!=2 or x.shape[1]!=2 or len(x)<3 or
                not np.isfinite([x,y]).all() or
                any((length(np.roll(p,-1,axis=0)-p)<1.e-6).any() for p in (x,y))):
            raise ValueError("Expected matching finite rings of distinct vertices")
    outer = shapely.Polygon(curves[0][0])
    if not outer.is_valid or outer.area <= 0:
        raise ValueError("Invalid photograph boundary")
    for x, y in curves:
        if not all(shapely.LinearRing(p).is_simple for p in (x,y)):
            raise ValueError("Loop mismatch or non-simple constraint")
    if len(curves) > 1:
        rings = [shapely.LinearRing(a) for a,_ in curves]
        for i, ring in enumerate(rings[1:], start=1):
            if not outer.contains(ring) or any(ring.intersects(q) for q in rings[:i]):
                raise ValueError("Photographic constraints intersect")
    verts = np.vstack([a for a,b in curves])
    tree = cKDTree(verts)
    x0, y0, x1, y1 = outer.bounds
    core = []
    # Graded interior spacing. Triangle edge scale grows away from the rim.
    step0 = max(size/4., min(size, np.median(tree.query(verts, k=2)[0][:, 1])*1.85))
    # Removing occluded points can leave a long straight constraint. A
    # candidate far from both ends may be on the segment itself. Protect
    # the interior of those chords as well as the measured vertices.
    chords=np.vstack([np.stack([a,np.roll(a,-1,axis=0)],axis=1) for a,_ in curves])
    chords=chords[length(chords[:,0]-chords[:,1])>step0]
    if len(chords):
        guard=shapely.multilinestrings(shapely.linestrings(chords))
        shapely.prepare(guard)
    for step in np.geomspace(step0, size, 3):
        yy, xx = np.mgrid[y0:y1:step*.8660254, x0:x1:step]
        xx[1::2] += step*.5
        cand = np.c_[xx.ravel(), yy.ravel()]
        cand = cand[shapely.contains_xy(outer, *cand.T)]
        d = tree.query(cand)[0]
        ok = (d >= step*.74) & ((step == size) | (d <= 2.05 * step))
        if len(chords):
            ok[ok] &= ~shapely.dwithin(guard,shapely.points(cand[ok]),step*.56)
        if core:
            ok &= cKDTree(np.vstack(core)).query(cand)[0] >= .73*step
        core.append(cand[ok])
    core = np.vstack(core)
    for _ in range(8):
        p = np.vstack([a for a,b in curves])
        q = np.vstack([b for a,b in curves])
        pos = np.vstack([p,core])
        tri = Delaunay(pos)
        cells = tri.simplices
        edges = np.sort(np.vstack([cells[:, [0,1]], cells[:, [1,2]], cells[:, [2,0]]]), axis=1)
        keys = set((edges[:, 0]*len(pos)+edges[:, 1]).tolist())
        new, index, changed = [], 0, False
        for a,b in curves:
            i = index + np.arange(len(a))
            j = np.roll(i, -1)
            key = np.minimum(i,j)*len(pos) + np.maximum(i,j)
            split = np.array([k not in keys for k in key])
            if split.any():
                changed = True
                def divide(x):
                    return np.insert(x, np.flatnonzero(split)+1,
                                     (.5*(x + np.roll(x,-1,axis=0)))[split], axis=0)
                new.append((divide(a), divide(b)))
            else:
                new.append((a,b))
            index += len(a)
        if not changed:
            break
        curves = new
    else:
        raise ValueError("Unresolved constraint. Check narrow or overlapping parts")
    inside = shapely.contains_xy(outer, *pos[cells].mean(axis=1).T)
    inside &= cell_stats(pos, cells)[0] > 1.e-8
    cells = cells[inside]
    area, quality = cell_stats(pos, cells)
    if abs(area.sum()*.5 - outer.area) > max(1.e-6, outer.area*1e-7):
        raise ValueError("Photograph mesh does not cover the domain")
    moved = harmonic(pos, cells, q)
    target, tq = cell_stats(moved, cells)
    jac = target / area
    quality = np.minimum(quality,tq)
    # A fold or thin sliver is evidence of a bad 2D transfer. Hide those
    # cells on BOTH sides. Never pull a real edge to improve the display.
    valid = (jac > .15) & (jac < 6.) & (quality > .095)
    return Warp(pos, moved, cells, valid, len(p), jac, quality)
