"""Profile focal length and framing independently for each view.
The retained interval is a sensitivity exercise, not a confidence interval.
"""
import argparse
import json
import numpy as np
from camera import HERE,project
from optics import Profile,load
from pathlib import Path


def group(key):
    k=key.lower()
    if any(s in k for s in ('mirror','stalk','opposite','cap')):return 'mirrors'
    if any(s in k for s in ('hub','contact','tyre')):return 'running gear'
    if any(s in k for s in ('roof','rail','window','pillar','screen','glass','shoulder','sill','scuttle')):return 'cabin'
    if any(s in k for s in ('lamp','light','pilot','signal','stop','fog','dipped','drl','aux')):return 'lamps'
    return 'body'


def profile(spec,hold=(),samples=27):
    fit=Profile(spec,hold)
    w=fit.width
    best,rows=fit.sweep(samples)
    choice=[p for p in rows if p.cost<=best.cost+4.]
    # Keep related parts together. Near and far mirrors can otherwise
    # predict one another under the symmetry prior and hide a bad fit.
    withholds={}
    for family in sorted(set(map(group,fit.names))):
        names=[k for k in fit.names if group(k)==family and k not in hold]
        held=[*hold,*names]
        if not names or len(fit.names)-len(held)<5:continue
        leave=Profile(spec,held)
        alt=leave.profile()
        idx=[fit.names.index(k)for k in names]
        withholds[family]=dict(focalPx=round(float(alt.f),2),
            omitted=names,heldRMS=round(float(np.sqrt(np.nanmean(alt.err[idx]**2))),3))
    # Fix lens centre before varying the angle and body datum. These trials
    # do not train a radial lens on arbitrary body errors.
    shifts=[(.05*w,0),(-.05*w,0),(0,.05*w),(0,-.05*w)]
    other=[]
    for delta,k in [(q,0) for q in shifts]+[((0.,0.),n) for n in (-.025,.025)]:
        test=Profile(spec,hold,delta,k)
        a=test.profile()
        other.append(dict(shift=delta,edgeRadial=k,focalPx=round(float(a.f),3),projected=a.err))
    err=np.stack([r.err-best.err for r in choice]+[r['projected']-best.err for r in other])
    delta=np.max(np.linalg.norm(np.nan_to_num(err),axis=2),axis=0)
    for item in other:del item['projected']
    return dict(optimum=best.export(),rms=fit.scores(best),held=hold,
        intervalPx=[round(float(r.f),2)for r in (choice[0],choice[-1])],
        limited=[choice[i]is rows[i]for i in (0,-1)],sensitivity=dict(zip(fit.names,delta.round(2))),
        withheld=withholds,alternates=other,sweep=[p.export() for p in rows])


def panel_specs():
    old=json.loads((HERE/'poses.json').read_text())
    panels=json.loads((HERE/'panels.json').read_text())
    for key,src in old.items():
        row=panels[key]
        c=row['cam']
        if not c[3]:continue
        # The image region is a crop from the comparison. Report in
        # comparison pixels. Do not use this crop to infer a physical FOV.
        w,h=row['box'][2:]
        f0=c[3]*c[4]
        lo,hi=.4*f0/w,2.5*f0/w
        spec=dict(src,start=c,principal=c[5:7],grid=[w,h],rays=[lo,hi],
                  depth=0.,minimum=max(2.9,c[3]*.3),maximum=max(75,c[3]*3.))
        yield key,spec


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    p.add_argument('--only',nargs='+')
    p.add_argument('--samples',type=int,default=27)
    args=p.parse_args()
    reports={}
    sources=load()
    cases=[('photo'+k,v) for k,v in sources.items()]
    cases.extend(('photo'+k+'-review',dict(v,hold=v['reviewHold'])) for k,v in sources.items() if 'reviewHold' in v)
    for key,spec in [*panel_specs(),*cases]:
        if args.only and key not in args.only:continue
        q=profile(spec,spec.get('hold',[]),args.samples)
        cur=reports[key]=dict(q,initial=spec['start'])
        print(key,round(cur['optimum']['focalPx']),cur['intervalPx'],max(cur['sensitivity'].values()),flush=True)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(reports,indent=1,allow_nan=False)+'\n')


if __name__=='__main__':main()
