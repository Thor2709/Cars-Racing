"""Feature markup on original pixel grids. No generated model positions are inputs.

Each text file starts with the width and height of the reference grid.
't Name | x y x y ...' is visible tyre edge, 'tc' closes a perimeter.
'@w Name | cx cy rx ry [rotation in degrees]' records a fitted ellipse.
Slashes separate repeated instances. An ellipse counts as one five-parameter
observation, however many samples are needed to draw or search along it.
"""
from dataclasses import dataclass
from pathlib import Path
import numpy as np
import math
from collections import Counter

FOLDER=Path(__file__).with_name('features')
CODES={
    's':'Silhouette', 'p':'Panel edge', 'g':'Glass', 't':'Tyre', 'w':'Wheel',
    'l':'Lens', 'z':'Lamp interior', 'b':'Opening', 'h':'Hardware',
    'm':'Brightwork', 'r':'Rubber', 'd':'Panel joint', 'f':'Surface transition',
    'a':'Badge or graphic', 'i':'Interior', 'x':'Variant or excluded'
}


@dataclass
class Feature:
    name:str
    kind:str
    points:np.ndarray
    ellipse:tuple|None=None

    @property
    def closed(self):
        return np.allclose(self.points[0],self.points[-1],atol=1.e-6,rtol=0)

    @property
    def marks(self):
        if self.ellipse:return 0
        return len(self.points)-int(self.closed)


def read(file):
    path=Path(file)
    if not path.is_file():
        path=FOLDER/(str(file)+'.txt')
    head,*lines=path.read_text().splitlines()
    size=np.array(head.split(),int)
    assert size.shape==(2,)
    curves=[]
    seen=set()
    for number,line in enumerate(lines,2):
        if not line.strip() or line.lstrip().startswith('#'):continue
        label=path.name+' line '+str(number)
        header,detail=line.split('|')
        token,title=header.strip().split(maxsplit=1)
        oval=token.startswith('@')
        closed=token.endswith('c')
        tag=token.removeprefix('@').removesuffix('c')
        if tag not in CODES or (oval and closed):raise ValueError(label+' unknown tag '+token)
        pieces=detail.split('/')
        for j,coords in enumerate(pieces):
            name=title.strip()+(' '+str(j+1) if len(pieces)>1 else '')
            if name in seen:raise ValueError(label+' duplicate name '+name)
            seen.add(name)
            v=np.array(coords.split(),float)
            ellipse=None
            if oval:
                cx,cy,rx,ry,*angle=v
                assert len(angle)<=1 and min(rx,ry)>0,label
                a=math.radians(angle[0] if angle else 0)
                # Trace the four extrema and enough extra points that the
                # plotting polygon follows the round part to 0.2 pixels.
                n=max(12,4*math.ceil(math.pi/4/math.acos(1-min(.4,.19/max(rx,ry)))))
                t=np.arange(n+1)*math.tau/n
                pts=np.stack([rx*np.cos(t),ry*np.sin(t)],1)@np.array(
                    [[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]])+[cx,cy]
                pts[-1]=pts[0]
                ellipse=tuple(v)
            else:
                if len(v)%2:raise ValueError(label+' unpaired ordinate')
                pts=v.reshape(-1,2)
                if closed and not np.array_equal(pts[0],pts[-1]):pts=np.vstack([pts,pts[0]])
            if (len(pts)<2 or not np.isfinite(pts).all() or (pts<-.05).any() or
                 (pts>size+.05).any() or (np.linalg.norm(np.diff(pts,axis=0),axis=1)<1.e-5).any()):
                raise ValueError(label+' invalid grid location or repeated point in '+name)
            curves.append(Feature(name,tag,pts,ellipse))
    return tuple(size),curves


if __name__=='__main__':
    counts=Counter()
    for f in sorted(FOLDER.glob('*.txt')):
        size,paths=read(f)
        stats=dict(paths=len(paths),closed=sum(p.closed for p in paths),marks=sum(p.marks for p in paths),
                   ellipses=sum(bool(p.ellipse) for p in paths),excluded=sum(p.kind=='x' for p in paths))
        counts.update(stats)
        print(f.stem,tuple(int(i)for i in size),stats)
    print(dict(counts))
