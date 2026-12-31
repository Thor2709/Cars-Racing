"""Neutral studio views of the DJ build with fixed observations.
From cars/ set HI=1 PX=1600 and run python src/dj_render.py <tag>.
The .json table also drives the Three.js paired lighting test.
"""
from pathlib import Path
import json,sys,os
from proof import *
folder=Path('../dev/film06/dj');folder.mkdir(parents=True,exist_ok=True)
read=lambda name:json.loads(Path(name).read_text())
def crop(c,rect):
 x,y,w=rect
 return [*c[:4],c[4]*500/w,(c[5]-x)*500/w,(c[6]-y)*500/w]
def observation():
 data=read('dj06.json');lenses=read('dj06-camera.json')
 out={}
 for q,name in zip(data['side'],['macro','track','moving']):
  c=lenses[q['ref']]['camera']
  out[name]=dict(camera=crop(c,q['window']),photo=q['ref'],crop=q['window'])
 for q,names in zip(data['rear'],[['low','tail','vent'],['high','tiny']]):
  c=lenses[q['ref']]['camera']
  for name,rect in zip(names,q['crops']):out[name]=dict(camera=crop(c,rect),photo=q['ref'],crop=rect)
 for name,rect,base in [('far',[425,275,625],'tail'),('run',[289,134,840],'moving'),('small',[746,339,234],'moving')]:
  ref=out[base]['photo']
  out[name]=dict(camera=crop(lenses[ref]['camera'],rect),photo=ref,crop=rect)
 live=read('../docs/FilmAngles.json')[1]
 assert live['id']==1
 old=read('angles06-camera.json')['1']
 # This measurement used an 960-wide working frame. Derive the
 # corresponding crop from the registration, including its principal shift.
 orig,c=old['view'],live['framing'][0]
 k=c[4]/orig[4]
 width=read('angles06.json')[1]['width']
 out['press']=dict(camera=c,photo=live['reference'],map=[k*width,c[5]-k*orig[5],c[6]-k*orig[6]])
 for name,a,b,r,d,aim,span in [
  ('rearfield',180.,1.,0.,7.35,[.0,1.001,-1.41],2.94),
  ('underside',203.,-1.,0.,7.6,[.0,.486,-1.61],2.12),
  ('roof',263.,61.,0.,9.43,[.0,1.1,-.19],5.35),
  ('blade',192.,-3.,0.,8.,[0.,1.89,-1.19],2.98),
  ('rear',190.,-1.,-2.,9.,[0,1.18,-.2],5.72),('wide',230.,11.,0.,8.35,[0,1.16,-.24],5.61),
  ('side',270.,.6,0.,12.,[0,1.18,0.],5.36),('other',90.,.6,0.,12.,[0,1.18,0.],5.36),
  ('nose',3.,3.,0.,9.22,[0,1.11,.38],5.54),('front',46.,8.,0.,8.59,[0,1.17,.06],5.74),
  ('port',139.,8.,0.,8.88,[0,1.16,-.15],5.68),('starboard',312.,8.,0.,8.99,[0,1.15,.23],5.67),
  ('plate',180.,4.,0.,7.,[0.,1.063,-1.43],2.667),('upper',184.,5.,0.,6.,[.0,1.33,-1.296],1.77),
  ('bass',181.,2.,0.,7.,[-.01,.752,-1.454],1.35),
  ('hatch',194.,-1.,-2.,6.,[-.008,1.01,-1.45],2.27),
  ('wires',260.,-6.,-10.,8.,[.712,1.33,-.531],1.358),
  ('otherstack',94.,1.,4.,7.,[-.706,1.34,-.517],1.39),
  ('eq',277.,1.,1.,6.5,[1.,.467,.13],1.25),
  ('wing',216.,-1.,0.,8.,[.02,1.989,-1.235],3.20),
  ('jets',181.,1.1,0.,7.5,[-.008,.32,-2.],1.63),
  ('marker',184.,1.,0.,6.9,[.69,.944,-1.48],.693),
  ('woofer',248.,6.,0.,5.5,[.746,1.324,-.22],.495)]:
  focus=np.array([aim])
  a0,b0=np.deg2rad([a,b]);depth=(np.cos(a0)*aim[2]-np.sin(a0)*aim[0])*np.cos(b0)+(aim[1]-.85)*np.sin(b0)
  v=[a,b,r,d,500.*(1-depth/d)/span,0.,0.]
  v[5:]=([250.,150.]-project3(focus,v)[0]).tolist()
  out[name]=dict(camera=v)
 return out
def main():
 shots=observation()
 (folder/'views.json').write_text(json.dumps(shots,indent=1)+'\n')
 model,rr,cloud=load(1,True)
 for key in sys.argv[2:] or shots:
  v=shots[key]['camera'];f=folder/(sys.argv[1]+'-'+key+'.jpg')
  draw(model,v,True).save(f,quality=96,subsampling=0)
  print(key,flush=True)
 for r in rr:r.release()
if __name__=='__main__':main()
