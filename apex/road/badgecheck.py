"""Check exterior text and crest handedness on the exported mesh.
Reconstruct right and up on each card from the actual texture coordinates.
Coordinate frame is glTF X right, Y up, Z aft. Front views look along Z.
The up vector tilts towards the centre of the car for horizontal cards.
"""
from audit import *
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
atlas=json.loads((root/'uv.json').read_text())
def check(slot,stage):
 d,get=decode(root/stage/f'{slot}.glb')
 marks=[]
 for node in d['nodes']:
  if node['name']not in ('Shell','Fittings','Steering','PodL','PodR'):continue
  for part in d['meshes'][node['mesh']]['primitives']:
   mat=d['materials'][part['material']]['name']
   fields=[j for j in d['asset']['extras'].get('inlays',[]) if j['part']==node['name'] and j['material']==mat]
   if mat!='Art' and not fields:continue
   at=part['attributes']
   v=1000.*(get(at['POSITION'])+np.array(node['translation']))
   f=get(part['indices']).reshape(-1,3).astype(int)
   uv=get(at['TEXCOORD_0'])*4096
   selectors=[];free=np.ones(len(v),bool)
   for badge in fields:
    start=badge['first'];end=start+badge['count']
    assert end<=len(v)and free[start:end].all()
    pick=np.arange(len(v));pick=(pick>=start)&(pick<end)
    assert np.all((pick[f].sum(1)==0)|(pick[f].sum(1)==3))
    free[pick]=False;selectors.append((pick,badge))
   if mat=='Art':
    links=f[:,[0,1,1,2,2,0]].reshape(-1,2)
    g=coo_matrix((np.ones(len(links)),links.T),shape=(len(v),len(v)))
    n,label=connected_components(g,directed=False)
    for j in range(n):
     if np.any(free&(label==j)):selectors.append((label==j,None))
   for pick,badge in selectors:
    if pick.sum()<4:continue
    pt=v[pick];a=uv[pick]
    x,y=a.mean(0)
    tags=[k for k,(u,v0,w,h)in atlas.items()if u<=x<=u+w and v0<=y<=v0+h]
    if len(tags)!=1:continue
    text=tags[0]
    if badge:assert text==badge['tag']
    if text not in ('script','crest','mark','mBadge','lettering','front','back'):continue
    u,v0,w,h=atlas[text]
    u0=(a[:,0]-u)/w;v1=(v0+h-a[:,1])/h
    if badge:
     u0=(u0-u0.min())/np.ptp(u0)
     v1=(v1-v1.min())/np.ptp(v1)
    # Least squares allows the letters to wrap a curved bumper surface.
    T=np.stack([u0-.5,v1-.5,np.ones(len(u0))],1)
    if np.linalg.matrix_rank(T)<3:continue
    r,up,c=np.linalg.lstsq(T,pt,rcond=None)[0]
    tangent=lambda q:q/np.linalg.norm(q)
    if node['name']=='Steering':
     origin='inside';right=[1,0,0];high=[0,1,0]
    elif text=='mark' or (abs(c[0])>730 and abs(c[2])<1240):
     origin='side';right=[0,0,-np.sign(c[0])];high=[0,1,0]
    else:
     facing=1 if c[2]>0 else -1
     origin='rear' if facing>0 else'front'
     right=[facing,0,0];high=tangent(np.array([0.,1.,-.613*facing]))
    score=[tangent(r)@right,tangent(up)@high]
    relief={}if not badge else dict(thickness=badge['depthMM'],material=mat,components=badge['components'],counters=badge['holes'])
    marks.append(dict(**relief,tag=text,face=origin,atMM=np.round(c,1).tolist(),widthMM=round(float(np.linalg.norm(r)),2),heightMM=round(float(np.linalg.norm(up)),2),
     projection=np.round(score,5).tolist(),correct=bool(min(score)>.21)))
 assert len(d['asset']['extras'].get('inlays',[]))==sum('thickness'in m for m in marks)
 return marks
if __name__=='__main__':
 stage,label=sys.argv[1:3]
 for i in list(map(int,sys.argv[3:]))or range(8,15):
  marks=check(i,stage)
  where=root.parent/'dev/road05'/label/str(i)
  where.mkdir(parents=True,exist_ok=True)
  (where/'badges.json').write_text(json.dumps(marks,indent=1)+'\n')
  print(i,len(marks),[(u['tag'],u['face'],u['projection'])for u in marks if not u['correct']],flush=True)

