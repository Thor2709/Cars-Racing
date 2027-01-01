"""Compare the four treatment groups on exactly the same 30 models."""
from pathlib import Path as P
import json
app=P(__file__).resolve().parents[1]
def data(*tags):
 table={}
 for tag in tags:
  items=json.loads((app/'dev/transport06'/(tag+'.json')).read_text())
  for row in items:
   k=row['i'],row['hd'];assert k not in table
   table[k]=row
 assert set(table)=={(i,b)for i in range(15)for b in [False,True]}
 return table
def assemble():
 baseline=data('earlierFilm','earlierRoad','earlierBMW');a=data('literalMain','literalBMW')
 b=data('unitVectors','unitBMW');c=data('strips','stripHD')
 rows=[];totals={}
 for i,hi in sorted(baseline):
  k=(i,hi);old=baseline[k]
  assert all(t[k]['input']==old['input'] for t in [a,b,c])
  literal=a[k]['samples']
  assert literal[0]['size']==old['geometry']
  best=min(x['size']for x in literal)
  trial=old['bytes']+best-old['geometry']
  d={name:r[k]['bytes'] for name,r in [('baseline',baseline),('normals',b),('columns',c)]}
  d['literals']=trial;d['smallest']=min(d['baseline'],d['normals'],d['columns'])
  row=dict(i=i,master=hi,input=old['input'],original=old['raw'],**d,streams=[dict(digest=q[k]['digest'],mode=q[k]['format'])for q in (baseline,b,c)],
           literalSizes=[x['size']for x in literal],media=old['media'],chosen=min([baseline[k],b[k],c[k]],key=lambda r:r['bytes'])['format'])
  rows.append(row)
  totals.setdefault('master'if hi else 'race',[]).append(row)
 for name,v in totals.items():
  totals[name]={k:sum(r[k]for r in v)for k in ['original','baseline','literals','normals','columns','smallest','media']}
 print(totals)
 print('Selected',[q['chosen']for q in rows])
 result=dict(units='Bytes. 15 car test grid from 31 December, including the G11 lamp update. Masters and race cars are separate files. Every normal and column candidate passed a byte-for-byte browser decoder check under Node. Literal tests expand the raw geometry in liblzma. The last column chooses among the three fully tested files. It does not measure pages, code or track content.',literalOrder=['lc3 pb2 preset 6','lc0 pb0','lc2 pb0','lc1 pb1','lc3 pb2 preset 6 extreme'],totals=totals,rows=rows)
 (app/'docs/Transfer06First.json').write_text(json.dumps(result,indent=1)+'\n')
if __name__=='__main__':assemble()
