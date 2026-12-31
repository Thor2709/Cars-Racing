"""Read downloaded automotive reference pages into local text and source link notes."""
from html import unescape
from pathlib import Path
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import re,json,sys
def read(k,url):
 p=Path(k)
 o=Path('parsed')/p.stem
 if o.exists() or not p.exists() or p.stat().st_size<2000 or p.suffix in ('.png','.jpg','.webp','.tif','.exr','.fits','.gif','.json','.jpeg','.gz','.tiff'):return
 if p.suffix=='.pdf':return
 s=p.read_text(errors='ignore')
 d=BeautifulSoup(s,'html.parser')
 data=[]
 for tag in d.find_all(['a','img','source','meta','link']):
  ref=tag.get('href') or tag.get('data-src')or tag.get('src')or tag.get('data-srcset')or tag.get('srcset')
  if tag.name=='meta' and 'image' in str(tag.get('property')):ref=tag.get('content')
  if not ref or ref.startswith(('data:','mailto:','javascript:','#')):continue
  label=tag.get('alt')or tag.get('title')or tag.text or tag.name
  data.append([tag.name, re.sub(r'\s+',' ',label[:112]).strip(),urljoin(url,unescape(ref))])
 sources=[unescape(s.replace(r'\/','/')) for s in re.findall(r'(?:https:|/)(?:[^\'"<>{}\s]){4,340}?\.(?:pdf|jpg|webp|jpeg|png)(?:\?[^\'"<>{}\s]+)?',s,re.I)]
 txt=' '.join(' '.join(d.stripped_strings).split())
 title=d.title.string if d.title and d.title.string else ""
 o.write_text(txt)
 o.with_suffix('.json').write_text(json.dumps({'title':title,'url':url,'links':data,'refs':list(dict.fromkeys(sources))},ensure_ascii=False))
 print(p.name,len(txt),title[:91],flush=True)
if __name__=='__main__':
 Path('parsed').mkdir(exist_ok=True)
 for m in sorted(Path('.').glob('motor*')):
  for line in m.read_text().splitlines():
   if line:read(*line.split(' ',1))
