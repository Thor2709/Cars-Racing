from survey import *
from bake import *
def info(i):
 a,get=source(i)
 for m,w,v,n,uv,f in raw(i):
  if w>1:continue
  mat=a['materials'][m];k=mat['pbrMetallicRoughness'].get('baseColorTexture',{}).get('index')
  print(f"{m} {w} /{k} {str(get(k).size) if k!=None else ''} {mat.get('alphaMode','')} {mat.get('name','')} {fmt(uv.min(0))} {fmt(uv.max(0))}")
def coords(i,mat,k=None,ch=0):
 for m,w,v,n,uv,f in raw(i):
  if m==mat and w==ch:
   for a,faces,j in chunks(v,f):
    if k is not None and a not in k:continue
    print(a)
    L=np.unique(np.round(np.column_stack([v[j],uv[j]]),3),axis=0)
    for b in L:print(fmt(b))
if __name__=='__main__':exec(sys.argv[1])
