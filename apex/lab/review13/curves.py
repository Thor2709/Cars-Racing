"""Fit a small physical parameter vector to a set of closed photo marks.

Use only for complete, independently identified parts. The callbacks
return Nx3 arrays of body coordinates in millimetres, in curve order.
Every projection uses the same fixed camera as the mesh inspection.
"""
from dataclasses import dataclass
from pathlib import Path
import json

import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import cKDTree

from camera import project,world

PANELS=json.loads(Path(__file__).with_name('panels.json').read_text())


def uniform(line,count):
    xy=np.vstack([line,line[0]])
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(xy,axis=0),axis=1))]
    return np.column_stack([np.interp(np.arange(count)*s[-1]/count,s,v) for v in xy.T])


@dataclass
class Observation:
    view:str
    feature:str
    sigma:float
    def __post_init__(self):
        panel=PANELS[self.view]
        self.cam=panel['cam']
        path=np.float64(panel['trace'][self.feature][1:]).reshape(-1,2)
        if not np.allclose(path[0],path[-1]) or self.sigma<=0:
            raise ValueError(self.feature)
        self.points=uniform(path,192)
        self.tree=cKDTree(self.points)
    def errors(self,xyz,axis):
        xy=uniform(project(self.cam,world(xyz,axis)),192)
        return np.r_[self.tree.query(xy)[0],cKDTree(xy).query(self.points)[0]]


def fit(curves,axis,seed,prior,limits,iterations=72):
    """Each item is (Observation, function). Equal weight per view,
    independent of how many points happened to be traced on the rim."""
    seed,prior=np.float64(seed),np.float64(prior)
    def residual(values):
        data=[obs.errors(fn(values),axis)/obs.sigma for obs,fn in curves]
        return np.r_[np.concatenate(data)/np.sqrt(384), (values-seed)/prior]
    sol=least_squares(residual,seed,x_scale=prior,max_nfev=iterations,bounds=limits)
    if not sol.success:raise ValueError(sol.message)
    return sol.x
