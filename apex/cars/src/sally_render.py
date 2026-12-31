"""Nine fixed film views and an all-round neutral studio for Sally."""
from pathlib import Path
import json,sys,os
from proof import *
from dj_render import crop
output=Path('../dev/film06/sally')
read=lambda p:json.loads(Path(p).read_text())
def observation():
 lens=read('sally06-camera.json')
 obs=read('sally06.json')
 out={}
 for k,items in {"hero":{"hero":[305,64,1225],"fwd":[634,382,666],"drive":[672,428,516],"forged":[770,497,332],"sidelight":[699,434,300],"amberface":[725,452,209],"rearwheel":[1248,335,593],"bright":[533,289,389],"housing":[322,275,618],"doorkey":[1188,293,344],"wingcase":[1004,229,460],"arch":[742,325,615],"talkback":[635,85,656]},"talk":{"talk":[221,120,1085],"lowbeam":[425,386,337],"rimlight":[935,318,316],"smirk":[638,521,402],"talkfull":[426,336,750]},"calm":{"calm":[221,120,1085],"cross":[468,401,264],"chin":[611,461,537],"wind":[392,152,805]},"sweep":{"sweep":[75,362,703],"quick":[331,499,359],"quickrear":[68,489,329]},"pass":{"pass":[122,346,750],"passing":[408,491,381],"passfront":[481,533,264],"passback":[114,509,298]},"trail":{"trail":[182,391,679],"louvers":[222,484,291],"sidewing":[449,446,241],"trailwheel":[402,534,276],"tips":[216,569,236]},"tail":{"tail":[46,560,769],"louvred":[79,665,348],"script":[97,741,223],"red":[212,730,229],"piston":[326,756,308],"exhaust":[65,790,307],"sideglass":[272,591,413]},"neon":{"neon":[110,354,841],"firefly":[219,583,317],"nightbeam":[332,540,319],"grin":[479,619,370]},"studio":{"station":[153,64,1250],"discbrake":[276,397,573],"rosette":[339,456,401],"well":[311,265,559],"stud":[445,492,244],"marker":[488,354,297],"crest":[885,301,342],"lens":[564,241,407],"mirror":[227,118,393],"gaze":[415,66,771],"smile":[812,402,523],"farlens":[1175,299,324]}}.items():
  for key,rect in items.items():
   out[key]=dict(camera=crop(lens[k]['camera'],rect),photo=obs[k]['ref'],crop=rect)
 for key,az,el,roll,d,aim,span in [
  ["nose",0,2,0,10,[0,0.724,0.33],3.654],
  ["front",34,10,0,10,[0.123,0.724,0.04],4.983],
  ["left",90,2.5,0,10.8,[0,0.724,0],4.89],
  ["port",141,9,0,10.5,[-0.15,0.724,-0.025],5.022],
  ["rear",180,1,0,10.7,[0,0.724,-0.266],3.578],
  ["right",270,2,0,10,[0,0.724,0.01],4.976],
  ["wide",215,6,0,10.7,[0.116,0.724,-0.05],5.08],
  ["starboard",319,10,0,10.48,[-0.102,0.724,0.04],4.953],
  ["roof",268,78,0,10.08,[-0.02,0.724,0.025],5.2],
  ["high",205,34,0,9.45,[-0.117,0.724,0.073],5.553],
  ["base",210,-4,1,10.4,[-0.01,0.724,-0.016],5.045],
  ["disc",274,1,0,5,[0.873,0.339,1.17],1.263],
  ["hub",89,1,0,6,[-0.884,0.336,1.17],0.967],
  ["rim",240,1,0,7,[0.949,0.357,-1.16],1.409],
  ["shield",305,0,0,7,[0.879,0.338,1.171],0.416],
  ["bolt",251,4,-3,7,[0.88,0.387,1.171],0.382],
  ["inside",287,8,2,6,[0.883,0.446,1.106],0.652],
  ["noseband",291,6,0,6,[0.848,0.593,1.577],0.572],
  ["amber",54,8,0,6,[-0.843,0.605,1.566],0.479],
  ["flute",89,0,0,6,[-0.848,0.607,1.577],0.275],
  ["optic",26,18,0,6,[-0.624,0.724,1.782],0.76],
  ["bulb",14,19,0,6,[-0.643,0.776,1.681],0.436],
  ["rearbulb",211,5,0,6,[0.619,0.66,-1.997],0.746],
  ["badge",172,0,0,6,[0.01,0.659,-2.137],0.812],
  ["plate",175,-2,0,6,[0,0.401,-2.143],0.761],
  ["exit",175,-1,0,6,[-0.486,0.245,-2.099],0.586],
  ["coil",198,24,0,7,[0,0.913,-1.845],1.624],
  ["bonnet",345,39,0,8,[0,0.874,1.404],2.579],
  ["mouth",3,1,0,6,[0,0.392,2.122],1.029],
  ["eyes",356,4,0,6,[0,1.116,0.486],1.877],
  ["side",94,6,0,7,[-0.891,0.657,0.22],2.36],
  ["handle",275,4,0,7,[0.903,0.798,-0.501],0.666],
  ["wing",257,8,0,7,[0.86,0.974,0.468],0.765],
  ["foot",23,3,0,7,[-0.547,0.503,1.777],1.811],
  ["under",90,-89,0,10,[0,0.295,0.047],4.914],
  ["wish",270,-74,0,8,[0,0.264,1.11],2.477],
  ["tub",18,-63,0,7,[-0.518,0.27,1.134],1.517],
  ["flat",0,-77,0,8,[0,0.264,1.153],2.34],
  ["axle",161,-64,0,7,[-0.47,0.313,1.142],1.312],
  ["tray",220,-71,0,7,[0.006,0.214,-0.326],2.972],
  ["hatch",125,19,0,8,[-0.109,0.843,-1.717],2.137],
  ["pinhole",284,0,0,6,[0.89,0.8,-0.504],0.28],
  ["profile",59,4,0,7,[-0.834,0.451,1.292],1.683]]:
   p=np.deg2rad(az);q=np.deg2rad(el)
   depth=(np.cos(p)*aim[2]-np.sin(p)*aim[0])*np.cos(q)+(aim[1]-.85)*np.sin(q)
   c=[az,el,roll,d,500*(1.-depth/d)/span,0.,0.]
   c[5:]=(np.array([250,150])-project3(np.array([aim]),c)[0]).tolist()
   out[key]=dict(camera=c)
 return out
if __name__=='__main__':
 views=observation();output.mkdir(exist_ok=True,parents=True)
 (output/'views.json').write_text(json.dumps(views,indent=1)+'\n')
 def stage(t):
  os.environ['WING']=str(t)
  return load(5,True)
 model,rr,cloud=stage(0)
 for k in sys.argv[2:] or views:
  draw(model,views[k]['camera'],views[k]['camera'][1]>-22.).save(output/(sys.argv[1]+'-'+k+'.jpg'),quality=95,subsampling=0)
  print(k,flush=True)
 for r in rr:r.release()
