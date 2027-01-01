"""Detailed rolling units. Units are mm except nominal bead diameters and
rim widths, which follow the corresponding tyre conventions. The z argument
in face() is the distance outboard from the centre of the tread.
"""
from forms import *
import json
options=json.loads((root/'rolling.json').read_text())
class Rolling:
 def __init__(self,b,corner,key):
  self.b=b;self.key=key;self.slot=i=b.slot
  self.full=b.detail>1
  self.spec=options[i-8]
  assert self.spec['slot']==i
  b.part=key;self.O=b.origins[key]
  self.j=j=corner//2
  self.sign=1 if corner%2 else -1
  self.axle=P(0,0,self.sign)
  self.r=b.rad[j];self.w=b.tyres[j,0]*.5
  self.R=b.rim[j]
  self.N=120 if self.full else 72
  self.bead=self.spec['section'][j]*12.7
  self.lip=self.bead+9.
  self.c=self.lip-self.spec['recess'][j]
  self.disc=b.spec['discs'][j]*.5
  # Room for the inner pad, the web and a path to the mounting face.
  self.width=self.spec['discWidth'][j]
  self.pcd=self.spec['pcd']*.5
  self.offset=self.c-[60,56,68,79,66,71,76,55,53][i-8]
  if i==9:self.offset-=6
  if i==14:self.offset=float(b.spec['installedOffset'][j])-12.4
  self.bell=min(self.disc*.58,93.)
  self.brakeangle=self.spec['caliper'][j]
 def ring(self,m,profile,n=None,**opts):
  self.b.lathe(m,self.O,self.axle,profile,n if n is not None else self.N,**opts)
 def face(self,z,r,a):
  return self.O+P(r*np.sin(a),r*np.cos(a),self.sign*z)
 def cart(self,xy,z):
  return self.O+P(xy[...,0],xy[...,1],self.sign*z)
 def point(self,a,dx,y,z):
  x=dx*np.cos(a)+y*np.sin(a);h=y*np.cos(a)-dx*np.sin(a)
  return self.O+P(x,h,self.sign*z)
 def pin(self,m,a,r,z,d,diameter,n=8):
  self.b.rod(m,self.face(z,r,a),self.face(z+d,r,a),diameter*.5,n)
 def mark(self):
  # The verifier extracts the submitted wheel faces, separately from the
  # rotating brake discs. This makes spoke clearance measurable at any angle.
  return {m:sum(len(l[0]) for l in parts)for (node,m),parts in self.b.geo.items() if node==self.key}
 def build(self):
  from rubber import tyre
  from brakes import rotor,calliper
  from alloys import rim
  tyre(self)
  a=self.mark()
  rotor(self);calliper(self)
  assert self.b.part==self.key
  c=self.mark()
  rim(self)
  d=self.mark()
  def span(p,q):
   return {m:[p.get(m,0),q[m]] for m in q if q[m]>p.get(m,0)}
  self.b.rolling[self.key]=dict(rotor=span(a,c),casting=span(c,d),discFrontMM=float(self.offset),discWidthMM=self.width,lipMM=float(self.lip))
def running(b):
 b.rolling={}
 for j,k in enumerate(['FL','FR','RL','RR']):Rolling(b,j,k).build()
 b.part='Shell'
