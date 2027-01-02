"""Build a draft, trace it against locked cameras and show regressions.

Examples from apex/
  python lab/review13/inspect_car.py 10 /tmp/db/base --source build/models
  python lab/review13/inspect_car.py 10 /tmp/db/v1 --before /tmp/db/base --sweep
  python lab/review13/inspect_car.py 10 /tmp/db/v2 --before /tmp/db/v1 --studio

Outputs are isolated per slot and per pass. No changes to shipping assets.
"""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
from time import perf_counter

from trace import HERE, ROOT, compare, glb

SCRIPTS={8:'type951_tail',10:'db5',11:'v540',12:'vh43',13:'am6',14:'bmw06',15:'estate_p2',16:'estate_vf'}


def generate(slot,folder,detail,rays,*,preview=False):
    path=folder/f'{slot}.glb'
    if slot==14:
        args=['-c','import bmw06,sys; bmw06.build(sys.argv[1],int(sys.argv[2]),True)',folder,str(detail)]
    elif slot in (15,16):
        args=[SCRIPTS[slot]+'.py','--out',path]+(['--master'] if detail==2 else [])
    else:
        args=[SCRIPTS[slot]+'.py',path,str(detail)]
    env={**os.environ,'RAYS':str(rays),'APEX_SHAPE_OUTPUT':''}
    if preview:
        if path.resolve().is_relative_to(ROOT/'road') or path.resolve().is_relative_to(ROOT/'build'):
            raise ValueError('Use a separate scratch output for shape inspection')
        env['APEX_SHAPE_OUTPUT']=str(path.resolve())
    subprocess.run([sys.executable,*args],cwd=ROOT/'road',check=True,env=env)


def changes(before,after):
    """Flag losses in one view even when a different view improves."""
    for view,parts in after.items():
        for part,(mean,high,dx,dy) in parts.items():
            init=before[view][part]
            dm,dp=mean-init[0],high-init[1]
            if dm>.75 or dp>2.0 or dm<-.75 or dp<-2.0:
                yield ('check' if dm>.75 or dp>2 else 'better',
                       f'{view} {part}: {init[0]:.2f} -> {mean:.2f}, p95 {init[1]:.2f} -> {high:.2f}, bias {dx:+.2f},{dy:+.2f}')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('slot',type=int,choices=SCRIPTS)
    p.add_argument('folder',type=Path)
    p.add_argument('--before',type=Path,help='directory containing an earlier report')
    p.add_argument('--source',type=Path,help='inspect existing uncompressed GLB instead of building')
    p.add_argument('--sweep',action='store_true')
    p.add_argument('--studio',action='store_true')
    p.add_argument('--shape',action='store_true',help='Exact geometry, omit the lighting bake and decal images in a scratch draft')
    p.add_argument('--master',action='store_true')
    p.add_argument('--rays',type=int,default=3)
    p.add_argument('--ss',type=int,default=2,choices=(1,2,3,4))
    a=p.parse_args()
    if a.shape and (a.source or a.studio):
        p.error('Use --shape for a fresh geometry pass. Use a complete model for --studio.')
    folder=a.folder.resolve()
    folder.mkdir(exist_ok=True,parents=True)
    slot=a.slot
    pics=json.loads((HERE/'panels.json').read_text())
    views={k:v for k,v in pics.items() if v['id']==slot}
    key=sha256(json.dumps([views,a.ss],sort_keys=True).encode()).hexdigest()
    job=folder/f'{slot}-review.json'
    old=None
    if a.before:
        src=a.before.resolve()/job.name
        if src==job:p.error('Keep each pass in a separate directory')
        old=json.loads(src.read_text())
        if old['projection']!=key:p.error('Cameras, marks or sampling changed. Re-run the baseline.')
    start=perf_counter()
    if a.source is None:
        if a.rays<1:p.error('Expected positive ray count')
        generate(slot,folder,2 if a.master else 1,a.rays,preview=a.shape)
    path=(a.source or folder).resolve()/f'{slot}.glb'
    built=perf_counter()
    model=list(glb(path))
    results={}
    closed={}
    for name,spec in views.items():
        closed[name]={}
        results[name]=compare(model,spec,folder/name,a.ss,closed=closed[name])
        if not old:print(name,' '.join(f'{k}={v[0]}' for k,v in results[name].items()),flush=True)
    measured=perf_counter()
    if old:
        for state,note in sorted(changes(old['parts'],results)):
            print(state,note,flush=True)
    if a.sweep:
        for name,yaw,pitch,angle in [('front',43,9,-20),('tail',129,9,32),('other',-143,8,-65),
                                      ('side',-89,4,5),('above',-90,90,45),('end',180,3,12),('nose',0,3,-11)]:
            spec=dict(box=[0,0,900,446],cam=[yaw,pitch,0,12.,155 if slot in (11,14,15,16) else 169.,450.,220.],trace={})
            compare(model,spec,folder/f'{slot}-{name}',min(2,a.ss),angle)
    if a.studio:
        subprocess.run(['node',HERE/'studio.cjs',path.parent,folder/'studio',str(slot)],cwd=ROOT,check=True)
    end=perf_counter()
    times=dict(build=round(built-start,2),trace=round(measured-built,2),extra=round(end-measured,2))
    report=dict(slot=slot,projection=key,glb=sha256(path.read_bytes()).hexdigest(),seconds=times,
                parts=results,isolated=closed)
    job.write_text(json.dumps(report,indent=1)+'\n')
    print('seconds',times)

if __name__=='__main__':
    main()
