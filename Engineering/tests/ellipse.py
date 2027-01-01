"""Audit the joint force demand in the centred MF reference slices.
The orthogonal projection onto the exact release force ellipse gives
a lower bound on component RMSE for any law that respects the same limits.
The tilt and shifts in the underlying tyre are outside this exercise.
"""
import math,json,sys,csv
from pathlib import Path as P
from family import tyre_file
from rig import reference,coeff,rmse

def projection(x,y,rx,ry):
    if math.hypot(x/rx,y/ry)<=1:return x,y
    def point(t):return x*rx*rx/(t+rx*rx),y*ry*ry/(t+ry*ry)
    # Minimise distance to the demand by a scalar Lagrange multiplier.
    l,h=0.,1.
    def constraint(t):
        a,b=point(t)
        return math.hypot(a/rx,b/ry)
    while constraint(h)>1:h*=2
    for i in range(55):
        t=(l+h)*.5
        if constraint(t)>1:l=t
        else:h=t
    return point(h)

def check(ref,src,dest):
    data=list(csv.DictReader(src.open()))
    cases={1:'gT0',3:'caseT1',4:'caseT0'}
    results={}
    for family,model in cases.items():
        params=coeff(ref/'gPac.data',ref/'gT0.data')[1]if family==1 else tyre_file(ref/(model+'.data'))
        grouped={}
        for row in data:
            if int(row['section'])!=family or float(row['press'])!=1:continue
            n=float(row['load']);k=float(row['slipratio']);degrees=float(row['slipangle'])
            if k==0 or degrees==0:continue
            a=math.radians(degrees)
            r=reference(params,int(family==1),n,k,a)
            if family>1:
                for c,x,y in [('X',k,a),('Y',a,k)]:
                    df=n/(params['FNOMIN']*params['LFZO'])-1
                    z=params['RB'+c+'1']*math.cos(math.atan(params['RB'+c+'2']*x))*y
                    e=params['RE'+c+'1']+df*params['RE'+c+'2']
                    f=math.cos(params['RC'+c+'1']*math.atan(z-e*(z-math.atan(z))))
                    r['f'+c.lower()]*=f
            x,y,rx,ry=(float(row[q])/n for q in ['X','Y','Xcap','Ycap'])
            a,b=r['fx']/n,r['fy']/n
            clipped=projection(a,b,rx,ry)
            for run,use in [('all',True),('below 10 degrees and 20 percent',degrees<10 and k<0.2),
                             ('high slip',k>=.35 or degrees>=13),('turn-in',degrees<=5 and k<=.10)]:
                if not use:continue
                q=grouped.setdefault(run,dict(errors=[],best=[],x=[],y=[],ref=[],game=[]))
                q['errors'].extend([a-x,b-y]);q['best'].extend([a-clipped[0],b-clipped[1]])
                q['x'].append(a-x);q['y'].append(b-y)
                q['ref'].append(math.hypot(a/rx,b/ry));q['game'].append(math.hypot(x/rx,y/ry))
        summary={}
        for run,q in grouped.items():
            rms,upper=rmse(q['errors']),rmse(q['best'])
            assert rms+1.e-7>=upper and max(q['game'])<1.00001
            summary[run]={k:round(v,6)for k,v in dict(points=len(q['ref']),error=rms,bound=upper,
                 xError=rmse(q['x']),yError=rmse(q['y']),MSEfraction=(upper/rms)**2,
                 outside=sum(a>1.0001 for a in q['ref']),maxReference=max(q['ref']),maxGame=max(q['game'])).items()}
        results[model]=summary
        print(model,summary['all'],flush=True)
    dest.write_text(json.dumps(results,indent=1)+'\n')
if __name__=='__main__':check(*map(P,sys.argv[1:]))
