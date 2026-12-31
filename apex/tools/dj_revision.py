"""Compare DJ's two test lamp assemblies through the game lens.
The masks and camera are identical within each view. No rescaling of the film.
"""
from dj_colour import *
from dj_trials import stats,distance
observations=get(base/'docs/DJMeasurement.json')['observations']
measurements=get(base/'cars/dj06.json')['side']
def sample_view(k,i,radii,mode,mask=1.):
 view=images[k]
 x0,y0,w=view['crop']
 assert view['photo']==observations[i]['ref']==measurements[i]['ref']
 if mode=='source':
  img=load(out.parent/'library'/view['photo'])
  xy=np.asarray(measurements[i]['points']);scale=1.
 else:
  img=load(out/('fx-web-'+mode+'-'+k+'.jpg'))
  scale=img.shape[1]/w
  xy=(np.array(observations[i]['proposed']['predicted'])-[x0,y0])*scale
 h,w=img.shape[:2];rows,cols=np.mgrid[:h,:w];labels=np.zeros((h,w),np.uint8)
 for (x,y),r in zip(xy,radii):
  d=(np.square(rows-y)+np.square(cols-x))/(r*mask*scale)**2
  labels[(d>=.37)&(d<=1.11)]=2
  labels[d<.38**2]=1
 return dict(centre=stats(img[labels==1],False),rim=stats(img[labels==2],True))
def eval_view(k,i,radii):
 checks=[]
 for s in [1.,.9,1.1]:
  sample={key:sample_view(k,i,radii,mode,s) for key,mode in [('film','source'),('D','final'),('E','e')]}
  if k=='macro' and s==1.:
   from dj_trials import bins
   for key,mode in zip(('film','D','E'),('source','final','e')):assert sample[key]==bins(mode)
  score={v:{part:distance(sample[v][part],sample['film'][part])for part in ('centre','rim')} for v in ['D','E']}
  checks.append(dict(multiplier=s,samples=sample,difference=score))
 return dict(image=measurements[i]['ref'],view=k,radii=radii,checks=checks)
if __name__=='__main__':
 results=[eval_view(k,i,r)for i,(k,r)in enumerate([('macro',[140,83,76,140]),('track',[154,90,87,145]),('small',[20,13,12,20])])]
 for item in results:
  samp=item['checks'][0]
  print(item['view'],samp['samples'])
  print([v['difference']for v in item['checks']])
 data=dict(criterion=get(base/'docs/DJLightingTrials.json')['criterion'],notes='Side glass. Trial selection uses macro only. Track is part of the same shot. Small is another cut with distance blur. Screen-space JPEG plus approximate circle masks. Side illumination only. Lower is better. The sensitivity check changes all mask radii by 10 percent in either direction.',observations=results)
 (base/'docs/DJLightRevision.json').write_text(json.dumps(data,indent=1)+'\n')
