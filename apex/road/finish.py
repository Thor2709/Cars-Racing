from running import running
from transfer import prepare
from cabin import interior,wipes
from fittings import mirrors
from panels import exterior

def dress(b):
 b.rig={'lamps':[],'stops':[],'jets':[],'neon':[],'markers':[],'gaze':[0,1,1,1]}
 prepare(b)
 interior(b)
 from forming import interior_limits
 interior_limits(b)
 exterior(b)
 b.part='Mirrors'
 b.origins[b.part]=b.origins['Shell']
 mirrors(b)
 b.part='Shell'
 wipes(b)
 if b.slot==8:
  if getattr(b,'lift06',False):
   from type951 import front
   front(b)
  else:
   from weissach import transaxle
   transaxle(b)
 if b.slot==9:
  if getattr(b,'nose06',False):
   from type930_nose import panels
   panels(b)
  else:
   from weissach import flat_six
   flat_six(b)
 if b.slot==10:
  if getattr(b,"db5press",False):
   from db5 import panels
   panels(b)
  else:
   from newport import classic
   classic(b)
 if b.slot==11:
  if getattr(b,"nose540",False):
   from v540 import panels
   panels(b)
  else:
   from newport import v540
   v540(b)
 if b.slot==12:
  if getattr(b,'vh43',False):
   from vh43 import panels
   panels(b)
  else:
   from gaydon import vh
   vh(b)
 if b.slot==13:
  if getattr(b,'am6',False):
   from am6 import panels
   panels(b)
  else:
   from gaydon import am6
   am6(b)
 if b.slot==14:
  from dingolfing import seven
  seven(b)
 for p in getattr(b,'press',[]):p.finish()
 running(b)
