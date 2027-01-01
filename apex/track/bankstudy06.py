"""Photographic checks and AHN cross slopes, run under apex/track.
The windows are local regressions on the original survey, not a second survey.
The camera fit does not use sponsorship board locations as ties.
"""
from bowls import *
from bank06 import points
import struct
def bank():
 q=points()
 t,x,y,intensity=q.T
 width=interp(t,road[:,5])
 z=interp(t,road[:,2])
 def slope(s,lateral):
  i=(abs(t-s)<2.5)&(abs(x/width-lateral)<.124)&(abs(x)<width-.14)
  assert i.sum()>90
  vals=interp(t[i],road)
  d=x[i]
  # At each region replace the varying centreline grade first, then
  # fit residual longitudinal slope, crossfall, and a constant.
  reg=np.stack([np.ones(i.sum()),t[i]-s,d],1)
  ha=y[i]-z[i]
  hb=height(t[i],x[i])-z[i]
  fit=lambda u,a:np.linalg.lstsq(reg[a],u[a],rcond=None)[0]
  sample=abs(ha-reg@fit(ha,slice(None)))<.086
  assert sample.sum()>90
  return [int(sample.sum()),*[round(float(np.degrees(np.arctan(fit(h,sample)[2]))),3)for h in [ha,hb]]]
 return {str(s):[slope(s,x)for x in (-.828,0.,.828)]for s in [765.,775.,785.,795.,805.,815.,825.]}
def cameras():
 out={}
 for key,cam in [('n087',bowl()),('e005',gerlach())]:
  a=cam.solve(False)
  result={}
  for n,p,q,w in a.wire:
   uv=cam.uv(a.a,p)
   u=uv[:-1];d=uv[1:]-u
   v=q[:,None,:]-u
   t=((v*d).sum(-1)/np.maximum((d*d).sum(-1),1.e-7)).clip(0.,1.)
   e=v-d*t[...,None]
   err=np.sqrt(np.min((e**2).sum(-1),axis=1))
   result[n]=[int(len(err)),round(float(np.median(err)),3),round(float(err.max()),3)]
  pts={n:(cam.uv(a.a,p)-q).round(2).tolist() for n,p,q,w in a.ties}
  out[key]=dict(camera=cam.args(),width=a.w,height=a.h,lines=result,point_offsets_px=pts)
 # Ends are separate observations. Keep the sign base solve out
 # of the camera constraints and test actual terrain grade separately.
 def board(v,d):
  return a.uv(a.a,edge(v,-1,d))
 out['e005']['markers']=[dict(pixel=xy,s=s,d=d,projected_polynomial=board(s,d).round(2).tolist())for s,d,xy in [(540.25,3.07,[675,316]),(585.29,3.26,[1094,481])]]
 return out
def terrain():
 mesh=np.load('cache/land.npz')
 data=Path('cache/land.bin').read_bytes()
 nv=nf=tiles=top=0
 start=0;e_max=0
 while start<len(data):
  sx,sz,n,nn=struct.unpack_from('<iiII',data,start)
  start+=16
  v=np.frombuffer(data,dtype=np.uint8,offset=start,count=16*n).reshape(n,16)
  start+=n*16+nn*2
  t=(v[:,10:12].copy().view('<u2').ravel().astype(np.int32)+65536*(v[:,14].astype(np.int32)&127))/64-660
  assert (t>=-660.001).all() and (t<=L-659.99).all()
  nv+=n;nf+=nn//3;tiles+=1;top+=int(np.count_nonzero((t<-400.)|(t>=623.984375)))
 p=mesh['v'][:,::2];t,x=station(p);t=(t+660)%L-660
 tick=np.rint((t+660)*64).astype(np.uint32)
 e_max=np.max(abs(t-(tick/64-660)))
 assert e_max<1/128+.0000001
 return dict(tile_count=tiles,local_vertices=nv,triangles=nf,formerly_saturated=top,tick_mm=15.625,max_rounding_mm=round(float(e_max*1000),5))
def main():
 out=dict(camera_legend='Origin and look target in game metres, vertical FOV in degrees, roll in radians. For each polyline, sample count, median and maximum error in source pixels on the calibration set.',
   cameras=cameras(),station_encoding=terrain(),slope_legend='Five metre windows centred on station in metres. Each list shows inside, middle and outside. Each row gives return count after trimming, AHN6 and model crossfall in degrees, from a local plane on both sets. The outer bands are centred at 82.8% of the distance to the edge.',slopes=bank())
 Path('../docs/Bank06Study.json').write_text(json.dumps(out,indent=1)+'\n')
 print(out['station_encoding']);print(out['cameras']);print(out['slopes'])
if __name__=='__main__':main()
