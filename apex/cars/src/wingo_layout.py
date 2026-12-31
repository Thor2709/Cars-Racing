"""Dimensions used for both the meshes and the frozen-camera audit, in metres."""
import numpy as np
from math import pi
# Sorted from the inside out, paired right and left. Millimetres on the
# existing rake of the light bucket, see wingo_measure.joint_fit.
shift=np.array([[12,1],[28,-11],[27,-15],[19,-8],[20,-15],[6,-22],
 [11,-7],[-5,-10],[-3,-8],[5,-10],[-7,-11],[9,-7],[2,-1],[1,-9],[-2,-1]])*.001
depth=np.array([3,5,18,16,5,15,0,-3,1,-1,-16,-7,-6,-16,-21])*.001
crescent={6,7,13,14}
def projector(s,j,p):
 x,y=shift[j]
 return np.asarray(p)+[s*x,y,-.36*x-.57*y+depth[j]]
def tails():
 return [(u,.833,.0228)for u in (.686,.6135,.54)]+[(u,.767,.0228)for u in (.6625,.5895,.515)]
def back(s,u,y):
 return np.array([-.045+s*u,y,-1.802+(u-.53)*.055+(y-.8)*.223+max(0,u-.653)*.114-(s<0)*.00055])
nozzle=np.array([.594,.306,-2.248])
def shoulder(s,t):
 # Follows the edge above the A-pillar. Raised in the centre for the diffuser.
 x=-.028+s*(.466+.049*t)
 y=1.404+.0031*s-.011*t-.014*t*t
 z=.196-.043*t
 return np.stack([x,y,z],axis=-1)
blades=[
 (1.529,-1.430,-1.919,.642,.565,.577),
 (1.768,-1.448,-1.885,.621,.553,.564),
 (2.018,-1.457,-1.849,.589,.529,.54),
 (2.264,-1.464,-1.808,.557,.506,.516),
 (2.51,-1.474,-1.767,.507,.471,.48)]
def sheet(k,x,u):
 h,fore,aft,a,b,c=blades[k]
 mid=-.042+(b-c)*.5*u
 span=a+((b+c)*.5-a)*u
 # Distinct spans at the trailing ends follow the unequal fence tapers.
 y=h+.015+.012*(1-x*x)+(.018+.002*k)*(1-2*u)+.006*np.sin(u*pi)
 return np.stack([mid+x*span,y,fore+u*(aft-fore)+x*0],axis=-1)
def blade_end(k,leading):
 return sheet(k,np.array([1.,-1.]),float(not leading))
