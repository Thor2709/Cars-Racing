"""Captions for the two Newport Pagnell cars. No photographs embedded."""
limits={
 'good77':'Gooding 2019. Manual 1977 bolt-on Vantage, red. Preserve the distinction between this car and the automatic prototype. Low resolution, visible auction watermark.',
 'good65':'Gooding 2021. Left-hand drive 1965 DB5, air conditioning, matching-number 3995 cc engine. Check controls and bay routing on a UK example. Watermarked.',
 'db65':'Green 1965, 4.2 litre conversion. Shell details only. Check wheels, support hardware, induction and exhaust on a standard example.',
 'db63':'Silver 1963, 4.2 litre conversion. Check the restoration, interior and mechanical changes before modelling.',
 'db64':'Green 1964. Check trim, colour, wheels and provenance against factory cars.',
 'dbworks':'Aston Martin Works. The Vantage wing script identifies a different specification. Check shared body dimensions only.',
 'rdb64':'1964 silver. Check restoration, engine and wheel options.',
 'rdb65':'1965 green. Check restoration, engine and wheel options.',
 'db60th':'Anniversary. Blue car only. DB12 not a reference for the DB5. Do not count crops as new views.',
 'dbpress':'Manufacturer press photos. Use one version per pose. Confirm the variant and model year.',
 'dbrest':'Restoration photographs. Compare only the finished shell and fittings.',
 'dbbolt':'Silver 1977 automatic prototype. Compare details with the first production manual example. Exclude transmission and unverified trim.',
 'vb77':'First production Vantage. Etienne Dricot for Dylan Miles. Check surviving trim, wheel finish, bumper guards, grille and plate mounting.'}
maps={
 'good65':dict(enumerate(['Front quarter','Side, facing right','Rear quarter','Rear, low','Rear quarter','Side, facing left','Front quarter','Front, low','Front quarter','Vent blade','Superleggera script','Arch and wire wheel','Grille and emblem','Crest detail','Rear bumper','Tail lamp column','Sill badge and wheel','Boot handle','Cabin','Left-hand driving position','Instrument panel','Steering hub','Shifter','Pedals','Front seats','Dashboard','Rear seats','Cushion','Front seat','Knock-off','Engine bay','Cam cover and airbox','Carburettor side'])),
 'good77':dict(enumerate(['Front quarter','Head-on','Front quarter','Side facing left','Rear quarter','Rear quarter','Rear quarter','Side facing right','Steering and gauges','Driver seat','Centre console','Tachometer','Cibie lamp','Lower ducts and bumper','Fender and wheel','Separate spoiler and taillamp','Cam covers and plenum'])),
 'db65':{0:'Head-on',1:'Front quarter',2:'Profile facing left',3:'Rear quarter',4:'Rear',5:'Rear quarter',6:'Profile facing right',7:'Front quarter',8:'Front',9:'Front quarter',10:'Wing vent and wheel',11:'Rear arch',12:'Boot',13:'Rear',14:'Rear arch',15:'Front arch',23:'Rear',26:'Distant profile',46:'Rear lamps and bumper',50:'Rear quarter',54:'Tail and pillar',55:'Boot lock and lamps',58:'Rear bumper',62:'Rear arch',65:'Rear pillar',66:'Front arch',70:'Boot emblem',74:'Headlamp bezel',75:'Grille',78:'Wing mirror',82:'Window seal',86:'Panel fit',90:'Lower badge',94:'Quarter fitting',98:'Stacked rear lenses',102:'Boot trim',106:'Boot trim',110:'Spokes',114:'Wheel',118:'Knock-off and spokes',122:'Driver seat',128:'Door panel',163:'Instrument cluster',173:'Speaker',178:'Tachometer',183:'Centre console',188:'Underside of bonnet',190:'Bonnet hinge',197:'Intake side',205:'Intake and fuel lines',207:'Exhaust route',209:'Spare wheel well',211:'Tunnel and exhaust',213:'Twin pipes',215:'Chassis rail',217:'Front wheel from beneath',219:'Underfloor'},
 'db63':{0:'Front',1:'Front quarter',2:'Profile facing right',3:'Rear quarter',4:'Rear',5:'Rear quarter',6:'Profile facing left',7:'Front quarter',8:'Bonnet scoop',9:'Scoop lip',10:'Front lamp stack',11:'Grille and wing',12:'Headlamp cover',14:'Lower lamp and grille',16:'Grille top',18:'Front wheel',19:'Bumper end',23:'Bumper and grille',27:'Pillar',31:'Wiper',35:'Seal',39:'Side glass',42:'Bonnet badge',51:'Twin exhaust',60:'Rear lamp stack',69:'Rear glass',78:'Lower badge',87:'Filler door',91:'Paint measurement',118:'Arch clearance',124:'Wire wheel',130:'Sill height',140:'Inertia belt',210:'Gear lever',235:'Door jamb',245:'Door pocket',255:'Hinge pillar',265:'Door opening',275:'Boot hinge',285:'Boot lip',295:'Engine compartment',305:'Cam cover',315:'Brake hydraulics',325:'Electrical fittings',335:'Open bonnet'},
 'db64':{10:'Superleggera script',15:'Bonnet, high angle',19:'Front quarter',23:'Profile',30:'Backlight and arch',38:'Rear quarter',45:'Lamp and bumper',52:'Badge',66:'Vent spear',78:'Door hinge',90:'Door card',94:'Door pocket',103:'Auxiliary dials',118:'Door pocket',131:'Steering and dials',145:'Pillar',151:'Headlining',161:'Full engine bay',171:'Engine and carburettors',178:'Boot'},
 'dbbolt':{0:'Front',1:'Front quarter',2:'Front quarter',3:'Profile facing left',4:'Rear quarter',5:'Rear',6:'Rear quarter',7:'Profile facing right',8:'Front quarter',9:'Front',10:'Front quarter',11:'Left profile',12:'Rear quarter',13:'Rear quarter',14:'Rear',15:'Rear quarter',16:'Right profile',17:'Front quarter',18:'Front',19:'Front',22:'Open boot',24:'Bumper and grille',25:'Lamp pair',26:'Scoop face',27:'Scoop face',28:'Scoop return',29:'Pillar, trim and mirror',30:'Lamp and exhaust',31:'Separate rear spoiler',32:'Boot lip',33:'Mirror',34:'Mirror',35:'Rear wheel',36:'Front wheel',37:'Archive photograph',38:'Archive photograph',40:'Open door',43:'Seats',51:'Steering and dials',53:'Dashboard',54:'Radio',57:'Door mirror control',58:'Inner handle',59:'Inner handle',61:'Selector',67:'Engine bay and bonnet prop',71:'Intake duct',72:'Intake duct',73:'Cam cover lettering',74:'Cam cover lettering',81:'Dipstick',83:'Induction linkage',86:'Bare engine',87:'Separate tank',90:'Removed parts',98:'Removed component'},
 'dbworks':dict(enumerate(['Front quarter','Rear quarter','Vantage vent script','Vent and rim','Steering','Dashboard','Seats','Left profile','Right profile','Rear quarter','Front quarter','Front wheel','Hood script and scoop'])),
 'dbrest':{0:'Completed body',1:'Completed body',9:'Completed body'},
 'db60th':{14:'Side by side',15:'Cabin',16:'Instruments',17:'Steering',18:'Vent spear',19:'Badge',20:'Badge spacing',22:'Group view'},
 'dbpress':{14:'Front quarter',15:'Rear quarter',16:'Lit front quarter',17:'Dashboard',18:'Stacked lights',19:'Wing vent'},
 'vb77':{0:'Front quarter',2:'Front',6:'Front',7:'Front quarter',9:'Rear quarter',10:'Rear quarter',12:'Front quarter, plate and guards',13:'Cabin',14:'Door panel',15:'V8 and intake'}}
def classify(z,n):
 limit=limits[z]
 if z in ('good65','good77'):
  return ('observed'if n<(9 if z=='good65'else 8)else 'detail'),maps[z][n],limit
 if z in ('rdb64','rdb65'):
  words=['Front quarter','Rear quarter','Rear quarter','Profile','Profile','Front','Rear','Bonnet up']
  if z=='rdb65':words=['Front quarter','Profile','Profile','Rear quarter','Rear quarter','Front','Rear','Bonnet up']
  if n in (24,25)and (n==25 or z=='rdb65'):return 'excluded','Chassis plate','No model information required.'
  view='Front quarter'if not n else words[n-13] if n<=20 else ('Engine'if (n in (22,23)if z=='rdb65'else n in (23,24))else 'Boot'if (n==21 if z=='rdb65'else n==22)else 'Front rim'if n==21 else 'Side badge' if n==31 else 'Cabin')
  return 'related',view,limit
 fallback='Front view'
 if z=='db65':
  fallback='Underbody'if n>=207 else 'Engine compartment'if n>=188 else 'Cabin'if n>=122 else 'Bonnet and front quarter'
 elif z=='db63':fallback='Cabin'
 elif z=='dbbolt':
  fallback='Engine bay'if n>=62 else 'Cabin'if n>=39 else 'Bonnet raised'
 elif z=='dbrest' and n>=14:return 'excluded','Unrestored state',limit
 elif z=='db60th':fallback='DB5 and DB12'
 view=maps[z].get(n,fallback)
 if z=='dbbolt' and n in (37,38,87,90,98):return 'related',view,limit
 if z in ('dbrest','db60th','dbworks'):return 'related',view,limit
 return ('observed'if n <dict(db63=8,db64=10,db65=10,dbbolt=20,vb77=13,dbpress=17)[z] else 'detail'),view,limit

