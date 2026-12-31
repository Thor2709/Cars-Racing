"""Render the same technical inset on the two GLBs with a locked viewpoint.
From road/ with PX=1600. No photo files required. Boxes use the original
800-wide image frame. An inset can include a little background.
"""
from pathlib import Path
import json,os,sys
import numpy as np
root=Path(__file__).resolve().parent
details={
 14:[('bml','grille',395,320,263),('bmt','lamp',227,271,143),('bml','intake',223,376,143),
     ('bmu','rear',218,310,199),('bmm','outlet',259,380,121),('bmu','glass',399,173,422),
     ('bmj','breather',487,343,121),('bmj','wheel',361,412,259),
     ('bms','quarter',201,334,134),('bmr','mirror',266,348,115)]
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
