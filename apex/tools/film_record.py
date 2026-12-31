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
def proof(study,tag,pairs,web=None,model='',size='',views=None):
 assert study.isalnum() and tag.isalnum()
 source=app/'dev/film06'/study
 target=app/'media/film/06'/study
 cameras=json.loads((source/'views.json').read_text())
 items=web.split() if web else []
 index=['# '+model+' · checkpoint 06 development model','',
    'Each column uses the same camera. The left column is checkpoint 05. The right column is the new test body. The neutral studio uses the full geometry. Night pairs use the actual Three.js vehicle, lamp and lens code on a separate stage. A photographic reference is included in the owner’s Drive comparison where available.','',
    size,'']
 record={}
 for group,label,keys in [('','Neutral inspection',pairs.split()),('fx-web-','Lamp and lens inspection',items)]:
  if not keys:continue
  index.extend(['## '+label,'','View | 05 live | 06 test','---|---|---'])
  for k in keys:
   lens=cameras[k.split('-')[0]]
   links=[]
   for v,s in [('live','05'),(tag,'06')]:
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
 else:raise ValueError(sys.argv[1])
