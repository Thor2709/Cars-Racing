# Doc Hudson · Plated trim and tyre travel

**31 December 2026 · 06 development car.** Checkpoint 05 remains the [playable version](https://apex-run-zandvoort.givingsun2048.chatgpt.site). The starting asset is the owner's supplied Hudson. The studio comparisons use its previously released and revised meshes.

[Before and after](../media/film/06/doc/README.md) · [Detailed GLB](../cars/revision06/Doc%20Hudson.glb) · [Race GLB](../cars/revision06/6.glb) · [Dimensions and source marks](DocMeasurement.json)

## Reading the images

The [frozen library](ReferenceLibrary.json) has five usable views. The straight shot in Promo 013 resolves the lower grille, wheel stance, ornament and mirror. Promo 075 shows the ridges in the small lamps, the shield, side of the glass, hood and left edge of the image in much better detail. Promo 001 is a distant check during the dirt run. Studio 015 shows the other front corner and the red wheels. French 033 shows the parked chrome wheels, Hornet badge and side mouldings. There is no full broadside, roof or rear view. The gallery includes all three angles to help identify mesh errors. No rear accuracy score is possible.

To compare at like angles, I marked the two sealed beams, fender spears, split glass, mirror, roof and visible wheel or door points. The fit holds the camera and crop fixed between the 05 and 06 model passes. The largest overhead errors come from the roof silhouette, a poor point correspondence when the driver is seen from the side. On dirt the tyre contact points sit higher in the image than on the parked mesh. The fitted cameras are approximations. The 05 and 06 cars both use their focused expression in Promo 013 and 075. Studio 015 uses the red wheels. Three.js runs on a repeatable inspection stage with the race lamp and lens code. It has different lighting from the source photograph.

## Measured changes

I removed the thin vertical grille ribs, old inner arch and twin supports. A new chromed rail, dark recess and two rolled braces sit beneath the original hood opening. The pressed lower blade has a shallower neutral curve and comes almost straight when the eyes narrow. A new dark apron folds behind it. The red enamel now has a tapered silhouette, white centre, bright border, six letters and small heraldic marks. Their fine design is an interpretation. Each sealed beam has twelve cut prisms and a bright central boss. Each lower lamp has nine horizontal flutes with a separate stud. Both function in the Three.js day and night passes.

The hood V is open, the fender spears and mirror are separate castings and the side plaque reads HORNET on both doors. I reduced the upper lid sheen, lowered the pupil centres and added a new lower eyelid. Four rings surround the three-sided emblem in each hubcap. The raised-looking sidewall script comes from a drawing projected around the tyre. I read the unwrapped mark in French 033 as “Glidewell”. The band, rolled lip and rib profiles are geometry. The competition wheels lose the unrelated pale tyre lettering. The Fabulous and headset variants retain their independent nodes and pivots.

[Marked coordinates](../cars/doc06.json) · [Camera residuals](../cars/doc06-camera.json) · [Measurement code](../cars/src/doc_measure.py)

The table reports median point distances in the native image pixels. Compare the two values in a row. The same feature can be large in one reference and small in another. Construction points come from the original sections and the new swept profiles. Scoring them checks how the parts are placed. It cannot establish overall likeness, especially under different reflections, open mouths, steering or occlusion.

Detail | 05 median | 06 median | Closer marks
---|---:|---:|---:
Crest | 9.67 | 5.69 | 4 / 5
Lower ends of V | 30.10 | 12.92 | 9 / 10
Upper joints of V | 7.46 | 6.66 | 6 / 10
Lower rail | 16.49 | 11.81 | 3 / 5
Rectangular lamps | 48.24 | 14.32 | 10 / 10
Centre of inner arch | 13.86 | 14.09 | 4 / 5
Feet of inner arch | 57.18 | 12.05 | 9 / 10
Hood ornament | 25.71 | 13.90 | 5 / 5
Side plaque | 18.99 | 16.69 | 3 / 4
Lower bumper | 83.14 | 18.93 | 5 / 5

In total, 58 marks were closer and 11 were farther away. The centre of the arch has a slightly worse median despite four improvements. Trial F placed the V too high in all ten comparisons. Its final millimetres now return into the brow. Orange highlights in the daylight studio come from the lamp material and the studio's fixed emissive contribution. The live Three.js headlamp test includes a separate off state.

## Wheels under load

[Steering fit](DocTurn.json) · [Two Zandvoort sessions](DocLaps06.json) · [Static and dynamic contacts](DocSteering.json) · [Selected poses](DocPose.json) · [Full replay](DocCoverage.json)

Applying −26.30° to the near wheel in French 033 brings its outer sidewall to 183.3 pixels across against 184 marked pixels. It remains 14.6 pixels too tall and its centre is about 22 pixels too low. Both versions use the same angle in the turned views. The fit considers only angles with the outer wheel face visible. Promo 075 is still 54 pixels too tall. The mechanical check retains the 3.090 m wheelbase and both track widths.

The original steel and chrome wheel envelopes intersected the front assembly by up to 45.88 mm in a sweep of 41 steering commands. Revision C cleared this test and still intersected the shoulder by 44 mm under compression. D cleared the tested moving poses but bent the Hornet badge. E straightened the badge and lost up to 5.35 mm at the top of the opening. F increased the crown while protecting the side trim. G revises the inner arch of the grille, the V joints and the return under the bumper. A close-up caught a lost gold ornament after a fender edit. H restores both sides of the hood V. A new regression check fails on G and passes H for both exports. The [envelope comparison](../tests/doc_envelope.py) found byte-identical wheel centres, rotating front wheel coordinates and sampled-area triangles in G and H.

The 06 master contains 431,062 triangles across all variants. The race model has 218,289. Both passed the glTF validator with zero errors or warnings. The 16 entries in the two simulated Zandvoort races finished with no logged edge excursions. The minimum reported track margin was 0.7457 m. The smallest static margin on the race model was 15.11 mm across both sets and both front wheels.

Across both runs I tested 1,204 wheel poses directly, including extrema. The smallest sampled support value was 11.04 mm. The check covers 132,596 front-wheel positions at 120 Hz, counting the two alternate wheel sets on the same two replays. The geometric bound left 797 positions for direct retests. The smallest result in those retests was 13.85 mm. No unresolved overlaps remained.

The test samples triangle surfaces near the front tyres and bounds the radial tread section. Rust transports the support distances between the replay samples using a bound on translation and axle angle. It caps usable margins at 30 mm. Direct tests check the remaining positions. This detects overlap at the sampled surfaces and recorded motions. Mesh between sample points, rear wheels, hard landings, damaged parts and the body outside that replay still need scrutiny.

## Reproduction

Run from the project root with the local source and fit cache prepared as described for the other seven cars. The existing build supplies the Rust steering API and circuit. For comparing older builds keep the original assets at their 05 paths.

```sh
(cd cars && python src/doc_measure.py)
(cd cars && APEX_CANDIDATE_DIR=revision06 RAYS=76 python src/pack.py 4096 6)
(cd cars && APEX_CANDIDATE_DIR=revision06 RAYS=36 python src/pack.py 1024 6)
node tests/check.cjs 'cars/revision06/Doc Hudson.glb' cars/revision06/6.glb
python tests/doc_model.py --save
(cd cars && python src/doc_turn.py)
APEX_TYRE_PROBE=1 APEX_TYRE_ALL=1 python tests/trial_fleet.py docs/DocLaps06.json 6
(cd cars && PX=1420 HI=1 python src/doc_render.py live)
(cd cars && PX=1420 HI=1 APEX_CANDIDATE_DIR=revision06 python src/doc_render.py dh)
```

## Still open

The shoulder crease above the front wheel needs a smoother transition. The parked cabin, body height, side glass tint, lower valance, roof crown, reflections, mouth and hubcap depth still differ. The camera fit and mechanical clearance should be retested after any further changes to the front of the car. The test file includes optional equipment, so the total triangle count exceeds the number visible in a normal race.
