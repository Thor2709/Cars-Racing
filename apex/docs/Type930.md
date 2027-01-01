# Type 930 rear assembly

[Before and after](../media/updates/2027-01-01-0046-09.jpg) · [Original measurements](Type930Study.json) · [Cameras](Type930Cameras.json) · [Reference rules](RoadReference06.json)

Workshop revision for checkpoint 06, 1 January 2027. The comparison uses the separate 4K inspection masters. The site still serves 05. The target remains a Guards Red upright 330 PS Turbo S WLS. We use the UK Limited Edition as the main visual reference for the rear assembly. The later UK gearbox, right-hand-drive cabin, registration, body options and wheels do not define the four-speed target. The plates on the meshes are fictional.

## What changed

At the end of the 05 study the reflector was too high, too wide and covered in heavy black letters. Two 1989 cars showed lower-contrast red-on-red letters separated from the outer tail lamps by darker sections. The [new rear tooling](../road/type930.py) and [original vector drawing](../road/insignia.cjs) follow those observations. No dealer photo appears in the texture atlas.

- Seven moulded letters, three real counters and a clear red cover. The small negative spaces in P, O and R go all the way through each individual glyph. The stylised lid badge is shorter. Choosing the word “turbo” on its own follows the LE photographs. The vehicle selection and reference plate still say Turbo S.
- A separate prismatic reflector, darker fog sockets and outer red reflectors, tiny moulding relief, three fasteners per lamp and a curved red, clear and amber assembly. Only the outside red cells act as stop and tail lamps. The dark fog elements are passive in this build. There is no independently switched rear fog circuit or working indicator stalk yet.
- New fenders from the rear axle back, corrected backlight and wiper, narrower intercooler plinth, rolled rubber wing with 14 slats, lower impact bar, pleated side returns and four shorter, narrower outlets. The LE has two pairs. The standard G50 in some study views has one pair. The grille count, profiles and attachments remain estimates.
- The early draft covered the grille with an extended roof panel. A later draft left a trough above the lens. The revised plan curve has a more gradual turn. A 111 × 129 sample over the right shoulder found 691 downward orientations before that change and zero afterwards. The final test also checks the projected areas of the actual GLB triangles on both upper rear quarters.

## Evidence and limitations

The [earlier Porsche report](PorscheStudy.md) and [catalogue](ReferenceLibrary.json) remain part of this work. The new inspection covered 16 additional listings, then 141 valid photographs. Of those, 47 pictures of the 930 and 68 of the 944 were admitted only for their stated features. Twenty-six were set aside, including 600-pixel unrelated cards, redundant small crops, paperwork and conversion bodywork. The combined road reference libraries contain 2,800 records and 2,794 unique file hashes including rejected records. Those totals are for the whole library, not the count used for this study.

The studio images of a [1987 blue Turbo](https://richmonds.com.au/portfolio/1987-porsche-930-turbo/) include the open engine bay above a late red panel. The [1985 white coupe](https://richmonds.com.au/portfolio/1985-porsche-930-turbo/) shows the earlier treatment. The [modified coupe](https://richmonds.com.au/portfolio/1987-porsche-930-turbo-coupe-manual/) cannot define stock bumpers, lighting, wheels or bodywork. Exact image URLs, file dimensions, provenance and limits are in the two catalogues. These remain third-party photographs for reference.

The main rear assembly views are le89-004, le89-011 and pr89r-014. The camera bundle uses 50 mm focal lengths, an assumed UK plate width of 520 mm, tyre contacts, the nominal 1,775 mm body width and 1,280 mm height. It estimates a panel 851 mm across centred at 513 mm above the reference ground. The old 907 mm carrier was centred at 586 mm. These are fitted model coordinates. Lens correction, crop, load, ride height, tyre deformation and differences in trim introduce error.

The close views pr89r-028, pr89r-059 and le89-054 constrain the optical layout. The last two poses are approximate. The fitted angle for le89-054 reached the search boundary. The right corner close-up matched the lens substantially better than the bumper reflector. The latter landmark missed by 123 pixels on a 1,050-pixel frame. Avoid reading a millimetre measurement from those close-ups.

## Results

The projected contour metric averages distances in both directions at twice the annotated resolution. It compares the outline of each part with a hand trace. The views are 1,050 pixels wide at the rear and 800 pixels wide in the existing oblique and side set. Averages across these frames describe this test only. Projecting parts individually can include occluded surfaces. In particular, the wing includes material below the cooling slots in the higher rear view. Most of the pose and surface decisions used these same photographs.

| Part | Outlines | 05 master, px | First draft, px | Final master, px |
| --- | ---: | ---: | ---: | ---: |
| Centre reflector | 4 | 13.776 | 2.778 | 2.781 |
| Outside lenses | 4 | 15.471 | 4.109 | 2.970 |
| Clear reverse sections | 4 | 25.995 | 4.169 | 3.890 |
| Spoiler | 4 | 19.508 | 6.293 | 7.149 |
| Lid script | 4 | 25.666 | 7.434 | 5.639 |
| Rear window | 3 | 14.772 | 14.772 | 3.536 |
| Plate | 4 | 4.682 | 3.327 | 3.327 |
| Side glass | 7 | 4.314 | 4.314 | 3.808 |

Thirty of the 34 master outlines improved. Their overall mean distance fell from 14.556 to 4.126 pixels. The four regressions are all in the fixed le89-005 oblique view. The wing went from 6.88 to 8.53 pixels, the plate from 5.20 to 8.82, and the script and side glass both changed by under 0.02 pixels in the wrong direction. The race model improved on 31 of 34, with the same final overall mean to three decimals.

Using the same photograph with the camera constrained to rear features gives a mean of 2.347 pixels for the six rear elements instead of 10.185 on the original fit. It is an in-sample sensitivity check. The original oblique stays in the headline result. The alternate fit and the 34 studio comparisons are distinct from the 34 measured outlines.

## Mechanical and rendering checks

| Check | Race | Inspection |
| --- | ---: | ---: |
| Triangles | 529,931 | 723,739 |
| Main art atlas | 2,048 | 4,096 |
| File size | 15,688,712 bytes | 22,001,288 bytes |
| Upper rear quarter triangles with reversed plan orientation | 0 of 884 | 0 of 1,800 |
| Unpaired glazing edges and open roof rail edges | 0 | 0 |
| Minimum spinning wheel clearance to caliper | 7.130 mm | 7.130 mm |
| Minimum rotating disc clearance to caliper | 0.910 mm | 0.819 mm |
| Light settings checked for this car | 196 | 196 |
| glTF validation errors and warnings | 0 | 0 |

All 607 sampled badge face vertices per export landed within 0.0002 mm of their prescribed offsets in the digital model. That is a numerical seating test. The physical dimensions have much larger uncertainty. The brake, headlight, reverse and front fog checks use the actual exported material names and the game's light controller. They do not measure photometry. Both exports also returned 116 glTF informational notes. The new 930 has yet to enter the complete driving build.

## Reproduction

Run from the apex directory with the same Python, Node, studio renderer and native kernels used for [the previous study](PorscheStudy.md). Use the 05 originals as the baseline. The camera and trace checks use annotations and GLB files only.

```sh
APEX_COACHWORK=6 node road/insignia.cjs 9
python road/type930_view.py
THREADS=3 RAYS=30 python road/type930.py road/revision06/9-race.glb 1
THREADS=3 RAYS=64 python road/type930.py road/revision06/9-master.glb 2
node tests/check.cjs road/revision06/9-race.glb road/revision06/9-master.glb
python road/type930_check.py road/output/9.glb dev/road06/p05/metrics.json --plots
python road/type930_check.py road/revision06/9-master.glb dev/road06/master/metrics.json --plots
python road/porsche_check.py 9 road/revision06/9-master.glb dev/road06/master/audit.json
python tests/porsche_lights.py 9
PX=1800 python road/type930_view.py road/revision06/9-master.glb dev/road06/back06 L H S W Q pgf A D J E bar lamps
```

Next work covers the upright front lights, leading edge of the fenders, front valance, window surrounds, side ducts, mirror backs, wheel finishes, engine compartment and lighting under track conditions. The engine cover is still fixed. The master is a workshop candidate with remaining shape and finish differences.
