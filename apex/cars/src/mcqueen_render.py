"""Seven fixed film views and an all-round neutral studio for Lightning McQueen."""
from pathlib import Path
import json,sys
from proof import *
from dj_render import crop
output=Path('../dev/film06/mcqueen')
read=lambda p:json.loads(Path(p).read_text())
def observation():
 lens=read('mcqueen06-camera.json')
 obs=read('mcqueen06.json')
 out={}
 for k,items in {"straight":{"chase":[781,291,1276],"tail":[843,319,1149],"row":[1019,337,809],"cap":[1004,469,345],"swash":[1211,508,421],"ribbon":[912,484,988],"number":[1591,456,360]},"opening":{"start":[838,10,1082],"foil":[981,163,373],"stays":[1120,65,710],"porthole":[1041,167,333],"print":[1214,179,472],"yellow":[1038,190,828],"tank":[1186,374,556],"corner":[1584,123,335]},"bank":{"turn":[918,265,1890],"flash":[1513,407,1030],"speck":[1519,762,834],"vents":[1429,583,491],"straps":[1706,782,718],"name":[1732,640,537],"outer":[2061,470,534]},"pass":{"bend":[441,15,835],"low":[604,120,641],"lower":[746,179,391]},"smile":{"teeth":[272,0,1328],"hed":[329,179,518],"upper":[610,5,801],"mouth":[523,329,766],"catch":[959,212,441],"pins":[409,116,969]},"stage":{"conf":[433,3,1328],"stud":[1012,504,482],"vent":[622,553,410],"left95":[680,470,479],"front95":[935,350,608],"wing":[489,319,406]},"pits":{"returning":[701,0,1219],"mark":[1269,272,629],"fenders":[1549,313,371],"silver":[985,297,442]},"hauler":{"haul":[161,120,2080],"tread":[1470,767,816],"rimcut":[1511,881,583],"letter":[1554,756,472],"glare":[871,218,950],"smallsmile":[408,861,584]},"garage":{"entry":[457,203,1870],"script":[852,474,1036],"inside":[1090,361,720],"glance":[970,265,1020],"screen":[1333,659,655]},"trail":{"run":[360,98,723],"stride":[494,151,470],"pass":[594,170,301]},"graphic":{"lap":[421,52,2400],"sidefill":[1239,535,837],"slant":[1587,338,1196],"filler":[1362,625,442]}}.items():
  for key,rect in items.items():
   out[key]=dict(camera=crop(lens[k]['camera'],rect),photo=obs[k]['ref'],crop=rect)
 for key,az,el,roll,d,aim,span in [
  ["nose",0,2,0,10,[0,0.804,0.33],3.908],
  ["front",34,10,0,10,[0.123,0.803,0.04],5.675],
  ["left",90,2.5,0,10.8,[0,0.81,0],5.569],
  ["port",141,9,0,10.5,[-0.15,0.81,-0.025],5.72],
  ["rear",180,1,0,10.7,[0,0.82,-0.266],3.827],
  ["right",270,2,0,10,[0,0.81,0.01],5.667],
  ["wide",215,6,0,10.7,[0.116,0.82,-0.05],5.786],
  ["starboard",319,10,0,10.48,[-0.102,0.815,0.04],5.641],
  ["roof",268,78,0,10.08,[-0.02,0.81,0.025],5.923],
  ["high",205,34,0,9.45,[-0.117,0.846,0.073],6.325],
  ["base",210,-4,1,10.4,[-0.01,0.749,-0.016],5.746],
  ["rim",246,0,0,7,[0.98,0.477,-1.251],1.861],
  ["hub",103,1,0,6,[-1.034,0.434,1.384],1.213],
  ["sidewall",76,2,0,5,[-1.056,0.455,1.384],1.755],
  ["gas",240,3,0,6,[0.899,1.11,-1.767],0.862],
  ["mast",201,4,0,7,[0.692,1.215,-2.314],0.8],
  ["neck",180,0,0,6,[0.538,1.036,-2.298],0.395],
  ["shield",183,1,0,8,[0,0.976,-2.294],2.394],
  ["pipes",288,0,0,6,[1.045,0.236,-0.62],0.8],
  ["rearpipe",105,-2,0,7,[-1.036,0.241,-0.614],0.864],
  ["side",270,8,0,7.4,[0.974,0.584,0.18],2.966],
  ["badges",256,4,0,6,[1.017,0.59,0.731],1.778],
  ["bonnet",345,38,0,8,[0.073,0.929,1.352],2.516],
  ["visor",331,6,0,7,[0.122,1.195,0.613],2.447],
  ["bay",187,-6,0,7,[0,0.406,-2.14],1.617],
  ["arc",180,1,0,7,[0.001,1.194,-2.296],1.895],
  ["wingtip",142,4,0,7,[-0.766,1.23,-2.284],0.891],
  ["white",180,2,0,6,[-0.649,1.004,-2.289],0.656],
  ["oiland",179,2,0,7,[0,0.776,-2.306],1.868],
  ["hoodpin",25,15,0,7,[-0.749,0.927,1.875],0.428]]:
   p=np.deg2rad(az);q=np.deg2rad(el)
   depth=(np.cos(p)*aim[2]-np.sin(p)*aim[0])*np.cos(q)+(aim[1]-.85)*np.sin(q)
   c=[az,el,roll,d,500*(1.-depth/d)/span,0.,0.]
   c[5:]=(np.array([250,150])-project3(np.array([aim]),c)[0]).tolist()
   out[key]=dict(camera=c)
 return out
if __name__=='__main__':
 views=observation();output.mkdir(exist_ok=True,parents=True)
 (output/'views.json').write_text(json.dumps(views,indent=1)+'\n')
 model,rr,cloud=load(4,True)
 for k in sys.argv[2:] or views:
  draw(model,views[k]['camera'],True).save(output/(sys.argv[1]+'-'+k+'.jpg'),quality=95,subsampling=0)
  print(k,flush=True)
 for r in rr:r.release()
