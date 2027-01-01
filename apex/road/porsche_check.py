"""Mesh inspection for Porsche exports. All face checks use final GLB data."""
from audit import decode,batches,root
from pathlib import Path
import json,sys,hashlib,numpy as np
import wheelcheck,weatherstrip,contact,stitch

def folded(path):
 doc,att=decode(path);data=doc['asset']['extras']
 groups=list(batches(doc,att));plates=[]
 v,n,tri=next((v,n,f)for k,m,v,n,f in groups if k=='Shell'and m=='Pearl base and lacquer')
 for q in data.get('quarterPatches',[]):
  offset,rows,cols,start=[q[k]for k in ('first','rows','columns','start')]
  tv=tri.astype(int)-offset
  keep=((tv>=0)&(tv<rows*cols)&(tv%cols>=start)).all(axis=1)
  faces=tri[keep]
  expected=(rows-1)*(cols-start-1)*2
  a,b,c=v[faces].transpose(1,0,2)
  normals=np.cross(b-a,c-a)
  area=np.linalg.norm(normals,axis=1)
  vert=normals[:,1]/np.maximum(1.e-14,area)
  plates.append(dict(side=q['side'],faces=len(faces),expected=int(expected),
   reversedInPlan=int((vert<=0.).sum()),leastY=round(float(min(vert)),6),
   smallestTriangleMM2=round(float(min(area)*.5),5)))
 atlas=[(w['name'] if 'name'in w else '',w.get('mimeType'))for w in doc.get('images',[])]
 tags=data['inlays']
 for item in tags:
  if item['tag']=='lettering' and '930' in data.get('title',''):
   assert item['components']==7 and item['holes']==3,item
 return dict(sha256=hashlib.sha256(path.read_bytes()).hexdigest(),bytes=path.stat().st_size,
   triangles=sum(len(f)for *_,f in groups),atlas=atlas,rearQuarters=plates,art=tags)
def read(slot,path,out):
 result=folded(path)
 print('rear quarters',result['rearQuarters'],flush=True)
 result.update(rolling=wheelcheck.inspect(slot,path),windows=weatherstrip.inspect(slot,path),
   mounts=contact.audit(slot,path),rails=stitch.report(slot,path))
 out.parent.mkdir(exist_ok=True,parents=True)
 out.write_text(json.dumps(result,indent=1)+'\n')
 print(path.name, result['triangles'],'triangles,',
   sum(len(q['unpaired'])for q in result['windows']),'unpaired window edges,',
   sum(q['open']for q in result['rails']),'open rail edges,',
   max(q['maximumError']for q in result['mounts']),'mm mounting error,',
   min(q['spinningWheelToCaliperMM']for q in result['rolling'].values()),'mm wheel clearance',flush=True)
 assert all(not x['reversedInPlan'] and x['faces']==x['expected']for x in result['rearQuarters'])
 if slot==9:assert len(result['rearQuarters'])==2
 assert all(not x['unpaired']for x in result['windows'])
 assert all(not x['open'] and not x['orientation']for x in result['rails'])
 assert all(x['maximumError']<=.01 for x in result['mounts'])
 assert all(min(x['rotatingDiscToCaliperMM'],x['spinningWheelToCaliperMM'])>0. and not x['unpairedTyreEdgesAboveBead']for x in result['rolling'].values())
if __name__=='__main__':read(int(sys.argv[1]),Path(sys.argv[2]).resolve(),Path(sys.argv[3]))
