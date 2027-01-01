"""Scheivlak and Masters kerb profiles. From track run
python scheivlak06.py --source ../dev/circuit06/sourceF [--rebuild].
The source is a pristine copy of the F survey caches and current
runtime tables before this local update. Retain that baseline.
"""
from pathlib import Path
import json,shutil,argparse
import numpy as np
import shoulder06 as sh
from shoulder06 import env,s,scan,analyse,M,N,interp,ramp,replace
from scipy.sparse import csr_matrix,eye,diags,kron
from scipy.sparse.linalg import spsolve

# Side, beginning, end, maximum width, entry and exit taper lengths.
edges=[
 (-1,1448.92,1471.26,.898,1.12,.94),
 (1,1646.12,1698.27,.678,1.47,1.66),
 (-1,1746.95,1806.04,1.974,4.62,4.14),
 (-1,1836.52,1881.82,.975,1.05,1.51),
 (1,1963.21,1987.09,1.778,3.89,4.46)]
zones=[q[:3]for q in edges]
def do_widths(old):
 base=old.copy()
 for sign,lo,hi,width,entry,exit in edges:
  idx=(s>lo-5.)&(s<hi+5.)
  width1=width*ramp(s[idx],lo,lo+entry)*ramp(s[idx],hi,hi-exit)
  base[idx,9+int(sign>0)]=np.round(width1,6)
 return base
def survey(sign,lo,hi,w,*unused):
 t,d,rgb=scan(lo-5.,hi+5.,sign,np.arange(-.12,3.39,.04),step=.08)
 y=rgb.mean(2);o=rgb[:,:,0]-rgb[:,:,2]
 band=(d>.28)&(d<.664)
 val=np.median(y[:,band],1)
 bright=(val>=194.)|((val>=160.)&(np.median(o[:,(d>.42)&(d<.784)],1)>22.))
 ix=np.flatnonzero(bright)
 parts=np.split(ix,np.flatnonzero(np.diff(t[ix])>3.7)+1)
 run=max(parts,key=len)
 q,arc,rows=analyse(t,d,rgb,sign,w,lo,hi)
 q['bright_span_m']=[round(float(t[i]),2)for i in [run[0],run[-1]]]
 q['matched']=bool(q['r']>=.70 and q['samples']>=5 and q['phase_rms']<.10)
 return q,arc,rows
def prepare(src):
 src.mkdir(exist_ok=True,parents=True)
 if not (src/'game.npz').exists():
  if interp(1653.,sh.road[:,10])>.4:raise ValueError('Provide an 06 F source directory')
  for p in [Path('cache/game.npz'),Path('cache/land.npz'),Path('../build/circuit.json'),env/'runoff.bin',env/'kerb06.bin']:
   shutil.copy2(p,src/p.name)
 sh.src=src
 sh.pts=src.parent/'Fpoints.npy'
 if not sh.pts.exists():np.save(sh.pts,sh.match())
 sh.original=np.load(src/'game.npz')['road']
 sh.revised=do_widths(sh.original)
 sh.zones=zones

def detail(t,d,y,lo,hi):
 # Shorter knots resolve the rather abrupt ends of the raised inside
 # portion at Masters. Keep the step regularised in the lateral direction.
 fine=lo>1950
 count=max(9,round((hi-lo+16)/(1.724 if fine else 3.381)))
 knots=[np.linspace(lo-8,hi+8,count+1),
  [.117,.319,.612,.898,1.079,1.281,1.539,1.791,2.048,2.41,2.84,3.54,4.14] if fine else [.117,.339,.67,.965,1.299,1.68,2.078,2.44,2.93,3.61,4.14]]
 ok=(d>.117)&(abs(y)<.44)
 a=sh.tensor(t[ok],d[ok],knots)
 yt=y[ok]
 m=len(knots[0])+2;n=len(knots[1])+1
 dx=kron(csr_matrix(np.diff(np.eye(m),n=2,axis=0)),eye(n))
 dy=kron(eye(m),csr_matrix(np.diff(np.eye(n),n=2,axis=0)))
 penalty=(.154 if fine else .58)*(dx.T@dx)+(.127 if fine else .604)*(dy.T@dy)+.0001*eye(m*n)
 wt=np.ones(a.shape[0])
 for i in range(4):
  at=a.T@diags(wt)
  c=spsolve((at@a+penalty).tocsc(),at@yt)
  wt=np.minimum(1.,.027/np.maximum(1e-8,np.abs(a@c-yt)))
 return lambda t,m:sh.tensor(t,m,knots)@c
def materials(raw):
 v=raw[:,:,2:].reshape(N,2,len(M),3)
 idx=s[:,None];d=M[None,:]
 road=sh.revised
 for sign,a,b,width,_,_ in edges:
  c=int(sign>0)
  mat=v[:,c,:,2]
  strip=(idx>=a)&(idx<=b)
  w=road[:,9+c:10+c]
  mat[strip&(d<=w+.22)]=0
  if sign==1:
   mat[strip&(d>w+.22)&(d<3.27)]=1
  if a==1746.95:
   mat[strip&(d>w+.28)&(d<13.56)]=2
  if a==1836.52:
   mat[strip&(d>w+.238)&(d<3.51)]=1

def rebuild(raw,fits):
 original=sh.original;revised=sh.revised
 src=sh.src
 assert np.array_equal(revised[:,:9],original[:,:9]) and np.array_equal(revised[:,11:],original[:,11:])
 before=np.fromfile(src/'runoff.bin','u1').reshape(N,2,-1)
 assert np.array_equal(raw[:,:,:2],before[:,:,:2])
 paint=np.fromfile(src/'kerb06.bin','<i2').reshape(N,2)
 for (sign,a,b,*rest),(q,arc,t)in zip(edges,fits):
  if not q['matched']:continue
  value=(np.interp(s,t,arc)-q['first'])*q['cycles']+.5
  mask=(s>a-4.)&(s<b+4.)
  assert abs(value[mask]).max()<127.
  paint[mask,int(sign>0)]=np.rint(value[mask]*256.).astype('<i2')
 materials(raw)
 summary=sh.terrain(raw)
 summary['rail_clearances_unchanged']=int(N*2)
 summary['changed_material_bins']=int(np.count_nonzero(before[:,:,4::3]!=raw[:,:,4::3]))
 summary['changed_kerb_width_rows']=int(np.count_nonzero(original[:,9:11]!=revised[:,9:11]))
 game=np.load(src/'game.npz')
 desc=json.loads((src/'circuit.json').read_text())
 desc['road']=revised.tolist()
 np.savez('cache/game.npz',road=revised,r=game['r'],s=game['s'],L=game['L'])
 replace(Path('../build/circuit.json'),json.dumps(desc,separators=(',',':')).encode())
 replace(env/'runoff.bin',raw.tobytes())
 replace(env/'kerb06.bin',paint.tobytes())
 return summary
if __name__=='__main__':
 p=argparse.ArgumentParser()
 p.add_argument('--source',type=Path,default=Path('cache/scheivlak06'))
 p.add_argument('--rebuild',action='store_true')
 p.add_argument('--smooth',action='store_true')
 args=p.parse_args()
 prepare(args.source)
 if not args.smooth:sh.fit=detail
 fits=[survey(*q)for q in edges]
 for q,_,_ in fits:print('colour',q,flush=True)
 vals,raw=sh.solve()
 info=dict(source='AHN6 2026 class 2 NAP returns, PDOK 2025 colour, 8 cm orthophoto.',
   test='Five folds withholding 3.5 m strips. Internal comparison outside the white lines, from 0.085 to 2.18 m beyond centreline half-width. The base road fit is retained.',
   zones=vals,paint=[q for q,_,_ in fits],widths=edges)
 if args.rebuild:
  info['mesh']=rebuild(raw,fits)
  Path('../docs/Scheivlak06Fit.json').write_text(json.dumps(info,indent=1)+'\n')
  alternate=sh.src/'smooth.json'
  if alternate.is_file():
   info['alternative_holdout_mm']=[v['holdout']['rms_mm'] for v in json.loads(alternate.read_text())['zones']]
   Path('../docs/Scheivlak06Fit.json').write_text(json.dumps(info,indent=1)+'\n')
  print(info['mesh'])
 else:
  (sh.src/('smooth.json' if args.smooth else 'fine.json')).write_text(json.dumps(info,indent=1)+'\n')
