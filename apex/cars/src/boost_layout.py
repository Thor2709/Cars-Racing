"""Common hardware locations in metres before the car-wide deformation."""
import numpy as np
def unit(a):return np.asarray(a)/np.linalg.norm(a)
def stop_bank(s):
 # Preserve the corner radius on the underlying lens. The insert is
 # recessed at the outer edge, sitting inside the painted bumper.
 data=[(.366,.685,-1.556,.0365),(.464,.742,-1.546,.036),(.594,.717,-1.531,.0586)]
 return [(np.array([s*x,y,z]),unit([s*.128,.121,-1.]),r)for x,y,z,r in data]
def strip(s):return np.array([s*.468,.661,-1.546])
def stamp(s,revision=True):
 if not revision:return .4985,0.
 # Same winding station on both smaller bottles. Keep mirror symmetry
 # for this trial rather than forcing the occluded third graphic.
 return (.588,.104*s) if s else (.536,.047)
def flange(s):
 return np.array([s*.536,.238,-1.9]),unit([s*.021,.031,-1.])
def lip(s):
 return np.array([s*.26,.62,-1.522])
def foil_profile(x,f,top=True,stage=True):
 # Pivot each foil about its existing pillar. Correct the deeper outer
 # chords independently from the middle. The controls are in metres.
 l=abs(x)
 z=-1.548-.105*l**1.72-(.687-.054*l)*f if top else -1.399-.071*l**1.7-(.525-.016*l)*f
 y=1.002+.049*l**2+.189*f+.038*f*f+.017*np.sin(np.pi*f)-.016*l*l*f if top else .908+.014*l**2+.043*f-.007*f*f
 if stage:
  a=f**1.34
  y=y+(a*(.102+.066*l*l) if top else a*(.066+.011*l*l))
  z=z-(.069*a if top else .012*a)
 return np.stack((x*(1.179-.039*f if top else .938-.014*f),y,z),axis=-1)
