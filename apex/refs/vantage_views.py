"""View index for the early 4.3 and the 2024-on Vantage coupe."""
limits={
 'av2005':'Collecting Cars, UK, 4.3 manual. Verify equipment and ride height. Do not reproduce the registration.',
 'bm05':'Bramley, 4.3. Small images, use for visual checks only.',
 'avnsw':'Australian 4.3. Check model year and market details against the first UK cars. Do not reproduce the registration.',
 'bm24':'Bramley, silver launch-specification coupe. Verify wheels and option pack before transferring details to the green car.',
 'dubai25':'Dubai coupe, check the model year, equipment and left-hand drive. Verify the trim separately.',
 'avmaker':'Aston Martin, current Vantage page. Some images are illustrations or crops. Verify specification by model year.'}
for i in range(1,5):
 limits['avpress'+str(i)]='Aston Martin press. '+['Silver','Yellow','Ion Blue','Orange'][i-1]+' launch car. Check year, trim and equipment separately. Count crops only once.'
early={
 30:'Headlamp',31:'Crest',32:'Crest',33:'Grille',34:'Headlamp',35:'Headlamp',36:'Bonnet vent',37:'Bonnet vent',38:'Strake',39:'Mirror and pillar',40:'Mirror and pillar',41:'Handle',42:'Quarter trim',43:'Strake',44:'Strake',45:'Mirror',46:'Pillar and mirror',47:'Handle',48:'Rear lens',49:'Boot emblem',50:'Rear lens',51:'Exhaust',52:'Exhaust',56:'Console',57:'Steering wheel',60:'Cabin',63:'Centre stack',64:'Radio',68:'Instruments',69:'Instruments',72:'Seats',75:'Seats',76:'Seats',80:'Road wheel',81:'Road wheel',84:'Road wheel',87:'Road wheel',88:'Road wheel',89:'Engine cover',90:'Engine cover',91:'Filler cap',92:'Strut',93:'Full bay',94:'Full bay',95:'Full bay',96:'Brace',97:'4.3 legend',98:'Tool kit'}
for a,b,s in [(0,2,'Front quarter'),(3,4,'Head-on'),(5,10,'Front quarter'),(11,12,'Profile'),(13,16,'Rear quarter'),(17,18,'Rear'),(19,20,'Opposite rear'),(21,21,'Opposite profile'),(22,23,'Opposite side'),(24,29,'Distant exterior')]:
 early.update({n:s for n in range(a,b+1)})
walk=['Front quarter','Front','Front quarter','Profile','Rear quarter','Rear','Rear quarter','Profile']
new={
 'av2005':early,
 'avnsw':{**dict(enumerate(walk*2)),16:'Front quarter',17:'Front',18:'Front quarter',19:'Profile',20:'Rear quarter',24:'Rear',29:'Front, partial',35:'Mirror, pillar and seal',42:'Nose, lamps and grille',49:'Bonnet crest',52:'Wipers and windscreen',60:'Rear arch and lamp',63:'Rear, boot and valance',66:'Tail lamp, filler cap',72:'Tail and arch',78:'Mirror and lower windscreen',85:'Seats and console',99:'Radio',115:'Seat',130:'Door trim',154:'Boot lip, carpet',160:'Open hatch',170:'Boot release notice',180:'Scuttle and brace'},
 'dubai25':{**dict(enumerate(walk+['Front quarter','Front','Front quarter','Profile','Rear quarter','Distant front','Distant front','Distant front quarter','Front quarter','Front quarter','Distant front quarter','Distant front quarter','Distant profile'])),26:'Distant front quarter',35:'Front quarter',42:'Rear',51:'Nose and grille',60:'Headlamp',70:'Strake, sill',74:'Side glass, mirror',81:'Quarter and filler cap',91:'Rear duct and reflector',102:'Spoiler and crest',115:'Wheel and strake',130:'Air vent',150:'Console',166:'Seat and console'},
 'bm05':dict(enumerate(['Profile','Front quarter','Rear quarter','Front quarter','Rear quarter','Cabin'])),
 'bm24':dict(enumerate(['Front quarter']*4+['Head-on','Front quarter','Rear quarter','Rear','Rear quarter','Rear quarter','Profile','Front quarter','High rear quarter','Opposite profile','Tyre, strake','Engine','Door']+['Cabin']*7+['Dash'])),
 'avpress1':{9:'High side',14:'Drive modes',15:'Drive modes',16:'Console',17:'Instrument panel',18:'Instrument panel',19:'Instrument panel'},
 'avpress3':{9:'Front quarter',14:'Dash',15:'Sill',16:'Speaker',17:'Paint',18:'Console',19:'Console'},
 'avmaker':{35:'Rear',37:'Engine',40:'Powertrain overlay',42:'Front',44:'Cutaway',46:'Front',48:'Brake',50:'Rear',53:'Front',55:'Powertrain overlay',57:'Light',59:'Engine',61:'Steering',63:'Chassis overlay',65:'Strake',67:'Rear',69:'Graphic',71:'Cutaway',73:'Cutaway',75:'Front',77:'Cutaway',79:'Rim',81:'Brake',91:'Speaker',93:'Infotainment',95:'Rotary control',99:'Seat',101:'Console',103:'Console',105:'Speaker',109:'Steering',129:'Rear',135:'Wing',137:'Paddle',139:'Headrest'}}
for k in ('avpress2','avpress4'):new[k]=dict.fromkeys([9,14,15,16,17,18,19],'Outdoor front quarter')
def classify(z,n):
 view=new[z][n]
 state='detail'
 if z=='avmaker'and n in (40,44,55,63,69,71,73,77):state='supplementary'
 if view in ('Outdoor front quarter','High side','Head-on','Front quarter','Profile','Rear quarter','Rear','Front','Opposite profile','Opposite rear','Opposite side','High rear quarter') or view.startswith('Distant'):state='observed'
 return state,view,limits[z]
