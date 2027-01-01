"""Instrumented eight-car tests on measured circuit. Compile once per candidate."""
import sys,os,json,hashlib,subprocess,concurrent.futures,shutil
from pathlib import Path as P
sys.path.insert(0,str(P(__file__).resolve().parent))
from traffic import prepare
base=P(os.environ.get('STUDY',P(__file__).resolve().parents[1]))
(base/'out').mkdir(parents=True,exist_ok=True)
def run(ver,name,level='1',count='1',wet='0',ids='all',temp='32',air='20',modes='01',workers='2',wind='0',prep=0,loss=0):
 root=(base/ver/'build' if ver!='live' else base/'build')
 path=base/'out'/('gridtrial-'+ver)
 if not(path/'build/engine.wasm').is_file():
  prepare(path,root,'live')
 if ids=='all':ids=','.join(map(str,range(17)))
 script=path/'tests'/('run-'+name+'.cjs')
 source=(path/'tests/traffic.cjs').read_text()
 body=source.replace('w.reset(L);','w.reset(L);w.track_conditions(%g,%g,%g);w.wind_mode(%d);'%(float(wet),float(temp),float(air),int(wind)))
 body=body.replace('w.reset(L);','w.reset(L);').replace(' const grid=states.map',' assert.equal(w.tyre_preparation(%d,%g),1);const tyre=new Float32Array(w.memory.buffer,w.thermal_data(),4*w.thermal_stride()),cor=new Float32Array(w.memory.buffer,w.corner_data(),4*w.corner_stride()); const tempLog=[]; const grid=states.map'%(prep,loss))
 body=body.replace('  let done=true;',"""  if(t%120===0&&states[0][16]===0){
      const fresh=Array.from({length:4},(_,i)=>Array.from(tyre.slice(i*w.thermal_stride(),i*w.thermal_stride()+6)).concat([cor[i*w.corner_stride()],cor[i*w.corner_stride()+1],cor[i*w.corner_stride()+8]]).map(round));
      tempLog.push([t/120,round(states[0][0]),round(states[0][2]*3.6),...fresh]);
  }
  let done=true;""").replace('grid:+mode,id,','grid:+mode,id,tempLog,')
 body=body.replace('let margin=20,','let minimum=[],boundaries=Array(8).fill(null),margin=20,')
 body=body.replace('if(offset<margin)margin=offset;',"""
   if(offset<margin||!boundaries[i]||offset<boundaries[i][0]){
    const first=[+offset.toFixed(5),t/120,i,grid[i],q[0],q[1],q[2],q[3],q[4],q[5],q[6],q[13],q[14],q[7],q[8]].map(round);
    if(offset<margin){margin=offset;minimum=first}
    if(!boundaries[i]||offset<boundaries[i][0])boundaries[i]=first;
   }
 """)
 body=body.replace('grid:+mode,id,','grid:+mode,id,minimum,boundaries,')
 script.write_text(body)
 def part(task):
  mode,subset=task
  raw=subprocess.check_output(['node',str(script),mode,subset,level,count],cwd=path/'build')
  return json.loads(raw)
 tasks=[(mode,ids)for mode in modes]
 with concurrent.futures.ThreadPoolExecutor(max_workers=int(workers))as ex:
  rows=sum(list(ex.map(part,tasks)),[])
 totals={k:sum(r[k]for r in rows)for k in ['passes','outside','pairStarts','railStarts','envelopes','overlap']}
 totals.update(finished=sum(q>0 for r in rows for q in r['times']),mingap=min(r['minGap']for r in rows),edge=min(r['margin']for r in rows))
 print(name,len(rows),totals,flush=True)
 for row in rows:
  if row['outside']or row['pairStarts']or row['railStarts']or row['overlap']:print(row['grid'],row['id'],row['minimum'],row['pairStarts'],row['railStarts'],row['overlap'],flush=True)
 (base/'out'/(name+'.json')).write_text(json.dumps(dict(summary=totals,wind=wind,level=level,laps=count,moisture=wet,temperature=temp,air=air,preparation=prep,startingWear=loss,trial=ver,releaseSha256=hashlib.sha256((root/'engine.wasm').read_bytes()).hexdigest(),probeSha256=hashlib.sha256((path/'build/engine.wasm').read_bytes()).hexdigest(),races=rows),indent=1)+'\n')
if __name__=='__main__':
 tag=sys.argv[1]if len(sys.argv)>1 else 'live'
 for variant,name,level,wet,tc,ta,loss in [(1,'dry','1','0','32','20',0.90),(1,'wet','1','1','15','13',0.90),(1,'maxdry','1.025','0','32','20',1.),(1,'maxwet','1.025','1','15','13',1.)]:
  code=tag+'-prep-'+name+'-used'
  if not (base/'out'/(code+'.json')).exists():
   run(tag,code,level,'1',wet,'all',tc,ta,'1','1','2',variant,loss)
