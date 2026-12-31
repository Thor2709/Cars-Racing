from optics import *
def setup(b):
 # tinted headlight covers remain clear. Quarter windows keep their smoked finish.
 _,_,v,n,uv,f=b.part(0)
 film=f[(v[f,2].max(1)<1.49)&(v[f,1].min(1)>.885)]
 b.spec('Smoke','213040',.185,.29)
 b.add('Smoke',v-F*.002,n,film)
 # two banks of fifteen projector lamps
 projectors(b,2,'Projector','Halo')
 for s in (-1,1):
  b.tube('Mint',[[s*.28-.025,.093,.84],[s*.655-.025,.093,.82],[s*.86-.029,.097,.736],[s*.882-.027,.098,.33]],.006)
  # three pairs of skewed screws along the side skirts
  for z in [-.482,-.412,-.342]:
   b.bolt(b.surface(0,s)(.176,z,.001),s*R,.004)
 from kite import cascade,cluster,can,intake
 cascade(b);cluster(b);can(b);intake(b)



