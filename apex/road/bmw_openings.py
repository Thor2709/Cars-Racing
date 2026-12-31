"""Material and component aware G11 tests at all fixed camera trials.
Write diagrams for the release report. Pixel measures refer to a width of 800.
Rebuild after bmw_cameras.py, bmw06.py and weatherstrip.py.
"""
import numpy as np, json, cv2,sys
from types import SimpleNamespace as Obj
from newview import root,decode,batches,project,texture
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from porsche_lamps import score
from weatherstrip import inspect
read=lambda f:json.loads(f.read_text())
cv2.setNumThreads(1)
def subset(v,f):
 idx,remap=np.unique(f,return_inverse=True)
 return Obj(p=v[idx]*[-.001,.001,-.001],f=remap.reshape(-1,3))
def glass_parts(raw):
 panes={k:[]for k in ('front','rear','left','right')}
 for name,m,v,n,f in raw:
  if m not in ('Glass','Privacy')or name!='Shell':continue
  graph=coo_matrix((np.ones(f.size),(f.ravel(),np.roll(f,1,axis=1).ravel())),shape=(len(v),len(v)))
  _,idx=connected_components(graph,directed=False)
  for label in np.unique(idx[f[:,0]]):
   faces=f[idx[f[:,0]]==label]
   data=subset(v,faces)
   w,h,l=np.ptp(data.p,axis=0)
   # Components with a very short vertical dimension are hardware.
   # Preserve even the narrow fixed rear side light.
   if h<.15 or max(w,l)<.17:continue
   key=('front' if data.p[:,2].mean()>0 else 'rear') if w>1 else ('left' if data.p[:,0].mean()>0 else 'right')
   panes[key].append(data)
 for key in panes:panes[key].sort(key=lambda a:-a.p[:,2].mean())
 return panes
def hardware(raw):
 def pick(labels,where):
  v=np.vstack([v for name,m,v,n,f in raw if m in labels and name=='Shell'])
  v=v[where(*v.T)]
  assert len(v)>=90 and np.all(np.abs(v[:,0])>145)
  return [v[v[:,0]*s>0]*[-.001,.001,-.001] for s in (-1,1)]
 return dict(front=dict(main=pick(['Clear'],lambda x,y,z:(z<-1980)&(y>553)),
   fog=pick(['Clear'],lambda x,y,z:(z<-1980)&(y<512))),
   rear=dict(combination=pick(['Tail and brake','Red glass'],lambda x,y,z:(z>2100)&(y>780)),
   reflector=pick(['Reflector'],lambda x,y,z:(z>2510)&(y>640)),
   outlet=pick(['Gunmetal'],lambda x,y,z:(z>2440)&(y<410)&(abs(x)>468))))
def measure(items,obs,cam,folder,primary,label):
 hw=obs['height'],800
 ref=np.zeros((hw[0]*2,1600),np.uint8)
 for loop in (obs['glass']if 'glass'in obs else [obs['screen']]):cv2.fillPoly(ref,[np.int32(np.array(loop)*2)],1)
 mesh=np.zeros_like(ref)
 for part in items:mesh|=texture(part,cam,hw,2)
 if primary:
  pic=np.full((*mesh.shape,3),(35,26,18),np.uint8)
  for v,c in [(mesh,(93,173,249)),(ref,(226,222,73))]:
   cv2.drawContours(pic,cv2.findContours(v,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],-1,c,3,cv2.LINE_AA)
  y,x=np.where(ref>0)
  cx=(int(x.min())+int(x.max()))//2;cy=(int(y.min())+int(y.max()))//2
  w=int(max(380,np.ptp(x)*.64));h=int(.412*w)
  pic=cv2.copyMakeBorder(pic,h,h,w,w,cv2.BORDER_CONSTANT,value=(35,26,18))
  cv2.imwrite(str(folder/(label+'-panes.png')),pic[cy:cy+2*h,cx:cx+2*w])
 def bounds(v):
  y,x=np.where(v>0);return np.array([x.min(),y.min(),x.max(),y.max()])*.5
 return dict(iou=round(float((ref&mesh).sum()/(ref|mesh).sum()),5),bounds=(bounds(mesh)-bounds(ref)).tolist(),area=round(float(mesh.sum()/ref.sum()),4))
def main(name):
 cameras=read(root.parent/'docs/BMWCameras.json')
 current='../dev/bmw06/'+name
 models={};out=dict(note='Camera parameters frozen on 04 and 05. Select connected panes before rendering, excluding the small rear camera lens and any badge. Each flank has two panes in 05 and three in this physical trial. Marks informed the drawing. Camera variations share the same images and are not independent tests. The grille, boot trim, badges and lamp surfaces were not changed by the window revision.',study=name,stages={},views=[])
 for label,stage in [('live','output'),('trial',current)]:
  raw=list(batches(*decode(root/stage/'14.glb')))
  if label=='live':parts=hardware(raw)
  glass=glass_parts(raw)
  expected=3 if label=='trial' else 2
  assert [len(glass[k])for k in glass]==[1,1,expected,expected]
  models[label]=glass
  joins=inspect(14,stage)
  assert not any(q['unpaired']for q in joins)
  out['stages'][label]=dict(components={k:[np.round(np.ptp(v.p,axis=0)*1000,3).tolist()for v in glass[k]]for k in glass},
    interfaces=len(joins)//2,edges=sum(r['count']for r in joins),unpaired=sum(len(r['unpaired'])for r in joins))
 for q in cameras['views']:
  tag=q['study'];obs,=read(root/(tag+'.json'))
  region=obs.get('end','left' if obs['yaw']<0 else 'right')
  record=dict(study=tag,slot=14,photo=obs['ref'],region=region,trials=[])
  folder=root.parent/'dev/road05'/tag/'14'
  folder.mkdir(exist_ok=True,parents=True)
  for pos,r in enumerate(q['trials']):
   cam=np.float64(r['camera'])
   row=dict(index=pos,scale=r['scale'],offsetM=r['offsetM'])
   for label,m in models.items():row[label]=measure(m[region],obs,cam,folder,pos==0,label)
   if region in parts:
    record['marks']=obs['apertures']
    row['hardware']={t:score(objects,cam,record['marks'][t])for t,objects in parts[region].items()}
   record['trials'].append(row)
  a=record['trials'][0]
  print(tag,a['live']['iou'],a['trial']['iou'],sum(v['trial']['iou']>v['live']['iou']for v in record['trials']),a['trial']['bounds'],flush=True)
  out['views'].append(record)
 (root.parent/'dev/bmw06'/name/'Openings.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':main(sys.argv[1]if len(sys.argv)>1 else 'trial')
