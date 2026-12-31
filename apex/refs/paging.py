# Follow the next link on the public Dutch BGT via the API's opaque cursor.
from pathlib import Path
import json
from grab import get
for j in range(7):
 prefix='pdok/town%d'%j
 file=prefix+'.json'
 for k in range(1,12):
  data=json.load(open(file))
  more=[p['href']for p in data['links']if p['rel']=='next']
  if not more:break
  dest=prefix+chr(97+k)+'.json'
  url=more[0]
  assert url.startswith('https://api.pdok.nl/kadaster/bgt/ogc/v1/collections/pand/items?')
  if not Path(dest).exists():
   with open('round24','a')as f:print(dest,url,file=f)
   get((dest,url))
  file=dest
