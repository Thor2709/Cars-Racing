"""Image-space boundary fitting. Pixel centres have half-integer coordinates.

The photo pass is independent of GLB data. A boundary station is only
an observation if a directional image edge supports it. Retain the seed,
subpixel peak and confidence separately, even when drawing a continuous line.
"""
from dataclasses import dataclass

import cv2
import numpy as np
import native13


def length(d):
    return np.linalg.norm(d, axis=-1)


def unit(d):
    return d / np.maximum(1e-9, length(d)[..., None])


def path(xy):
    p = np.array(xy, float).reshape(-1, 2)
    if len(p)<2:
        raise ValueError("Need two different finite positions")
    p = p[np.r_[True, length(np.diff(p, axis=0)) > 1e-5]]
    if len(p) < 2 or not np.all(np.isfinite(p)):
        raise ValueError("Need two different finite positions")
    loop = length(p[-1] - p[0]) < 1e-5
    if loop and len(p) < 4:
        raise ValueError("Degenerate loop")
    return (p[:-1] if loop else p), loop


def tangent(x, loop):
    adjacent = unit(np.roll(x, -1, axis=0) - x)
    before = np.roll(adjacent, 1, axis=0)
    if not loop:
        before[0] = adjacent[0]
        adjacent[-1] = before[-1]
    return unit(before + adjacent), np.arccos(np.clip((before * adjacent).sum(axis=1), -1, 1))


def sample(xy, spacing=5., factor=4, tolerance=.28, grading=1.4):
    """Limit both the gap and estimated chord sag, grading into tight bends.

    The endpoints of every original chord survive. Very short consecutive
    marks set a practical lower spacing of one image pixel for added probes.
    """
    if not (spacing > 0 and tolerance > 0 and factor >= 1 and grading > 1):
        raise ValueError("Invalid sampling request")
    p, loop = path(xy)
    _, turn = tangent(p, loop)
    edge = np.roll(p, -1, axis=0) - p
    if not loop:
        edge = edge[:-1]
    lens = length(edge)
    # Arc sagitta h²/(8R). A corner is a landmark, never a fillet.
    cap = min(spacing, max(1., lens.sum() / (len(p) * factor)))
    incoming = np.roll(lens, 1) if loop else np.r_[lens[0], lens]
    outgoing = lens if loop else np.r_[lens, lens[-1]]
    radii = .5 * (incoming + outgoing) / np.maximum(1e-6, turn)
    step = np.clip(np.sqrt(8 * tolerance * radii), min(1., cap), cap)
    # Limit growth per unit arc length to avoid a jump at a corner.
    for _ in range(2):
        for j in range(len(edge)):
            k = (j + 1) % len(p)
            step[k] = min(step[k], step[j] + (grading - 1) * lens[j])
        for j in reversed(range(len(edge))):
            k = (j + 1) % len(p)
            step[j] = min(step[j], step[k] + (grading - 1) * lens[j])
    points, marks, station, corner = [], [], [], []
    for j, (v, arc) in enumerate(zip(edge, lens)):
        # Integrate 1/h on the chord. Allocate equal increments in that metric.
        abscissa = np.linspace(0., arc, 49)
        local = np.minimum(cap, np.minimum(step[j] + (grading - 1) * abscissa,
                                          step[(j+1) % len(p)] + (grading - 1) * (arc - abscissa)))
        metric = np.r_[0., np.cumsum(np.diff(abscissa) * .5 * (1/local[1:] + 1/local[:-1]))]
        count = max(1, int(np.ceil(metric[-1] - 1e-8)))
        marks.append(len(points))
        for a in np.interp(np.arange(count) * metric[-1] / count, metric, abscissa) / arc:
            points.append(p[j] + v * a)
            station.append(j + a)
            corner.append(turn[j] if a == 0 else 0.)
    if not loop:
        marks.append(len(points))
        points.append(p[-1])
        station.append(len(p) - 1)
        corner.append(0.)
    return np.array(points), loop, np.array(marks), np.array(station), np.array(corner)


def image_field(bgr, sigma=.95):
    """Derivative of the colour image, preserving equal-luminance boundaries."""
    if bgr.dtype != np.uint8:
        raise TypeError("Expected an 8-bit photo")
    if bgr.ndim == 2:
        image = bgr.astype(np.float32) / 255.
    else:
        image = cv2.cvtColor(bgr, cv2.COLOR_BGR2Lab).astype(np.float32)
        image *= np.float32([1., 1.35, 1.35]) / 255.
    blur = cv2.GaussianBlur(image, (0, 0), sigma)
    return [cv2.Sobel(blur, cv2.CV_32F, dx, 1-dx, scale=1./8) for dx in [1, 0]]


def _chain(cost, states, points, loop, penalty):
    """Shortest path through normal displacements, with an exact cyclic seam.

    For a loop try all start states jointly. Use a robust penalty on slope
    so the tracker can recover from an occluder or a second parallel edge.
    """
    n, m = cost.shape
    steps = np.maximum(1., length(points - np.roll(points, 1, axis=0)))
    if native13.NATIVE:
        return native13.chain(cost,states,steps,loop,penalty)
    slope = (states[:, None, :] - np.roll(states, 1, axis=0)[:, :, None]) / steps[:, None, None]
    smoothing = penalty * (np.sqrt(1. + 12. * slope * slope) - 1.)
    energy = np.full((m, m), np.inf) if loop else cost[0:1].copy()
    if loop:
        np.fill_diagonal(energy, cost[0])
    history = []
    for j in range(1, n):
        new = energy[:, :, None] + smoothing[j]
        history.append(new.argmin(axis=1))
        energy = new.min(axis=1) + cost[j]
    if loop:
        energy += smoothing[0].T
    start, end = np.unravel_index(energy.argmin(), energy.shape)
    answer = [end]
    for back in reversed(history):
        answer.append(back[start, answer[-1]])
    return np.array(answer[::-1])


@dataclass
class Fit:
    seed: np.ndarray
    xy: np.ndarray
    marked: np.ndarray
    station: np.ndarray
    support: np.ndarray
    strength: np.ndarray
    distinct: np.ndarray
    loop: bool


def repeat_distances(first, fine):
    """Evaluate the higher density result at identical input stations.

    Only compare spans supported in both passes. A distance of -1 denotes
    a missing observation and is distinct from zero displacement.
    """
    if first.loop!=fine.loop or len(first.marked)!=len(fine.marked):
        raise ValueError("The search paths differ")
    p,q=first.station,fine.station
    xy=fine.xy
    good=fine.support
    if fine.loop:
        q=np.r_[q,len(fine.marked)]
        xy=np.vstack([xy,xy[0]])
        good=np.r_[good,good[0]]
    j=np.searchsorted(q,p)
    k=np.maximum(0,j-1)
    keep=first.support & good[j] & ((abs(p-q[j])<1.e-8)|good[k])
    value=np.stack([np.interp(p,q,a) for a in xy.T],axis=1)
    return np.where(keep,length(value-first.xy),-1.)


def repeated_fit(field,raw,**options):
    """Change station density alone, without touching the camera or photo."""
    cfg=dict(options)
    cfg.update(spacing=cfg.get('spacing',5.)*.5,factor=cfg.get('factor',4)*2,
               tolerance=cfg.get('tolerance',.28)*.25)
    return follow(field,raw,**cfg)


def follow(field, xy, *, spacing=5., factor=4, radius=6., cutoff=.020,
           step=.4, sigma=.95, penalty=.22, tolerance=.28):
    """Find image-supported edge locations along an open or closed trace.

    No model, camera or fit-to-game term enters this function. An unsupported
    station supplies connectivity only. Quality is tested before accepting it.
    """
    if min(step,radius,cutoff,sigma)<=0 or penalty<0:
        raise ValueError("Invalid edge search")
    p, loop, marks, station, corner = sample(xy, spacing, factor, tolerance)
    t, _ = tangent(p, loop)
    normal = t[:, ::-1] * [-1, 1]
    extent = max(3, int(np.ceil(radius / step)))
    offsets = np.arange(-extent-1, extent+2) * step
    uv = p[:, None] + normal[:, None] * offsets[None, :, None]
    coords = (uv - .5).astype('f')
    dx, dy = (cv2.remap(a, coords, None, cv2.INTER_LINEAR,
                        borderMode=cv2.BORDER_REPLICATE).reshape(len(p), len(offsets), -1)
              for a in field)
    response = length(dx * normal[:, 0, None, None] + dy * normal[:, 1, None, None])
    alignment = response / np.maximum(1.e-8, np.sqrt((dx*dx + dy*dy).sum(axis=2)))
    h, w = field[0].shape[:2]
    in_frame = ((uv > 1.) & (uv < [w-1, h-1])).all(axis=2)
    a, b, c = response[:, :-2], response[:, 1:-1], response[:, 2:]
    peak = (b >= a) & (b > c) & in_frame[:, 1:-1] & (alignment[:, 1:-1] > .57)
    # Interpolate the maximum, bounded by the neighbouring bins.
    adjust = np.clip(.5 * (c - a) / np.maximum(1.e-9, 2*b-a-c), -.5, .5) * step
    shift = offsets[None, 1:-1] + adjust
    leash = np.full(len(p), radius, float)
    leash[marks] *= .76
    leash[corner > .8] *= .46
    relative = abs(shift) / leash[:, None]
    peak &= (relative <= 1.) & (b >= cutoff * .45)
    edge_power = (1.-np.exp(-b/(2.2*cutoff))) * alignment[:, 1:-1]**1.5
    score = np.where(peak, edge_power - .63 * relative**2, -100.)
    ids = np.argsort(-score, axis=1, kind='stable')[:, :4]
    ix = np.arange(len(p))
    get = lambda x: x[ix[:, None], ids]
    states = np.c_[get(shift), np.zeros(len(p))]
    cost = np.c_[-get(score), np.full(len(p), -.115)]
    choice = _chain(cost, states, p, loop, penalty)
    d = states[ix, choice]
    strength = np.c_[get(b), np.zeros(len(p))][ix, choice]
    quality = -cost[ix, choice]
    second = np.max(np.where(abs(shift - d[:, None]) > max(1.5, 2*sigma), score, -100.), axis=1)
    distinct = quality - np.maximum(0., second)
    support = (strength >= cutoff) & (distinct >= .044) & (quality >= .18)
    # A snaking path must not shortcut an occluded region to the next edge.
    # Keep weak stations as interpolants between nearby reliable locations.
    if np.any(support):
        xp = np.r_[0., np.cumsum(length(np.diff(p, axis=0)))]
        period = xp[-1] + length(p[-1] - p[0]) if loop else None
        fill = np.interp(xp, xp[support], d[support], period=period)
        d[~support] = np.clip(fill[~support], -leash[~support], leash[~support])
    else:
        d[:] = 0
    q = p + normal * d[:, None]
    # Do not allow two samples around a sharp bend to reverse their order.
    for _ in range(5):
        s = np.roll(p, -1, axis=0) - p
        moved = np.roll(q, -1, axis=0) - q
        bad = (s * moved).sum(axis=1) < .2 * (s*s).sum(axis=1)
        if not loop:
            bad[-1] = False
        if not bad.any():
            break
        bad |= np.roll(bad, 1)
        support[bad] = False
        q[bad] = .5 * (q[bad] + p[bad])
    return Fit(p, q, marks, station, support, strength, distinct, loop)
