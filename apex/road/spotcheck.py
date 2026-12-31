"""Identify the actual exported triangles at pixels in a close-up."""
from leaks import *
def spotcheck(stage,i,c,pixels,width=960):
 doc,get=decode(root/stage/f'{i}.glb')
 glass={m['name']for m in doc['materials']if m.get('alphaMode')=='BLEND'}
 labels=['Background']
 v=[];t=[];offset=0;counts=[]
 for part,m,x,n,f in batches(doc,get):
  if m in glass:continue
  v.append(x*[-.001,.001,-.001])
  t.append(np.c_[f.astype(int)+offset,np.full(len(f),len(labels))])
  counts.append([offset,sum(map(len,t[:-1]))])
  labels.append(part+'/'+m)
  offset+=len(x)
 xyz=np.ascontiguousarray(np.vstack(v),'f')
 tri=np.ascontiguousarray(np.vstack(t),'u4')
 scene=project_mesh(xyz,tri)
 img,traces=scene(c,width,tuple(np.int32(pixels).T[::-1]))
 for x,y,m,f,u,h,w in traces:
  k=int(m)
  if k==0:continue
  v0,f0=counts[k-1]
  print(int(x),int(y),labels[k],int(f)-f0,(tri[int(f),:3]-v0).tolist(),np.round([u,h,w],1).tolist())
 return img,labels
if __name__=='__main__':
 stage,tag,i,key,w,*pairs=sys.argv[1:]
 src=root.parent/'dev/road05'/tag/'optics'/i/'cameras.json'
 c=json.loads(src.read_text())[key]
 img,labels=spotcheck(stage,int(i),c,np.array(pairs,dtype=int).reshape(-1,2),int(w))
