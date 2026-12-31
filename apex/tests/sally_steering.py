"""Steer the two front tyres using actual WebAssembly lock, camber and lateral travel.
Sample the fender and adjacent pieces inside each tyre's axisymmetric envelope.
The signed penetration is a static indicator at fixed ride height.
"""
from pathlib import Path
import numpy as np,json,sys,struct,subprocess
APP=Path(__file__).resolve().parents[1]
def rig(slot=5):
 assert slot in (5,6,7)
 return json.loads(subprocess.check_output(['node','-e',"""
const m=new WebAssembly.Module(require('fs').readFileSync('engine.wasm'))
const sim=new WebAssembly.Instance(m).exports
console.log(JSON.stringify([1,0].map(k=>Array.from({length:41},(_,i)=>{
 const input=i/20-1,steer=sim.front_wheel_lock(5,k,input)
 return [input,steer,sim.inclination(5,k,0,0,steer,0),sim.lateral_shift(5,k,0,0)]
}))))
""".replace("(5,k",f"({slot},k")],cwd=APP/'build'))
def scan(file,log=False,races=None,slot=5):
 assert slot in (5,6,7)
 # Broad phase encloses every possible cut through the front wheel.
 z0,z1=(-1.912,-.713) if slot==7 else (-1.72,-.61) if slot==5 else (-2.262,-1.064)
 side0=.324 if slot==5 else .29
 names=('FR','FL') if slot!=6 else ('FR','FL','RedFR','RedFL')
 blob=file.read_bytes()
 m=struct.unpack('<I',blob[12:16])[0]
 d=json.loads(blob[20:20+m])
 data=memoryview(blob)[28+m:]
 def a(key):
  spec=d['accessors'][key]
  buf=d['bufferViews'][spec['bufferView']];k=buf.get('byteOffset',0)
  return np.frombuffer(data[k:k+buf['byteLength']],dtype={5123:'<u2',5125:'<u4',5126:'<f4'}[spec['componentType']]).reshape(spec['count'],-1)
 body=d['meshes'][0]
 positions=[]
 for mesh in body['primitives']:
  if d['materials'][mesh['material']]['name']in {'Gaze','Eyelid assembly'}:continue
  pts=a(mesh['attributes']['POSITION'])
  faces=a(mesh['indices']).reshape(-1,3)
  tri=pts[faces]
  pick=(np.abs(tri[:,:,0]).max(1)>(.34 if slot==5 else .293))&(tri[:,:,1].min(1)<.84)&(tri[:,:,2].min(1)<z1)&(tri[:,:,2].max(1)>z0)
  tri=tri[pick]
  if not len(tri):continue
  # Coarse or long faces need dense interior and edge samples.
  dxy=np.linalg.norm(tri-tri[:,[1,2,0]],axis=2).max(1)
  for res,lo,hi in [(1,0,.009),(3,.009,.036),(7,.036,.09),(17,.09,.28),(39,.28,4)]:
   f=tri[(dxy>lo)&(dxy<=hi)]
   if not len(f):continue
   bary=np.array([(j,k,res-j-k)for j in range(res+1) for k in range(res+1-j)],float)/res
   positions.append((bary@f).reshape(-1,3))
 pos=np.unique(np.vstack(positions).round(6),axis=0)
 result={}
 for name,cfg in zip(names,rig(slot)*(len(names)//2)):
  node=next(n for n in d['nodes']if n['name']==name)
  center=np.array(node['translation'])
  s=np.sign(center[0])
  shell=pos[pos[:,0]*s>side0]
  # Rotation about the X axle cannot enlarge the radial profile.
  spin=np.vstack([a(p['attributes']['POSITION'])for p in d['meshes'][node['mesh']]['primitives']])
  rad=np.hypot(spin[:,1],spin[:,2]);R=rad.max()
  keep=rad>.89*R
  outer=spin[keep,0]*s
  # Build the convex envelope of the rolled tread shoulder.
  from scipy.spatial import ConvexHull
  points=np.c_[outer,rad[keep]]
  points=np.vstack((points,[outer.min(),.73*R],[outer.max(),.73*R]))
  eq=ConvexHull(points.round(6)).equations
  def clearance(delta,incline,shift,lift,pose):
   if pose is None:
    x,y,z=(shell-center-[shift,lift,0.]).T
   else:
    roll,pitch,heave,pivot=pose
    xx,yy,zz=shell.T
    x=xx*np.cos(roll)-yy*np.sin(roll)
    u=yy*np.cos(roll)+xx*np.sin(roll)
    y=np.cos(pitch)*u-np.sin(pitch)*zz-heave+pivot*(1.-np.cos(pitch))
    z=np.sin(pitch)*u+np.cos(pitch)*zz-pivot*np.sin(pitch)
    x=x-center[0]-shift;y=y-center[1]-lift;z=z-center[2]
   xx=x*np.cos(delta)+z*np.sin(delta)
   zz=z*np.cos(delta)-x*np.sin(delta)
   X=s*(np.cos(incline)*xx+np.sin(incline)*y)
   Y=np.hypot(zz,np.cos(incline)*y-np.sin(incline)*xx)
   mask=(np.abs(X)<.226)&(Y<.443)&(Y>.193)
   # An unloaded tyre can clear every point in the initial window. Expand
   # the search for an actual witness instead of reporting a made-up gap.
   if not mask.any():mask=(np.abs(X)<.287)&(Y<.53)&(Y>.153)
   if not mask.any():mask=np.ones(len(X),dtype=bool)
   q=np.c_[X[mask],Y[mask]]
   dist=(q@eq[:,:2].T+eq[:,2]).max(1)
   k=dist.argmin()
   return float(dist[k]),shell[mask][k].round(4).tolist(),int((dist<-.0002).sum())
  # The inner support and outer extents also bound points culled by the
  # .226 x .193/.443 prefilter. Use a smaller 30 mm cap in the Rust test.
  assert np.max(np.abs(points[:,0]))<.196 and points[:,1].min()>.223 and points[:,1].max()<.413
  assert np.linalg.norm(points,axis=1).max() < (.427 if slot==7 else .411)
  marks=[]
  for frac,delta,incline,shift in cfg:
   margin,point,hits=clearance(delta,incline,shift,0,None)
   marks.append([margin,float(frac),float(delta),point,hits])
  if log:
   print(name,len(shell),len(eq),'static',marks[20],'peak',min(marks),'locks',marks[0],marks[-1])
  def report(row):
   return dict(supportMarginMM=round(row[0]*1000,2),steering=row[1],degrees=round(np.rad2deg(row[2]),2),bodyPoint=row[3],interiorSamples=row[4])
  result[name]=dict(tests=len(marks),samples=len(shell),straight=report(marks[20]),worst=report(min(marks)),minimumLock=report(marks[0]),maximumLock=report(marks[-1]))
  if races:
   probes=[]
   index=5 if name.endswith('FR') else 9
   for frames in races:
    values=[]
    for row in frames['frames']:
     steer,incline,shift,lift=row[index:index+4]
     margin,point,hits=clearance(steer,incline,shift,lift,row[1:5])
     values.append((margin,row[0],point,hits,round(np.rad2deg(steer),2)))
    gap,at,pt,hit,deg=min(values)
    margins=[[v[1],round(v[0]*1000,6)] for v in values]
    probes.append(dict(supportsMM=margins,mixed=frames['mixed'],poses=len(values),testedTicks=frames['all'],minSupportMM=round(1000.*gap,3),tick=at,point=pt,interiorAtMinimum=hit,lockDeg=deg,withOverlap=sum(1 for v in values if v[3])))
    if log:print(name,{k:v for k,v in probes[-1].items()if k!='supportsMM'},flush=True)
   result[name]['poses']=probes
 return result
def trials():
 body=APP/'cars'
 poses=json.loads((APP/'docs/SallyPose.json').read_text())
 out={}
 for k,model in [('before',body/'output/Sally.glb'),('race',body/'revision06/5.glb'),('master',body/'revision06/Sally.glb')]:
  print(k,flush=True)
  out[k]=scan(model,True,poses['poses'] if k=='race' else None)
 (APP/'docs/SallySteering.json').write_text(json.dumps(out,indent=1)+'\n')
 return out
if __name__=='__main__':
 if '--save'in sys.argv:trials()
 else:
  for path in sys.argv[1:]:
   print(path)
   scan(Path(path),True)
