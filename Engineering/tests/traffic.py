"""Exercise a temporary instrumented WASM with the same packed chassis dimensions.
All inputs can be supplied without repacking textures. See docs/Traffic.md.
"""
from pathlib import Path
import json,shutil,subprocess,tempfile,concurrent.futures,argparse,os
from contact_probe import inject
app=Path(__file__).resolve().parents[1]
def prepare(trial,src,baseline):
 b=trial/'build';tests=trial/'tests'
 for d in [b/'packed',tests]:d.mkdir(exist_ok=True,parents=True)
 for p in [*src.glob('*.rs'),src/'circuit.json',src/'packed/production.rs']:
  shutil.copyfile(p,b/p.relative_to(src))
 for name in ('traffic.cjs','laps.cjs','footprints.cjs','hazard.cjs'):shutil.copyfile(app/'tests'/name,tests/name)
 (b/'env').symlink_to(src/'env',target_is_directory=True)
 if Path(baseline).exists():
  dims=json.loads(Path(baseline).read_text())['candidates']
  rows=(src/'packed/chassis.rs').read_text().splitlines()
  keys=[i for i,s in enumerate(rows)if s.startswith('    [')]
  for i,record in dims.items():
   rows[keys[int(i)]]='    ['+', '.join(f'{q:.5f}'for q in record['after'])+'],'
  (b/'packed/chassis.rs').write_text('\n'.join(rows)+'\n')
 else:
  if baseline!='live':raise ValueError(baseline)
  shutil.copyfile(src/'packed/chassis.rs',b/'packed/chassis.rs')
 inject(trial)
 engine=b/'engine.rs'
 engine.write_text(engine.read_text().replace('probe_step(8*i+j,0);','probe_step(8*i+j,0); LAST_PAIR=(8*i+j)as u32;')+
  '\nstatic mut LAST_PAIR:u32=0;\n#[no_mangle] pub unsafe extern "C" fn last_pair()->u32 {LAST_PAIR}\n')
 impact=b/'impulse.rs'
 impact.write_text(impact.read_text().replace('    let ma=vehicle_mass(ia);','    unsafe { PROBE_COUNTS[5]+=1; }\n    let ma=vehicle_mass(ia);'))
 subprocess.run(['rustc','-C','opt-level=3','-C','strip=symbols','--target','wasm32-unknown-unknown','--crate-type','cdylib','engine.rs','-o','engine.wasm'],cwd=b,check=True)
 return b

def main():
 parser=argparse.ArgumentParser()
 parser.add_argument('report',type=Path)
 parser.add_argument('--input',default=str(app/'docs/FilmLaps06.json'))
 parser.add_argument('--build',type=Path,default=app/'build')
 parser.add_argument('--ids',default='0,1,2,3,4,5,6,7')
 parser.add_argument('--modes',default='0,1')
 parser.add_argument('--level',type=float,default=1.)
 parser.add_argument('--laps',type=int,default=1)
 parser.add_argument('--record',type=int,default=0)
 parser.add_argument('--previous')
 parser.add_argument('--repository',type=Path,default=app.parent)
 parser.add_argument('--park',help='Comma separated stations of stopped cars')
 parser.add_argument('--angles',default='0',help='Stopped car yaw angles in degrees')
 parser.add_argument('--locations',default='0,1.85,-1.85,0.55,-0.55,2.9,-2.9')
 opt=parser.parse_args()
 (app/'dev').mkdir(exist_ok=True)
 with tempfile.TemporaryDirectory(dir=app/'dev',prefix='gridtrial-')as scratch:
  src=opt.build.resolve()
  if opt.previous:
   import re
   if not re.fullmatch(r"[a-z0-9]{7,40}",opt.previous):raise ValueError(opt.previous)
   before=Path(scratch)/'prior'
   before.mkdir()
   for p in [src/'env',src/'packed',src/'circuit.json']:(before/p.name).symlink_to(p,target_is_directory=p.is_dir())
   listing=subprocess.check_output(['git','ls-tree','--name-only',opt.previous+':apex/build'],cwd=opt.repository,text=True)
   for name in listing.splitlines():
    if name.endswith('.rs'):(before/name).write_bytes(subprocess.check_output(['git','show',opt.previous+':apex/build/'+name],cwd=opt.repository))
   src=before
  b=prepare(Path(scratch),src,opt.input)
  def grid(mode):
   return json.loads(subprocess.check_output(['node','../tests/'+('hazard' if opt.park else 'traffic')+'.cjs',mode,opt.ids,str(opt.level),str(opt.laps),str(opt.record),opt.park or '',opt.angles,opt.locations],cwd=b))
  with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:
   rows=sum(pool.map(grid,opt.modes.split(',')),[])
  if opt.park:
   summary=dict(scenarios=len(rows),accounted=sum(r['passed']+r['waiting']==7 for r in rows),waiting=sum(r['waiting']for r in rows),held=sum(r['passed']==0 and r['waiting']==7 for r in rows),passed=sum(r['passed'] for r in rows),allClear=sum(r['passed']==7 for r in rows),minMargin=min(r['margin']for r in rows),minGap=min(r['minGap']for r in rows),**{k:sum(r[k]for r in rows)for k in ['playerHits','outside','overlap','envelopes','pairSteps','pairStarts','railStarts','speedExchanges']})
   print(summary)
   for r in rows:
    if r['playerHits']or (r['passed']+r['waiting'])!=7 or r['outside']or r['overlap']:print(r['grid'],r['id'],r['station'],r['location'],r['angle'],r['passed'],r['playerHits'],r['minGap'],r['gapAt'])
   opt.report.write_text(json.dumps(dict(summary=summary,level=opt.level,races=rows),indent=1 if not opt.record else None)+'\n')
   return
  summary=dict(finishes=sum(sum(t>0 for t in r['times'])for r in rows),minMargin=min(r['margin']for r in rows),minGap=min(r['minGap']for r in rows),meanSeconds=round(sum(sum(r['times'])for r in rows)/len(rows)/8,3),**{k:sum(r[k]for r in rows)for k in ['outside','overlap','envelopes','pairSteps','pairStarts','railStarts','speedExchanges','passes','finalSwaps']})
  print(summary,flush=True)
  for r in rows:
   print(r['grid'],r['id'],r['pairSteps'],r['passes'],r['margin'],r['times'][0],r['minGap'],r['events'][:1],r['nearest']if r['minGap']<0.1 else '',flush=True)
  opt.report.parent.mkdir(exist_ok=True,parents=True)
  opt.report.write_text(json.dumps(dict(summary=summary,level=opt.level,laps=opt.laps,record=opt.record,races=rows),indent=1 if not opt.record else None)+'\n')
if __name__=='__main__':main()
