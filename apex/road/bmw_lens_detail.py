"""Detail captures for the second G11 study. Always render the mesh."""
from bmw_detail import root,crop,os,json,sys
targets=[
 ('bml','nose',258,321,224), ('bmf','fog',187,273,128), ('bmt','head',249,283,202),
 ('bmg','bar',307,265,172), ('bmm','red',274,258,178), ('bmu','cluster',221,332,238),
 ('bms','pillar',201,334,134), ('bmr','mirror',266,348,115)]
def render(tag,folder):
 os.chdir(root.parent/'cars')
 sys.path.insert(0,str(root.parent/'cars/src'))
 from proof import draw,load
 source=root/folder/'14.glb'
 os.environ['COACHWORK']=str(source)
 obj,res,_=load(14,True)
 for study,detail,x,y,w in targets:
  lens=json.loads((root/(study+'-lenses.json')).read_text())['14']
  c=crop(lens['camera'],x,y,w)
  assert len(c)==9 and lens['pose']=='fixed'
  target=root.parent/'dev/bmw06'/tag
  target.mkdir(exist_ok=True,parents=True)
  draw(obj,c,True).save(target/(detail+'.jpg'),quality=96,subsampling=0)
  print(tag,detail,flush=True)
 for r in res:r.release()
if __name__=='__main__':render(*sys.argv[1:])
