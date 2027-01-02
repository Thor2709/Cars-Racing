"""Check the same dense, closed Holden outline with the Python and Rust solvers."""
import argparse
import json
import time
from pathlib import Path
from statistics import median
import cv2
import numpy as np
import edgefit
import native13
import warp

def bench(root,loops=5):
    data=json.loads((root/'view14.json').read_text())
    body=next(p for p in data['parts'] if p['closed'] and 'game' in p)
    a,b=map(np.asarray,[body['source'],body['game']])
    field=edgefit.image_field(cv2.imread(str(root/'view14-source.png')))
    results={}
    native=native13.NATIVE
    assert native
    orig=edgefit._chain
    saved=[]
    def capture(*args):
        saved.append(args)
        return orig(*args)
    edgefit._chain=capture
    try:edgefit.follow(field,np.asarray(body['seed'])[body['original']],**data['config'])
    finally:edgefit._chain=orig
    for key,call in [('path',lambda:orig(*saved[0])),('rim',lambda:warp.homologous(a,b))]:
        trial=[]
        def timed(use):
            native13.NATIVE=use
            start=time.process_time()
            value=call()
            return time.process_time()-start,value
        try:
            for _ in range(loops+1):
                t,x=timed(None)
                s,y=timed(native)
                np.testing.assert_array_equal(x,y)
                trial.append((t,s))
        finally:native13.NATIVE=native
        slow,fast=[1000.*median(v) for v in zip(*trial[1:])]
        results[key]=dict(samples=len(x),controlMs=slow,nativeMs=fast,speedup=slow/fast)
    print(json.dumps(results,indent=1))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder',type=Path)
    parser.add_argument('--trials',type=int,default=5)
    opts=parser.parse_args()
    bench(opts.folder,opts.trials)
