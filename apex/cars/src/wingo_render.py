"""Six fixed film views and an all-round neutral studio for Wingo."""
from pathlib import Path
import json,sys
from proof import *
from dj_render import crop
output=Path('../dev/film06/wingo')
read=lambda p:json.loads(Path(p).read_text())
def observation():
 lens=read('wingo06-camera.json')
 obs=read('wingo06.json')
 out={}
 for k,items in [
  ('front',[('face',[12,-129,1896]),('eyes',[364,0,1252]),('frontglass',[195,272,1464]),('head',[1130,378,622]),('otherhead',[128,363,588]),('vent',[372,355,996]),('cap',[440,0,1034])]),
  ('quarter',[('glance',[0,0,1260]),('inside',[0,172,657]),('hips',[304,248,849]),('door',[334,0,700]),('heel',[65,341,739])]),
  ('rear',[('rake',[276,0,1612]),('rearbank',[433,36,797]),('jets',[410,231,946]),('flank',[67,0,1041]),('plate',[875,222,918]),('diodes',[561,108,517]),('mirror',[206,127,509])]),
  ('stair',[('span',[503,-10,1385]),('thin',[632,135,690]),('rung',[863,241,984]),('rivets',[608,206,591])]),
  ('gallery',[('lower',[0,413,462]),('ladder',[14,299,314]),('tail',[0,502,264])]),
  ('road',[('press',[1061,132,803]),('blade',[1390,140,484]),('follow',[1124,315,690])])]:
  for key,rect in items:
   out[key]=dict(camera=crop(lens[k]['camera'],rect),photo=obs[k]['ref'],crop=rect)
 for key,az,el,roll,d,aim,span in [
  ('nose',0,1,0,9.85,[-.02,1.298,.17],5.53),('front',34,8,0,10,[-.032,1.236,.018],5.978),
  ('left',90,3,0,10.8,[-.02,1.255,0],5.59),('port',141,8,0,10.5,[-.02,1.302,-.08],6.121),
  ('rear',179,1,0,10.7,[-.035,1.319,-.266],5.81),('right',270,2,0,10,[-.022,1.305,0],5.75),
  ('wide',215,6,0,10.7,[-.012,1.34,-.131],6.087),('starboard',319,9,0,10.48,[-.012,1.28,.093],5.89),
  ('roof',268,72,0,10.08,[-.02,.966,-.104],6.06),('high',205,34,0,9.45,[-.023,1.39,.073],6.57),
  ('low',210,-3,1,10.4,[.01,1.31,-.226],6.041),('rim',237,0,0,7,[.93,.4,-1.12],1.74),
  ('pylon',221,3,0,8,[.534,1.962,-1.686],1.779),('joins',156,0,0,8,[-.61,1.72,-1.694],1.44),
  ('bars',183,-2,0,7,[-.035,.633,-1.82],2.063),('pipe',221,-1,0,7.1,[.595,.349,-1.978],1.031),
  ('side',270,7,0,7.4,[.974,.432,.135],3.04),('bulbs',337,3,0,6,[.575,.743,1.88],.783),
  ('rack',331,6,1,7,[.405,1.379,-.175],1.983),('visor',342,11,0,7,[.34,1.355,-.22],1.936),
  ('wings',178,4,0,7,[-.04,1.968,-1.651],2.94),('frame',178,2,0,7,[-.04,.521,-1.787],.741),
  ('inlets',348,5,0,7,[0,.594,2.07],1.184),('under',327,-2,0,7.64,[.612,.278,1.864],1.398)]:
   p=np.deg2rad(az);q=np.deg2rad(el)
   depth=(np.cos(p)*aim[2]-np.sin(p)*aim[0])*np.cos(q)+(aim[1]-.85)*np.sin(q)
   c=[az,el,roll,d,500*(1.-depth/d)/span,0.,0.]
   c[5:]=(np.array([250,150])-project3(np.array([aim]),c)[0]).tolist()
   out[key]=dict(camera=c)
 return out
if __name__=='__main__':
 views=observation();output.mkdir(exist_ok=True,parents=True)
 (output/'views.json').write_text(json.dumps(views,indent=1)+'\n')
 model,rr,cloud=load(2,True)
 for k in sys.argv[2:] or views:
  draw(model,views[k]['camera'],True).save(output/(sys.argv[1]+'-'+k+'.jpg'),quality=95,subsampling=0)
  print(k,flush=True)
 for r in rr:r.release()
