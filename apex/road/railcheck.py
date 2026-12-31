"""Measure slope continuity on the door/quarter panel surface.
This deliberately excludes the glass seals, the base return hidden under
the shoulder, and the front and back panel terminations.
"""
from upper import *
from body import Body
def rail_angle(b,x):
 # Compare the actual outward normals on either side of the same edge.
 # Compare only exposed sheet. Some ends disappear into the bonnet.
 h=.1
 edge=b.roof_skin(x,1)
 v=b.roof_skin(x+h,1)-b.roof_skin(x-h,1)
 q=b.roof_skin(x,1.-.00002)-edge
 z=b.pane_side(edge[:,0],edge[:,1]-h)
 a=unit(np.cross(v,q));k=unit(np.cross(v,edge-z))
 degree=np.rad2deg(np.arccos(np.clip(np.abs(dot(a,k)),0.,1.)))
 ok=edge[:,1]>b.rail_floor(edge[:,0])+30.
 return round(float(degree[ok].max()),4)
def check(i,verbose=False):
 b=Body(i)
 x=np.linspace(b.roofStart+145,b.roofEnd-142,221)
 b.unroll=PchipInterpolator(x+b.arc_shift(x),x)
 y0=b.rail_floor(x);y1=b.edge_top(x)
 X,Y=np.meshgrid(x,np.arange(738.,b.H,1.))
 Z=b.pane_side(X,Y)[...,2]
 angles=np.rad2deg(np.arctan(np.diff(Z,axis=0)))
 change=np.abs(np.diff(angles,axis=0))
 where=(Y[1:-1]>y0+18)&(Y[1:-1]<y1-12)
 change[~where]=0
 r,c=np.unravel_index(np.argmax(change),change.shape)
 q=change[where]
 d={'slot':i,'outerSeamDegrees':rail_angle(b,x),'maximumDegreesPerMillimetre':round(q.max(),3),'p99':round(np.percentile(q,99),3),'peakX':round(x[c]),'peakY':round(Y[r+1,c]),'samples':int(len(q))}
 if verbose:print(d,flush=True)
 return d
if __name__=='__main__':
 import sys,json
 reports=[check(i,True) for i in range(8,15)]
 if len(sys.argv)>1:
  (root.parent/'dev/road05'/sys.argv[1]/'rail-slope.json').write_text(json.dumps(reports,indent=2)+'\n')

