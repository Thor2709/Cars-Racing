"""Second check on eight fixed front and rear views from two generations.
Run from road/ with both versions available. The 05 reflectors are
explicitly separate components. Exclude 04 exhausts and small markers
where equivalent materials are missing. Units are mm in the source mesh.
"""
from newview import root,decode,batches,Shape,end_camera,eye_height
from porsche_lamps import read,score
import numpy as np,json
def apertures(slot,stage):
 doc,a=decode(root/stage/f'{slot}.glb')
 raw=[(m,v)for name,m,v,n,f in batches(doc,a)if name=='Shell']
 def select(labels,where):
  v=np.vstack([v for m,v in raw if m in labels])
  v=v[where(*v.T)]
  assert len(v)>=90 and np.all(np.abs(v[:,0])>145)
  return [v[v[:,0]*sign>0]*[-.001,.001,-.001] for sign in (-1,1)]
 front={'main':select(['Clear','Projector glass'],lambda x,y,z:(z<-1560)&(y>462))}
 current=stage=='output'
 if slot==12:
  rear={'combination':select(['Garnet cover'] if current else ['Tail and brake','Red glass'],lambda x,y,z:(z>1660)&(y>590))}
 else:
  rear={'guide':select(['Tail and brake'],lambda x,y,z:(z>1700)&(y>682)&(np.abs(x)>304))}
 if current:
  rear['reflector']=select(['Reflector'],lambda x,y,z:z>1925)
  # Shared trim materials extend along the entire valance. Only keep
  # the separate rolled rims behind the lower mask, not the chrome bar.
  from scipy.sparse import coo_matrix
  from scipy.sparse.csgraph import connected_components
  rims=[]
  for name,m,v,n,f in batches(doc,a):
   if name!='Shell'or m!=('Bright' if slot==12 else 'Gunmetal'):continue
   matrix=coo_matrix((np.ones(f.size),(f.ravel(),np.roll(f,1,axis=1).ravel())),shape=(len(v),len(v)))
   _,idx=connected_components(matrix,directed=False)
   for val in np.where(np.bincount(idx)>80)[0]:
    p=v[idx==val]
    if p[:,2].min()>1900 and p[:,1].min()>250 and p[:,1].max()<460 and np.ptp(p[:,0])<165 and abs(p[:,0].mean())>470:
     assert len(p)==400
     # Exclude the innermost strip in the pipe by keeping its outward rolls.
     rim=p.reshape(8,-1,3)[2:7].reshape(-1,3)
     rims.append(rim*[-.001,.001,-.001])
  assert len(rims)==(2 if slot==12 else 4)
  rear['outlet']=rims
 return dict(front=front,rear=rear)
def run():
 out=dict(method='Oblique cover or lit region compared with a hand-marked rectangle at width 800. Positive errors point right and down. Main uses clear lower glass or the whole housing of the headlamp. Combination for the early rear includes the whole lens region or the lit area where no cover is separate. Guide for the current rear includes the raised arc, excluding the middle bar. Use the rolled outlet rims and reflectors only on the 05. Exposure, field of view and unknown camera height remain uncertainties. Nominal lens and plus or minus 5 percent in focal length. Never fit with the lamp or window marks.',views=[])
 stages={'before':'../dev/coach04/output','after':'output'}
 for i in (12,13):
  parts={k:apertures(i,v) for k,v in stages.items()}
  shapes=[Shape(i,v)for v in stages.values()]
  for tag in ('vtf','vtg','vtm','vtn'):
   obs=next(q for q in read(tag+'.json')if q['slot']==i)
   end=obs['end'];lens=read(tag+'-lenses.json')[str(i)]
   assert lens['ref']==obs['ref']
   row=dict(slot=i,photo=obs['ref'],study=tag,marks=obs['apertures'],screens={},sweep=[])
   if end=='front'and 'main' not in row['marks']:row['marks']['main']=row['marks']['combination']
   if i==13 and end=='rear':row['marks']['guide']=[[164,192,311,235],[504,191,650,235]] if tag=='vtg'else [[158,222,312,263],[489,221,645,263]]
   for phase in parts:
    result=read('../dev/road05/'+tag+'/'+str(i)+'/'+phase+'.json')
    row['screens'][phase]={k:v for k,v in result.items()if k.startswith('screen')or k=='overlap'}
   for factor in [.95,1.,1.05]:
    optics=dict(obs['optics'],crop=obs['optics']['crop']*factor)
    c=lens['camera'] if factor==1. else end_camera(dict(obs,optics=optics),shapes)['camera']
    item=dict(camera=c,focalFactor=factor,eyeHeightM=round(float(eye_height(c)),4))
    for k,p in parts.items():
     item[k]={name:score(points,np.asarray(c),row['marks'][name])for name,points in p[end].items()}
    row['sweep'].append(item)
   out['views'].append(row)
   print(obs['ref'],row['screens']['after'],{k:v['centerDeltaPx']for k,v in row['sweep'][1]['after'].items()},flush=True)
 (root.parent/'docs/VantageLamps.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':run()

