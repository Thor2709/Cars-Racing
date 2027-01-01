"""Recompute the cold-start, tyre-wear and automatic-driver summary from the archived raw measurements.
Run python tests/inspect12.py from the apex working directory or from Engineering.
The script does not require network access or change the input files.
"""
from pathlib import Path
import statistics as st, math, sys, json, hashlib
root = Path(__file__).resolve().parents[1]
docs = root / 'docs'
if not docs.is_dir():
    docs = root.parent / 'Reports'
def read(p):
    return json.loads(p.read_bytes())
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def series(sheet):
    assert sheet['laps']==3 and sheet['Hz']==120 and sheet['mixed']
    assert sorted(c['id']for c in sheet['cars'])==list(range(17))
    rows=sorted(sheet['cars'],key=lambda c:c['id'])
    for c in rows:
        assert len(c['finish'])==8 and c['allFinished'] and min(c['finish'])>0
        assert [a['lap']for a in c['perLap']]==[1,2,3]
        trace=c['series']
        assert trace[0][0]==0 and all(len(x)==16 and all(math.isfinite(z)for z in x)for x in trace)
        assert all(0<=b[0]-a[0]<=1.01 for a,b in zip(trace,trace[1:]))
        assert max(abs(x-sheet['air'])for x in trace[0][4:9])<0.1
    laps=[a for c in rows for a in c['perLap']]
    fields={'endTreadC':lambda v:st.mean(v['end'][4:8]),'endPressureKPa':lambda v:v['end'][9],
            'peakDiscC':lambda v:v['peakDisc'],'peakPadC':lambda v:v['peakPad'],
            'lowestBrakeFactor':lambda v:v['minimumFade'],'peakRollDeg':lambda v:v['peakRollDeg'],
            'peakPitchDeg':lambda v:v['peakPitchDeg'],'maxShoulderDeltaC':lambda v:v['peakShoulderDiff'],
            'wearPctEnd':lambda v:v['end'][12]}
    assert all(0.0<=v['minimumFade']<=1.000001 for v in laps)
    return dict(measuredCars=len(rows),finishers=sum(len(c['finish'])for c in rows),
        laps=len(laps),samples=sum(len(c['series'])for c in rows),
        lapMedians=[{k:round(st.median(f(c['perLap'][lap])for c in rows),4)for k,f in fields.items()}for lap in range(3)],
        largestDisc=max(v['peakDisc']for v in laps),smallestBrakeFactor=min(v['minimumFade']for v in laps),
        greatestRoll=max(v['peakRollDeg']for v in laps),greatestPitch=max(v['peakPitchDeg']for v in laps),
        energyClampJ=round(sum(v['clampJ']for v in laps),5),
        energyImbalanceJ=round(sum(v['unbalancedJ']for v in laps),5),
        brakeAndTyreInputJ=round(sum(v['workJ']for v in laps),4),
        aboveThresholdLockSec=round(sum(v['lockSeconds']for v in laps),3),
        worstWearPct=max(v['end'][12] for v in laps))
def inspect_grid(f):
    d=read(f)
    r=sorted(d['races'],key=lambda x:x['id'])
    assert len(r)==17 and [x['id']for x in r]==list(range(17))
    assert all(x['grid']==1 and len(x['times'])==8 for x in r)
    s=d['summary'].copy()
    for v in 'pairStarts railStarts outside passes envelopes overlap'.split():
        assert sum(x[v]for x in r)==s[v],v
    assert min(x['margin']for x in r)==s['edge']
    assert s['finished']==sum(t>0 for x in r for t in x['times'])
    s['racesWithExit']=sum(x['outside']>0 for x in r)
    s['racesWithContact']=sum(x['pairStarts']>0 or x['railStarts']>0 for x in r)
    s['medianTimeSec']=round(st.median(x['times'][0]for x in r),3)
    s['largestCornerExit']=max(0,-s['edge'])
    return dict(sha256=sha(f),engine=d['releaseSha256'],probe=d['probeSha256'],pace=d['level'],
                initialWear=d['startingWear'],summary=s)
def analyze():
    result={'stints':{},'grids':{},'paired':{}}
    for k in ('dry','wet'):
        f=docs/('Stint'+k.title()+'11.json')
        s=read(f)
        assert s['engine']==read(docs/'Site11.json')['engine'] and s['weather']==k
        result['stints'][k]=dict(sha256=sha(f),**series(s))
    for f in sorted((root/'lab'/'grids12').glob('q*-prep-*.json')):
        result['grids'][f.stem]=inspect_grid(f)
    for k in ('dry','wet'):
        old,new=[root/'lab'/'grids12'/('q%d-prep-%s-used.json'%(i,k))for i in [19,21]]
        if not (old.is_file()and new.is_file()):continue
        a,b=read(old),read(new)
        for key in 'wind level laps moisture temperature air preparation startingWear'.split():assert a[key]==b[key]
        diffs=[]
        for x,y in zip(a['races'],b['races']):
            assert x['id']==y['id'] and x['models']==y['models']
            diffs.append(round(y['times'][0]-x['times'][0],4))
        result['paired'][k]=dict(differences=diffs,medianDeltaSeconds=st.median(diffs),slower=sum(d>0 for d in diffs))
    return result
if __name__=='__main__':
    data=analyze()
    print(json.dumps(data,indent=2,allow_nan=False))
    if (docs/'Evidence12.json').exists():
        assert read(docs/'Evidence12.json')==data
        print('All archived summaries reproduced',file=sys.stderr)
