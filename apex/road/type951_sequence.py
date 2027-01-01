"""Reproduce the in-game 944 cover motion in locked workshop views.
The comparison uses identical time fractions. The old hidden-at-rest pose
is intentionally preserved, including its intersection during travel.
"""
from type951_view import base,crop
import json,os,sys
def sequence(path,suffix):
 sys.path.insert(0,str(base/'cars/src'))
 os.chdir(base/'cars')
 from proof import draw,load
 dest=base/'media/road/06'
 dest.mkdir(parents=True,exist_ok=True)
 os.environ['COACHWORK']=str(path)
 cam=json.loads((base/'docs/Type951Cameras.json').read_text())['views']['pgd']['lens']
 lens=crop(cam,[253.,345.],198.)
 for frac in (0,25,50,75,100):
  os.environ['POD_RISE']=str(frac*.01)
  model,resources,_=load(8,True)
  draw(model,lens,True).save(dest/('951-'+suffix+'-%03d.jpg'%frac),quality=96,subsampling=0)
  for item in resources:item.release()
  print(suffix,frac,flush=True)
if __name__=='__main__':
 for suffix,model in [('before','output/8.glb'),('after','revision06/8-master.glb')]:
  if len(sys.argv)<2 or suffix in sys.argv:sequence(base/'road'/model,suffix)
