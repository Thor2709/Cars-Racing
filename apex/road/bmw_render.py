"""Render a candidate isolated to dev for direct comparison to the live master.
Use PX=1770 python bmw_render.py trial after preparing newrender.py views."""
from pathlib import Path
import sys,os,json
from bmw_detail import crop,details
def main(rev):
 root=Path(__file__).resolve().parent
 os.chdir(root.parent/'cars')
 sys.path.insert(0,str(root.parent/'cars/src'))
 os.environ['COACHWORK']=str(root.parent/'dev/bmw06'/rev/'14.glb')
 from proof import draw,load
 read=lambda path:json.loads(path.read_text())
 obj,res,pts=load(14,True)
 try:
  for letter in (sys.argv[2]if len(sys.argv)>2 else 'arsuempqgbfcdhijklnot'):
   tag='bm'+letter
   folder=root.parent/'dev/road05'/tag/'14'
   frame=read(folder/'framing.json')
   lens=read(root/(tag+'-lenses.json'))['14']['camera']
   shots={'car':frame['car']}
   if letter in 'bmsregu':shots.update(frame)
   for study,title,x,y,w in details[14]:
    if study==tag:shots[title]=crop(lens,x,y,w)
   for title,c in shots.items():
    path=folder/(rev+'-'+title+'.jpg')
    temp=path.with_suffix('.building.jpg')
    draw(obj,c,True).save(temp,quality=95,subsampling=0)
    temp.replace(path)
   print(tag,*shots,flush=True)
 finally:
  for r in res:r.release()
if __name__=='__main__':main(sys.argv[1] if len(sys.argv)>1 else 'trial')
