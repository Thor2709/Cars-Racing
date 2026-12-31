"""Five fixed film views and an all-round neutral studio for Doc Hudson."""
from pathlib import Path
import json,sys,os
from proof import *
from dj_render import crop
output=Path('../dev/film06/doc')
read=lambda p:json.loads(Path(p).read_text())
def observation():
 lens=read('doc06-camera.json')
 obs=read('doc06.json')
 out={}
 for k,items in {"head":{"still":[0,714,1880],"grille":[80,1048,1400],"crest":[561,1173,437],"brace":[523,1240,515],"blade":[220,1138,1111],"inner":[332,1133,860],"lowers":[197,1138,1090],"join":[516,1396,494],"edge":[45,1383,416],"glint":[3,1139,367],"hoodtip":[586,918,411],"forehead":[183,751,1261],"bead":[530,839,560],"mirror":[1143,939,415],"bonnet":[135,868,1203],"stance":[5,1515,568]},"dirt":{"pass":[0,645,1904],"bend":[198,997,1364],"medal":[765,1082,390],"foot":[684,1119,563],"rail":[656,1234,662],"flute":[203,1266,444],"tooth":[1064,1190,464],"beam":[131,1030,507],"hood":[179,992,392],"vane":[752,909,344],"fender":[0,1173,300],"wall":[8,1330,527],"rubber":[33,1443,540],"mould":[0,1095,312],"lid":[80,717,1119]},"light":{"dusk":[0,0,1150],"chrome":[49,179,858],"badge":[231,337,302],"stays":[152,334,508],"mouth":[68,245,745],"casting":[631,456,391],"louvre":[637,242,495],"charm":[256,142,383],"fins":[703,211,459],"glare":[959,100,378],"sky":[550,63,830],"decal":[974,349,494],"redrim":[893,392,496]},"park":{"station":[22,143,1241],"curve":[633,388,627],"beamface":[588,355,380],"strip":[641,451,355],"crestside":[865,401,270],"cowl":[762,265,368],"plaque":[341,506,259],"wheel":[374,530,463],"cap":[434,562,321],"script":[481,648,228],"pillar":[231,266,369],"visor":[327,182,599],"trim":[87,459,533],"handle":[141,366,277],"glass":[192,252,492],"rearhub":[110,559,243]},"race":{"run":[198,424,744],"oval":[206,517,509],"flare":[474,499,350],"elbow":[328,577,310],"lap":[551,585,388],"eyes":[404,409,435]}}.items():
  for key,rect in items.items():
   out[key]=dict(camera=crop(lens[k]['camera'],rect),photo=obs[k]['ref'],crop=rect)
 for key,az,el,roll,d,aim,span in [
  ["nose",0,2,0,10,[0,0.804,0.33],4.032],
  ["front",34,10,0,10,[0.123,0.803,0.04],6.0249999999999995],
  ["left",90,2.5,0,10.8,[0,0.81,0],5.919],
  ["port",141,9,0,10.5,[-0.15,0.81,-0.025],6.069999999999999],
  ["rear",180,1,0,10.7,[0,0.82,-0.266],3.951],
  ["right",270,2,0,10,[0,0.81,0.01],6.0169999999999995],
  ["wide",215,6,0,10.7,[0.116,0.82,-0.05],6.135999999999999],
  ["starboard",319,10,0,10.48,[-0.102,0.815,0.04],5.991],
  ["roof",268,78,0,10.08,[-0.02,0.81,0.025],6.273],
  ["high",205,34,0,9.45,[-0.117,0.846,0.073],6.675],
  ["base",210,-4,1,10.4,[-0.01,0.749,-0.016],6.096],
  ["face",0,2,0,7,[0,0.726,2.272],2.613],
  ["lip",7,1,0,8,[0,0.623,2.337],1.767],
  ["bow",0,1,0,6,[0,0.718,2.443],0.768],
  ["seal",354,3,0,7,[0.001,0.856,2.472],0.339],
  ["arch",331,3,0,6,[0.356,0.724,2.389],1.128],
  ["side",260,8,0,7,[0.96,0.709,0.283],2.97],
  ["tyre",241,3,0,7,[0.912,0.37,1.593],1.449],
  ["hub",90,0,0,7,[-0.928,0.358,1.658],1.35],
  ["fin",311,8,0,7,[0.752,1.035,2.116],0.718],
  ["signal",9,1,0,6,[-0.782,0.593,2.296],0.486],
  ["lamp",331,2,0,6,[0.744,0.878,2.304],0.594],
  ["topper",322,5,0,6,[0,1.181,2.159],0.63],
  ["screen",352,3,0,7,[0,1.324,0.666],1.913],
  ["round",337,2,0,5,[0.907,1.158,0.552],0.451],
  ["boot",180,4,0,8,[0,0.752,-2.217],2.406],
  ["rearstop",198,3,0,7,[0.67,0.542,-2.36],0.717],
  ["outlet",166,-1,0,7,[-0.472,0.295,-2.342],0.719],
  ["fab",252,5,0,10,[0.141,0.794,-0.112],5.868],
  ["fleet",38,6,0,10,[0.059,0.836,0.055],5.958],
  ["radio",293,9,0,8,[0.379,1.19,0.31],3.87],
  ["pit",332,6,0,10,[-0.1,0.852,0.174],5.706],
  ["circuit",265,1,0,6,[0.934,0.355,1.65],1.423],
  ["sidecrest",90,5,0,6,[-0.98,0.589,1.132],0.473]]:
   p=np.deg2rad(az);q=np.deg2rad(el)
   depth=(np.cos(p)*aim[2]-np.sin(p)*aim[0])*np.cos(q)+(aim[1]-.85)*np.sin(q)
   c=[az,el,roll,d,500*(1.-depth/d)/span,0.,0.]
   c[5:]=(np.array([250,150])-project3(np.array([aim]),c)[0]).tolist()
   out[key]=dict(camera=c)
 return out
if __name__=='__main__':
 views=observation();output.mkdir(exist_ok=True,parents=True)
 turn={"turnstation":"station","turncap":"cap","turnwheel":"wheel","turnpass":"pass","turnwall":"wall","turnlap":"lap","turnrun":"run"}
 turns=read('../docs/DocTurn.json')
 views.update({key:views[name]for key,name in turn.items()})
 (output/'views.json').write_text(json.dumps(views,indent=1)+'\n')
 def group(k):
  if k in ('pit','radio'):return (3,'0,0,0')
  if k in ('fab','fleet'):return (2,'0,0,0')
  if k=='circuit' or views[k].get('photo')=='studio-015.jpg':return (1,'0,0,0')
  if views[k].get('photo') in ('promo06-013.jpg','promo06-075.jpg'):return (0,'1,0,0')
  return (0,'0,0,0')
 from collections import defaultdict
 queue=defaultdict(list)
 for k in sys.argv[2:] or views:
  angle=''
  if k in turn:
   angle='park'if turn[k]in ('station','wheel','cap')else 'race'if turn[k]in ('run','lap')else 'dirt'
  queue[(*group(k),angle)].append(k)
 for (mode,pose,angle),keys in queue.items():
  if angle:os.environ['DOC_TURN']=json.dumps(turns[angle]['rack'])
  else:os.environ.pop('DOC_TURN',None)
  os.environ.update(HERITAGE=str(mode),POSE=pose)
  model,rr,cloud=load(6,True)
  for k in keys:
   draw(model,views[k]['camera'],True).save(output/(sys.argv[1]+'-'+k+'.jpg'),quality=95,subsampling=0)
   print(k,flush=True)
  for r in rr:r.release()
