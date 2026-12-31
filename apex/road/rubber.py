"""Build the sidewalls on the actual bead and tyre section. Tread shoulder
cuts lower the surface under a chamfered leading and trailing edge. Each
figure on the size strip is read from the corresponding axle specification.
"""
from forms import *
from scipy.interpolate import PchipInterpolator
def bridge(q,ringA,ringB,side):
 # Merge different sampling rates at the two ends of the block strip.
 # All regular-ring edge stations are retained. Connections use exactly
 # the two arrays of positions, leaving no long chords across the gap.
 x,a=ringA;y,b=ringB
 xy=np.vstack([x[:-1],y[:-1]])
 ax=a[:-1]%(2*pi);by=b[:-1]%(2*pi)
 u=np.argsort(ax);v=np.argsort(by)+len(ax)
 order=np.argsort(np.r_[ax,by])
 l,r=u[-1],v[-1];tri=[]
 for k in order:
  tri.append([l,r,k])
  if k<len(ax):l=k
  else:r=k
 tri=np.array(tri)
 A,B,C=xy[tri].transpose(1,0,2)
 n=xy-q.O;n[:,2]=q.sign*side*([.04,.91][int(len(ax)>len(by))])*q.r
 z=dot(np.cross(B-A,C-A),n[tri].mean(1))
 tri[z<0]=tri[z<0,::-1]
 q.b.add('Tyre',xy,unit(n),tri)
def tyre(q):
 b=q.b;R,r,w,N=q.R,q.r,q.w,q.N
 i=q.slot;wall=r-R;outer=q.lip
 classic=i in (10,11)
 limit=.62 if not classic else .59
 shoulder=[.006,.009,.013,.007,.006,.006,.007,.007,.006][i-8]*r
 cuts=[-.435,0,.435]if i in (8,9,11) else [-.33,.33]if i==10 else [-.49,-.161,.161,.49]
 path=[(-w*limit,r)]
 for x in cuts:
  e=[4,4.1,2.6,3.9,5.,5.3,5.,4.6,4.9][i-8]
  z=w*x
  path+=[(z-e-1,r),(z-e,r-.78),(z-e*.755,r-6.8),(z+e*.755,r-6.8),(z+e,r-.78),(z+e+1,r)]
 path.append((w*limit,r))
 if i==10:
  # The DB5 press photograph shows five zigzag channels spanning the
  # full tread, with shallow ribs running into the shoulders.
  t=np.linspace(0.,2.*pi,N+1)
  shift=(np.arange(N+1)%2-.5)*7.8
  axes=[np.full_like(t,-w*limit)]
  roll=[r]
  for c in np.linspace(-.44,.44,5):
   for delta,cut in [(-3.37,0.),(-2.68,-.84),(-1.75,-6.86),(1.75,-6.86),(2.68,-.84),(3.37,0.)]:
    axes.append(c*w+shift+delta);roll.append(r+cut)
  axes.append(np.full_like(t,w*limit));roll.append(r)
  g=q.face(np.stack(axes),np.array(roll)[:,None],t)
  b.sheet('Tyre',g,(g-q.O)*[1.,1.,0.],loop=[1])
 else:q.ring('Tyre',path)
 # Each block has a slightly different pitch. The endpoints lie on
 # regular rings to share a profile with the shoulder and sidewall.
 count=60 if q.full else 36
 if classic:count=48 if q.full else 36
 edges=np.linspace(0.,2*pi,count+1)
 edges+=.0045*np.sin(13*edges)+.0036*np.sin(7*edges)
 width=2*pi/count
 theta=np.stack([edges[:-1]+a*width for a in (.0,.009,.041,.069,.085,.249,.564)],1).ravel()
 depth=np.tile([0.,.31,1.,1.,.32,0.,0.],count)
 theta=np.r_[theta,2*pi];depth=np.r_[depth,0.]
 # Sidewall radii are fractions of the space between the bead and tread.
 # The largest bulge occurs below the shoulder, including on the DB5.
 raw=np.array([[min(w*.824,outer-7),-1.3],[outer-3.,8.4],[max(outer+.5,w*.889),13.7],
   [max(outer+.8,w*.932),wall*.224],[max(w*.978,outer+.6),wall*.352],[w,wall*.522],
   [w*.998,wall*.625],[w*.979,wall*.777],[w*.945,wall*.852],[w*.91,wall*.901]])
 raw[:,1]+=R
 raw[:,0]=np.minimum(w,raw[:,0])
 assert np.all(np.diff(raw[:,1])>0),raw
 curve=PchipInterpolator(raw[:,1],raw[:,0])
 S=np.linspace(raw[0,1],raw[-1,1],23 if q.full else 15)
 S[np.argmin(np.abs(S-raw[5,1]))]=raw[5,1]
 side=np.c_[curve(S),S]
 for sg in (-1,1):
  q.ring('Tyre',side*[sg,1],inside=sg>0)
  # The lateral cuts have depth and turn into the trailing shoulder.
  arc=theta[None,:]
  k=np.array([limit,.656,.734,.806,.858,.894,.91])
  rad=r-np.array([0.,.052,.421,shoulder*.878,wall*.036,wall*.069,wall*.099])
  rad[-1]=raw[-1,1]
  cut=[0.,1.74,5.24,5.7,5.62,2.15,0.]
  sweep=[.0,.0017,.0067,.014,.021,.027,.029]
  a=arc+np.asarray(sweep)[:,None]*(1 if i in (9,13) else sg)
  xyz=q.face(sg*k[:,None]*w,rad[:,None]-depth[None,:]*np.array(cut)[:,None],a)
  # No axial z-fighting. A meridian describes the intended outward normals.
  v=xyz-q.O;v[:,:,2]=q.sign*sg*np.linspace(0.,r*.65,len(k))[:,None]
  b.sheet('Tyre',xyz[1:-1],v[1:-1],loop=[1])
  station=np.linspace(0.,2*pi,N+1)
  bridge(q,(q.face(sg*w*limit,r,station),station),(xyz[1],a[1]),sg)
  bridge(q,(xyz[-2],a[-2]),(q.face(sg*raw[-1,0],raw[-1,1],station),station),sg)
 # Outboard side only. Set the text a fraction of a millimetre above
 # the bulge and curve the letters with the circumference.
 for y in [.213,.274,.716,.774,.827]:
  h=R+y*wall;width=.48 if y>.3 else .83
  q.ring('Rubber',[(curve(h+width)+.05,h+width),(curve(h)+.68,h),(curve(h-width)-.13,h-width)])
 if not hasattr(b,'art'):return
 for mark,angle,scale,ratio in [('rearTyre' if q.j else 'frontTyre',.15,.224,6.52),('spec',pi+.17,.211,3.42),('stamp',1.664,.263 if i==11 else .151,6.27)]:
  h=wall*scale;c=R+wall*.497
  u,v=uvgrid(32,6)
  rr=c+(v-.5)*h
  a=angle+(u-.5)*h*ratio/c
  wallpoint=q.face(curve(rr)+.78,rr,a)
  b.art(mark,wallpoint,q.axle)
 # Mould registration dots on the sidewall and paired crest marks on
 # the inner heel. These small marks use the same rubber as the bead.
 if q.full:
  for phase in [-.81,2.3,4.1]:
   t=np.linspace(phase,phase+.195,11);h=R+wall*.726
   b.tube('Shadow',q.face(curve(h)+.65,h,t),.72,4)
   for x in (phase,phase+.185):
    a=q.face(curve(h)+.51,h,x)
    b.rod('Rubber',a,a+q.axle*1.73,2.25,7)
