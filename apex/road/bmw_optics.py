"""Measure G11 lenses after meshing. Paired views use the same cameras at both LODs.
Run from road. Stage names refer to directories containing 14.glb.
"""
import sys,hashlib
from bmw_openings import read,root,decode,batches,hardware,glass_parts,score,measure,np,json
from audit import metrics
from weatherstrip import inspect
from stitch import report
from closures import audit
def metrics_for(stage,tag=''):
 path=root/stage/'14.glb'
 raw=list(batches(*decode(path)))
 parts=hardware(raw)
 glass=glass_parts(raw)
 summary={}
 for item in ('Roof rails','Glazing','Panel joins'):
  if item=='Roof rails':
   q=report(14,stage)
   assert not any(v['orientation'] or v['open'] for v in q),item
   summary['rails']=sum(v['segments']for v in q)
  elif item=='Panel joins':
   q=audit(14,stage)
   assert len(q)==6 and not any(v['issues']for v in q),item
   summary['joins']=len(q)
  else:
   q=inspect(14,stage)
   assert len(q)==2*sum(map(len,glass.values())) and not any(v['unpaired'] for v in q),item
   summary['panes']=len(q)//2
   summary['seals']=sum(v['count']for v in q)
 base=metrics(14,stage)
 assert max(map(abs,base['error_mm']))<.012
 result=dict(sha256=hashlib.sha256(path.read_bytes()).hexdigest(),bytes=path.stat().st_size,
             **summary,triangles=base['triangles'],mesh_mm=base['mesh_mm'],error_mm=base['error_mm'])
 print(tag,summary,base['triangles'],flush=True)
 views=[]
 for q in read(root.parent/'docs/BMWCameras.json')['views']:
  k=q['study']
  obs,=read(root/(k+'.json'))
  region=obs.get('end','left' if obs['yaw']<0 else 'right')
  row=dict(view=k,photo=obs['ref'],region=region,trials=[])
  for j,r in enumerate(q['trials']):
   c=np.array(r['camera'])
   v=dict(j=j,glass=measure(glass[region],obs,c,None,False,tag)['iou'])
   if region in parts:
    v['boxes']={a:score(b,c,obs['apertures'][a])['modelBoxesPx']for a,b in parts[region].items()}
   row['trials'].append(v)
  views.append(row)
 result['views']=views
 return result
def stats(data):
 g={};items={}
 for q in data['views']:
  k=q['view']
  obs,=read(root/(k+'.json'))
  area=obs.get('end','side')
  for t in q['trials']:
   g.setdefault(area,[]).append((t['j'],t['glass']))
   if k[2]in'abepqrs':g.setdefault('profile',[]).append((t['j'],t['glass']))
   for label,boxes in t.get('boxes',{}).items():
    d=np.array(boxes)-obs['apertures'][label]
    items.setdefault(label,[]).append([t['j'],np.abs(d[:,2]-d[:,0]).mean(),np.abs(d).mean(),np.abs((d[:,2]+d[:,0])*.5).mean(),np.abs(d[:,3]-d[:,1]).mean()])
 return {k:np.array(v)for k,v in {**g,**items}.items()}
def compare(a,b):
 A=stats(a);B=stats(b)
 for k,v in A.items():
  z=B[k];s=v[:,0]==0
  print(k,len(v),*[np.around(q[s,1:].mean(0),3)for q in (v,z)],'wins',int(((z[:,1]>v[:,1])if v.shape[1]==2 else (z[:,1]<v[:,1])).sum()),flush=True)
def process(tag,stage,compare_to=None):
 where=root.parent/'dev/bmw06'
 a=metrics_for(stage,tag)
 (where/(tag+'.json')).write_text(json.dumps(a,indent=1)+'\n')
 if compare_to:compare(read(where/(compare_to+'.json')),a)
if __name__=='__main__':process(*sys.argv[1:])
