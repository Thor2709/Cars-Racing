"""Freeze pose from wheels and outline. Compare unseen clear headlamp apertures.
Run from road/ once the paired 04/05 GLBs and pg*-lenses.json are ready.
Also repeat the fit at two horizontal fields of view. Do not select a
camera using the lamp residuals. Observations are pixels at width 800.
"""
from pathlib import Path
import json
import numpy as np
from newview import root,decode,batches,project,Shape,measured_camera
# [left,top,right,bottom], in left-to-right image order. Specular bloom
# around the 944 illuminated buckets obscures the exact edge of the glass.
lenses={
  'p44rose-042.jpg': [[105,320,124,355],[234,320,266,362]],
  'le89-001.jpg': [[158,253,193,295],[373,271,418,318]],
  'le89-009.jpg': [[152,252,183,296],[367,280,408,330]],
  'pr89r-003.jpg': [[424,273,458,313],[605,257,632,294]]}
def read(p):return json.loads((root/p).read_text())
def lamps(slot,stage):
 d,a=decode(root/stage/f'{slot}.glb');out=[]
 for name,m,v,n,f in batches(d,a):
  if m!='Clear':continue
  if slot==8 and not name.startswith('Pod'):continue
  # 930 fog/reversing lamps and 944 secondary optics have clear material too.
  mask=(v[:,2]<-1550)&(v[:,1]>515)&(np.abs(v[:,0])>350)
  if mask.any():out.append(v[mask])
 xyz=np.vstack(out)
 assert xyz.shape[0]>=400 and np.max(abs(xyz[:,0]))<750
 return [xyz[xyz[:,0]*s>0]*[-.001,.001,-.001]for s in (-1,1)]
def box(pts,c):
 p=project(pts,c)
 return np.r_[p.min(0),p.max(0)]
def score(parts,c,target):
 boxes=sorted([box(p,c)for p in parts],key=lambda x:x[0])
 d=boxes-np.asarray(target)
 return dict(modelBoxesPx=np.round(boxes,3).tolist(),
     centerDeltaPx=np.round((d[:,0:2]+d[:,2:4])*.5,3).tolist(),
     widthHeightDeltaPx=np.round(d[:,2:4]-d[:,0:2],3).tolist())
def run():
 stages={'before':'../dev/coach04/output','after':'output'}
 out=dict(method='Original clear covers only. Boxes exclude bezels, rims, shadows, projectors and auxiliary lights. Hand readings in the 800-wide frame. Deltas are model minus photo, right and down positive. Width and height ignore foreshortening of the cutline by an adjoining panel. +/- 5% focal length is a sensitivity test and not a confidence interval.',views=[])
 for i in [8,9]:
  parts={k:lamps(i,v)for k,v in stages.items()}
  shapes=[Shape(i,v)for v in stages.values()]
  for tag in ['pgd','pgg','pgh','pgi']:
   obs=next(q for q in read(tag+'.json')if q['slot']==i)
   ref=obs['ref']
   if ref not in lenses:continue
   fixed=read(tag+'-lenses.json')[str(i)]
   assert fixed['ref']==ref
   row=dict(slot=i,photo=ref,study=tag,marks=lenses[ref],sweep=[])
   for factor in [.95,1.,1.05]:
    optics=dict(obs['optics'],crop=obs['optics']['crop']*factor)
    lens=measured_camera(dict(obs,optics=optics),shapes)if factor!=1. else fixed
    c=np.array(lens['camera'])
    item=dict(focalFactor=factor,camera=c.tolist(),hubError=lens['hubErrorPx'])
    for phase,p in parts.items():item[phase]=score(p,c,lenses[ref])
    row['sweep'].append(item)
   print(ref,row['sweep'][1]['after'],flush=True)
   out['views'].append(row)
 assert len(out['views'])==len(lenses)
 (root.parent/'docs/PorscheLamps.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':run()
