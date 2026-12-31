"""Quantify the local comparisons with 05. Report both frames separately."""
from boost_measure import *
from boost_layout import *
def stats(target,p):
 e=np.linalg.norm(p-target,axis=1)
 return dict(mean=round(e.mean(),3),distances=e.round(3).tolist(),predicted=p.round(3).tolist(),residual=(p-target).round(3).tolist())
def m05():
 # The row extends from 0.451 to 0.571 in 8 mm increments at three heights.
 bar=[-.511,np.mean([.662,.671,.681]),-1.562+(.511-.37)*.14]
 return np.array([*lamps(True)[:3],bar])
def m06():return np.array([*[p for p,a,r in stop_bank(-1)],strip(-1)])
def sides(ob,pose,j,rng,n=64):
 target=np.asarray(ob['sample'])[[0,1,2,3 if j else 4]]
 live=stats(target,proj(m05(),pose));stage=stats(target,proj(m06(),pose))
 noise=[]
 for _ in range(n):
  c=fit_plate(dict(ob,plate=np.asarray(ob['plate'])+rng.uniform(-2,2,(4,2))))
  noise.append([stats(target,proj(pts,c))['mean']for pts in [m05(),m06()]])
 noise=np.asarray(noise)
 check=dict(better=int(np.count_nonzero(noise[:,0]>noise[:,1])),count=n,
            q05q50q95=np.percentile(noise,[5,50,95],axis=0).round(3).tolist())
 return dict(ref=ob['ref'],live=live,proposed=stage,
   plate=stats(np.asarray(ob['plate']),proj(plate(),pose)),sensitivity=check)
def sleeves(ob,pose):
 result=dict(ref=ob['ref'])
 for label,test in [('live',False),('proposed',True)]:
  points=[tank_marks(s,*stamp(s,test))[2]for s in [1,0,-1]]
  result[label]=stats(np.asarray(ob['art']),proj(points,pose))
 return result
def wing(ctr,pose):
 result={}
 for top,key in [(True,'redTop'),(False,'redBase')]:
  target=np.asarray(ctr[key])
  result[key]={}
  for label,stage in [('live',False),('proposed',True)]:
   edge=foil_profile(np.linspace(1,-1,401),1.,top,stage)
   curve=proj(edge,pose)
   assert np.all(np.diff(curve[:,0])>0)
   assert target[:,0].min()>curve[0,0] and target[:,0].max()<curve[-1,0]
   error=np.interp(target[:,0],curve[:,0],curve[:,1])-target[:,1]
   result[key][label]=dict(mean=round(np.abs(error).mean(),3),delta=error.round(3).tolist())
 print('wing',result)
 return result
def measure():
 obs=read('boost06.json')
 lens=read('boost06-camera.json')
 rng=np.random.default_rng(20263112)
 pack=dict(guide='Mean Euclidean offset at source resolution. Compare the three rings in order of increasing absolute x followed by the strip, all on camera right. The four corners constrain each solve. Sensitivity refits 64 times with independent uniform +-2 px offsets to each corner, summary columns live and proposed. The bottle marks compare the mathematical decal centres. Measurements guided the design.',
    sides=[sides(ob,lens[ob['ref']],j,rng) for j,ob in enumerate(obs['sides'])],
    tanks=sleeves(obs['bottles'],lens[obs['bottles']['ref']]))
 for v in [*pack['sides'],pack['tanks']]:
  print(v['ref'],v['live']['mean'],v['proposed']['mean'],v['live']['distances'],v['proposed']['distances'],v['proposed']['residual'],v.get('sensitivity'))
 pack['wing']=wing(obs['sides'][1],lens[obs['sides'][1]['ref']])
 pack['guide']+=' The wing subsection measures vertical distance to the two trailing-edge curves at six observed columns in 2274. Association with the upper and lower trailing edges is an interpretation. The original unlit edge has no equivalent light centre. The leading edges and end plates are excluded.'
 return pack
if __name__=='__main__':
 (root.parent/'docs/BoostMeasurement.json').write_text(json.dumps(measure(),indent=1)+'\n')
