"""Recheck the 21 G11 views. Run from road/ after newview.py.
Both models share each trial. Widths are the original 800 px working frame.
No EXIF focal length supplied. Apertures are never used in a camera fit.
"""
from vantage_cameras import clipping,read
from newview import Shape,root,project,eye_height,check,end_camera
from axle_lens import calibrate_wheels
import numpy as np,json,copy
from pathlib import Path
import cv2
cv2.setNumThreads(1)
def main():
 stages=['../dev/coach04/output','output']
 shapes=[Shape(14,q)for q in stages]
 out=dict(slot=14,note='Nominal joint pose plus exact wheel rays with the focal length at 80%, 100% and 120%. Ends use a 3 by 3 grid of equivalent lenses and plausible standing or low camera heights. Areas from a normal filter may contain small outliers. See BMWOpenings for the connected surfaces.',views=[])
 for letter in 'abcdefghijklmnopqrstu':
  tag='bm'+letter
  ob,=read(tag+'.json')
  lens=read(tag+'-lenses.json')['14']
  assert lens['ref']==ob['ref']
  row=dict(study=tag,photo=ob['ref'],end=ob.get('end','side'),trials=[])
  out['views'].append(row)
  path=root.parent/'dev/road05'/tag/'14'
  variation=[(1.,0.,True)]
  variation+= [(f,h,False) for f in [.8,1.,1.2]for h in ([-.20,0.,.20] if 'end'in ob else [0.])if 'end'not in ob or f!=1. or h!=0.]
  for scale,offset,primary in variation:
   trial=copy.deepcopy(ob)
   trial['optics']['focalMm']*=scale
   if 'end'in ob:trial['heightPriorM']+=offset
   if primary:L=lens
   elif 'end'in ob:L=end_camera(trial,shapes)
   else:
    try:L=calibrate_wheels(trial,shapes)
    except (ValueError,AssertionError) as e:
     row.setdefault('rejected',[]).append(dict(scale=scale,reason=str(e)))
     continue
   cam=L['camera']
   assert eye_height(cam)>.04
   rec=dict(camera=cam,scale=scale,offsetM=offset,primary=primary,eyeHeightM=round(float(eye_height(cam)),5),hubErrorPx=L['hubErrorPx'])
   row['trials'].append(rec)
   for sh,stage,label in zip(shapes,stages,['before','after']):
    # Keep a single scratch mask for all alternative camera fits.
    data=read(path/(label+'.json')) if primary else check(sh,stage,L,ob,path/('trial-'+label))
    depth=clipping(sh.p,cam)
    assert not depth['nowClippedVertices']
    target='screen' if 'end'in ob else 'glass'
    rec[label]=dict(outline=data['overlap'],meanPx=data['meanPx'],p95Px=data['p95Px'],glass=data[target+'IoU'],area=data[target+'Area'],bounds=data[target+'LTRB'],depth=depth)
  print(tag,len(row['trials']),[v['after']['glass']for v in row['trials']],flush=True)
  # A running partial file is confined to dev.
  (root.parent/'dev/technical/bm-cam.json').write_text(json.dumps(out))
 (root.parent/'docs/BMWCameras.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':main()
