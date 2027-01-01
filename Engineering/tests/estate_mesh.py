"""Validate exported 06 estate meshes and the joining surfaces used to
make them. This test is not a survey or a test of real-world fit.
Run from apex. Supply a single GLB with --source for a workshop check.
"""
from pathlib import Path
import numpy as np,json,sys,argparse
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'road'))
from audit import decode,batches
from estate_p2 import P2
from estate_vf import VF
def join_test(b):
 b.surface_setup()
 gap=[];sym=[]
 for i,d in enumerate(b.ends):
  s=(b.F,b.R)[i]
  t=np.linspace(-1.,1.,561)
  a=b.top(s,t*700.)
  c=d.map(t*b.end_width[i],np.ones_like(t)*b.ridge(s))
  gap.append(np.max(abs(a-c)))
  for sg,side in b.sides.items():
   yy=np.linspace(b.floorline[-1 if i else 0][1],b.ridge(s),621)
   gap.append(np.max(abs(side.map(np.full_like(yy,s),yy)-d.map(np.full_like(yy,sg*b.end_width[i]),yy))))
  xx,yy=np.meshgrid(t*b.end_width[i],np.linspace(b.floorline[-1 if i else 0][1],b.ridge(s),75))
  v=d.map(xx,yy)
  sym.append(np.max(abs(v-v[:,::-1]*[1,1,-1])))
  assert np.min(np.diff(v[:,:,2],axis=1))>0
  assert np.max(abs(v[:,:,2]))<b.W*.5+6
 for sg,side in b.sides.items():
  x=np.linspace(b.F,b.R,401)
  gap.append(np.max(abs(side.map(x,b.ridge(x))-b.top(x,np.full_like(x,sg*700.)))))
 x,z=np.meshgrid(np.linspace(b.F,b.R,1290),np.linspace(-700.,700.,211))
 v=b.top(x,z)
 sym.append(np.max(abs(v-v[::-1]*[1,1,-1])))
 assert max(gap)<1.e-6,gap
 assert max(sym)<1.e-6,sym
 return dict(analyticMaxSeamMm=round(float(max(gap)),8),analyticMaxSymmetryMm=round(float(max(sym)),8),
  canopyMinAdvanceMm=round(float(np.min(np.diff(v[:,:,0],axis=1))),5))
def audit(path,b):
 d,read=decode(path)
 e=d['asset']['extras']
 coords={node['name']:np.array(node.get('translation',[0,0,0]))*1000. for node in d['nodes']}
 geom=list(batches(d,read))
 shell=np.vstack([v for node,m,v,n,f in geom if node=='Shell'])
 exterior=np.vstack([v for node,m,v,n,f in geom if node in ['Shell','Fittings','Mirrors']])
 tyres={k:np.vstack([v for node,m,v,n,f in geom if node==k and m=='Tyre']) for k in ['FL','FR','RL','RR']}
 l,w,h,wb,fa,tf,tr=b.spec['dimensions']
 v=coords
 measured=[np.ptp(shell[:,2]),np.ptp(shell[:,0]),shell[:,1].max(),v['RL'][2]-v['FL'][2],v['FL'][2]-shell[:,2].min(),v['FR'][0]-v['FL'][0],v['RR'][0]-v['RL'][0]]
 err=np.array(measured)-[l,w,h,wb,fa,tf,tr]
 assert abs(err).max()<.01,err
 assert len(e['windows'])==8
 tyre_bottom={name:round(float(x[:,1].min()),4) for name,x in tyres.items()}
 assert max(abs(v)for v in tyre_bottom.values())<1.1,tyre_bottom
 for k in tyres:
  assert np.max(abs(coords['Upright'+k]-coords[k]))<.01
 rig=next(nd for nd in d['nodes']if nd['name']=='Shell')['extras']['rig']
 assert len(rig['lamps'])==len(rig['stops'])==2
 assert all(p[2]<-1.6 for p in rig['lamps'])and all(p[2]>1.8 for p in rig['stops'])
 assert np.isfinite(np.array(rig['jets'])).all()
 for label in e['inlays']:assert label['count']>2
 assert len(e['inlays'])>=5
 assert {k['name']for k in d['materials']}>=set(['Headlamps','Full beam','Brake','Dual','Daylight'if b.slot==16 else 'Fog lamp','Reverse','Plate lamp'])
 return dict(triangles=sum(len(f)for nd,m,v,n,f in geom),vertices=sum(len(v)for nd,m,v,n,f in geom),bytes=path.stat().st_size,
  shellMm=np.round(measured,3).tolist(),targetsMm=b.spec['dimensions'],initialMm=e['originalDeviationsMm'],
  widthWithMirrorsMm=round(float(np.ptp(exterior[:,0])),2),heightWithRailsMm=round(float(exterior[:,1].max()),2),
  rollingLowPointsMm=tyre_bottom,windows=len(e['windows']),badges=len(e['inlays']),rig={k:len(rig[k])for k in ['lamps','stops','jets']})
if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('--source',type=Path)
 parser.add_argument('--vf',action='store_true')
 parser.add_argument('--write',action='store_true')
 args=parser.parse_args()
 d=base/'road/revision06';body=VF()if args.vf else P2()
 tag='VF' if args.vf else 'P2'
 r=dict(scope='Sewn analytic outer boundaries checked at samples. Tessellation, internal gaps and occlusion require separate tests. Rounding reflects export precision, not accuracy against the real car.',surfaces=join_test(body))
 for path in ([args.source]if args.source else [d/f'{body.slot}-{v}.glb' for v in ['race','master']]):r[path.stem]=audit(path,body)
 print(json.dumps(r,indent=1))
 if args.write:
  assert not args.source
  (base/f'docs/{tag}Mesh.json').write_text(json.dumps(r,indent=1)+'\n')
