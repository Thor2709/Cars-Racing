"""Curate and verify the vehicle dynamics reading list.
This keeps the URLs, response digests and scope of use, never the articles.
Run from repository root in an existing study directory.
"""
from pathlib import Path as P
import os,sys,json,hashlib,re
base=P(os.environ.get('STUDY','.'))
src=base/'ref'
out=P(sys.argv[1])if len(sys.argv)>1 else P('docs/DynamicsSources07.json')
records=[];seen=set();sourceList=[]
def include(field,ids,role):
 for key in ids.split():
  meta=json.loads((src/(key+'.meta.json')).read_text())
  body=src/(key+'.'+meta['type'])
  digest=hashlib.sha256(body.read_bytes()).hexdigest()
  assert meta['ok']and meta['status']=='200'and digest==meta['sha256'],(key,meta)
  if digest in seen or any(r['url']==meta['url']for r in records):continue
  seen.add(digest);sourceList.append(key+' '+meta['url'])
  label=' '.join(meta['title'].split())
  if key.startswith('epa'):
   label='US EPA light-duty test vehicles, model year 20'+key[3:]
  elif key in cards:label=cards[key]
  record=dict(id=key,topic=field,title=label,usage=role,url=meta['url'],sha256=digest,bytes=body.stat().st_size)
  if meta.get('source')and meta['source']!=meta['url']:record['finalUrl']=meta['source']
  records.append(record)
cards={
 'gPac':'Project Chrono sedan tyre, PAC2002 parameter file for 245/40 R18',
 'gT0':'Project Chrono generic tyre, MF 6.2 example parameters for 255/55',
 'gTM':'Project Chrono TMeasy sedan tyre parameters',
 'gT4':'Project Chrono Fiala example tyre',
 'licenseCh':'Project Chrono BSD licence',
 'ferodoDs':'Ferodo Racing DS2500 operating range',
 'adacG11':'ADAC Autotest BMW 730d Steptronic',
 'specSheet17':'BMW specifications and press material',
 'sapTire':'Alcázar Vargas et al. Modeling of the Influence of Operational Parameters on Tire Lateral Dynamics, Sensors 22 (2022), 6380',
 'euroBraking':'UN Regulation No. 13-H, OJ L 335 of 22 December 2015, including Annexes 6 and 9',
 'coastUS':'40 CFR § 1066.305, road-load force specification',
 'fmvss126':'49 CFR § 571.126, electronic stability control',
 'fmvss135':'49 CFR § 571.135, light vehicle brake systems',
 'roadField40':'US EPA test car list field definitions, 2000–2009'
}
include('Transient response','sapTire','Reference tyre only. Speed and normal-load dependence of relaxation length and load-dependent cornering stiffness. Equations 6 and 7.')
include('Tyre models','chronoTire chronoTmeasy rillMeas mathMF mftLoad mathTire mfCamberSlip racecarTyre raceGrip raceRubber','Model choice, slip definitions, force limits, contact assumptions or comparison architecture. No make-specific calibration inferred.')
include('Reference curves','gPac gT0','Centred, offset-free test sections of these example files. Both use zero camber at the reference pressure. Rebuild with tests/rig.py.')
include('Model families','gTM gT4 licenseCh','Context for the range of model capabilities in publicly available examples. The game has its own force solver.')
include('Road and tyre','fhwaTexGuide fhwaAdvisory fhwaFriction isoRoad chronoTerrain','Texture wavelengths, wet friction, surface profiles and road height fields. No local Zandvoort friction map is available from these sources.')
include('Wet tyre evidence','adacUhp adacTest3 adacTest2','ADAC test definitions, years, dimensions and braking speeds. Flooded trough and wet stopping are different tests.')
water=json.loads((base/'out/drywet.json').read_text())
for sample in water['sets']:
 include('Wet tyre samples',' '.join(q['id']for q in sample['items']),str(sample['year'])+' ADAC test. Selected tyre and size. The wet and dry average decelerations are computed from the published stopping distances.')
include('Water and wear','adacWorn adacTief contiHydro michelinWet','Tread, pressure and speed sensitivity. The ADAC depth comparison used winter tyres. Only the direction and order of magnitude transfer here.')
include('Braking and stability','mathBrake mathABS boschABS boschESC splitBosch','Hydraulic torque, wheel-speed feedback and selective intervention. Implementation and gains are independent estimates.')
include('Brake heat','ferodoDs ebcTherm pagid','Product-specific pad examples, useful for temperature and compound sensitivity. Actual friction curves for the individual cars are unknown.')
include('Stability and test protocols','euroBraking fmvss126 fmvss135','Engineering test concepts only. The simulations cannot demonstrate regulatory approval.')
include('Suspension and load transfer','chronoSusp mathSusp mathCamber mathDamper mathAero math2axle raceDampers','Sprung and unsprung motion, damping, suspension geometry and rigid-body dynamics. Exact hard points are unavailable for most of the cars.')
include('Aerodynamic forces','nasaAir nasaDrag nasaLift raceAeroFlow raceAero','Dynamic pressure, drag, vertical load, wake effects and sensitivity to ride height. The game uses approximate coefficients.')
include('Powertrain','mathMotor mathTC mathDiffe mathDiff mathAxle mftRolling','Engine, converter, differential and rolling-resistance modelling. Reference implementations and terminology only.')
include('Road load','coastUS roadField40','Test procedure, coefficient units and road-load reporting conventions.')
include('Road load records','epa04 epa06 epa17 epa25 epa26','EPA car list records. See the road-load table in the report for matching variants, surrogate comparisons and exclusions.')
include('Instrumented road tests','adacG11 astonRecent','G11 rear-drive 730d and current Vantage road test comparisons. Year, drivetrain, brake options, tyre and launch procedures limit direct matching.')
include('Porsche specifications','specSheet0 specSheet1 specSheet3 specSheet6','Selected 944 Turbo S and 930 S driveline, tyre or performance context. See the separate model-specific source files for identification.')
include('Aston Martin specifications','specSheet7 specSheet8 specSheet9 specSheet10 specSheet11 specSheet12 specSheet14 specSheet15 specSheet16','DB5, initial V540, early VH and contemporary Vantage. Variant-specific history and specification checks.')
include('Other production cars','vfSheet','Holden reference. The project also carries separate sources on both wagons and the G11 BMW.')
assert len(records)>55 and len({r['url']for r in records})==len(records)
out.write_text(json.dumps(dict(project='Apex Run',stage=7,scope='Selected public engineering and test references checked during the dynamics study. A digest identifies the response used. Hosts may update it. Model, circuit and asset sources are catalogued separately.',count=len(records),references=records),ensure_ascii=False,indent=2)+'\n')
(out.parent/'DynamicsSources07.txt').write_text('\n'.join(sourceList)+'\n')
print('Curated',len(records),'references',len(seen),'unique checksums')
