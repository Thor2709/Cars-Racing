"""Re-run the measured circuit matrix against a checkout.
Try python tests/scenario.py --state wet --level expert --wind gusts --ids 15,16
Leave out selectors for the full 4 x 3 x 4 x 2 x 17 matrix. Each run compiles
a fresh collision probe in private temporary storage. No production writes.
"""
import sys,json,hashlib,subprocess,concurrent.futures,tempfile,argparse
from pathlib import Path as P
from traffic import prepare
app=P(__file__).resolve().parents[1]
weather={'dry':(0,32,20),'damp':(.5,21,16),'wet':(1,15,13)}
winds={'calm':0,'west':1,'gusts':2,'east':3}
levels={'rookie':.79,'club':.92,'pro':1.,'expert':1.025}
def run(path,folder,state,difficulty,ids,count,workers,wind):
 root=app/'build'
 name=wind+'-'+state+'-'+difficulty
 wet,temp,air=weather[state]
 level=str(levels[difficulty])
 modes='01'
 if ids=='all':ids=','.join(map(str,range(17)))
 script=path/'tests'/('run-'+name+'.cjs')
 source=(path/'tests/traffic.cjs').read_text()
 body=source.replace('w.reset(L);','w.reset(L);w.track_conditions(%g,%g,%g);w.wind_mode(%d);'%(float(wet),float(temp),float(air),winds[wind]))
 body=body.replace('let margin=20,','let minimum=[],boundaries=Array(8).fill(null),margin=20,')
 body=body.replace('if(offset<margin)margin=offset;',"""
   if(offset<margin||!boundaries[i]||offset<boundaries[i][0]){
    const first=[+offset.toFixed(5),t/120,i,grid[i],q[0],q[1],q[2],q[3],q[4],q[5],q[6],q[13],q[14],q[7],q[8]].map(round);
    if(offset<margin){margin=offset;minimum=first}
    if(!boundaries[i]||offset<boundaries[i][0])boundaries[i]=first;
   }
 """)
 body=body.replace('grid:+mode,id,','grid:+mode,id,minimum,boundaries,')
 assert 'boundaries,models:' in body and 'track_conditions(' in body and 'minimum=first' in body and 'w.wind_mode(' in body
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
 (folder/(name+'.json')).write_text(json.dumps(dict(summary=totals,wind=winds[wind],level=level,laps=count,moisture=wet,temperature=temp,air=air,trial='instrumented',releaseSha256=hashlib.sha256((root/'engine.wasm').read_bytes()).hexdigest(),probeSha256=hashlib.sha256((path/'build/engine.wasm').read_bytes()).hexdigest(),races=rows),indent=1)+'\n')
 return totals
def main():
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--ids',default='all')
 parser.add_argument('--laps',type=int,default=1,metavar='1–72',choices=range(1,73))
 parser.add_argument('--state',choices=weather)
 parser.add_argument('--wind',choices=winds)
 parser.add_argument('--level',choices=levels)
 parser.add_argument('--jobs',type=int,default=2,choices=[1,2])
 parser.add_argument('--out',type=P,default=app/'dev'/'validation'/'traffic')
 args=parser.parse_args()
 if args.ids!='all':
  ids=[int(t)for t in args.ids.split(',')]
  if len(set(ids))!=len(ids)or min(ids)<0 or max(ids)>=17:parser.error('Choose unique car IDs from 0 to 16.')
 args.out.mkdir(exist_ok=True,parents=True)
 failed=[]
 with tempfile.TemporaryDirectory(prefix='gridtrial-rig-')as temp:
  path=P(temp);prepare(path,app/'build','live')
  for state in [args.state]if args.state else weather:
   for difficulty in [args.level]if args.level else levels:
    for wind in [args.wind]if args.wind else winds:
     r=run(path,args.out,state,difficulty,args.ids,str(args.laps),args.jobs,wind)
     if any(r[k] for k in ['pairStarts','railStarts','outside','overlap'])or r['finished']!=16*(17 if args.ids=='all'else len(ids)):failed.append((wind,state,difficulty))
 if failed:raise SystemExit('Inspect vehicle margins and contacts in '+str(failed))
if __name__=='__main__':main()
