"""Check normal probes against known curves and repeat a real trace at two densities.

No generated observations enter the review. The three test images are in
memory only. Numbers are at native scale unless explicitly normalised.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.special import ndtr
import edgefit as e


def arc_case(angle, rise, offset, *, obstruction=None, noise=0., rng=None):
    # x follows a straight chord. True edge position is a smooth bowed curve.
    v = np.array([np.cos(angle),np.sin(angle)])
    n = np.array([-v[1],v[0]])
    length=153.
    origin=np.array([117.3,120.2])+offset-length*.5*v
    ends=np.stack([origin,origin+v*length])
    def truth(u):
        return rise*np.sin(np.pi*u)*(1.+.12*np.sin(2*np.pi*u))
    grid=np.mgrid[:240,:240][::-1].transpose(1,2,0)+.5-origin
    t,h=grid@v/length,grid@n
    y=truth(t)
    image=39.+155.*ndtr((h-y)/.71)
    if obstruction=='bar':
        image[(t>.34)&(t<.61)]=112.
    if obstruction=='glare':
        # Short, intense colour-neutral highlight on the bright side.
        image+=60*np.exp(-.5*((h-y-4.2)/.75)**2-((t-.43)/.26)**6)
    if rng is not None:
        image+=rng.normal(0.,noise,image.shape)
    field=e.image_field(image.round().clip(0,255).astype('uint8'))
    def measure(points):
        q=points-origin
        u=q@v/length
        probe=np.linspace(.003,.997,257)
        return abs(np.interp(probe,u,q@n)-truth(probe))
    return field,ends,measure


def simulate():
    rng=np.random.default_rng(13881)
    trials=[]
    for i in range(36):
        args=(rng.uniform(-np.pi,np.pi),rng.choice([-1,1])*rng.uniform(1.5,4.25),rng.uniform(-17.,17.,2))
        field,ends,error=arc_case(*args,noise=2.2,rng=rng,obstruction='glare' if i%2 else None)
        rows=[error(ends)]
        for factor in (4,8):
            fit=e.follow(field,ends,factor=factor,spacing=1.e3,radius=6.)
            rows.extend([error(fit.seed),error(fit.xy)])
        trials.append(rows)
    data=np.array(trials)
    return {key:dict(median=float(np.median(a)),p95=float(np.quantile(a,.95)),maximum=float(a.max()))
            for key,a in zip(('chord','dense4','fit4','dense8','fit8'),data.transpose(1,0,2))}


def common_observations(one,two):
    """Match repeated measures at identical stations on a single input path.

    Interpolate the fine trace only on supported spans. A second spacing
    experiment measures sensitivity, never absolute correctness.
    """
    p=np.array(one['station'])
    q=np.array(two['station'])
    assert one['closed']==two['closed']
    assert len(one['original'])==len(two['original'])
    xy=np.array(two['source'])
    good=np.array(two['measured'])
    if one['closed']:
        q=np.r_[q,len(two['original'])]
        xy=np.vstack([xy,xy[0]])
        good=np.r_[good,good[0]]
    j=np.searchsorted(q,p)
    k=np.maximum(0,j-1)
    keep=np.array(one['measured']) & good[j] & ((p==q[j])|good[k])
    value=np.stack([np.interp(p,q,a) for a in xy.T],axis=1)
    return e.length(value-np.array(one['source']))[keep]


def compare(coarse,fine):
    a,b=[json.loads(f.read_text())for f in (coarse,fine)]
    assert a['photoHash']==b['photoHash'] and a['cam']==b['cam'] and a['crop']==b['crop']
    assert [r['name']for r in a['parts']]==[r['name']for r in b['parts']]
    d=np.concatenate([common_observations(r,s) for r,s in zip(a['parts'],b['parts'])])
    return dict(samples=[sum(len(p['source']) for p in v['parts'])for v in (a,b)],
                comparable=len(d),median=float(np.median(d)),p95=float(np.quantile(d,.95)),
                overOne=int((d>1).sum()))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('tests',type=Path,nargs='*',help='pairs of repeated measurement JSON files')
    files=p.parse_args().tests
    if len(files)%2:p.error('Expected pairs of inputs')
    stats={'synthetic':simulate()}
    for low,high in zip(files[::2],files[1::2]):
        stats[low.stem]=compare(low,high)
    print(json.dumps(stats,indent=2,allow_nan=False))
