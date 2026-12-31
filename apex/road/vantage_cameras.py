"""Project matched 04/05 meshes against the 2005 and current cars.
Alternate optical model, nominal EXIF, prop placement from wheel centres.
Also inspect old and revised clipping planes for every short camera in
the road-car comparisons. Run from road/ after rendering vt[a-k].
"""
import numpy as np, json, cv2
from pathlib import Path
from newview import Shape,root,project,eye_height,check
from axle_lens import calibrate_wheels
def read(p):return json.loads(Path(p).read_text())
def clipping(points,cam):
 # Coordinates at the pupil are positive in front. Roll and translation
 # along image axes do not affect the magnitude of this depth.
 a,b=np.deg2rad(cam[:2])
 z=(points[:,2]*np.cos(a)-points[:,0]*np.sin(a))*np.cos(b)+(points[:,1]-.85)*np.sin(b)
 front=cam[3]-float(z.max())
 old=5./1.95;near=np.clip(1.4*(cam[3]-3.),.1,5.)/1.95
 return dict(minimumM=round(front,5),oldNearM=round(old,5),nearM=round(float(near),5),oldClippedVertices=int(np.sum(cam[3]-z<old)),nowClippedVertices=int(np.sum(cam[3]-z<near)))
def main():
 stages=['../dev/coach04/output','output']
 dest=root.parent/'dev/road05'
 out=dict(note='The first study is the primary. The second constrains both centre caps exactly. Both use the same optics, trace and lighting. A fitted centre is not evidence of accuracy. The exact pose can change the implied camera height or the silhouette score. Camera uncertainty affects both results.',views=[],clip=[])
 short={}
 for p in root.glob('*-lenses.json'):
  lenses=read(p)
  if not isinstance(lenses,dict):continue
  for k,lens in lenses.items():
   if not isinstance(lens,dict)or 'camera'not in lens or not k.isdigit():continue
   cam=lens['camera']
   if cam[3]<5.62:short.setdefault(int(k),[]).append((p.stem[:-7],lens))
 for i in sorted({12,13,*short}):
  if not 8<=i<=14:continue
  shapes=[Shape(i,q) for q in stages]
  for tag,lens in sorted(short.get(i,[])):
   c=lens['camera']
   row=dict(study=tag,slot=i,photo=lens['ref'],camera=c,tests=[clipping(sh.p,c)for sh in shapes])
   assert not any(test['nowClippedVertices']for test in row['tests'])
   out['clip'].append(row)
   print('depth',i,tag,[(r['minimumM'],r['oldClippedVertices'])for r in row['tests']],flush=True)
  if i not in (12,13):continue
  for letter in 'abcdefghijklmn':
   tag='vt'+letter
   ob=next(row for row in read(tag+'.json') if row['slot']==i)
   lens=read(tag+'-lenses.json')[str(i)]
   assert lens['ref']==ob['ref']
   row=dict(slot=i,study=tag,photo=ob['ref'])
   out['views'].append(row)
   for kind in ['primary','anchored'] if ob['hubs'] else ['primary']:
    L=lens if kind=='primary' else calibrate_wheels(ob,shapes)
    c=L['camera']
    assert eye_height(c)>.04
    rec=dict(camera=c,eyeHeightM=round(float(eye_height(c)),5),hubErrorPx=L['hubErrorPx'],centres=shapes[0].centres(ob['yaw']).tolist() if ob['hubs'] else [])
    row[kind]=rec
    for stage,sh,name in zip(stages,shapes,['before','after']):
     path=dest/tag/str(i)
     if kind=='primary':
      metric=read(path/(name+'.json'))
      assert np.allclose(c,lens['camera'])
     else:
      metric=check(sh,stage,L,ob,path/('anchor-'+name))
     depth=clipping(sh.p,c)
     assert not depth['nowClippedVertices']
     rec[name]=dict(overlap=metric['overlap'],meanPx=metric['meanPx'],p95Px=metric['p95Px'],glass=metric.get('glassIoU',metric.get('screenIoU')),depth=depth)
   print(i,tag,[(q,v['after']['glass'],v['eyeHeightM'])for q,v in row.items() if q in ('primary','anchored')],flush=True)
 (root.parent/'docs/VantageCameras.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':main()
