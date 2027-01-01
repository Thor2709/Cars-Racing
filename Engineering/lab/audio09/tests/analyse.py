"""Compare raw 16-bit renders. Use stdlib wave and NumPy, no measurement normalization."""
import csv,sys,json,math,statistics as st,wave
from pathlib import Path as P
import numpy as np
def signal(file):
 with wave.open(str(file),'rb')as a:
  fs=a.getframerate()
  assert a.getsampwidth()==2 and a.getnchannels()==2
  x=np.frombuffer(a.readframes(a.getnframes()),'<i2').reshape((-1,2)).astype(float)/32768
 return x,fs
def spectrum(x,fs):
 w=np.hanning(len(x))
 p=(abs(np.fft.rfft(x*w[:,None],axis=0))**2).sum(1)/(len(w)*(w*w).sum())
 p[0]*=.5
 if len(w)%2==0:p[-1]*=.5
 f=np.fft.rfftfreq(len(w),1/fs)
 return f,p
def db(q):return round(10*math.log10(max(1e-14,float(q))),3)
def stats(folder):
 runs=json.loads((folder/'bench.json').read_text())
 for a in runs:
  prefix='%02d-%s'%(a['id']+1,a['kind'])
  x,fs=signal(folder/(prefix+'.wav'))
  assert len(x)==round(fs*a['duration'])and fs==a['fs']and a['guard']==0
  rpm={'steady':3000,'idle':a['idle'],'full':a['red']*.9}.get(a['kind'],None)
  span=(.5,1.5) if rpm else (1.57,2.22)if a['kind'].startswith('rub')else(.62,a['duration']-.15)
  s=x[round(span[0]*fs):round(span[1]*fs)]
  f,p=spectrum(s,fs)
  dominant=int(np.argmax(p))
  a['dominant_hz']=round(float(f[dominant]),2)
  a['rms_dbfs']=db((s**2).mean())
  a['above_800_pct']=round(float(p[f>=800].sum()/max(1e-12,p.sum())*100),4)
  a['dc']=float(abs(s.mean(0)).max())
  a['step_max']=float(abs(np.diff(x,axis=0)).max())
  if rpm:
   hz=rpm/120*a['n']
   a['firing_hz']=round(hz,2)
   a['event_error']=round(a['events']-hz*a['duration'],3)
   a['firing_dbfs']=db(p[abs(f-hz)<2].sum())
   a['order_pct']=round(100*float(p[abs(f-hz)<2].sum()/max(1e-12,p.sum())),5)
   # A V8 bank or resonant pipes can put another order above the firing line.
   a['highest_order']=round(float(f[dominant]/(rpm/60)),2)
   a['closest_peak']=round(float(f[abs(f-hz)<4][p[abs(f-hz)<4].argmax()]),2)
  if a['kind'].startswith('rub'):
   r=list(csv.DictReader(open(folder/(prefix+'.csv'))))
   a['theory_first_hz']=float(r[len(r)//3]['tread_Hz'])
   a['rub_dbfs']=db(p[(f>=850)&(f<3200)].sum())
  if a['kind']=='cut':
   r=list(csv.DictReader(open(folder/(prefix+'.csv'))))
   a['events_last_half_second']=int(r[-1]['events'])-int(r[int(.75*len(r))]['events'])
 (folder/'results.json').write_text(json.dumps(runs,indent=1)+'\n')
 return runs
def summary(vals):
 for k in ('sweep','steady','idle','full'):
  a=[x for x in vals if x['kind']==k]
  if not a:continue
  print(k,*[(t,round(min(q[t] for q in a),3),round(max(q[t]for q in a),3))for t in ['rms_dbfs','peak','above_800_pct','median_pct','step_max']])
 for x in vals:
  if x['kind'] in ('idle','steady'):
   print(x['id'],x['kind'],x['dominant_hz'],x['firing_hz'],x['firing_dbfs'],x['rms_dbfs'],x['above_800_pct'],x['event_error'])
  elif x['kind'].startswith('rub'):print(x['kind'],x['dominant_hz'],x['rub_dbfs'],x['rms_dbfs'])
if __name__=='__main__':
 for filename in sys.argv[1:]:
  print(filename)
  summary(stats(P(filename)))
