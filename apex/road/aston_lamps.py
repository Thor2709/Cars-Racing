"""Hold out lenses and glazing while fitting four end cameras. Run in road/.
Use the existing free-standing 04, 05 GLBs. Material names changed between
builds. Compare luminous centres, not the specular surround or flange.
"""
from newview import root,decode,batches,Shape,end_camera,eye_height
from porsche_lamps import read,score
import numpy as np,json
def apertures(slot,stage):
 doc,a=decode(root/stage/f'{slot}.glb')
 raw=[(m,v)for name,m,v,n,f in batches(doc,a)if name=='Shell']
 def select(labels,where):
  x=np.vstack([v for m,v in raw if m in labels])
  x=x[where(*x.T)]
  assert len(x)>=96 and np.all(np.abs(x[:,0])>160)
  return [x[x[:,0]*sign>0]*[-.001,.001,-.001] for sign in (-1,1)]
 if slot==10:
  front={'main':select(['Headlamps'],lambda x,y,z:z<-1400)}
  if stage=='output':
   front['indicator']=select(['Position'],lambda x,y,z:z<-1400)
  rear={key:select([mat],lambda x,y,z:z>2100)for key,mat in [('rear','Amber'),('stop','Tail and brake')]}
  if stage=='output':
   rear['reverse']=select(['Reverse'],lambda x,y,z:z>2100)
 else:
  front={'main':select(['Headlamps'],lambda x,y,z:(z<-1700)&(np.abs(x)>490)),
         'driving':select(['Headlamps','Full beam'],lambda x,y,z:(z<-1700)&(np.abs(x)<490))}
  rear={'combination':select(['Amber','Tail and brake','Reverse','Red glass','Light'],lambda x,y,z:(z>2100)&(y>530)&(np.abs(x)>300))}
  if stage=='output':
   rear['fog']=select(['Reflector'],lambda x,y,z:z>2100)
 return dict(front=front,rear=rear)
def run():
 out=dict(method='Use the light source, then the union of chambers for the V8 combination. This understates cover diameters. Camera fit holds out the apertures and glazing. Nominal focal length plus two sensitivity trials. Auction photographs have no EXIF. Test at 110/180/300 mm equivalent with a low eye inferred from the visible underside. Compare only named objects, not full bumpers. Marks at width 800 px. Positive centre residuals point right and down. DB5 rear is the upper amber, indicator denotes the small lower front position lamp. V8 fog denotes the low red reflector, electrical function unconfirmed. Exclude plates, exhaust, intakes and bright trim from scoring.',views=[])
 stages={'before':'../dev/coach04/output','after':'output'}
 for i in (10,11):
  parts={k:apertures(i,v) for k,v in stages.items()}
  shapes=[Shape(i,v)for v in stages.values()]
  for tag in ('hmf','hmg','hmj'):
   obs=next(q for q in read(tag+'.json')if q['slot']==i)
   end=obs['end'];lens=read(tag+'-lenses.json')[str(i)]
   assert lens['ref']==obs['ref']
   row=dict(slot=i,photo=obs['ref'],study=tag,marks=obs['apertures'],screens={},sweep=[])
   for phase in parts:
    result=read('../dev/road05/'+tag+'/'+str(i)+'/'+phase+'.json')
    row['screens'][phase]={k:v for k,v in result.items()if k.startswith('screen')or k=='overlap'}
   for factor in ([110/180,1.,300/180] if tag=='hmj' else [.95,1.,1.05]):
    optics=dict(obs['optics'],crop=obs['optics']['crop']*factor)
    c=lens['camera'] if factor==1. else end_camera(dict(obs,optics=optics),shapes)['camera']
    item=dict(camera=c,focalFactor=factor,eyeHeightM=round(float(eye_height(c)),4))
    for k,p in parts.items():
     item[k]={name:score(points,np.asarray(c),row['marks'][name])for name,points in p[end].items()}
    row['sweep'].append(item)
   out['views'].append(row)
   print(obs['ref'],row['screens']['after'],{k:v['centerDeltaPx']for k,v in row['sweep'][1]['after'].items()},flush=True)
 (root.parent/'docs/AstonLamps.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':run()
