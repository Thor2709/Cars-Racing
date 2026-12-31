"""Matched close-up camera tool for authoring, centred on a body point.
Run in road/. Input is JSON array of [id, name, x, y, z, width, yaw, pitch].
Body coordinates are rearward, up and right in mm. Width is at the target.
"""
from progression import *
def aimed(b,x,y,z,width,yaw,pitch):
 centre=np.array([-z,y,b.axis-x])*.001
 dist=7.3
 a,b=np.deg2rad([yaw,pitch])
 along=np.array([-np.sin(a)*np.cos(b),np.sin(b),np.cos(a)*np.cos(b)])
 d=1.-np.dot(centre-np.array([0.,.85,0.]),along)/dist
 c=[yaw,pitch,0.,dist,500000.*d/width,0.,0.]
 e=project(centre[None,:],c)[0]
 return c[:5]+list(np.array([250.,150.])-e)
def render(i,stage,dest,entries):
 old=Path.cwd();b=Forms(i)
 try:
  os.chdir(root.parent/'cars')
  sys.path.insert(0,str(root.parent/'cars/src'))
  os.environ['COACHWORK']=str(root/stage/f'{i}.glb')
  from proof import load,draw
  obj,res,points=load(i,True)
  for name,*params in entries:
   lens=aimed(b,*params)
   view=draw(obj,lens,False)
   f=dest/(name+'.jpg')
   view.save(f,quality=97,subsampling=0)
   print(i,f.name,flush=True)
  for r in res:r.release()
 finally:os.chdir(old)
if __name__=='__main__':
 stage,dst,jfile=sys.argv[1:4]
 names=sys.argv[4:]
 jobs=json.loads(Path(jfile).read_text())
 dest=root.parent/'dev/road05'/dst
 dest.mkdir(parents=True,exist_ok=True)
 for i in sorted(set(k[0]for k in jobs)):
  batch=[j[1:]for j in jobs if j[0]==i and(not names or j[1]in names)]
  if batch:render(i,stage,dest,batch)

