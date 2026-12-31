from pathlib import Path
import json
target=Path('haven')
def add(f,t):
 (target/f).parent.mkdir(parents=True,exist_ok=True)
 requests[f]=t
requests={}
for f in target.glob('*.json'):
 k=f.stem
 d=json.load(open(f))
 if 'hdri' in d:
  add(k+'/sky.hdr',d['hdri']['2k']['hdr'])
  add(k+'/sky.jpg',d['tonemapped'])
 elif k in 'shrub_01 shrub_02 shrub_03 shrub_04 grass_medium_01 grass_medium_02 tree_small_02 wild_rooibos_bush'.split():
  g=d['gltf']['1k']['gltf']
  add(k+'/plant.gltf',g)
  for name,o in g['include'].items():
   add(k+'/'+name,o)
 else:
  for kind in ['Diffuse','nor_gl','arm']:
   size='2k' if k=='asphalt_track' and kind!='arm' else '1k'
   if kind in d:add(k+'/'+kind+'.jpg',d[kind][size]['jpg'])
print(len(requests),int(sum(v['size'] for v in requests.values())/1e6),'MB')
with open("round9","w") as dst:
 for key,v in requests.items():print("haven/"+key,v['url'],file=dst)

