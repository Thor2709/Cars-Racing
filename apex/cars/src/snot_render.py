"""Seven fixed film views and an all-round neutral studio for Snot Rod."""
from pathlib import Path
import json,sys
from proof import *
from dj_render import crop
output=Path('../dev/film06/snot')
read=lambda p:json.loads(Path(p).read_text())
def observation():
 lens=read('snot06-camera.json')
 obs=read('snot06.json')
 out={}
 for k,items in [
  ('scoop',[('intake',[615,21,1230]),('butterfly',[653,102,743]),('throat',[879,200,497]),('flange',[783,334,793]),('case',[1060,70,792]),('cast',[826,218,984])]),
  ('fire',[('fire',[390,35,1400]),('tubes',[649,212,977]),('spark',[1087,257,561]),('outer',[1033,346,392]),('bend',[490,353,767])]),
  ('sweep',[('header',[0,0,1480]),('lead',[646,278,639]),('lip',[644,327,428]),('knee',[5,288,935])]),
  ('run',[('stance',[377,136,927]),('lamp',[390,281,442]),('level',[716,352,374]),('profile',[430,203,466]),('rubber',[866,241,526])]),
  ('blast',[('burst',[821,0,1038]),('flare',[1163,90,703]),('tip',[1194,24,686])]),
  ('above',[('track',[11,366,432]),('deck',[38,368,322])]),
  ('amber',[('press',[1009,231,377]),('pattern',[1061,283,253])])]:
  for key,rect in items:
   out[key]=dict(camera=crop(lens[k]['camera'],rect),photo=obs[k]['ref'],crop=rect)
 for key,az,el,roll,d,aim,span in [
  ('nose',0,2,0,10,[0,.84,.33],3.98),('front',34,10,0,10,[.061,.847,.02],5.594),
  ('left',90,3,0,10.8,[0,.843,-.003],5.677),('port',141,9,0,10.5,[-.13,.84,.008],5.822),
  ('rear',180,1,0,10.7,[0,.841,-.266],3.976),('right',270,2,0,10,[0,.85,.001],5.745),
  ('wide',215,6,0,10.7,[.08,.848,-.05],5.823),('starboard',319,10,0,10.48,[-.041,.85,.04],5.684),
  ('roof',268,77,0,10.08,[-.02,.81,.025],6.06),('high',205,34,0,9.45,[-.023,.897,.073],6.424),
  ('low',210,-2,1,10.4,[.01,.839,-.016],5.746),('rim',237,0,0,7,[.98,.61,-1.186],2.306),
  ('face',7,1,0,7,[0,.762,2.253],2.851),('braces',358,3,0,6,[0,1.487,2.012],1.126),
  ('pipes',306,1,0,6,[1.135,.325,.235],1.07),('other',29,12,0,6,[-.045,1.48,1.678],1.466),
  ('valves',318,6,0,6,[.02,1.518,1.983],1.144),('belt',350,6,0,7.4,[.011,1.051,2.08],1.105),
  ('side',270,8,0,7.4,[.974,.526,.135],2.886),('bulbs',337,3,0,6,[.688,.646,2.178],.763),
  ('rack',290,6,1,7,[.326,1.232,1.669],1.631),('visor',331,6,0,7,[.132,1.195,.613],2.497),
  ('tail',180,3,0,7,[0,.947,-2.25],2.907),('frame',197,2,0,7,[0,.994,-2.288],.871),
  ('stamp',251,5,0,7,[1.099,1.354,-1.713],.814),('leftbank',128,-1,0,7.64,[-1.104,.343,.238],1.289),
  ('rightbank',238,0,0,7.64,[1.101,.359,.264],1.157),('liner',302,-2,0,7.64,[.98,.39,1.243],1.682)]:
   p=np.deg2rad(az);q=np.deg2rad(el)
   depth=(np.cos(p)*aim[2]-np.sin(p)*aim[0])*np.cos(q)+(aim[1]-.85)*np.sin(q)
   c=[az,el,roll,d,500*(1.-depth/d)/span,0.,0.]
   c[5:]=(np.array([250,150])-project3(np.array([aim]),c)[0]).tolist()
   out[key]=dict(camera=c)
 return out
if __name__=='__main__':
 views=observation();output.mkdir(exist_ok=True,parents=True)
 (output/'views.json').write_text(json.dumps(views,indent=1)+'\n')
 model,rr,cloud=load(3,True)
 for k in sys.argv[2:] or views:
  draw(model,views[k]['camera'],True).save(output/(sys.argv[1]+'-'+k+'.jpg'),quality=95,subsampling=0)
  print(k,flush=True)
 for r in rr:r.release()
