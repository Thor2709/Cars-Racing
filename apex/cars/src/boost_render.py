"""Frozen presentation cameras for Boost. See boost_measure.py for the poses."""
from pathlib import Path
import json,sys
from proof import *
from dj_render import crop
output=Path('../dev/film06/boost')
read=lambda p:json.loads(Path(p).read_text())
def observation():
 lens=read('boost06-camera.json')
 out={}
 for num,items in [(2277,[('tail',[630,0,1160]),('vent',[188,0,1312]),('plate',[696,0,730]),('skirt',[176,121,871]),('pipe',[410,130,908])]),
                   (2274,[('wing',[704,87,1148]),('guide',[949,280,724]),('lamps',[1306,248,262]),('lens',[1276,203,360]),('joint',[752,0,1158])]),
                   (2272,[('tanks',[298,0,1324]),('near',[366,82,612]),('print',[599,13,746]),('end',[830,124,670])])]:
  name='film06-0%d.jpg'%num
  for key,rect in items:out[key]=dict(camera=crop(lens[name],rect),photo=name,crop=rect)
 a=read('../docs/FilmAngles.json')[0]
 old=read('angles06-camera.json')['0'];c=a['framing'][0];v=old['view'];r=c[4]/v[4]
 out['press']=dict(camera=c,photo=a['reference'],map=[r*read('angles06.json')[0]['width'],c[5]-r*v[5],c[6]-r*v[6]])
 for key,az,el,roll,d,aim,span in [
  ('nose',0,3,0,9,[0,.8,.35],5.57),('front',34,9,0,9,[0,.775,.23],5.67),
  ('left',90,1,0,10.3,[0,.81,0],5.844),('port',143,11,0,9,[0,.825,-.1],5.91),
  ('rear',182,2,0,9.3,[0,.804,-.13],5.68),('right',270,1,0,10.3,[0,.81,0],5.844),
  ('wide',228,7,0,9.3,[0,.847,-.16],5.999),('low',197,-3,1,9.1,[0,.79,-.47],5.35),
  ('high',215,38,1,8.64,[0,.83,-.225],6.18),('roof',265,70,0,9.333,[0,.69,.01],5.96),
  ('starboard',313,7,0,9.35,[0,.764,.176],6.10),
  ('bay',185,36,0,7,[0,1.056,-1.04],2.04),('deck',249,33,0,7,[.05,1.056,-1.03],2.11),
  ('blade',217,10,0,7,[.08,1.08,-1.899],3.432),('bars',179,0,0,8,[0,.632,-1.648],1.838),
  ('bracket',188,1,0,7,[.001,.617,-1.51],.708),('led',164,-2,0,8,[-.532,.704,-1.53],.53),
  ('lower',181,-1,0,9,[.0,.311,-1.72],2.273),('sidejet',219,-2,0,8,[.56,.3,-1.771],1.29),
  ('regular',201,1,0,7,[.005,.511,-1.645],2.44),
  ('spokes',270,4,0,8,[.987,.388,-1.09],1.339),('window',236,8,0,9,[.71,.962,-.69],1.66)]:
   p=np.deg2rad(az);q=np.deg2rad(el)
   depth=(np.cos(p)*aim[2]-np.sin(p)*aim[0])*np.cos(q)+(aim[1]-.85)*np.sin(q)
   c=[az,el,roll,d,500*(1.-depth/d)/span,0.,0.]
   c[5:]=(np.array([250,150])-project3(np.array([aim]),c)[0]).tolist()
   out[key]=dict(camera=c)
 return out
if __name__=='__main__':
 views=observation();output.mkdir(exist_ok=True,parents=True)
 (output/'views.json').write_text(json.dumps(views,indent=1)+'\n')
 model,rr,cloud=load(0,True)
 for k in sys.argv[2:] or views:
  draw(model,views[k]['camera'],True).save(output/(sys.argv[1]+'-'+k+'.jpg'),quality=95,subsampling=0)
  print(k,flush=True)
 for r in rr:r.release()
