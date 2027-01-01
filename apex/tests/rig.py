"""Build a read-only steady-state test from a specified Rust engine tree.
Reference files are public Project Chrono example parameters. They do not
identify the tyres fitted to the cars in this game. See docs/Dynamics07.md.
"""
from pathlib import Path as P
import argparse, json, os, tempfile, subprocess, math, csv, re, hashlib
from math import exp,sin,atan,cos,tan,pi,radians,atan2,sqrt
def build(base,test,output):
 with tempfile.TemporaryDirectory()as tmp:
  tmp=P(tmp)
  for f in [*base.glob('*.rs'),base/'packed',base/'env']:
   if f.name!='engine.rs':(tmp/f.name).symlink_to(f.resolve())
  exe=tmp/'data'
  (tmp/'engine.rs').write_text((base/'engine.rs').read_text()+'\n'+test.read_text()+'\n')
  subprocess.run(['rustc','-A','dead_code','-C','opt-level=2','engine.rs','-o',str(exe)],cwd=tmp,check=True)
  with output.open('wb')as out:subprocess.run([str(exe)],stdout=out,check=True)
def coeff(pac,mf):
 a={k:float(v)for k,v in re.findall(r'^([A-Z0-9_]+)\s*=\s*([+\-\.0-9eE]+)\s',pac.read_text(),re.M)}
 other=json.loads(mf.read_text())
 b={k:float(v)for sec in other.values()if type(sec)==dict for k,v in sec.items()if isinstance(v,(float,int))}
 assert a['FNOMIN']==4850 and a['LFZO']==0.81 and b['FITTYP']==62
 return [a,b]
def reference(p,idx,N,k,a):
 # Reduced, sign-folded, offset-free evaluation of public parameter sets
 # at zero camber and nominal pressure. Intentionally excludes vertical
 # and horizontal shifts and asymmetry to compare symmetric shape only.
 nominal=p['FNOMIN']*p.get('LFZO',1)
 dfz=(N-nominal)/nominal
 Dx=N*(p['PDX1']+dfz*p['PDX2'])
 Dy=N*(p['PDY1']+dfz*p['PDY2'])
 Kx=N*(p['PKX1']+dfz*p['PKX2'])*exp(dfz*p['PKX3'])
 Ky=abs(p['PKY1'])*nominal*sin(p.get('PKY4',2)*atan(N/(nominal*p['PKY2'])))
 Cx=p['PCX1'];Cy=p['PCY1']
 Ex=p['PEX1']+dfz*(p['PEX2']+dfz*p['PEX3'])
 Ey=p['PEY1']+dfz*p['PEY2']
 def curve(D,K,C,E,t):
  x=t*K/(C*D)
  return D*sin(C*atan(x-E*(x-atan(x))))
 fx=curve(Dx,Kx,Cx,Ex,k)
 fy=curve(Dy,Ky,Cy,Ey,a if idx==0 else tan(a))
 # The Sedan parameter file supplies pure slip only. Do not substitute
 # guessed combined-slip coefficients in that comparison.
 if idx==1:
  def factor(axis,x,y):
   b=p['RB'+axis+'1']*cos(atan(p['RB'+axis+'2']*x))
   c=p['RC'+axis+'1'];e=p['RE'+axis+'1']+dfz*p['RE'+axis+'2']
   z=b*y
   return cos(c*atan(z-e*(z-atan(z))))
  fx*=factor('X',k,tan(a))
  fy*=factor('Y',tan(a),k)
 return dict(fx=fx,fy=fy,Kx=Kx,Ky=Ky,muX=Dx/N,muY=Dy/N)
def rmse(z):return sqrt(sum(y*y for y in z)/max(1,len(z)))
def save(p,obj):p.write_text(json.dumps(obj,indent=1,ensure_ascii=False)+'\n')
def main():
 parser=argparse.ArgumentParser()
 parser.add_argument('build',type=P)
 parser.add_argument('pac',type=P)
 parser.add_argument('mf',type=P)
 parser.add_argument('prefix',type=P)
 opts=parser.parse_args();power=opts.prefix
 build(opts.build,P(__file__).with_name("rig.rs"),power.with_suffix('.csv'))
 A=coeff(opts.pac,opts.mf)
 rows=[]
 with power.with_suffix('.csv').open()as f:
  for row in csv.DictReader(f):
   z={k:float(x)for k,x in row.items()}
   idx=int(z['set']);N=z['N'];t=z['argument'];axis=int(z['axis'])
   if idx==2 or idx==0 and axis>=2:continue
   k=t if axis!=1 else 0.
   a=[0,t,atan(0.05241),atan(.14054)][axis]
   ref=reference(A[idx],idx,N,k,a)
   rows.append((idx,N,axis,t,z,ref))
 output=dict(rig='Centred symmetric sections only. MC means model comparison. These are parameter files for generic tyres. Not individual vehicle tests.',source=[{'size':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}for p in [opts.pac,opts.mf]],length=len(rows),summary={},curves=[])
 for idx,axes in [(0,2),(1,4)]:
  for ax in range(axes):
   data=[r for r in rows if r[0]==idx and r[2]==ax]
   fields=('fx',)if ax==0 else ('fy',)if ax==1 else ('fx','fy')
   errors=[(row[k]-ref[k])/N for _,N,_,t,row,ref in data for k in fields]
   errs=[(row[k]-ref[k])/N for _,N,_,t,row,ref in data if t<=.205 for k in fields]
   widths={}
   for load in (2000,4000,6000):
    point=[(t,row,ref)for _,N,_,t,row,ref in data if N==load]
    widths[load]={}
    for k in fields:
     pts=widths[load][k]=[[round(a,5),round(b[k]/load,5),round(c[k]/load,5)] for a,b,c in point[::2]]
     output['curves'].append({'tyre':idx,'axis':ax,'N':load,'channel':k,'values':pts})
   _,_,_,_,z,r=next(y for y in data if y[1]==4000)
   summary={'points':len(data),'forceOverLoadRMSE':round(rmse(errors),5),'nearPeakAndBelow':round(rmse(errs),5),'K4kN':[[round(x['Kx']),round(x['Ky'])]for x in [z,r]]}
   output['summary'][str(idx)+'-'+str(ax)]=summary
   print(idx,ax,summary['forceOverLoadRMSE'],summary['nearPeakAndBelow'],summary['K4kN'])
 save(power.with_suffix('.json'),output)
if __name__=='__main__':main()
