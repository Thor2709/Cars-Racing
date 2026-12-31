"""Render the same technical inset on the two GLBs with a locked viewpoint.
From road/ with PX=1600. No photo files required. Boxes use the original
800-wide image frame. An inset can include a little background.
"""
from pathlib import Path
import json,os,sys
import numpy as np
root=Path(__file__).resolve().parent
details={
 12:[('vtf','grille',395,348,276),('vtf','lamp',273,305,131),('vtg','exhaust',280,330,169),('vta','strake',391,350,142)],
 13:[('vtf','grille',400,338,457),('vtf','lamp',198,247,161),('vtg','exhaust',577,359,204),('vta','strake',496,277,131)]
}
def crop(c,x,y,width):
 sc=500/width
 return [*c[:4],c[4]*sc,*([250,150]+(np.asarray(c[5:]).reshape(-1,2)-[x,y])*sc).ravel()]
def render():
 os.chdir(root.parent/'cars')
 sys.path.insert(0,str(root.parent/'cars/src'))
 from proof import draw,load
 read=lambda p:json.loads(p.read_text())
 for slot,frames in details.items():
  for stage,title in [('../dev/coach04/output','before'),('output','after')]:
   os.environ['COACHWORK']=str(root/stage/f'{slot}.glb')
   for state in ('fixed',):
    obj,res,_=load(slot,True)
    for study,detail,x,y,w in frames:
     lens=read(root/(study+'-lenses.json'))[str(slot)]
     if lens['pose']!=state:continue
     c=crop(lens['camera'],x,y,w)
     assert len(c)==9
     target=root.parent/'dev/road05'/study/str(slot)
     target.mkdir(exist_ok=True,parents=True)
     draw(obj,c,True).save(target/(title+'-'+detail+'.jpg'),quality=95,subsampling=0)
     print(slot,detail,title,flush=True)
    for r in res:r.release()
if __name__=='__main__':render()

