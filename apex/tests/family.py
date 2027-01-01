"""Repeat the extended force and trail check.

Usage:
 python tests/family.py BUILD_DIR REF_DIR OUT_PREFIX

See refs/tyre03.psv, refs/vehicle07.psv and refs/dynamics.py. The original
files are retained privately. python tests/rig.py defines the reduced
reference. Do not treat these sections as measured on any game car.
"""
import math,sys,hashlib,io,json,re,csv,tempfile
from pathlib import Path as P
from math import sin,cos,sqrt,atan,atan2,tan,radians
from statistics import mean
from rig import build,coeff,reference,save,rmse

def tyre_file(path):
 return {k:float(v)for k,v in re.findall(r'^[ \t]*([A-Z0-9_]+)\s*=\s*([+\-\.0-9eE]+)[\s]',path.read_text(),re.M)}

def trail(p,load,a):
 # Centered pneumatic trail from the PAC convention, longitudinal slip
 # zero, no shifts, residual aligning moment, camber or turn slip.
 f=p['FNOMIN']*p.get('LFZO',1)
 d=load/f-1
 b=abs(p['QBZ1']+d*(p['QBZ2']+d*p['QBZ3']))
 c=p['QCZ1']
 e=min(1.,p['QEZ1']+d*(p['QEZ2']+d*p['QEZ3']))
 z=b*a
 D=load*(p['QDZ1']+d*p['QDZ2'])*p['UNLOADED_RADIUS']/f
 return D*cos(c*atan(z-e*(z-atan(z))))*cos(a)
def pressure(p,n,pi):
 f=p['FNOMIN']*p['LFZO']
 d=n/f-1
 x=reference(p,1,n,0.,0.)
 y=abs(p['PKY1'])*f*(1.+p['PPY1']*pi)*sin(p['PKY4']*atan(n/(f*p['PKY2']*(1.+p['PPY2']*pi))))
 return {'Kx':x['Kx']*(1.+pi*(p['PPX1']+pi*p['PPX2'])),'Ky':y,
      'Xcap':n*x['muX']*(1.+pi*(p['PPX3']+pi*p['PPX4'])),
      'Ycap':n*x['muY']*(1.+pi*(p['PPY3']+pi*p['PPY4']))}
def circle(y,cap):return max(0.,y/cap)

def evaluate(source,index,prefix):
 filenames=['gPac','gT0','sapTire','caseT1','caseT0']
 files=[index/(a+('.html'if a=='sapTire'else'.data'))for a in filenames]
 docs=coeff(files[0],files[1])+[None]+list(map(tyre_file,files[3:]))
 text=P(__file__).with_name('family.rs').read_text()
 # Older game tags use a rational trail instead of the new shape.
 if 'fn pneumatic(' in (source/'tread.rs').read_text():track='c.pneumatic(k,angle,r,0.)'
 else:track='0.32*c.foot/(1.+0.565*(x*x+y*y))'
 with tempfile.TemporaryDirectory()as tmp:
  trial=P(tmp)/'t.rs'
  trial.write_text(text.replace('TRAIL',track))
  build(source,trial,prefix.with_suffix('.csv'))
 stats={'protocol':'Pressure and load perturbation. Three in-family examples, a narrow high-profile radial and an out-of-domain SUV example. Published parameter files and one regression, no raw tyre measurement campaign. Units are N, m and deg. Slip is dimensionless.',
   'sha':{key:hashlib.sha256(f.read_bytes()).hexdigest() for key,f in zip(filenames,files)},'results':{}}
 with prefix.with_suffix('.csv').open()as f:
  allrows=[{k:float(v)for k,v in row.items()}for row in csv.DictReader(f)]
 assert len(allrows)==5*3*9*14*16
 for family,key in enumerate(filenames):
  p=docs[family]
  focus=[r for r in allrows if r['section']==family]
  section=[r for r in focus if r['press']==1]
  check=stats['results'][key]={'count':len(section),'demand':max(math.hypot(z['X']/z['Xcap'],z['Y']/z['Ycap']) for z in focus)}
  if family==2:
   check['Kref']=[{'load':r['load'],'measuredFit':round(52000*sin(2.7*atan(0.00011*r['load']))),'game':round(r['Ky']),'lengthGame':r['Ly'],'lengthFit':round(-0.14+0.021*60/3.6+r['load']*(0.00019-.000000016*r['load']),4)} for r in section if r['slipratio']==r['slipangle']==0 and 2000<=r['load']<=6000]
   continue
  groups={};curves=[]
  def report(k,v):groups.setdefault(k,[]).append(v)
  for row in section:
   n=row['load'];k=row['slipratio'];a=radians(row['slipangle'])
   if family==0 and a and k:continue
   ref=reference(p,int(family!=0),n,k,a)
   if family>=3:
    # PAC2002 uses the angle, not its tangent. Re-evaluate the
    # centered pure equation and add the supported combined terms.
    ref=reference(p,0,n,k,a)
    if a and k:
     def w(ax,x,y):
      df=n/(p['FNOMIN']*p['LFZO'])-1
      z=p['RB'+ax+'1']*cos(atan(p['RB'+ax+'2']*x))*y
      e=p['RE'+ax+'1']+df*p['RE'+ax+'2']
      return cos(p['RC'+ax+'1']*atan(z-e*(z-atan(z))))
     ref['fx']*=w('X',k,a);ref['fy']*=w('Y',a,k)
   if k==0:
    report('lateral',(row['Y']-ref['fy'])/n)
    rt=trail(p,n,a)
    report('trail_mm',(row['trail']-rt)*1000)
    report('centredMz_Nm',row['trail']*row['Y']-rt*ref['fy'])
    if n==4000:curves.append([row['slipangle'],round(row['Y']/n,6),round(ref['fy']/n,6),round(row['trail']*1000,3),round(rt*1000,3)])
   if a==0:report('longitudinal',(row['X']-ref['fx'])/n)
   if k and a:
    report('combined',(row['Y']-ref['fy'])/n);report('combined',(row['X']-ref['fx'])/n)
   if a==k==0:
    report('Kxrel',row['Kx']/ref['Kx']-1.)
    report('Kyrel',row['Ky']/ref['Ky']-1.)
  check['rms']={k:round(rmse(v),6)for k,v in groups.items()}
  check['curve_N4000']=curves
  if family==1:
   check['pressure']=[]
   for r in focus:
    if r['slipratio']==r['slipangle']==0 and r['load']in (2500,4000,7000):
     a=pressure(p,r['load'],r['press']-1.)
     check['pressure'].append(dict(relative=r['press'],N=r['load'],game={k:round(r[k])for k in a},reference={k:round(q)for k,q in a.items()}))
  print(family,key,check['rms'])
 stats['points']=len(allrows)
 save(prefix.with_suffix('.json'),stats)
if __name__=='__main__':evaluate(*map(P,sys.argv[1:]))
