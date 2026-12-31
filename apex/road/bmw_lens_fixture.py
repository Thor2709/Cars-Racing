"""Run from the road directory. Convert the fixed aperture cameras to
the common WebGL fixture. Used by tests/film-stage.cjs g11 14.
"""
from bmw_lens_detail import crop,root,json,targets
import numpy as np
out=root.parent/'dev/film06/g11'
out.mkdir(parents=True,exist_ok=True)
def get(s):return json.loads((root/(s+'-lenses.json')).read_text())['14']['camera']
shots={k:dict(camera=crop(get(s),x,y,w),study=s) for s,k,x,y,w in targets}
for s,k in [('bmc','front'),('bmk','aft'),('bmr','side'),('bmu','boot'),('bml','bow')]:
 obs,=json.loads((root/(s+'.json')).read_text())
 p=np.array(obs['perimeter'])
 x,y=(p.max(0)+p.min(0))*.5
 w=max(np.ptp(p,axis=0)*[1.,5/3])/.906
 shots[k]=dict(camera=crop(get(s),x,y,w),study=s)
(out/'views.json').write_text(json.dumps(shots,indent=1)+'\n')
