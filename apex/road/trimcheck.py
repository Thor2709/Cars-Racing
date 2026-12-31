"""Hand-marked feature centres on the same two locked photographs. The
marks on mirrors and pull handles represent projected centres. The two
references can show different equipment. Use physical priors on the depth
of mirrors and the corresponding panel surface to regularize the fit.
"""
from datum import *
from body import Body
from audit import root,decode,json
targets=json.loads((root/'trim-targets.json').read_text())
def points(i):
 item=targets[i-8]
 return {k:[(j,item[view][k])for j,view in enumerate(('primary','oblique'))if k in item[view]]
    for k in dict.fromkeys(list(item['primary'])+list(item['oblique']))}
def prior(b):
 i=b.slot
 x=b.wind[0]+[315,187,196,140,294,233,248][b.a]
 y=b.sash(x)+[-19,-9,28,-7,18,19,9][b.a]
 mx=[x+42,y+81,b.W*.5+[10,-34,-3,-39,11,-49,7][b.a]+36]
 d={'mirror':mx,'door':b.grips[0].tolist()}
 if i==14:d['second']=b.grips[1].tolist()
 if i in (8,14):d['fuel']=[b.ra+188,b.sash(b.ra+188)-118]
 if i in (8,9,11,12):
  d['repeater']={8:[b.fa+410,b.y(86)-4],9:[b.fa+349,639],11:[b.fa-320,616],12:[b.fa+b.arch[0]+44,558]}[i]
 if i>=10:
  d['vent']=[b.fa+b.arch[0]+43+[160,190,187,217,68][i-10],[669,672,711,724,483][i-10]]
 return d
def sample(b,k,u):
 if k=='mirror':return np.asarray(u)
 return b.wall(*u,1,17. if k in ('door','second') else 8.)
def fit(i):
 m=Datum(i);b=Body(i);src=prior(b)
 out={}
 for k,marks in points(i).items():
  def err(u):
   xyz=sample(b,k,u)
   return np.concatenate([(m.paint(j,xyz[0],xyz[1],xyz[2]*np.sign(m.cameras[j,0]))-px)[0]for j,px in marks])
  p=src[k]
  if k=='mirror':
   if i==10:p=[1203.,931.,674.]
   else:p[2]=[921.,904.,0.,845.,982.,1022.,986.][i-8]
  pri=np.array([.027,.054,.058] if k=='mirror' else [.034,.044])
  q=least_squares(lambda u:np.r_[err(u),(u-p)*pri],p)
  out[k]=[np.rint(p).astype(int).tolist(),np.rint(q.x).astype(int).tolist(),np.round(err(q.x),1).tolist()]
 return out
def measure(i,stage):
 m=Datum(i)
 doc,att=decode(root/stage/f'{i}.glb')
 trim=doc['asset']['extras']['fittingsMM']
 data=[]
 for k,marks in points(i).items():
  x,y,z=trim[k]
  for j,px in marks:
   p=m.paint(j,x,y,z*np.sign(m.cameras[j,0]))[0]
   data.append(dict(feature=k,photo=j,reference=px,mesh=p.round(2).tolist(),error=round(float(np.linalg.norm(p-px)),3)))
 return data
if __name__=='__main__':
 if len(sys.argv)==1:
  for i in range(8,15):print(i,fit(i),flush=True)
 else:
  stage,dst=sys.argv[1:3]
  for i in list(map(int,sys.argv[3:]))or range(8,15):
   result=measure(i,stage)
   out=root.parent/'dev/road05'/dst/str(i)
   out.mkdir(exist_ok=True,parents=True)
   (out/'fittings.json').write_text(json.dumps(result,indent=1)+'\n')
   print(i,len(result),round(np.mean([q['error']for q in result]),2),[(q['feature'],q['photo'],q['error'])for q in result if q['error']>10],flush=True)

