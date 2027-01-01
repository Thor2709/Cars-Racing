"""Aggregate published dry 100 and wet 80 km/h results, tyre soaking proxies.
Read text from refs/dynamics.py's private local cache. The aggregate and
a citation list may be shared. Original pages are excluded.
"""
from collections import defaultdict
from pathlib import Path as P
import sys,re,hashlib,json,statistics as st
root=P(sys.argv[1])
output=P(sys.argv[2])
def extract(p):
 rows=[line.strip()for line in p.read_text().splitlines()]
 link=json.loads(p.with_suffix('.meta.json').read_text())
 def fetch(*words):
  for i,t in enumerate(rows):
   if all(x.lower() in t.lower() for x in words):
    nxt=rows[i+1] if len(rows)>i+1 else ''
    if re.fullmatch('[0-9]+[,.]?[0-9]*',nxt):return float(nxt.replace(',','.'))
  return None
 if not link['ok']:return
 dry=fetch('bremsweg','100','trocken')
 wet=fetch('bremsweg','80','asphalt')
 rain=fetch('bremsweg','80','beton')
 flood=fetch('Aquaplaning','Aufschwimmgeschw')
 water=fetch('Aquaplaning','Kreis','Quer')
 if not all([dry,wet,rain,flood,water]):return
 key=p.stem
 name,year,size=next(v for v in [('adacUhp',2025,'225/40 R18'),('adacTest2',2023,'205/55 R16'),('adacTest3',2024,'215/55 R17')] if key.startswith(v[0]))
 return dict(id=key,test=name,year=year,size=size,title=link['title'],source=link['source'],
  dry100=dry,wet80=wet,concrete80=rain,longitudinalKmh=flood,circleMS2=water,ratio=round((80/100)**2*dry/wet,4))
tests=defaultdict(list)
visited=set()
for p in sorted(root.glob('adac*x*.txt')):
 r=extract(p)
 if r and r['source']not in visited:
  tests[r['year']].append(r);visited.add(r['source'])
sets=[]
for year,items in sorted(tests.items()):
 summary={}
 for field in ['dry100','wet80','concrete80','longitudinalKmh','circleMS2','ratio']:
  v=[row[field]for row in items]
  summary[field]=list(map(lambda x:round(x,4),[min(v),st.median(v),max(v)]))
 print(year,len(items),summary)
 sets.append(dict(year=year,summary=summary,items=items))
output.write_text(json.dumps(dict(note="Selected ADAC tyre tests, not all entries. Min, median, max by year and size. Distances in m. Ratio is the kinematic average wet deceleration divided by average dry deceleration from the two stated speeds. Water-float speeds are separate standing-water tests.",sets=sets),indent=1,ensure_ascii=False)+'\n')
