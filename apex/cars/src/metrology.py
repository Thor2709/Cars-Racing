"""Screen-space checks of final glTF exports, not CAD measurements.
Renders projected silhouettes, without a new crop or independent fit of the old versions.
"""
from traceview import *
from shape import names,items
import io,os,sys
def geometry(i,which,k=0,rig=False):
 if which=='Original':
  V=[];F=[];s=0
  for m,w,v,n,t,f in items(i):
   V.append(v);F.append(f+s);s+=len(v)
  return np.vstack(V),np.vstack(F)
 file=Path('../../workshop/models/'+names[i]+'.glb' if which=='Workshop' else f'../build/models/{i}.glb' if which=='Browser' else 'output/'+names[i]+'.glb')
 data=file.read_bytes()
 off=int.from_bytes(data[12:16],'little')
 d=json.loads(data[20:20+off])
 def view(j):
  v=d['bufferViews'][j];start=off+28+v.get('byteOffset',0)
  return memoryview(data)[start:start+v['byteLength']]
 def read(j):
  a=d['accessors'][j]
  return np.frombuffer(view(a['bufferView']),dtype={5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']])
 P=[];F=[];s=0;W=[];hubs=np.zeros((5,3))
 for node in d['nodes']:
  w=node['name']
  if i==6 and w not in ('Shell','FR','FL','RL','RR'):continue
  for part in d['meshes'][node['mesh']]['primitives']:
   v=read(part['attributes']['POSITION']).astype('d').reshape(-1,3)
   if i==5 and w in ('Deck','Inlay'):
    a=.718 if w=='Deck' else -1.14
    c=np.cos(a);si=np.sin(a)
    v=v@np.array([[1,0,0],[0,c,si],[0,-si,c]])
   v=(v+node['translation'])*[-1,1,-1]
   idx=read(part['indices']).astype(np.int32).reshape(-1,3)
   F.append(idx+s);s+=len(v);P.append(v)
   if rig:
    name=w.replace('Upright','')
    part=['','RR','FR','RL','FL'].index(name) if name in ('RR','FR','RL','FL')else 0
    if part:hubs[part]=np.array(node['translation'])*[-1.,1.,-1.]
    W.append(np.full(len(v),part,'i'))
 if rig:return np.vstack(P),np.vstack(F),np.concatenate(W),hubs
 return np.vstack(P),np.vstack(F)
def loops(img,rep,S):
 contour,_=cv2.findContours(img,rep,cv2.CHAIN_APPROX_SIMPLE)
 # A simplified copy for the interactive overlay only.
 vv=[cv2.approxPolyDP(c,.455*S,True)[:,0,:] for c in contour if cv2.arcLength(c,True)>S*16]
 return ['M'+'L'.join(','.join('%g'%e for e in p) for p in v/S)+'Z' for v in vv]
def distances(A,B,S):
 a=cKDTree(A).query(B)[0]/S
 b=cKDTree(B).query(A)[0]/S
 return np.round(np.percentile(np.r_[a,b],[50,90,95,100]),3).tolist()
def measure(i):
 path=Path(f'align/match{i}.json');cfg=json.loads(path.read_text())
 save=Path(os.getenv('REPORT','../show/report'));save.mkdir(parents=True,exist_ok=True)
 S=int(os.getenv("DPI","4"))
 views=[View(i,j,S) for j in range(2)]
 result={}
 for version in os.getenv("VERSIONS","Original Workshop Browser Current").split():
  P,F=geometry(i,version)
  for j,mode in enumerate(['art','film']):
   camera=np.array(cfg[mode]);app=views[j];app.render(P,F,camera)
   r=result.setdefault(mode,dict(lens=list(camera)))
   retrieval=cv2.RETR_EXTERNAL if j else cv2.RETR_LIST
   r[version]=dict(iou=round(float(app.iou),6),boundary=distances(app.query,app.trace,S),paths=loops(app.occupancy,retrieval,S))
   if 'reference' not in r:r['reference']=dict(paths=loops(app.mask,retrieval,S))
   if version==os.getenv("CHECK","Current"):
    app.preview(str(save/f'{i}-{mode}.jpg'))
    # Review witness: bins of residual distance reported on each side of the frame.
  print(i,version,*[(k,v[version]['iou'],v[version]['boundary']) for k,v in result.items()],flush=True)
 (save/f'{i}.json').write_text(json.dumps(result,separators=(',',':')))
if __name__=="__main__":
 for ch in sys.argv[1]:measure(int(ch))
