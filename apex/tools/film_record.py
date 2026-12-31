"""Publish exported geometry and render proofs. Original photographs stay private."""
from pathlib import Path as P
import os,hashlib,json,sys
app=P(__file__).resolve().parents[1]
def install(src,path):
 path.parent.mkdir(parents=True,exist_ok=True)
 if not src.is_file():raise FileNotFoundError(src)
 if path.exists() and os.path.samefile(src,path):return
 temp=path.with_name(path.name+'.pending')
 if temp.exists():raise RuntimeError(str(temp))
 os.link(src,temp)
 temp.replace(path)
def proof(study,tag,pairs,web=None,model='',size='',views=None,before='live',suffix='',labels=('05','06'),description=''):
 assert study.isalnum() and tag.isalnum()
 source=app/'dev/film06'/study
 target=app/'media/film/06'/study/suffix
 cameras=json.loads((source/'views.json').read_text())
 items=web.split() if web else []
 index=['# '+model+' · checkpoint 06 development model','',
    description or 'The left column shows checkpoint 05. The right column shows the candidate in the same camera. The neutral studio uses the full geometry. Night pairs use the actual Three.js vehicle, lamp and lens code on a separate stage. The owner’s Drive comparison includes photographs where available.','',
    size,'']
 record={}
 for group,label,keys in [('','Neutral inspection',pairs.split()),('fx-web-','Lamp and lens inspection',items)]:
  if not keys:continue
  index.extend(['## '+label,'','View | %s | %s'%labels,'---|---|---'])
  for k in keys:
   lens=cameras[k.split('-')[0]]
   links=[]
   for v,s in [(before,labels[0]),(tag,labels[1])]:
    p=source/(group+v+'-'+k+'.jpg')
    name=s+'-'+group+k+'.jpg'
    install(p,target/name)
    links.append('[!['+s+' '+k+']('+name+')]('+name+')')
   index.append(k+' | '+' | '.join(links))
   record[k]=lens
  index.append('')
 (target/'views.json').write_text(json.dumps(record,indent=1)+'\n')
 (target/'README.md').write_text('\n'.join(index).strip()+'\n')
if __name__=='__main__':
 if sys.argv[1]=='dj':
  proof('dj','final','nose front other port rear wide side starboard roof blade wires otherstack macro track small upper bass underside marker eq woofer jets','press far-jet macro tail plate plate-off wide','DJ','[High detail](../../../../cars/revision06/DJ.glb) · [Race model](../../../../cars/revision06/1.glb) · [Measurements and limitations](../../../../docs/DJStudy.md)')
 elif sys.argv[1]=='djlight':
  proof('dj','e','nose front other port side rear starboard roof wide wires otherstack moving macro woofer press','macro track small otherstack wide press tail plate-off','DJ · side lights','[High detail](../../../../../cars/revision06/DJ.glb) · [Race model](../../../../../cars/revision06/1.glb) · [Measurements](../../../../../docs/DJStudy.md) · [First revision](../)',before='final',labels=('D','E'),suffix='lighting',description='This compares the first speaker rebuild (D) with the recalibrated lights (E) at the same exposure. Both are test models. The rear cabinet is included as a control. See the lamp section for the three side cameras with bloom and tone mapping.')
 elif sys.argv[1]=='boost':
  proof('boost','boost2','nose front left port rear wide right starboard high roof low wing guide lamps led bars bracket plate tail sidejet vent skirt lower pipe tanks print near bay deck end joint blade window spokes press regular lens','press tanks wing lamps plate bars vent-jet low-jet blade wide regular-brake','Boost','[High detail](../../../../cars/revision06/Boost.glb) · [Race model](../../../../cars/revision06/0.glb) · [Measurements and limitations](../../../../docs/BoostStudy.md)')
 else:raise ValueError(sys.argv[1])
