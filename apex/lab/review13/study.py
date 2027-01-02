"""Run a paired, registered mesh inspection on the existing real-car photographs."""
import argparse
import json
from hashlib import sha256
from pathlib import Path

import cv2
import numpy as np
import shapely

import edgefit
import native13
import evidence
import warp
from panes import project_panes, find_pane, check_occlusions
from trace import glb, raster, select, shader, HERE, ROOT


def interior_field(field,shape,scale):
    """Keep a second edge search off the body exterior on narrow posts."""
    interior=np.zeros(field[0].shape[:2],np.uint8)
    cv2.fillPoly(interior,[np.int32(np.rint(shape-.5))],1)
    depth=cv2.distanceTransform(interior,cv2.DIST_L2,5)
    weight=np.clip((depth-1.45*scale)/scale,0,1).astype(np.float32)
    return [m*weight.reshape(weight.shape+(1,)*(m.ndim-2)) for m in field]


def observe(spec,img,scale,sampling):
    sigma = max(.85, scale*.83)
    field = edgefit.image_field(img, sigma=sigma) if img is not None else None
    inside = fine_inside = field
    for name, (key, raw) in spec.items():
        if field is not None:
            raw = np.float64(raw).reshape(-1, 2)
            fit = edgefit.follow(inside, raw, sigma=sigma, **sampling)
            fine = edgefit.repeated_fit(fine_inside, raw, sigma=sigma, **sampling)
            delta, count = edgefit.repeat_distances(fit,fine),len(fine.xy)
            if key=='full' and fit.loop:
                # A dark A-pillar creates two nearby edges. Once the outside
                # has been measured, the same peak cannot count as glass.
                # Also repeat the mask construction. Sharing it would
                # hide sensitivity of closely spaced lights and pillars.
                inside = interior_field(field,fit.xy,scale)
                fine_inside = interior_field(field,fine.xy,scale)
        else:
            p, closed = edgefit.path(raw)
            zero = np.zeros(len(p))
            fit = edgefit.Fit(p, p, np.arange(len(p)), np.arange(len(p)), zero.astype(bool), zero, zero, closed)
        yield fit, (delta,count) if field is not None else None


def pairs(spec, img, frame, groups, ss, scale=1., panes=(), **sampling):
    """Select visible closed material contours separately from the photo."""
    observations=evidence.get(img,(((name,key),raw) for name,(key,raw) in spec.items()),
        ['core',scale,sampling],lambda:observe(spec,img,scale,sampling))
    ids=native13.ids(frame,groups)
    masks={}
    for (name,(key,raw)),(fit,repeat) in zip(spec.items(),observations):
        if key not in masks:
            masks[key]=native13.select(select(groups,key),ids)
        mask=masks[key]
        rims = []
        pane = find_pane(panes, fit.xy) if key=='glass' and fit.loop else None
        if pane is not None:
            rims.append(pane[0])
            half=0
        elif fit.loop:
            if key=='full' and (mask[0].any() or mask[-1].any()):
                # An aerial may leave the original crop. Do not connect its
                # clipped ends. Exclude the thin aerial from the body mask.
                width=2*max(1, round(4.*ss*scale))+1
                mask=cv2.morphologyEx(mask, cv2.MORPH_OPEN,np.ones((1,width),'uint8'))
            # Thin trim/wiper lines sometimes divide the same aperture.
            # Prefer the native boundary, bridge only when no full rim survives.
            for gap in (0, .8, 2.0):
                half = round(gap*scale*ss)
                cand = mask if not half else cv2.morphologyEx(
                    mask, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*half+1,)*2))
                rim = warp.contour(cand,fit.xy,ss,external=key=='full')
                if rim is not None:
                    rims.append(rim)
                    break
        entry = dict(name=name, material=key, sparse=raw, fit=fit, reason='open' if not fit.loop else 'no unique visible rim')
        if repeat is not None:
            entry.update(repeat=repeat[0],repeats=repeat[1])
        if rims:
            rim = rims[0]
            target = warp.homologous(fit.xy, rim, band=25*scale, quantum=.4*scale)
            cost = edgefit.length(fit.xy-target)
            entry.update(target=target, gap=half/ss, full=rim, reason=None)
            if pane is not None:
                entry['exposed'] = check_occlusions(frame, ss, *pane, target)
            if np.quantile(cost, .95) > (50 if key=='full' else 35)*scale:
                entry.update(reason='outside correspondence range')
        yield entry


def make_mesh(items, scale):
    active = []
    rings = []
    for item in items:
        if item['reason']:
            continue
        a, b = item['fit'].xy, item['target']
        if not all(shapely.LinearRing(x).is_simple for x in [a,b]):
            item.update(reason='non-simple projection')
            continue
        curve = [shapely.LinearRing(x) for x in (a,b)]
        if active:
            # Narrow foreshortened strips may be unresolved. Omit those
            # constraints on both views, with no score at the gap. Retain
            # the measurements in the record for visual inspection.
            keep = np.ones(len(a), bool)
            for k,x in enumerate((a,b)):
                keep &= shapely.contains_xy(shapely.Polygon(rings[0][k]).buffer(-1.4*scale),*x.T)
                for previous in rings[1:]:
                    keep &= ~shapely.contains_xy(shapely.Polygon(previous[k]).buffer(1.3*scale),*x.T)
            if keep.mean()<.72 or keep.sum()<5:
                item.update(reason='overlapping constraints')
                continue
            if not keep.all():
                a, b = a[keep], b[keep]
                curve = [shapely.LinearRing(x) for x in (a,b)]
                item['exposed'] = item.get('exposed',True) & keep
            if not all(shapely.Polygon(rings[0][k]).contains(c) for k,c in enumerate(curve)):
                item.update(reason='part touches silhouette')
                continue
            if any(c.intersects(prev[k]) for k,c in enumerate(curve) for prev in rings):
                item.update(reason='intersecting parts')
                continue
        elif item is not items[0]:
            item.update(reason='missing parent silhouette')
            continue
        active.append((a,b))
        rings.append(curve)
    if not active:
        return None
    return warp.triangulate(active, size=26.*scale)


def describe(item, scale):
    f = item['fit']
    row = dict(name=item['name'], key=item['material'], source=f.xy, seed=f.seed, original=f.marked,
               station=f.station, measured=f.support, closed=bool(f.loop), reason=item['reason'])
    stable=True
    if 'repeat' in item:
        delta=item['repeat']
        stable=delta<=1.
        row.update(repeat=delta,repeats=item['repeats'],unstable=np.flatnonzero(~stable))
    if 'target' in item:
        game = item['target']
        row.update(game=game, bridge=item['gap'])
        if item['reason'] is None:
            # Signed normal gap on the measured nodes. Interior vertices,
            # short gap fills and unobserved regions have no score.
            n, _ = edgefit.tangent(f.xy, True)
            n = n[:, ::-1] * [1., -1.] * np.sign(warp.signed_area(f.xy))
            e = ((game - f.xy)*n).sum(axis=1)
            good = f.support & item.get('exposed', True) & stable
            row['eligible'] = good
            if good.any():
                row['normal'] = e
                row['median'] = np.median(abs(e[good])) / scale
                row['p95'] = np.quantile(abs(e[good]), .95) / scale
    return row


def record(items, tri, scale):
    result = dict(parts=[describe(row,scale) for row in items], scale=scale)
    if tri is not None:
        result.update(photo=tri.photo, game=tri.model, faces=tri.faces, valid=tri.valid,
                      jacobian=tri.jacobian, quality=tri.quality, fixed=tri.fixed)
    return result


def little(v):
    if isinstance(v,np.ndarray):
        return np.round(v, 4).tolist() if v.dtype.kind=='f' else v.tolist()
    if isinstance(v,np.generic):
        return v.item()
    raise TypeError(type(v).__name__)


def publish(out, key, result, photo, model):
    out.mkdir(parents=True, exist_ok=True)
    (out/(key+'.json')).write_text(json.dumps(result, default=little,separators=(',',':'),allow_nan=False))
    if photo is not None:
        cv2.imwrite(str(out/(key+'-source.png')), photo)
    cv2.imwrite(str(out/(key+'-model.png')), model)
    notes = []
    for p in result['parts']:
        notes.append(f"{p['name']} {sum(p['measured'])}/{len(p['source'])} "
                     + (p['reason'] or f"{p.get('median',-1):.1f}"))
    cells = 'no mesh'
    if 'valid' in result:
        cells = f"{sum(result['valid'])}/{len(result['valid'])} cells"
    print(key, cells, ' | '.join(notes),flush=True)


def registered(slot, folder, out, *, details=False):
    """Use the saved photo crop, scale and historic camera with the new GLB."""
    root = ROOT/'show'/'real'/str(slot)
    filename = root/'Reference'/'Photo.jpg'
    img = cv2.imread(str(filename))
    data = json.loads((ROOT/'media'/'road'/'Review'/f'{slot:02d}.json').read_text())
    spec = data['alignment']
    h, w = img.shape[:2]
    scale = w/1000.
    factor, x, y = spec['photo']
    raw = (np.asarray(data['contours']['photo'])*factor+[x,y])*(w/500.)
    traces = {'Body': ['full', np.vstack([raw, raw[0]])]}
    for name, (key, *points) in json.loads((HERE/'secondary.json').read_text())[str(slot)].items():
        traces[name] = key, np.asarray(points).reshape(-1,2)*scale
    cam = spec['camera'].copy()
    cam[4:] = (np.array(cam[4:])*(w/500.)).tolist()
    model_path = folder/f'{slot}.glb'
    mesh = list(glb(model_path,raised=slot==8))
    # road/match.py has its origin at 850 mm. Our raster uses 650 mm.
    # Keep the exact perspective denominator by shifting ALL vertices.
    for _, _, position, *_ in mesh:
        position[:,1] -= .20
    ss = 3 if w <= 1200 else 1
    frame, groups, mats = raster(mesh,cam,[0,0,w,h],ss)
    model = cv2.resize(shader(frame, mats, 17), (w,h), interpolation=cv2.INTER_AREA)
    panes = list(project_panes(mesh,cam,[0,0],frame,ss))
    items = list(pairs(traces,img,frame,groups,ss,scale,panes,spacing=5.5*scale,
                       radius=6.75*scale,cutoff=.016/max(1.,scale**.65),
                       step=max(.34,.25*scale),tolerance=.25*scale))
    tri = make_mesh(items,scale)
    result = record(items, tri, scale)
    result.update(car=slot, cam=cam, centre=850, size=[w,h], supersample=ss,
                  photoHash=sha256(filename.read_bytes()).hexdigest(),
                  glbHash=sha256(model_path.read_bytes()).hexdigest(),
                  credit=spec['credit'], ref=spec['ref'])
    publish(out,f'car{slot}',result,img,model)
    if details:
        from details import analyse_frame
        analyse_frame(out,f'car{slot}',result,img,frame,groups)


if __name__ == '__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('glbs',type=Path)
    ap.add_argument('output',type=Path)
    ap.add_argument('slots',type=int,nargs='*')
    opts=ap.parse_args()
    for slot in opts.slots or range(8,15):
        registered(slot,opts.glbs,opts.output)
