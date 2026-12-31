"""Reconstruct the locations where a visible upholstery ray hit the GLB."""
from leaks import *
def trace(slot,stage,label,width=1000):
 b=Forms(slot)
 home=root.parent/'dev/road05'/label/str(slot)
 home.mkdir(exist_ok=True,parents=True)
 prior=home/'inspection.json'
 rows={k['camera']:k['pixels']for k in json.loads(prior.read_text())['counts']}if prior.is_file() and width==1000 else None
 screen,names=raster(slot,stage);out=[]
 for k,c in angles(slot).items():
  if not exterior(k):continue
  if rows is not None and not rows.get(k):continue
  view,points=screen(c,width,True)
  if rows is not None:assert len(points)==rows[k],(slot,k,len(points),rows[k])
  for x,y,mid,f,u,v,w in points:
   out.append(dict(view=k,screen=[int(x),int(y)],material=names[int(mid)],face=int(f),
     location=np.round([u+b.axis,v,w],2).tolist()))
 (home/f'witness-{width}.json').write_text(json.dumps(out,indent=1)+'\n')
 print(slot,len(out),flush=True)
 for m in sorted({a['material'] for a in out}):
  for side in (-1,1):
   hits=[a['location'] for a in out if a['material']==m and a['location'][2]*side>0]
   if hits:
    print(m,len(hits),np.around(np.min(hits,0),2),np.around(np.max(hits,0),2),flush=True)
if __name__=='__main__':
 for i in [int(v)for v in sys.argv[3:]]or range(8,15):
  trace(i,sys.argv[1],sys.argv[2],int(os.getenv('WIDTH',1000)))
def nearby(slot,stage,label,index=0,width=1000):
 b=Forms(slot);home=root.parent/'dev/road05'/label/str(slot)
 q=json.loads((home/f'witness-{width}.json').read_text())[index]
 screen,names=raster(slot,stage)
 x,y=q['screen']
 X,Y=np.meshgrid(x+np.arange(-2,3),y+np.arange(-2,3))
 im,pts=screen(angles(slot)[q['view']],width,(Y.ravel(),X.ravel()))
 doc,attr=decode(root/stage/f'{slot}.glb')
 pointer=0;fields=[]
 for node,m,v,n,f in batches(doc,attr):fields.append((pointer,node+'/'+m));pointer+=len(f)
 def name(idx):return next(m for start,m in fields[::-1]if idx>=start)
 groups={}
 for p in pts:
  if int(p[2])==0:continue
  groups.setdefault(name(p[3]),[]).append(p[-3:]+[b.axis,0,0])
 print(slot,q['view'],q['screen'])
 for key,a in groups.items():print(key,len(a),np.min(a,axis=0).round(1),np.max(a,axis=0).round(1))

