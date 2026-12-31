"""Compare actual response bodies and reconstructed hashes on unchanged inputs."""
from pathlib import Path
import json,re,sys,hashlib,collections
root=Path(__file__).resolve().parents[1]
def read(path):
 return json.loads((root/path).read_text())
def group(name):
 return re.sub(r'\.(ar|gz\.bin)$','',name).removeprefix('/assets/')
def body(f): return hashlib.sha256(f.read_bytes()).hexdigest()
def compare(base,other):
 def path(col):return Path('dev/transfer')/(col+'.json')
 first=read(path(base))['phases'];second=read(path(other))['phases']
 assert len(first)==len(second)==4
 phases=[]
 for before,after in zip(first,second):
  label=before['label'];assert label==after['label']
  def model(p):
   result={}
   for o in p['entries']:
    uri=o['uri']
    if not uri.startswith('/assets/'):continue
    key=group(uri);assert key not in result
    result[key]=o['bytes']
   return result
  a,b=model(before),model(after)
  assert set(a)==set(b)-{'circuit.json'},(set(a)-set(b),set(b)-set(a))
  if label in ('night','telescope'):assert after['bytes']==0
  phases.append(dict(label=label,start=before['amount'],repacked=after['amount'],before_get=before['requests'],after_get=after['requests'],
    assets=[dict(file=f,old=a.get(f),new=b[f])for f in sorted(b)]))
 return phases
if __name__=='__main__':
 size=read('dev/size1/size.json')
 original={k:r['rawHash']for k,r in size.items()}
 assert all(body(root/'build'/k)==value for k,value in original.items())
 fleet=[read(f'dev/size2/result{x}.json')for x in (2,3)]
 assert all(a['input']==b['input'] for a,b in zip(*fleet))
 rows=[]
 for x,y in zip(*fleet):
  assert body(root/x['n'])==x['input']
  rows.append(dict(name=x['n'],sha256=x['input'],decoded=x['raw'],pass2=x['encoded'],pass3=y['encoded']))
 result=dict(reference="Checkpoint 04 simulation and content before any 05 model edits",
   units="Bytes. Values per phase are cumulative. Assets are the additional files in that phase.",
   geometry="Both versions reconstruct the same pre-existing GLBs. The higher-resolution files are optional in both.",
   circuit="The original embedded the course JSON into game.js. Passes two and three losslessly compress that file separately.",
   approach1={k:sum(v[k] for v in size.values())for k in ('raw','current','gzip','zstd','lzma','best')},
   approach2=compare('04','05p2'),approach3=compare('04','05p3b'),assets=original,cars=rows)
 print(len(original),len(rows),[x['repacked'] for x in result['approach3']])
 (root/'docs/Compression.json').write_text(json.dumps(result,indent=1)+'\n')

