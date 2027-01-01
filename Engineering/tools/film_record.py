"""Publish exported geometry and render proofs. Original photographs stay private."""
from pathlib import Path as P
import os,hashlib,json,sys
app=P(__file__).resolve().parents[1]
def install(src,path):
 path.parent.mkdir(parents=True,exist_ok=True)
 if not src.is_file():raise FileNotFoundError(src)
 if path.exists() and os.path.samefile(src,path):return
 temp=path.with_name(path.name+'.pending')
 if temp.exists():raise RuntimeError(str(temp))
 os.link(src,temp)
 temp.replace(path)
def proof(study,tag,pairs,web=None,model='',size='',views=None,before='live',suffix='',labels=('05','06'),description=''):
 assert study.isalnum() and tag.isalnum()
 source=app/'dev/film06'/study
 target=app/'media/film/06'/study/suffix
 cameras=json.loads((source/'views.json').read_text())
 items=web.split() if web else []
 index=['# '+model+' · checkpoint 06 development model','',
    description or 'The left column shows checkpoint 05. The right column shows the candidate in the same camera. The neutral studio uses the full geometry. Night pairs use the actual Three.js vehicle, lamp and lens code on a separate stage. The owner’s Drive comparison includes photographs where available.','',
    size,'']
 record={}
 for group,label,keys in [('','Neutral inspection',pairs.split()),('fx-web-','Lamp and lens inspection',items)]:
  if not keys:continue
  index.extend(['## '+label,'','View | %s | %s'%labels,'---|---|---'])
  for k in keys:
   lens=cameras[k.split('-')[0]]
   links=[]
   for v,s in [(before,labels[0]),(tag,labels[1])]:
    p=source/(group+v+'-'+k+'.jpg')
    name=s+'-'+group+k+'.jpg'
    install(p,target/name)
    links.append('[!['+s+' '+k+']('+name+')]('+name+')')
   index.append(k+' | '+' | '.join(links))
   record[k]=lens
  index.append('')
 (target/'views.json').write_text(json.dumps(record,indent=1)+'\n')
 (target/'README.md').write_text('\n'.join(index).strip()+'\n')
if __name__=='__main__':
 if sys.argv[1]=='dj':
  proof('dj','final','nose front other port rear wide side starboard roof blade wires otherstack macro track small upper bass underside marker eq woofer jets','press far-jet macro tail plate plate-off wide','DJ','[High detail](../../../../cars/revision06/DJ.glb) · [Race model](../../../../cars/revision06/1.glb) · [Measurements and limitations](../../../../docs/DJStudy.md)')
 elif sys.argv[1]=='djlight':
  proof('dj','e','nose front other port side rear starboard roof wide wires otherstack moving macro woofer press','macro track small otherstack wide press tail plate-off','DJ · side lights','[High detail](../../../../../cars/revision06/DJ.glb) · [Race model](../../../../../cars/revision06/1.glb) · [Measurements](../../../../../docs/DJStudy.md) · [First revision](../)',before='final',labels=('D','E'),suffix='lighting',description='This compares the first speaker rebuild (D) with the recalibrated lights (E) at the same exposure. Both are test models. The rear cabinet is included as a control. See the lamp section for the three side cameras with bloom and tone mapping.')
 elif sys.argv[1]=='boost':
  proof('boost','boost2','nose front left port rear wide right starboard high roof low wing guide lamps led bars bracket plate tail sidejet vent skirt lower pipe tanks print near bay deck end joint blade window spokes press regular lens','press tanks wing lamps plate bars vent-jet low-jet blade wide regular-brake','Boost','[High detail](../../../../cars/revision06/Boost.glb) · [Race model](../../../../cars/revision06/0.glb) · [Measurements and limitations](../../../../docs/BoostStudy.md)')
 elif sys.argv[1]=='wingo':
  proof('wingo','wc','front left nose port rear right starboard wide roof high low press follow glance door rack eyes face frontglass cap visor head otherhead inside vent bulbs heel inlets under side hips rim blade span thin rung ladder pylon rivets joins wings frame lower tail bars rake diodes rearbank mirror flank jets pipe plate','face head inside eyes press rearbank jets-jet bars span follow glance wide tail-brake visor plate-off wings','Wingo','[High detail](../../../../cars/revision06/Wingo.glb) · [Race model](../../../../cars/revision06/2.glb) · [Measurements and limitations](../../../../docs/WingoStudy.md)')
  source=app/'dev/film06/wingo'
  target=app/'media/film/06/wingo'
  with (target/'README.md').open('a')as out:
   print('\n## Detail retained in the race model\n\nView | Development master | Development race model\n---|---|---',file=out)
   for k in ['head','rearbank','press','span','plate']:
    labels=['06-fx-web-'+k+'.jpg','06-fx-fast-'+k+'.jpg']
    if k=='plate':
     install(source/'fx-web-wc-plate.jpg',target/labels[0])
     labels[1]='06-fx-web-plate-off.jpg'
     k='Plate, master only. Lights on and off'
    else:install(source/('fx-fast-wc-'+k+'.jpg'),target/labels[1])
    print(k+' | '+' | '.join('[!['+k+']('+name+')]('+name+')'for name in labels),file=out)
   print('\n## Light scattering through the cover\n\nThe geometry and camera are identical in the first three frames.\n\nNo scatter | Initial | Selected | Lamps off\n---|---|---|---',file=out)
   links=[]
   for label in ['pre','wd','wc','wc-off']:
    name='light-'+label+'.jpg'
    install(source/('fx-web-'+label.split('-')[0]+'-head'+('-off'if label.endswith('-off')else '')+'.jpg'),target/name)
    links.append('[!['+label+']('+name+')]('+name+')')
   print(' | '.join(links),file=out)
 elif sys.argv[1]=='snot':
  proof('snot','sd','intake butterfly throat flange case cast fire tubes spark outer bend header lead lip knee stance lamp level profile rubber burst flare tip track deck press pattern nose front left port rear right wide starboard roof high low rim face braces pipes other valves belt side bulbs rack visor tail frame stamp leftbank rightbank liner','intake intake-part burst-jet fire-lift header-lift-1.27 stance-lift press track-jet intake-jet leftbank-jet tail-brake tubes-lift-1.27 fire-jet header-jet stance-jet flare-jet tubes-jet spark-jet pattern lamp pipes-jet valves-jet rear-brake spark-lift-1.9 level-lift','Snot Rod','[High detail](../../../../cars/revision06/Snot%20Rod.glb) · [Race model](../../../../cars/revision06/3.glb) · [Measurements and limits](../../../../docs/SnotStudy.md)')
  source=app/'dev/film06/snot'
  target=app/'media/film/06/snot'
  with (target/'README.md').open('a')as out:
   print('\n## Header and throttle checks on the race mesh\n\nSame time, same in-game lighting engine. These views use a separate studio. The three-quarter and wheel cameras include the stage floor.\n\nView | Development master | Development race model\n---|---|---',file=out)
   for k in 'intake-part fire-lift header-lift-1.27 burst-jet stance-lift press'.split():
    labels=['06-fx-web-'+k+'.jpg','06-fx-fast-'+k+'.jpg']
    install(source/('fx-fast-sd-'+k+'.jpg'),target/labels[1])
    print(k+' | '+' | '.join('[!['+k+']('+name+')]('+name+')'for name in labels),file=out)
   print('\n## Rejected or earlier versions\n\nStage | Test | Selected\n---|---|---',file=out)
   for k,tag,note in [('fire','sa','Blind side of the first cut'),('fx-web-fire-lift','sb','First pulse and mixture'),('fx-web-burst-jet','sb','First burst length'),('fx-web-intake-part','sb','Too red at part throttle'),('fx-web-press','sb','Wide smile in the road shot')]:
    group='fx-web-' if k.startswith('fx-web-')else ''
    key=k[len(group):]
    a='trial-'+group+tag+'-'+key+'.jpg'
    install(source/(group+tag+'-'+key+'.jpg'),target/a)
    b='06-'+k+'.jpg'
    print(note+' | [![Trial]('+a+')]('+a+') | [![Selected]('+b+')]('+b+')',file=out)
 elif sys.argv[1]=='mcqueen':
  proof('mcqueen','mc','nose front left port rear right wide starboard roof high base rim hub sidewall gas mast neck shield pipes rearpipe side badges bonnet visor bay arc wingtip white oiland hoodpin chase tail row cap swash ribbon number start foil stays porthole print yellow tank corner turn flash speck vents straps name outer bend low lower teeth hed upper mouth catch pins conf stud vent left95 front95 wing returning mark fenders silver haul tread rimcut letter glare smallsmile entry script inside glance screen run stride pass lap sidefill slant filler','chase-day start-day turn-jet bend-day teeth-jet conf-brake returning-brake stud-day foil-day yellow-day neck-day gas-day shield-day bay-day arc-day hub-day rear-brake mouth-jet sidewall-jet haul-brake tread-day entry-jet glance-day teeth-day run-day sidefill-day','Lightning McQueen','[High detail](../../../../cars/revision06/Lightning%20McQueen.glb) · [Race model](../../../../cars/revision06/4.glb) · [Measurements and reference notes](../../../../docs/McQueenStudy.md)')
  source=app/'dev/film06/mcqueen'
  target=app/'media/film/06/mcqueen'
  with (target/'README.md').open('a')as out:
   print('\n## Master and race mesh\n\nBoth are 06 candidates. The front and rear foils remain printed rather than emitting light. In the comparison stage, day selects daylight, jet selects acceleration at night and brake selects deceleration at night. Neither mode adds an exhaust flame to this car.\n\nAngle | Master | Race\n---|---|---',file=out)
   for k in 'chase-day turn-jet stud-day teeth-day run-day sidefill-day'.split():
    labels=['06-fx-web-'+k+'.jpg','06-fx-fast-'+k+'.jpg']
    install(source/('fx-fast-mc-'+k+'.jpg'),target/labels[1])
    print(k+' | '+' | '.join('[!['+k+']('+name+')]('+name+')'for name in labels),file=out)
   print('\n## Intermediate workshop tests\n\nTrial issue | Early mesh | Selected mesh\n---|---|---',file=out)
   for k,tag,note in [('hub','ma','Calliper intruded through the wheel centre'),('rearpipe','ma','Sill covered the back pipe'),('teeth','ma','Gaze too low'),('gas','mb','Bright filler rim'),('nose','mb','Upper lip too flat')]:
    a='trial-'+tag+'-'+k+'.jpg'
    install(source/(tag+'-'+k+'.jpg'),target/a)
    b='06-'+k+'.jpg'
    print(note+' | [![Trial]('+a+')]('+a+') | [![Selected]('+b+')]('+b+')',file=out)
   print('\n## Height test after the first validation\n\nThe alternative keeps the new body width and applies 86 percent of the new downward adjustment. It improves three views and loses precision on three. See [the height sweep](../../../../docs/McQueenHeight.json). The hood pin close-up above was intentionally preserved.\n\nView | Candidate | Alternative\n---|---|---',file=out)
   for k in 'chase start turn bend run lap rear sidefill slant shield'.split():
    a='trial-md-'+k+'.jpg'
    install(source/('md-'+k+'.jpg'),target/a)
    b='06-'+k+'.jpg'
    print(k+' | [![Test C]('+b+')]('+b+') | [![Test D]('+a+')]('+a+')',file=out)
 elif sys.argv[1]=='sally':
  proof('sally','yli','nose front left port rear right wide starboard roof high base disc hub rim shield bolt inside noseband amber flute optic bulb rearbulb badge plate exit coil bonnet mouth eyes side handle wing foot profile hero fwd drive forged sidelight amberface rearwheel bright housing doorkey wingcase arch talkback talk lowbeam rimlight smirk talkfull calm cross chin wind sweep quick quickrear pass passing passfront passback trail louvers sidewing trailwheel tips tail louvred script red piston exhaust sideglass neon firefly nightbeam grin station discbrake rosette well stud marker crest lens mirror gaze smile farlens under wish tub flat axle tray hatch pinhole turnstation turndiscbrake turnrosette turnstud turnmarker turnhero turnforged','hero-day station-day hero-off neon calm-brake grin-off smile-jet rear-brake rear-off louvred-brake lens-off optic bulb-day amber-off amber firefly-day firefly hub-day forged-day discbrake-day pass-day exit-brake tail-day eyes-jet talk-smile smile-focus wind-blink wind-day louvred-open louvred-half louvred-day doorkey-day handle-day profile-day','Sally','[Detailed model](../../../../cars/revision06/Sally.glb) · [Race model](../../../../cars/revision06/5.glb) · [Measurements and limitations](../../../../docs/SallyStudy.md)')
  target=app/'media/film/06/sally'
  source=app/'dev/film06/sally'
  with (target/'README.md').open('a')as out:
   print('\n## Intermediate tests\n\nThe four stages here use the fixed neutral camera. A and B are earlier full-size trials with fewer ambient samples. F is the version that passed the static steering check and failed the first moving test. The final candidate also folds in the revised smile.\n\nDetail | Trial | Current\n---|---|---',file=out)
   for key,tag,note in [('bolt','yla','Seams across the old spokes'),('lens','ylb','Lower bowl too pronounced'),('handle','ylb','Grip still painted on'),('smile','ylb','An angular corner'),('wish','ylf','Insufficient bump travel'),('drive','ylf','Front arch and crown'),('tub','ylf','Inner tub at static height')]:
    a='trial-'+tag+'-'+key+'.jpg';install(source/(tag+'-'+key+'.jpg'),target/a)
    b='06-'+key+'.jpg'
    print(note+' | [![Trial]('+a+')]('+a+') | [![Current]('+b+')]('+b+')',file=out)
   install(source/'fx-web-ylh-talk-smile.jpg',target/'trial-h-talk.jpg')
   print('\n### Expression check in Three.js\n\nThe final pass adjusts the motion at the corners of the smile. The neutral shape stays the same.\n\nTrial | Current\n---|---\n[![Earlier smile](trial-h-talk.jpg)](trial-h-talk.jpg) | [![Revised smile](06-fx-web-talk-smile.jpg)](06-fx-web-talk-smile.jpg)',file=out)
   print('\n## Race model under the same game lights\n\nSame development revision, two detail levels. Stage width is 810 pixels.\n\nShot | Master | Race\n---|---|---',file=out)
   for k in 'station-day amber amber-off rear-brake hub-day'.split():
    a='06-fx-web-'+k+'.jpg';b='06-race-'+k+'.jpg'
    install(source/('fx-fast-yli-'+k+'.jpg'),target/b)
    print(k+' | [![Detailed]('+a+')]('+a+') | [![Race]('+b+')]('+b+')',file=out)
 elif sys.argv[1]=='doc':
  proof('doc','dh','nose front left port rear right wide starboard roof high base face lip bow seal arch side tyre hub fin signal lamp topper screen round boot rearstop outlet fab fleet radio pit circuit sidecrest still grille crest brace blade inner lowers join edge glint hoodtip forehead bead mirror bonnet stance pass bend medal foot rail flute tooth beam hood vane fender wall rubber mould lid dusk chrome badge stays mouth casting louvre charm fins glare sky decal redrim station curve beamface strip crestside cowl plaque wheel cap script pillar visor trim handle glass rearhub run oval flare elbow lap eyes turnstation turncap turnwheel turnpass turnwall turnlap turnrun','nose-day nose face-smile signal-day screen-blink lamp lamp-day front-day station-day face-focus nose-off signal rear-brake rear-day sidecrest-day hub-day rearstop-brake screen-focus lip-smile seal-day starboard','Doc Hudson','[Detailed model](../../../../cars/revision06/Doc%20Hudson.glb) · [Race model](../../../../cars/revision06/6.glb) · [Measurements and limitations](../../../../docs/DocStudy.md)',description='The same cameras compare the live 05 and development 06 cars. These neutral inspections use the detailed models. Keys starting with turn apply the measured steering to both columns. The front views on dirt use the focused expression. Dusk uses the red wheels, fab and fleet show the period livery, and pit and radio include the headset. Lighting pairs use Three.js with the race lamp controls on a separate stage. The five source photographs are in the private comparison only.')
  target=app/'media/film/06/doc'
  source=app/'dev/film06/doc'
  with (target/'README.md').open('a')as out:
   print('\n## Intermediate checks\n\nThese show why the intermediate models changed. Lower sample counts and smaller proof images were used in early trials. D and E show the race model in the studio, with a larger gap above the tyre in D. The final column always shows the detailed model.\n\nChange | Trial | Current\n---|---|---',file=out)
   for key,tag,note in [('signal','da','Rail visible through the small lamp'),('bow','da','Early arch and brace junction'),('hub','db','Ring geometry before opening the well'),('tyre','dc','Static pass, interference on compression'),('hub','dd','Room for suspension travel, distorted badge'),('hub','de','Straighter badge, tyre touching under load'),('seal','df','Blunt upper ends on the braces'),('face','df','Bumper, enamel and rail alignment'),('vane','dg','Missing upper V in the exported mesh')]:
    a='trial-'+tag+'-'+key+'.jpg';install(source/(tag+'-'+key+'.jpg'),target/a)
    b='06-'+key+'.jpg'
    print(note+' | [![Trial]('+a+')]('+a+') | [![Current]('+b+')]('+b+')',file=out)
   print('\n## Same game lighting at both levels of detail\n\nThe two models use the same car, camera and light settings for this comparison. The standard 810-pixel stage keeps the live post effects enabled.\n\nView | Detailed | Race\n---|---|---',file=out)
   for k in 'nose-day nose lamp signal-day hub-day rear-brake'.split():
    a='06-fx-web-'+k+'.jpg';b='06-race-'+k+'.jpg'
    install(source/('fx-fast-dh-'+k+'.jpg'),target/b)
    print(k+' | [![Detailed]('+a+')]('+a+') | [![Race]('+b+')]('+b+')',file=out)
 elif sys.argv[1]=='king':
  proof('king','kg','nose front left port rear right wide starboard roof high base face grin chin badge medallion figure eyes lid aero foil pylon turn flange sail roofmark deck rail trunk backlight opposite porthole quarter wingtip fuel rearlogo word door handle lock step vent cover bodyline arch sponsors scoop nut wheel backwheel lip cap archtrim glass rest mark altdoor althandle altlock altstep altvent altcover altbodyline altarch altsponsors altscoop altnut altwheel altbackwheel altlip altcap altarchtrim altglass altrest altmark station leader dual rightpin topbar straight pickup cameras interview smirk detail iris number handlebar triangle curves sill key pass venting outlet driverhub capfuel overtake tailfin passwheel hand passlock lettering stamp polish paint spindle garage sticks rubber nuts highlights flash scripts glare plan symbol two roofpanel banking feature othercap stripe checker highroof sprint scrum beams inflection limelight brace markings lugs lightyear','nose-day nose face-focus grin-smile eyes-blink right-day door-day altcover-day altwheel-day altcap-day quarter-day rear-brake rear-off rail-brake rearlogo-day badge-day starboard-day left-day wingtip-day backlight-day altscoop-day step-jet','The King','[Detailed model](../../../../cars/revision06/The%20King.glb) · [Race model](../../../../cars/revision06/7.glb) · [Measurements and limitations](../../../../docs/KingStudy.md)',description='The left column is checkpoint 05. The right column is revision G of the checkpoint 06 candidate. The first 75 pairs use neutral cameras. The next 60 are fixed crops from 14 estimated source cameras. The neutral renders use a fixed expression. The Three.js pairs include blink, focus and smile. The race body has a passive tail reflector and two unlit exhausts. Brake, jet and off set the driving inputs, so an unlit part should remain dark. Source frames appear in the private comparison only.')
  target=app/'media/film/06/king'
  source=app/'dev/film06/king'
  with (target/'README.md').open('a') as out:
   print('\n## Intermediate checks\n\nEarly renders use fewer ambient-occlusion rays and some use a lower image resolution. The final column uses the detailed model.\n\nInspection | Trial | Current\n---|---|---',file=out)
   for key,tag,note in [('door','ka','A · Plate too close to the 3'),('altdoor','ka','A · Early spacing of digits'),('altwheel','kb','B · Tyre still contacts inner arch on compression'),('garage','kc','C · Higher inner well'),('scripts','kc','C · Early tail panel'),('hand','kd','D · Recess and folded trim'),('sticks','ke','E · Decal clipped at the old seam'),('sticks','kf','F · Complete texture with letters buried in the fender')]:
    a='trial-'+tag+'-'+key+'.jpg';install(source/(tag+'-'+key+'.jpg'),target/a)
    b='06-'+key+'.jpg'
    print(note+' | [![Trial]('+a+')]('+a+') | [![Current]('+b+')]('+b+')',file=out)
   print('\n## Three.js under the same lighting\n\nView | Detailed | Race\n---|---|---',file=out)
   for k in 'nose-day grin-smile altcover-day altwheel-day quarter-day rear-brake eyes-blink'.split():
    a='06-fx-web-'+k+'.jpg';b='06-race-'+k+'.jpg'
    install(source/('fx-fast-kg-'+k+'.jpg'),target/b)
    print(k+' | [![Detailed]('+a+')]('+a+') | [![Race]('+b+')]('+b+')',file=out)
 else:raise ValueError(sys.argv[1])
