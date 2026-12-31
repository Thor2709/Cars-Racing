"""G11 reference index. The month on a listing describes registration.
Wheelbase, M aerodynamic kit, options and pre-facelift lamps have priority over
the advert title. Match parts across the London and parked cars separately.
"""
limits={
 'g11uk':'London press xDrive. RHD cabin, white paint, option wheels and moving suspension. Check ride height on the stationary car.',
 'g11iaa':'Frankfurt launch stand. Validate the engine and trim before transferring. Do not use an open door in the silhouette.',
 'g11eu':'October 2015 M Sport. Laserlight script. Compare with a second lens option before using the internal reflectors.',
 'g11italy':'May 2018 Italian M Sport. Different specification, registration and wheel finish. Use details only after cross-checking.',
 'g11laser':'May 2016. Related bumper, check appearance package. Do not mix valances with the white press car.',
 'g11sur':'March 2016. Different bumper trim. Avoid using kidney finish and lower apertures from this car.'}
for i,label in {
 1:'August 2016 730d xDrive M Sport. White car. Deep perspective, uncertain camera correction, unlit lamps and daylight glare.',
 3:'June 2016 xDrive M Sport. Black grilles. Confirm outer bright trim independently.',
 4:'January 2016 xDrive. Advertised M package with chrome blades. Valance and steering-wheel trim appear different. Shared controls and switches only.',
 5:'November 2015 M package. Black wheels, red calipers and open sunroof. Compare glass and door positions, not rim and brake finish.',
 7:'March 2017. Drive layout unverified. Check trim, use detail only.',
 8:'October 2015 M Sport controls. Check audio and seat options.',
 9:'April 2018. Related trim and uncertain drive layout. Check details individually.',
 10:'January 2017 High Executive xDrive M package. Use as an independent pre-facelift check. Verify trim, paint and lamps against the 2016 car.',
 12:'September 2017. Check nonstandard wheels before using any detail.',
 13:'October 2015. Roof box visible. Use only shared features.',
 15:'July 2018, Shadow trim. Verify glass and rim finish independently.',
 16:'July 2018 M Sport. Accessory variations. Check model and standard equipment.'
}.items():limits['g11sample'+str(i)]=label
views={}
def order(z,sequence,start=0):views.setdefault(z,{}).update(enumerate(sequence.split('|'),start))
def subset(z,numbers,sequence):
 values=sequence.split('|')
 assert len(numbers)==len(values)
 views.setdefault(z,{}).update(zip(numbers,values))
F='Front quarter'
B='Rear quarter'
views['g11uk']=dict.fromkeys(range(67),F)
views['g11uk'].update(dict.fromkeys([5,6,9,10,14,15,16,21,22,29,30,32,48,53,59],B))
subset('g11uk',[12,13,17,18,43,49,50,51,54,62,63,64,65,66],'Profile|Opposite profile|Head-on|Rear|Profile|Rear|Rear|Front wheel, sill and Air Breather|Profile|Profile|Tail light and bright strip|Engine bay, full cover and strut|Headlight lens, twin rings|Kidneys and bonnet crest')
views['g11iaa']=dict.fromkeys(range(24),F)
views['g11iaa'].update(dict.fromkeys([1,3,13,16],B))
subset('g11iaa',[2,4,5,6,7,10,11,12,14,15,17,22],'Nose grille and vent|Head-on|Rear|Projectors and light guides|Tail bars and 730d script|Head-on|Rear|Rear lamp and chrome|Rear|Head-on|Wheel and Air Breather|Carbon Core badge')
order('g11iaa','Front cabin|Cockpit|Steering wheel|Dash|Instruments, screen and vents|Lever|Seat and steering wheel|Front seats|Passenger dash and centre tunnel',24)
order('g11eu','Front quarter|Front quarter|Laserlight|Laserlight lettering|Sliding sunroof|Rear quarter|Front quarter|Rear quarter|Rear|Head-on|Door|Seat memory and speaker|Driver seat|Seat controls|Steering and cockpit')
order('g11laser','Front quarter|Front quarter|Front quarter|Rear quarter|Rear quarter|Front quarter|Front quarter|Rear quarter|Rear quarter|Rear lamp|Opposite rear lamp|Rear quarter')
order('g11sur','Front quarter|Profile|Rear quarter|Rear|Rear quarter|Front quarter|Head-on|Front wheel|Excluded|Driver seat|Dash|Centre stack')
order('g11italy','Front quarter|Profile|Driver cockpit|Dash|Cluster|Excluded|Driver seat|Rear seats|Rear quarter|Boot|Rear quarter|Front passenger seat|Glass roof|Front quarter|Excluded|Front quarter|Front quarter|Front quarter|Front rim|Rim and spoke face|Profile|Cockpit|Lever and driver door|Cockpit|Steering wheel|Dashboard and stack|Voice, vents and display|Selector, controller|Instrument cluster|Steering wheel|Centre tunnel|Steering wheel|Spokes|Left controls|Excluded|Excluded|Right spoke|Left paddle|Right paddle|Stalk')
views['g11italy'].update(dict.fromkeys(range(40,50),'Instruments and dial layout'))
order('g11sample1','Front quarter|Front quarter|Front quarter|Rear quarter|Head-on|Rear|Front seat|Rear quarter|Driver door|Rear seats|Rear air and controls|Steering and console|Sill and seat base|Boot|Passenger cushion|Roof lining|Wheel|Door panel|Air vents|Centre stack')
order('g11sample3','Front quarter|Front quarter|Rear quarter|Rear quarter|Front seat|Door|Lighting controls|Rear vents|Dash|Cluster|Wheel|Centre stack|Passenger seat|Rear space|Front lamp and kidney|Door jamb|Boot')
order('g11sample4','Front quarter|Front quarter|Front quarter|Light controls|Wheel|Cluster|Rear cabin|Driver seat|Memory and trim|Door|Roof console|Cockpit|Front quarter|Head-on|Rear quarter')
order('g11sample5','Front quarter|Head-on|Front quarter|Profile|Opposite profile|Rear quarter|Rear|Rear quarter|Driver seat|Front seat|Rear seats|Rear bench|Cabin|Passenger dash|Navigation|Display|Parking monitor|Sport mode|Selector|Head-up display|Stalk|Wiper lever|Left spoke|Right spoke|Steering rim|Audio tweeter|Grille cloth|Wing mirror|Memory|Key|Seat controls|Excluded|Door controls|Light switch|Excluded|Lamp dial|HVAC|Door pull|Ambient controls|Wheel and dials|Radio|Map|Display|Display|Carbon Core|Audio grille|Glass roof|Sill|Boot release|Boot')
order('g11sample10','Front quarter|Profile|Head-on|Opposite profile|Rear quarter|Rear|Headlamp detail|Driver cabin|Seat base|Seat controls|Door memory|Lamp switch|Switches|Left stalk|Airbag and spokes|Wipers|Cluster|Camera display|Mode switch|Display|Settings|Settings|Controls|Cup holders|Gear selector|Excluded|12V and console|Rear cabin|Rear armrest|Infotainment|Climate|Boot|Boot switch|M emblem|Front wheel|Grille camera|Door pull|Door hinge|M sill|Tail camera|Exhaust outlet and bumper|Windshield camera|Engine bay and ancillaries')
for z,s in {
 7:'Front quarter|Front quarter|Front quarter|Rear quarter|Tweeter',
 9:'Front quarter|Front quarter|Rear|Dash|Driver seat',
 12:'Front quarter|Head-on|Rear quarter|Profile|Cockpit',
 13:'Front quarter|Head-on|Rear quarter|Rear rim|Front rim',
 15:'Front quarter|Head-on|Boot|Badge|Rim',
 16:'Front quarter|Front quarter|Rear quarter|Dash|Navigation'
}.items():subset('g11sample'+str(z),[0,2,6,9,12],s)
subset('g11sample8',[18,24,29,36,40],'Wheel|Door|Rear vents|Rear door and insert|Door switch panel')
def classify(z,n):
 view=views[z][n]
 tag='observed' if view in (F,B,'Profile','Opposite profile','Rear','Head-on')else 'detail'
 if z in ('g11sur','g11laser','g11sample4','g11sample7','g11sample9','g11sample12','g11sample13','g11sample15','g11sample16'):tag='related'
 return tag,view,limits[z]
