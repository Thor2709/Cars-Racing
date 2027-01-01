"""Curate and verify the vehicle dynamics reading list.
This keeps the URLs, response digests and scope of use, never the articles.
Run from repository root in an existing study directory.
"""
from pathlib import Path as P
import os,sys,json,hashlib,re
base=P(os.environ.get('STUDY','.'))
src=base/'ref'
out=P(sys.argv[1])if len(sys.argv)>1 else P('docs/DynamicsSources08.json')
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
# New 08 studies. Apply the same response and digest checks to every entry.
# The public tyre files supply numerical examples, never model-specific tests.
cards.update({
 'caseT1':'Project Chrono, 185/80 R14 example for a Volkswagen microbus, PAC2002',
 'caseT0':'Project Chrono, SUV 265/70 R18 example, PAC2002',
 'caseT4':'Project Chrono, UAZBUS 225/75 example, PAC2002',
 'caseT5':'Project Chrono, Polaris 279 mm nominal section example, PAC2002',
 'shock8_00':'Project Chrono, generic MacPherson strut example',
 'shock8_01':'Project Chrono, HMMWV front double wishbone specification',
 'shock8_02':'Project Chrono, HMMWV front double wishbone with tabulated damper',
 'shock8_03':'Project Chrono, HMMWV rear double wishbone with tabulated damper',
 'shock8_04':'Project Chrono, sedan double wishbone example',
 'shock8_05':'Project Chrono, generic multi-link example',
 'air_ods10_00':'Chalmers, 2022. Driver subjective feedback study during crosswind gusts on driving simulator for high speed straight line driving',
 'air_ods10_01':'Chalmers. Shape Optimisation of Vehicles for Crosswind Stability Using Neural Networks',
 'air_ods10_03':'Chalmers, 2014. Large Eddy Simulation of a Simplified Car Model Exposed to an Unsteady Harmonic Crosswind',
 'air_ods10_04':'Chalmers. Steady and Unsteady Numerical Analysis of the DrivAer Model',
 'air_open8_13':'Technical University of Munich, DrivAer research geometry and experimental programme',
 'air_cite8_03':'SAE 980392. Transient pressures and forces on a generic hatchback under a gust',
 'air_cite8_04':'SAE 2018-01-0722. Active Crosswind Generation and Its Effect on the Unsteady Aerodynamic Vehicle Properties Determined in an Open Jet Wind Tunnel',
 'air_pri10_00':'SAE 2016-01-1601. Fully coupled six degree of freedom crosswind study',
 'air_pri10_01':'SAE 2020-01-0671. Experimental investigation of transient automotive aerodynamics',
 'air_books8_07':'MathWorks Vehicle Dynamics Blockset. Vehicle Body 6DOF',
 'air_books8_08':'MathWorks Vehicle Dynamics Blockset. Vehicle Body 3DOF',
 'air_open9_05':'SAE 2001-01-0133. Passenger Car Stability Under Random Wind Excitation',
 'air_open9_06':'SAE 2000-01-0874. Wake Surveys Behind a Passenger Car Subjected to a Transient Cross-Wind Gust',
 'brakeDisc':'MathWorks Simscape Driveline. Disc Brake',
 'boschIB':'Bosch Mobility. iBooster',
 'boschIPB':'Bosch Mobility. Integrated power brake',
 'stopTechMath':'scR motorsports. Brake Bias and Performance',
})
import html
def papers(ids,topic,role):
 keys=ids.split()
 for k in keys:
  txt=(src/(k+'.data')).read_text()
  title=re.search(r'<article-title>(.*?)</article-title>',txt,re.S)[1]
  cards[k]=' '.join(html.unescape(re.sub(r'<[^>]+>','',title)).split())
 include(topic,ids,role)
include('Tyre equations','caseT1 caseT0','Two additional centred force, effective stiffness and trail comparisons in tests/family.py. Values at the same nominal pressure and zero camber. Combined response parameters informed the tall-sidewall sensitivity study.')
include('Parameter provenance','caseT4 caseT5','Checked the horizontal force coefficients for reuse. A shared example parameter table in multiple nominal sizes cannot support a claim of independent validation.')
include('Brake actuation','boschIB boschIPB','Overview of electromechanical assistance. The simulated booster does not use a Bosch controller or its calibration.')
include('Brake force accounting','brakeDisc stopTechMath','Piston area, force arm, clamp convention and brake balance. Reconstruct wheel torque independently from the exported channels.')
include('Caliper reference','apType19 apType26 apType34 apType35 apType36 apType37 apType41 apType42 apType50 apType52 apType78','Public AP Racing examples. Piston number, bore and area conventions, rotor and pad sizes inform plausible hardware ranges. They do not identify the calipers fitted to each car.')
include('Hydraulic reference','apType82 apType84 apType88 apType89','AP Racing master cylinder packaging, actuation and bore examples. Pedal and booster ratios remain estimates.')
include('Suspension layout','shock8_00 shock8_04 shock8_05','Open suspension templates for installation geometry, units and body-to-hub linkage. No pickup coordinates were transplanted to a production model.')
include('Shock absorber representations','shock8_01 shock8_02 shock8_03','Compare a linear suspension example and distinct front and rear tabulated damper forms. The HMMWV force curves do not describe the player cars.')
papers('p10532792 p9228707','Contact and road adhesion','Context for finite footprints, surface texture, rubber contact and adhesion. The project has no measured aggregate map for Zandvoort.')
papers('p11825053','Surface hydraulics','Water film modelling, sensitivity to texture, rain and slope. Table 3 supplies a reference Manning roughness of 0.016. The assumed crossfall floor and outlets remain synthetic.')
papers('p11991484 p12693772 p9266007','Wet surface limits','Context for water depth, topography, rolling speed and the difference between local film thickness and an aquaplaning threshold. Runway results were not fitted to these cars.')
papers('p12986543 p13860140','Road heat storage','Pavement volumetric heat capacity and thermal conduction. The effective surface layer uses an estimated depth. Its cooling time is a modelling choice.')
papers('p13809227 p13468885 p12656291','Suspension dynamics','Damping hysteresis, semi-active control strategies and limits on preview. The four corner valves use measured simulation states only.')
papers('p10708760 p12566140','Suspension tests','Measurement and chassis response context. The four-post inputs in this repository are synthetic.')
papers('p10819876 p12654942 p13529738','Brake and yaw control','Research comparison for integrated chassis feedback and low-adhesion control. The implemented regulator is deterministic and does not use a trained network.')
include('Vehicle force conventions','air_books8_07 air_books8_08','Reference frames, body velocities and the six aerodynamic force and moment terms. Default lookup values are not car data.')
include('Transient aerodynamic studies','air_cite8_03 air_cite8_04 air_pri10_00 air_pri10_01 air_open9_05 air_open9_06','Public abstracts only. Test design, transient wind-tunnel excitation, flow separation and handling metrics. No numerical tables are inferred from the abstracts.')
include('Crosswind rig','air_ods10_00','Table 3.2 gives the 1.6 second gust conditions, ±5 m/s and transition durations. Section 3.3 describes the coupling. The game rig uses smooth ramps, zero steering and a coasting car.')
include('Aerodynamic reference shape','air_ods10_03','Figures 1.2.3–4 and 4.3.1–2. Approximate magnitude of steady and transient coefficients on the 0.28 m Willy body at 21 m/s. Used for trends only. The exact yaw moment normalization is not assumed transferable.')
include('Body shape and wind','air_ods10_01 air_open8_13 air_ods10_04','Sensitivity of body shape and rear geometry, reference area definitions and DrivAer test practice. The game measures projected areas directly and estimates pressure centres.')
papers('p11279279 p12222866','Aerodynamic scope','Drag and crosswind background. The desert highway and SUV conditions are distinct from Zandvoort.')

cards.update({
 'mathVel2':'MathWorks. Vehicle Dynamics Blockset, Bicycle Model',
 'mathXY':'MathWorks. Vehicle Body 1DOF Longitudinal',
 'chrTMeasy':'Project Chrono. TMeasy, wheel-centred transport and bristle friction',
 'chrTMsimple':'Project Chrono. TMsimple, standstill and steady tyre forces',
 'chrFiala':'Project Chrono. Fiala physical tyre model',
 'chrPac02':'Project Chrono. PAC02 tyre model',
 'chrPac89':'Project Chrono. PAC89 tyre model',
 'vehicleK':'Mendes, Vehicle Dynamics Lateral. Vehicle Simple Nonlinear Modeling',
 'nhtRoll':'NHTSA. Federal Motor Vehicle Safety Standards, Electronic Stability Control Systems, Controls and Displays. 2007 final rule, RIN 2127-AJ77',
 'sddl14_2':'Weiss and Gerdes. High Speed Emulation in a Vehicle-in-the-Loop Driving Simulator',
 'sddl14_4':'Goh, Goel and Gerdes. A Controller for Automated Drifting Along Complex Trajectories, AVEC 2018',
 'sddl14_5':'Laurense and Gerdes. Speed Control for Robust Path-Tracking for Automated Vehicles at the Tire-Road Friction Limit, AVEC 2018',
 'sddl14_6':'Zhang, Thornton and Gerdes. Tire Modeling to Enable Model Predictive Control of Automated Vehicles From Standstill to the Limits of Handling, AVEC 2018'
})
include('Frame conventions','vehicleK mathVel2 mathXY','Coordinate frames, CG velocity, sideslip and separate body rotation. Check the direction of the lateral acceleration terms and handling of reverse travel.')
include('Sliding and rolling tyre states','chrTMeasy chrTMsimple chrFiala chrPac02 chrPac89','Implementation comparisons. Examined limits of pure rolling slip, standstill and sliding transitions. The game uses its own strain integrator and force equations.')
include('Stability control','nhtRoll','Context for the US sine-with-dwell test, sideslip and its time derivative. Current S5 and S7 thresholds are checked at 49 CFR 571.126. Nominal steering ratio and virtual test loads preclude certification.')
include('Motion cues','sddl14_2','Why yaw motion matters in a simulation. Desktop tests have no motion platform.')
include('Stability beyond peak forces','sddl14_4','Difference between rotation of the body and rotation of the velocity direction. Check the sign of the derivative of sideslip. No drift controller is imported.')
include('Trajectory control','sddl14_5','Limits on correcting path deviation with steering as tyres saturate. Motivation for testing turn-in with simultaneous longitudinal force.')
include('Tyres at low longitudinal speed','sddl14_6','Why conventional slip formulas become ill-conditioned near zero rolling velocity. Reference for treating sideways motion and rest as different states.')

assert len(records)>55 and len({r['url']for r in records})==len(records)
out.write_text(json.dumps(dict(project='Apex Run',stage=8,scope='Selected public engineering and test references checked during the dynamics study. A digest identifies the response used. Hosts may update it. Model, circuit and asset sources are catalogued separately.',count=len(records),references=records),ensure_ascii=False,indent=2)+'\n')
(out.parent/'DynamicsSources08.txt').write_text('\n'.join(sourceList)+'\n')
print('Curated',len(records),'references',len(seen),'unique checksums')
