"""Validate joined panels and raised marks on exported meshes.
Usage from apex: python tools/edge-report.py inlaysD [1920] [--gallery]
"""
from pathlib import Path
import json,sys,shutil,hashlib
base=Path(__file__).resolve().parents[1]
work=base/'dev/road05'
def read(p):return json.loads(p.read_text())
def verify(tag,size):
 total=[]
 for i in range(8,15):
  path=work/tag/str(i)
  def f(k,default=None):
   p=path/(k+'.json')
   if default is not None and not p.exists():return default
   return read(p)
  backing=f('backing',[])if i!=8 else []
  windows=f('windowJoints')
  joins=f('pressings')if i>=12 else []
  badges=f('badges')
  mounts=f('mounts');visibility=f('inlay-visibility')
  counts=f('inspection')
  large=f('witness-'+str(size))
  assert len(windows)==12 and not any(p['unpaired']for p in windows),i
  assert i==8 or backing
  assert not any(r['unmatched'] or r['sameWinding']for r in backing),i
  assert not any(q['issues']for q in joins),i
  assert len(joins)==(6 if i>=12 else 0),i
  assert len(badges)==[5,6,6,7,6,7,9][i-8] and all(k['correct']for k in badges),i
  assert len(mounts)==len(visibility)==sum('thickness'in k for k in badges),i
  assert all(v['maximumError']<.005 for v in mounts),i
  assert counts['total']==0 and counts['views']==34 and not large,(i,large[:2])
  for v in visibility:
   if i==9 and v['badge']=='script':
    assert v['rear22Degrees']['coveredPercent']<=.05
   else:assert v['coveredPercent']<=.05,(i,v)
  result=dict(id=i,panes=len(windows)//2,frameEdges=sum(w['count']for w in windows),
    openings=len(backing),backingEdges=sum(o['edges']for o in backing),pressingEdges=sum(q['edges']for q in joins),
    orientation=len(badges),raised=len(mounts),positions=sum(r['vertices']for r in mounts),
    maximumDistanceErrorMm=max(v['maximumError']for v in mounts),views=counts['views'],
    strayAt1000=counts['total'],largeWidth=size,strayAtLarge=len(large))
  total.append(dict(summary=result,graphics=badges,mounts=mounts,visibility=visibility,backing=backing,windowEdges=windows,pressingEdges=joins))
 print({k:sum(t['summary'][k]for t in total)for k in total[0]['summary'] if k not in ('id','largeWidth','maximumDistanceErrorMm')})
 return total

def gallery(tag,total):
 out=base/'media/road/05/details'
 out.mkdir(exist_ok=True,parents=True)
 (out/'Geometry.json').write_text(json.dumps(total,indent=1)+'\n')
 shots=read(work/'finalmarks/aimed.json')
 (out/'Cameras.json').write_text(json.dumps(shots,indent=1)+'\n')
 text=['# Panels and raised trim · development 05',
 'These are matched, fixed studio views of the fourth pass and the subsequent physical detailing work. Both use the actual car meshes. The before and after views use the same camera. The absolute image widths differ slightly. The seven production cars are still being revised.',
 'The badges are new drawings based on the photographic references, including the grey V8 with the grille blank and the close-up of the yellow 2005 car. The grille badge varies between early V8s. Thicknesses and small lettering dimensions are estimates.',
 '[Measurement tables](Geometry.json) · [Cameras](Cameras.json) · [Full fourth pass](../04)',
 'The material test forces the windows opaque and looks for exposed interior materials. The two widths are 1,000 and '+str(total[0]['summary']['largeWidth'])+' px. These tests cover the sampled views only. They do not establish physical accuracy. Each emblem is compared with its isolated silhouette. The 930 wing blocks a steep view of the script. The separate 22° rear view clears it.',
 'Distance error measures the difference between the nominal mounting depth and the depth recovered from the GLB at each sampled perimeter vertex. It is a numerical consistency check, independent of how closely our dimensions match a particular real example.',
 '## Reproduction',
 'From the road folder, compile the Rust contact and inspection libraries as described in contact.py and leaks.py. Use the normal wheel and visibility build prerequisites from pass four. Run these after generating the seven GLBs in draft.',
 '\x60\x60\x60sh\nfor task in weatherstrip presscheck closures badgecheck contact legibility leaks\ndo\n  python "$task.py" draft check\ndone\nWIDTH=1920 python witness.py draft check\npython ../tools/edge-report.py check\nPX=1150 python closeup.py draft plates ../media/road/05/details/Cameras.json\n\x60\x60\x60']
 for i,label in enumerate(['944 Turbo S','930 Turbo S','DB5','1977 V8 Vantage','2005 V8 Vantage','Vantage','730d xDrive M Sport'],8):
  text.append('## '+label)
  text.append('| Detail | Before | After |\n| --- | --- | --- |')
  for num,name,*_ in shots:
   if num!=i:continue
   links=[]
   for key,src in [('before','oldlogos'),('after','finalmarks')]:
    dst=out/key;dst.mkdir(exist_ok=True)
    filename=name+'.jpg'
    shutil.copy2(work/src/filename,dst/filename)
    links.append('!['+label+' '+key+']('+key+'/'+filename+')')
   title=name.split('-',1)[-1].replace('-',' ').capitalize()
   text[-1]+='\n| '+title+' | '+' | '.join(links)+' |'
 (out/'README.md').write_text('\n\n'.join(text)+'\n')
if __name__=='__main__':
 tag=sys.argv[1];result=verify(tag,int(sys.argv[2])if len(sys.argv)>2 and sys.argv[2].isdigit()else 1920)
 if '--gallery'in sys.argv:gallery(tag,result)
