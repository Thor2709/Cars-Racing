"""Part-level visual triage for the Porsche camera and engine studies.
The references have no authority over paint, lettering or registrations.
"""
limits={
'p44rose':'US example of the 1988 Turbo S. Track history. Exclude ride height, lettering, plates and incompatible US impact pads and markers.',
'm30new':'1989 Turbo with M030. Related running gear and upper body. This is not the 1988 paint and trim baseline.',
'pr87l':'Black 1987 930. Standard Turbo. Cross-check unchanged bodywork only.',
'pr88r':'White 1988 930. Standard Turbo. Verify wheel finish and rear quarters separately.',
'pr89r':'Five-speed 1989 Turbo. Use common upright headlamps, shell and trim. Do not replace the louvred quarters with flat stone guards.',
'le89':'UK 1989 Limited Edition, upright front and special side treatment. Check year, transmission, sills, side vanes, tailpipes and paint independently.'}
# Commas group a contiguous series with a single subject. All keys explicit.
raw={
'p44rose':{
'0,2,8,10,11,12,22,44,45,46,47':'front three-quarter, closed',
'1,9':'front, closed','3':'profile facing right','7':'profile facing left','4,6,32,34,35':'rear three-quarter','5':'rear','36,37,38,41,42,43':'front three-quarter, raised lamps','39,40':'front, raised lamps','48,49,50':'lamp lid and front panel','51,52':'badge','62':'side glass, pillar and door edge','72':'front seams','82':'sunroof opening','92':'wheel and rear quarter','102':'dashboard and console','112':'door panel','122':'radio','132':'footwell','142':'glove box and vents','152':'auxiliary gauges','162':'front seat and sill','166,167':'load floor','168,169,170':'engine bay','171':'power steering cap and reservoir','172':'header tank','173':'engine peripheral, electrical box','174':'reservoir and supply lines','175,176':'battery','177':'electrical cable','178,179':'strut tower and lines','180,181':'inlet and engine plumbing','182':'red valve and hose','183':'underhood label and pipework','184':'raised bonnet and engine layout','185,186,188,189,192':'chassis underside','187':'guard detail'},
'm30new':{
'0,1,2':'front three-quarter','3':'profile facing right','4,5':'rear three-quarter','6':'profile facing left','7':'spoiler and rear badge','8':'spoiler edge relief','9':'front fender and front lamp','10':'front wheel and panel','11':'mirror and side aperture','12':'lid seams and badge','13':'head on, raised lamps','14':'head on, lamps down','15':'rear','16,17':'rear lamp and panel gaps','18':'exhaust tips and rear valance','19,20,21':'wheel face and tyre','22':'front lamp, nose and bumper','23':'raised headlight detail','27':'steering wheel','34':'radio and shifter','43':'seat','50':'sun visor','52':'passenger door and latch','53':'load cover','54,55,56':'engine bay from above','57':'jack, wheel well','58':'bottle by battery','59,60':'luggage floor and well','61':'cover edge, cracked','63':'spoiler, damage','62':'rear wiper hinge','64':'hydraulic unit and hard lines','65':'intake manifold, engine','66':'strap and tools','67':'label area, exclude markings','68,69':'spare wheel and well','70':'folded seat','73,74,75,76':'underbody and suspension','79':'bellhousing'},
'pr87l':{
'0,1,3,5,9':'front three-quarter','12,79':'rear three-quarter','17,23,119':'steering and front cabin','27':'sill','34':'glove box','43':'wheel','50':'signal lamp and chin','99':'rear lamp detail'},
'pr88r':{
'0':'high front three-quarter','1':'profile facing left','3':'head on','5':'rear','9':'rear quarter','12':'bumper and signal','17':'front bellows','23':'lamp rim','27':'wheel face','34':'stone guard and sill','43':'door frame','50':'rear seat','66':'tachometer','79':'door sill'},
'pr89r':{
'0,10,11,12,13,15':'rear three-quarter','1,14':'rear','2,3,4,5,6,7,18,19,20':'front three-quarter','8,9,17':'profile facing right','16':'profile facing left','21,22':'head on','23,24,38':'rear quarter and haunch','25':'front fender in profile','26,30,40':'sill and side curvature','27,50,57,58':'rear spoiler and engine grille','28':'rear bumper strip','29':'hood seam and front lamp','31,37':'side window opening','32,53':'glass gasket and pillar base','33,48':'handle','34,35,46,49,54,64':'roof, gutter and aperture','36':'rear quarter glass','39':'panel detail','41,43':'headlight and trim ring','42':'rear centre strip','44':'filler door and fender','45,62':'side mirror','47,52':'lower sill and arch termination','51,59':'rear corner and accordion','55,56':'front bumper and signal','60':'rear light and exhaust','63':'B pillar','65':'wheel detail','66':'door jamb','75,78,79,80,84,86,88':'cabin and seats','92':'steering wheel and dashboard','99':'pedal box','115,120':'seat and switches','119':'instrument detail','124,131':'engine bay','129,133':'intercooler and intake hoses','136':'front compartment and spare wheel','138,142':'luggage compartment'},
'le89':{
'0,8':'front, upright lamps','1,7,9,14,15,17,90,99,207':'front three-quarter','2':'profile facing left','3,5,10,12,108,117':'rear three-quarter','4,11':'rear','6,13,63':'profile facing right','16':'roof detail','18,20,22,24,27,30':'lamp recess and bumper corner','26':'bonnet crest','28':'lower lamps and front grille','32':'mirror and A pillar','34':'wiper roots and vents','36,42':'door handle, rear inlet and strakes','38,40':'front bellows and bumper','44,56,60':'rear lamp and bumper corner','45,46':'spoiler lip and cooling grille','48':'front three-quarter, distant','50,52,54':'rear light strip and spoiler','58':'twin exhaust outlets','62':'lock and handle','64,66,68':'side strakes, sill and haunch','70,72,74':'front arch, side stripe and sill','76,78,80,81,82,84,86':'wheel lip, brakes and centre cap','126':'partial panel, exclude context','135,144,153,162,171':'UK interior and seat trim','180':'bonnet underside','185':'steering wheel','186,187':'gear selector','188,189,190':'door and cabin detail','191,192,193':'engine bay, lid raised','194,195':'engine compartment decals','196':'intercooler','197':'fan pulley and belt','198':'rear lid hinge and engine'}}
views={}
for tag,rows in raw.items():
 views[tag]={}
 for keys,title in rows.items():
  for item in map(int,keys.split(',')):
   assert item not in views[tag]
   views[tag][item]=title

def classify(tag,k):
 label=views[tag][k]
 state='related'
 if tag=='p44rose':state='observed'if k<48 else 'detail'
 if tag=='m30new' and k in (61,63,67):return 'excluded',label,'Damaged trim or vehicle-specific label. Do not transfer marks or codes.'
 return state,label,limits[tag]
