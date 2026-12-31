"""Build comparison sheets from current studies and component markers.

Run from apex/ with a local review cache. The public renderer omits sources.
The separate P2 evidence sheet is assembled only for private review.
"""
from pathlib import Path as P
import json,sys
data=json.loads(P('docs/FilmDetails.json').read_text())['studies']
dest=P('dev/reports');dest.mkdir(parents=True,exist_ok=True)
sections=['Exhaust surround','Window speakers','Projector spacing','Intake and shaft','Spoiler supports','Front wheel','Grille and chrome','Door number']
spots=[['Bottles','Wing-tip'],['Side-stack','Speaker-array'],['Wing-steps','Rear-optics'],['Blower','Side-pipes'],['Rear-lettering','Lamp-sticker'],['Headlamp','Side-marker'],['Lamp-trim','Hood-ornament'],['Contingency','Dinoco']]
observations=[
 'The N₂O bottles sit above this trim. A second rear frame is needed to see the opening without the flame. The nozzle corner is the least certain mark.',
 'The side array has two large and two small speakers. The lower hatch carries a different three-unit array. Check each location independently.',
 'Use the staggered lamp centres to check spacing. The upper ladder and rear lamps need another view with less glare.',
 'The central throttle pivot is close to the line between the other two. The left edge of the scoop needs another check.',
 'The three inner bolts land within three preview pixels. The clear sections of the lamps sit about 24–27 pixels lower on the model.',
 'The hub and rim edges are close in projection. The front marker sits about 38 pixels too low. Steering angle and panel rake affect this point.',
 'The brace feet are about 82 pixels apart in the model and 107 in the still. The headlamps set the scale in both views.',
 'The waist of the 3 is about 67 pixels farther left in the model. A second side view is needed to separate decal width from perspective.']
labels=[
 ['Vent base','Lower intake','Outlet corner'],
 ['Top driver','Bottom driver'],
 ['Inner bulb','Second bulb','Large bulb','Small bulb'],
 ['Centre shaft','Left lip','Top edge'],
 ['Bolt 2','Bolt 3','Bolt 4','Left clear lens','Right clear lens'],
 ['Hub centre','Rim left','Rim right','Side marker'],
 ['Brace left','Brace right','Marker left','Marker right','Crest'],
 ['Top of 4','Elbow of 4','Waist of 3','Foot of 3']]
def show(i):
 q=data[str(i)];s=q['observation'];photo=q['source']
 path=P('dev/film06/spots')/str(i)
 home=P('show/full')/str(i)
 variants=['Original','Current']
 base,x,y,w=s['crop']
 center=100*base/w
 name=photo['photo']
 whole=[['Matched studio views   /   Three angles around the complete car',*[[str(home/v/('Orbit-%03d.jpg'%a))for a in (315,255,195)]for v in variants]]]
 comp=[str(path/'original.jpg'),str(path/'current.jpg'),center,50-100*x/w,50-100*y/(.6*w),str(path/name),'Film reference   /   Detail','image/jpeg',dict(matched=q['matched'],landmarks=q['landmarks'])]
 source='Disney / Pixar via '+('TMDB' if name.startswith('promo')else 'ScreenCaps')
 credit=source+'    /    '+name+'    /    %d × %d px    ·    Detail spans %s source pixels. The same camera is used for both models.'%(photo['width'],photo['height'],format(q['cropWidthPx'],','))
 angles=spots[i]
 info=[
 [*[ [[str(home/v/(k+'.jpg')),k.replace('-',' ')]for k in angles]for v in variants],'Related details',s['description']],
 [*[str(home/v/(s['detail']+'.jpg')) for v in variants],'Studio close-up',observations[i]]]
 tab=[['Check point','Film position','Current position','Offset across','Offset down','Distance']]
 assert len(q['landmarks'])==len(labels[i])
 for k,p in enumerate(q['landmarks']):
  a,b=p['target'];u,v=p['model']
  tab.append([str(k+1)+'   '+labels[i][k],'%d, %d'%(a,b),'%.0f, %.0f'%(u,v),'%+.1f'%(u-a),'%+.1f'%(v-b),'%.1f px'%p['error']])
 chart=dict(title='Points left out of alignment   /   640 × 384 comparison pixels',rows=tab,legend='The two turquoise rings fix the camera framing. Numbered amber rings identify the other points. Positive offsets mean right or down. The supplied mesh provides a visual baseline. Only the current model was measured.')
 lo,hi=q['jitterMeanRange']
 notes=[['ALIGNMENT',s['anchors']+'. Mean distance for the other %d marks is %.1f px. The largest is %.1f px.'%(q['sampleSize'],q['meanPx'],q['maxPx'])],['PICKING ERROR','Changing the selected coordinates by up to 2 px gave a middle 90%% range of %.1f–%.1f px for the mean across 3,000 trials. Pose and camera error remain.'%(lo,hi)],['NEXT CHECK',s['change']]]
 return dict(title=s['title']+'   /   '+sections[i],first='Before   /   Supplied GLB',last='After   /   Current game model',pairLabels=['Supplied GLB','Current model'],whole=whole,comparison=[comp],credit=credit,rows=info,chart=chart,notes=notes,footer='06   /   Camera and reference study. The model comparison is cumulative. No body revision was made this interval. Studio lighting differs from the film.')
def main(ids):
 for i in map(int,ids):
  d=show(i)
  tag='2026-12-31-1546-%02d'%i
  d.update(id=tag,date='31 DEC 2026',range='15:16 – 15:46')
  (dest/(tag+'.json')).write_text(json.dumps(d,indent=1)+'\n')
if __name__=='__main__':main(sys.argv[1:])
