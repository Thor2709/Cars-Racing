"""Measure the painted edge panels in georeferenced source data.
The 2025 orthophoto covers a 1,600 m square with 8 cm pixels. No image is
saved by this program. Its outputs are channel statistics and fitted stations.
"""
from field import *
import zipfile,json
from scipy.ndimage import gaussian_filter1d,maximum_filter1d
def colors(z,q):
 # Only open the source tiles crossed by the local probes.
 ix=np.round(q[...,0]*12.5-.5).astype('i')
 iz=np.round(q[...,1]*12.5-.5).astype('i')
 tile=ix//2500+(7-iz//2500)*8
 result=np.zeros((*tile.shape,3),dtype='u1')
 for c in np.unique(tile):
  j,i=divmod(int(c),8)
  b=cv2.imdecode(np.frombuffer(z.read(f'tile{i}{j}.jpg'),np.uint8),cv2.IMREAD_COLOR)
  sel=tile==c
  result[sel]=b[iz[sel]%2500,ix[sel]%2500,::-1]
 return result
def scan(start,end,sign,d=np.arange(-.6,2.5,.08),step=.1):
 v=np.arange(float(start),float(end),step)
 cen,right=line(v)
 width=interp(v,road[:,5])
 probes=cen[:,None,:]+(width[:,None,None]+d[None,:,None])*sign*right[:,None]
 with zipfile.ZipFile('../../Aerial.zip') as z:
  rgb=colors(z,probes).astype('f')
 return v,d,rgb

from course import K
def analyse(v,d,rgb,k,width,begin,end):
 # Unroll the planar arc through each panel centre independently of
 # the variable offset radius at the apex of a turn.
 x=interp(v,road[:,5])+min(.74,width*.5)
 q=point(v,k*x)
 arc=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
 m=(d>=.095)&(d<width+.084)
 R,G,B=rgb.transpose(2,0,1)
 channel=(R-B)*.79+(R-G)*.21
 signal=channel[:,m].mean(1)
 u=np.arange(0,arc[-1],.071)
 t=np.interp(u,arc,v)
 signal=np.interp(u,arc,signal)
 y=signal-gaussian_filter1d(signal,17.)
 y=gaussian_filter1d(y,2)
 ok=(t>=begin+1.5)&(t<=end-1.5)
 g=np.where(ok,y,0.)
 # Dense Fourier search for a pair of panels (one orange, one white).
 count=8192
 dft=np.fft.rfft(g,n=count)
 cycles=np.fft.rfftfreq(count,.071)
 sel=(cycles>.12)&(cycles<.933)
 j=np.argmax(np.where(sel,np.abs(dft),0))
 band=np.abs(dft[j-1:j+2])
 freq=cycles[j]+.5*(band[0]-band[-1])/min(-1e-6,band[0]-2*band[1]+band[2])*(cycles[1]-cycles[0])
 power=np.mean(g[ok]*np.exp(-2j*np.pi*freq*u[ok]))
 score=abs(power)*np.sqrt(2)/np.std(y[ok]).clip(1e-5)
 pivot=-np.angle(power)/(2*np.pi*freq)
 peaks=np.flatnonzero((y==maximum_filter1d(y,max(4,int(.821/freq/.071))))&ok&(y>max(2.,abs(power)*.65)))
 residual=((u[peaks]-pivot)*freq+.5)%1-.5
 # Compare the fitted descriptor against the original single-frequency shader.
 oldPhase=(t[peaks]+1.685)/4.72
 def rms(a):return float(np.sqrt(np.mean(a**2))) if len(a)>0 else None
 stats=dict(side=k,begin=begin,end=end,width=width,period=round(1/freq,4),cycles=round(float(freq),6),
    first=round(float(pivot),5),contrast=round(float(abs(power)*2),3),r=round(float(score),3),
    samples=len(peaks),phase_rms=rms(residual),prior_rms=rms(oldPhase%1-.5))
 return stats,arc,v
def analyse_all():
 out=[];values=[]
 for k,regions in K.items():
  for begin,end,width in regions:
   v,d,rgb=scan(begin-3,end+3,k)
   stat,arc,x=analyse(v,d,rgb,k,width,begin,end)
   out.append(stat);values.append((arc,x))
   print(f"{k} {begin:4} {end:4} {stat['period']:6.3f} C {stat['contrast']:4.1f} r {stat['r']:.3f} {stat['samples']:>2}",flush=True)
 return out,values
def encode(results,values):
 # Store continuous phase rather than a wrapped angle. A triangle can
 # span the centre of an orange panel, including across a sector boundary.
 result=np.full((4096,2),-32768,dtype='<i2')
 kept=[]
 for study,(arc,v) in zip(results,values):
  lo=study['begin'];hi=study['end'];sign=study['side']
  valid=(study['r']>=.70 and study['samples']>=5 and study['contrast']>=3.
         and study['phase_rms'] is not None and study['phase_rms']<.10)
  study['matched']=bool(valid)
  if not valid:continue
  kept.append(study)
  phase=(np.interp(s,v,arc)-study['first'])*study['cycles']+.5
  mask=(s>lo-2.66)&(s<hi+2.66)
  assert np.max(abs(phase[mask]))<127
  column=int(sign>0)
  assert np.all(result[mask,column]==-32768)
  result[mask,column]=np.rint(phase[mask]*256.).astype('i2')
 # Store the measured circular error and the previous shader result separately.
 def rms(key):return round(float(np.sqrt(np.average([q[key]**2 for q in kept],weights=[q['samples']for q in kept]))),5)
 info=dict(source='PDOK 2025 orthophoto, RD New, 0.08 m per pixel',total=len(results),accepted=len(kept),
    peaks=sum(x['samples']for x in kept),prior_rms=rms('prior_rms'),current_rms=rms('phase_rms'),
    method='Spatial frequency in cycles per metre along the physical centre of each kerb strip. Orange centres matched on the aerial used for fitting, before 1/256-cycle quantization. Rejected intervals retain the earlier paint estimate.',
    records=results)
 dest=Path('../build/env/kerb06.bin')
 dest.with_suffix('.next').write_bytes(result.tobytes())
 dest.with_suffix('.next').replace(dest)
 Path('../docs/Bank06Kerbs.json').write_text(json.dumps(info,indent=1)+'\n')
 print('Accepted',len(kept),'intervals.',info['peaks'],'centres. RMS in cycles',info['prior_rms'],info['current_rms'])
if __name__=='__main__':encode(*analyse_all())
