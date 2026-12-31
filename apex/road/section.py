"""Inspect a longitudinal section of the actual tyre hull and shell.
python section.py draft 11 FL 81.7 before-tray (offset from wheel centre, mm)
"""
from arches import *
import cairosvg
def slice_edges(P,F,s):
 v=P[F]
 vals=v[:,:,0]-s
 hit=(vals.min(1)<=0.)&(vals.max(1)>0.)
 v=v[hit];vals=vals[hit]
 edge=(vals<=0.)!=(np.roll(vals,-1,axis=1)<=0.)
 src=v[edge];dst=np.roll(v,-1,axis=1)[edge]
 return (src+(dst-src)*((s-src[:,0])/(dst[:,0]-src[:,0]))[:,None]).reshape(-1,2,3)
def section(stage,slot,which,cut,tag):
 doc,at=decode(root/stage/f'{slot}.glb')
 o=next(np.array(n['translation'])*1000. for n in doc['nodes']if n['name']==which)
 bs=list(batches(doc,at))
 tyre=np.vstack([v for node,m,v,_,_ in bs if node==which and m in ('Tyre','Rubber','Art')])-o
 poly=hull(tyre)
 r=min((d-a*abs(cut))/b for a,b,d in poly if b>1.e-6)
 if abs(cut)>=poly[0,2]or r<=0:raise ValueError(cut)
 svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="792" viewBox="0 0 960 396"><rect width="960" height="396" fill="#142438"/>']
 add=svg.append
 def text(x,y,txt,c='#f2ffff',sz=20,weight=600):
  add(f'<text x="{x}" y="{y}" font-family="DejaVu Sans" fill="{c}" font-weight="{weight}" font-size="{sz}">{txt}</text>')
 cx=470;cy=205;u=.419
 def to(y,z):return np.array([cx+z*u,cy-y*u])
 def line(a,b,c,w=1):
  x,y=a;x1,y1=b
  add(f'<path d="M{x:.2f} {y:.2f} L{x1:.2f} {y1:.2f}" stroke="{c}" fill="none" stroke-width="{w}" stroke-linecap="round"/>')
 for i in range(-11,12):line(to(560,100*i),to(-500,100*i),'#24374b')
 for i in range(-5,6):line(to(100*i,-1040),to(100*i,1040),'#24374b')
 for rr,c,s in [(r,'#254c65','#b3eaff'),]:
  if rr==0:continue
  add(f'<circle cx="{cx}" cy="{cy}" r="{rr*u:.2f}" fill="{c}" stroke="{s}" stroke-width="3"/>')
 hit=0.;contact=None
 for name,m,v,_,f in bs:
  if name!='Shell' or m not in ('Well','Rubber','Pearl base and lacquer'):continue
  seg=slice_edges(v-o,f,cut)
  for p,q in seg:
   if min(p[2],q[2])>1100 or max(p[2],q[2])<-1100:continue
   c={'Well':'#91f5d9','Rubber':'#ffc878','Pearl base and lacquer':'#92a8bb'}[m]
   line(to(*p[1:]),to(*q[1:]),c,5 if m!='Pearl base and lacquer' else 2)
   diff=q[1:]-p[1:];u0=np.clip(-np.dot(p[1:],diff)/max(diff@diff,1e-8),0.,1.)
   v=p[1:]+u0*diff
   score=min(d-a*abs(cut)-b*np.linalg.norm(v)for a,b,d in poly)
   if score>hit:hit=score;contact=to(*v)
 line((cx-13,cy),(cx+13,cy),'#d6f9fb',1.8)
 line((cx,cy-13),(cx,cy+13),'#d6f9fb',1.8)
 text(cx-51,cy+41,'Tyre limit','#d6f7ff',19)
 add('<rect x="11" y="9" width="194" height="68" fill="#142438" rx="6"/>')
 text(21,38,'FRONT LEFT','#def0ff',19)
 line((22,59),(22+100*u,59),'#def0ff',2.5)
 text(80,65,'100 mm','#def0ff',16,400)
 text(693,46,'Wheel liner','#ffc878',20)
 line((681,39),(573,39),'#ffc878',2)
 line((573,39),(535,cy-u*(431 if hit<.1 else 361)),'#ffc878',2)
 text(22,234,'Undertray','#91f5d9',19)
 line((91,247),(181,274),'#91f5d9',1.5)
 if contact is not None:
  x,y=contact
  add(f'<circle cx="{x}" cy="{y}" r="11" fill="#ff796b" stroke="#ffa096" stroke-width="3"/>')
  line((x,y),(x-94,341),'#ff8c76',2.5)
  line((x-94,341),(162,341),'#ff8c76',2.5)
  text(23,370,f'{hit:.1f} mm overlap','#ff9785',23)
 else:
  text(23,370,'Clear at rest','#91f5d9',23)
 add('</svg>')
 dst=base/'updates'/f'{tag}.png';dst.parent.mkdir(exist_ok=True,parents=True)
 cairosvg.svg2png(bytestring=''.join(svg).encode(),write_to=str(dst))
 print(dst,'tyre cut radius',r,'overlap',hit)
if __name__=='__main__':section(sys.argv[1],int(sys.argv[2]),sys.argv[3],float(sys.argv[4]),sys.argv[5])
