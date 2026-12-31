"""Score swatch combinations with the frozen test cameras and unchanged exposure."""
from dj_colour import *
import json
def stats(p,ring):
 key='violet' if ring else 'cyan'
 tint=hues(p)[key]
 if tint['share']<.008:return dict(rgb=[0,0,0],nearWhite=1,colourFraction=0)
 return dict(rgb=tint['rgbMedian'],nearWhite=hues(p)['white']['share'],colourFraction=tint['share'])
def bins(mode,file=None):
 z=sample(mode,file)
 return dict(centre=stats(z[0],False),rim=stats(z[1],True))
def distance(a,b):
 return round(sum(abs(p-q)for p,q in zip(a['rgb'],b['rgb']))/3+84*abs(a['nearWhite']-b['nearWhite'])+20*abs(a['colourFraction']-b['colourFraction']),4)
def measure(root):
 src=bins('source')
 result=dict(criterion='Mean absolute 8-bit channel difference of colour medians plus 84 times near-white share difference and 20 times hue-mask coverage difference. Calculate each circuit separately. The two controls share a window and affect each other.',source=src,heldCamera=images['macro']['camera'],trials=[])
 for i,(rim,hub) in enumerate(get(root/'cars/dj06-colours.json')):
  file=out/('cab%d-fx-web-final-macro.jpg'%i)
  if not file.exists():continue
  t=bins('final',file)
  t.update(number=i,rimSetting=rim,hubSetting=hub,redGreenBlue='8-bit sRGB swatches')
  each=[distance(src[q],t[q])for q in ('centre','rim')]
  t.update(hubScore=each[0],rimScore=each[1])
  result['trials'].append(t)
  print(i,t['centre']['rgb'],t['centre']['nearWhite'],t['rim']['rgb'],each)
 if len(result['trials'])>0:
  scores=[min(result['trials'],key=lambda t:t[q])['number'] for q in ('hubScore','rimScore')]
  result['lowestHubThenRim']=scores
  print('best',scores)
 return result
if __name__=='__main__':
 table2=measure(base)
 if '--save' in sys.argv:
  assert len(table2['trials'])==len(get(base/'cars/dj06-colours.json'))
  (base/'docs/DJLightingTrials.json').write_text(json.dumps(table2,indent=1)+'\n')
