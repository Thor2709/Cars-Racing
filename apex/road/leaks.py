"""Test visible trim along the full orbit, with the glass made opaque.
Run rustc --edition 2024 -C opt-level=3 --crate-type cdylib inspect.rs -o ../dev/road05/inspect.so
Then use python leaks.py output inspection. Use a stage name to keep its maps separate.
"""
from progression import *
def raster(slot,stage):
 d,att=decode(root/stage/f'{slot}.glb')
 positions=[];faces=[];offset=0
 colors=['Background','Exterior','Openings','Leather','Suede','Cognac','Wood','Hide','Russet','Dash','Oak','Gauges','Ivory','Needle','Halo','Driver display']
 for name,m,v,n,f in batches(d,att):
  q=2 if m in ('Glass','Privacy') else colors.index(m) if m in colors[3:] else 1
  positions.append(v*[-.001,.001,-.001])
  faces.append(np.c_[f.astype('int32')+offset,np.full(len(f),q)])
  offset+=len(v)
 v=np.ascontiguousarray(np.vstack(positions),'f')
 f=np.ascontiguousarray(np.vstack(faces),'u4')
 return project_mesh(v,f),colors
def project_mesh(v,f):
 assert v.dtype==np.float32 and f.dtype==np.uint32
 assert v.flags.c_contiguous and f.flags.c_contiguous
 api=ctypes.CDLL(str(root.parent/'dev/road05/inspect.so')).inspect
 P=ctypes.c_void_p;S=ctypes.c_size_t
 api.argtypes=[P,S,P,S,P,S,S,P]
 api.restype=ctypes.c_int
 def screen(c,width=1000,detail=False):
  cam=np.ascontiguousarray(c,'f')
  b=np.empty((round(width*.6),width),np.uint8)
  args=[v.ctypes.data,len(v),f.ctypes.data,len(f),cam.ctypes.data,width,len(b),b.ctypes.data]
  if detail:
   hits=np.zeros((*b.shape,3),'f')
   trace=ctypes.CDLL(str(root.parent/'dev/road05/inspect.so')).inspect_detail
   trace.argtypes=api.argtypes+[P];trace.restype=api.restype
   assert trace(*args,hits.ctypes.data)
   yy,xx=np.where(b>2)if detail is True else (np.asarray(detail[0]),np.asarray(detail[1]));data=hits[yy,xx]
   faces=data[:,0].astype(int);cc=data[:,1:]
   wt=np.c_[cc,1-cc.sum(1)]
   tri=v[f[faces,:3]]*[-1000.,1000.,-1000.]
   xyz=np.sum(tri*wt[:,:,None],1)[:,::-1]
   return b,np.c_[xx,yy,b[yy,xx],faces,xyz]
  assert api(*args)
  return b
 return screen
def exterior(k):
 return k.startswith('Orbit') or k in ('Front','Rear','Profile','Reverse','Roof','Top','Photo','Oblique','Nose','Tail')
def study(i,stage,dst):
 dst.mkdir(exist_ok=True,parents=True)
 screen,colors=raster(i,stage)
 table=angles(i)
 counts=[];area=0;largest=0
 for k,c in table.items():
  if not exterior(k):continue
  img=screen(c)
  mask=np.uint8(img>2)
  n,lab,stats,cn=cv2.connectedComponentsWithStats(mask,8)
  sizes=stats[1:,4]
  biggest=int(sizes.max(initial=0))
  total=int(mask.sum())
  counts.append(dict(camera=k,pixels=total,largest=biggest,materials={q:int((img==j).sum())for j,q in enumerate(colors[3:],3)}))
  area+=total
  if biggest>largest:
   largest=biggest
   palette=np.array([[21,19,19],[101,85,67],[70,178,189],[249,231,42],[57,48,244],[0,180,242],[231,41,134],[78,170,41],[155,251,10],[210,120,14],[19,218,0],[54,47,226],[125,125,250],[222,88,54],[0,236,224],[116,223,215]],np.uint8)
   im=palette[img]
   cv2.putText(im,k,(15,32),cv2.FONT_HERSHEY_DUPLEX,.9,(226,245,235),1,cv2.LINE_AA)
   cv2.imwrite(str(dst/'inspect.png'),im)
 result=dict(slot=i,width=1000,height=600,views=len(counts),total=area,worst=max(counts,key=lambda c:c['largest']),counts=counts)
 (dst/'inspection.json').write_text(json.dumps(result,indent=1)+'\n')
 print(i,stage,len(counts),area,largest,result['worst']['camera'],flush=True)
if __name__=='__main__':
 stage,name=sys.argv[1:3]
 for i in list(map(int,sys.argv[3:])) or range(8,15):
  study(i,stage,root.parent/'dev/road05'/name/str(i))

