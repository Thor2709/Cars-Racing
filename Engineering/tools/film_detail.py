"""Check visible changes between the master and the game-ready mesh, same view."""
from film_record import install,app
import json,numpy as np,sys
from PIL import Image
def collect(name,version,keys):
 root=app/'dev/film06'/name
 target=app/'media/film/06'/name/'race'
 table=['# Master and race detail · '+name.upper(),'',
      'Three.js inspection scene at matched resolution. Both versions use the same camera, light setting and lens. The difference is the mean absolute difference of encoded 8-bit channels in the complete JPEG frame, including the background. Whole-frame averages do not rule out missing small details.','','View | Master | Race detail | Difference | Over 25','---|---|---|---:|---:']
 data={}
 for key in keys.split():
  images=[];links=[]
  for mode in ['web','fast']:
   tag='boost3' if name=='boost' and mode=='fast' else version
   src=root/f'fx-{mode}-{tag}-{key}.jpg'
   img=Image.open(src).convert('RGB')
   images.append(np.asarray(img).astype(float))
   dst=target/(mode+'-'+key+'.jpg')
   install(src,dst)
   links.append('[!['+key+' '+mode+']('+dst.name+')]('+dst.name+')')
  assert images[0].shape==images[1].shape
  delta=np.abs(images[0]-images[1])
  m=delta.mean();fraction=(delta.max(axis=-1)>25).mean()
  data[key]=dict(size=list(images[0].shape[1::-1]),mean=round(float(m),4),channelAbove25=round(float(fraction),5))
  table.append(' | '.join([key,*links,f'{m:.2f}',f'{100*fraction:.2f}%']))
 (target/'README.md').write_text('\n'.join(table)+'\n')
 print(name,data,flush=True)
 return data
def lit():
 root=app/'dev/film06/boost'
 target=app/'media/film/06/boost/race'
 result={}
 for k,(x1,y1,x2,y2) in [('bars',(70,115,710,233)),('wing',(423,124,558,256))]:
  samples={}
  for tag in ('web-boost2','fast-boost2','fast-boost3'):
   p=root/f'fx-{tag}-{k}.jpg'
   rgb=np.asarray(Image.open(p).convert('RGB'),float)[y1:y2,x1:x2]
   r,g,b=rgb.transpose(2,0,1)
   mask=(r>180)&(r-b>80)&(g>64)&(g-b>22)
   samples[tag]=dict(count=int(mask.sum()),median=np.median(rgb[mask],axis=0).round(1).tolist())
   if tag=='fast-boost2':install(p,target/('discs-'+k+'.jpg'))
  result[k]=dict(roi=[x1,y1,x2,y2],samples=samples)
  print(k,samples)
 return result
if __name__=='__main__':
 data={name:collect(name,tag,keys)for name,tag,keys in [('boost','boost2','wing bars vent-jet wide'),('dj','e','macro small wide tail')]}
 data['amber']=lit()
 (app/'docs/TunerDetail.json').write_text(json.dumps(data,indent=1)+'\n')
