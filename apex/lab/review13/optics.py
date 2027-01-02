"""Focal length profiles, with separate lens axis and subject position.

Distances are in metres and f is in *image pixels*. A reference focal length
in mm needs an active sensor width and post-crop scale, often unavailable.
Vary f, solve for distance, pose and framing, and test withheld features.
All trials use a rigid vehicle, square pixels and a single projection.
"""
from dataclasses import dataclass
from pathlib import Path
from collections import defaultdict
from functools import cached_property
import json
import argparse
import numpy as np
from scipy.optimize import least_squares, minimize_scalar
from camera import project, world, HERE


def residuals(cam,xyz,centre,radial=0,width=1):
    uv=project(cam,xyz)
    if radial:
        q=uv-centre
        uv+=q*radial*np.sum(q*q,axis=1,keepdims=True)/(width/2)**2
    return uv


def huber(z):
    return z*np.sqrt(2/(np.sqrt(1+z*z)+1))


@dataclass
class Solution:
    f:float
    cam:np.ndarray
    err:np.ndarray
    cost:float

    def export(self):
        return dict(focalPx=round(self.f,3),camera=self.cam.round(7).tolist(),
                    cost=round(self.cost,4))


class Profile:
    def __init__(self,spec,held=(),shift=(0.,0.),radial=0.,prior_weight=1.):
        self.spec=spec
        self.seed=np.float64(spec['start'])
        self.names=list(spec['anchors'])
        self.width=spec['grid'][0]
        self.centre=np.asarray(spec.get('principal',np.array(spec['grid'])/2))+shift
        self.radial=radial
        a=list(spec['anchors'].values())
        self.xyz=world([row[:3]for row in a],spec['axis'])
        self.goal=np.float64([row[3:5] for row in a])
        self.sigma=np.float64([row[5:7] if len(row)==7 else row[5:]*2 for row in a])
        self.train=np.array([k not in held for k in self.names])
        self.good=np.isfinite(self.goal)&self.train[:,None]
        self.prior=np.float64(spec['prior'])[[0,1,2,-2,-1]]
        self.fixed=self.seed[[0,1,2,5,6]]
        self.prior_weight=prior_weight
        self.depth=float(spec.get('depth',0.))
        self.minimum=float(spec.get('minimum',max(2.8,np.linalg.norm(self.xyz,axis=1).max()+.35)))
        self.maximum=float(spec.get('maximum',180.))
        self.scale0=self.seed[4]*self.seed[3]/(self.seed[3]-self.depth)
        assert self.good.sum()>=6 and np.all(self.prior>0)

    def errors(self,c):
        return residuals(c,self.xyz,self.centre,self.radial,self.width)-self.goal

    def at(self,focal):
        # A log distance to a point near the annotated features keeps
        # the optimisation well conditioned over short and long lenses.
        if focal<=0:raise ValueError('Use a positive focal length')
        def decode(x):
            v=self.fixed+x[:5]*self.prior
            d=self.depth+np.exp(x[5])*focal/self.scale0
            return np.r_[v[:3],d,focal/d,v[3:],self.centre]
        def cost(x):
            z=(self.errors(decode(x))/self.sigma)[self.good]
            return np.r_[huber(z),x[:5]*self.prior_weight]
        lo=np.r_[np.full(5,-5.),np.log((self.minimum-self.depth)*self.scale0/focal)]
        hi=np.r_[np.full(5, 5.),np.log((self.maximum-self.depth)*self.scale0/focal)]
        ini=np.clip(np.zeros(6),lo,hi)
        opt=least_squares(cost,ini,bounds=(lo,hi),ftol=1.e-9,xtol=1.e-9,max_nfev=250)
        if not opt.success:raise RuntimeError(opt.message)
        cam=decode(opt.x)
        return Solution(focal,cam,self.errors(cam),2*opt.cost)

    def profile(self,rays=None):
        if rays is None:rays=self.spec.get('rays',(0.55,8.))
        def evaluate(x):return self.at(np.exp(x)*self.width)
        lo,hi=np.log(rays)
        optimum=minimize_scalar(lambda x:evaluate(x).cost,method='bounded',bounds=(lo,hi),
            options=dict(xatol=1.e-4))
        return evaluate(optimum.x)

    def scores(self,result):
        err=result.err
        masks=dict(fit=self.train,held=~self.train)
        return {k:round(float(np.sqrt(np.nanmean(err[ok]**2))),3)for k,ok in masks.items()if ok.any()}

    def sweep(self,samples=33):
        best=self.profile()
        low,high=self.spec.get('rays',(.55,8.))
        rows=[self.at(f*self.width) for f in np.geomspace(low,high,samples)]
        rows.append(best)
        return best,sorted(rows,key=lambda r:r.f)


def load():
    return json.loads((HERE/'optics.json').read_text())


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('key',nargs='?',default='14')
    parser.add_argument('--list',action='store_true')
    parser.add_argument('--all',action='store_true')
    args=parser.parse_args()
    spec=load()[args.key]
    held=spec.get('hold',[]) if not args.all else []
    fit=Profile(spec,held)
    best=fit.profile()
    print('Fit',best.export(),fit.scores(best))
    if args.list:
        for key,ok,err in zip(fit.names,fit.train,best.err):
            print('train'if ok else 'check',key,err.round(2))
    for f in spec['trials']:
        r=fit.at(f)
        print(round(f),round(r.cam[3],3),'m',round(r.cost,2),fit.scores(r),
              ' '.join(str(round(e[0],1))for e,b in zip(r.err,fit.train) if not b))


if __name__=='__main__':main()
