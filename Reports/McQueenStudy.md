# Lightning McQueen · original race trim

31 December 2026 · Checkpoint 06 candidate. The owner’s private site still runs 05.

[Review sheet](../media/updates/2026-12-31-2046-04.jpg) · [115 matched pairs, six race comparisons and construction trials](../media/film/06/mcqueen/) · [High detail](../cars/revision06/Lightning%20McQueen.glb) · [Race car](../cars/revision06/4.glb)

## What to look for

The most consistent improvements are the five rear stays, the pale inboard inserts on the printed lights, the lettering on the bumper, the wheel centre and the two side exits. The comparison to promo 071 is worse. A second version of the tail helps that one image, but it moves the three low views farther from their targets. The combined model remains a work in progress.

The original model came from the owner’s upload. Both GLBs carry its credits. I verified the 50 McQueen entries against the [frozen library](ReferenceLibrary.json) and used original race trim. The late whitewall tyres, alternative paint and toy references were excluded from this pass. The Drive edition includes the comparison frames. The public gallery uses original renders, camera settings and the reference identifiers. The 26 game-lighting pairs run the Three.js renderer on a separate stage. Identical exposure, framing and model inputs are used across each pair. The 89 neutral pairs include one intentionally unchanged bonnet pin, which remained identical. The gallery includes the early problems as well as the chosen mesh.

## The body and face

The rear panel now drops smoothly behind the wheels. The width varies with height so the five wing struts move outward while the bumper band stays within the outside corners. The rear glass, paint, bolts, supports and foil lights pass through the same deformation as the body. Neither the tyres nor their swivelling brake assemblies stretch with the panels. The pan below the bumper has three wrapped straps and an inboard cradle. Two new screw pairs follow the curved returns of the wing. The filler is darker, with a recessed valve and a ring of fixings.

The printed headlamp number has a shallower angle. The rear light artwork has darker horizontal bands, shorter clear inserts and a larger number 95. The bumper strip now uses heavier script and separate letter spacing. The original 4096-square main paint remains. New artwork is applied in separate layers. The racing version uses lower resolution maps. Race-trim McQueen has stickers for lamps. No beam, lit brake bulb, underglow or flame was added to that trim.

A continuous red rim defines the new smile and rolls into the cheeks. The upper teeth and lower enamel have separate profiles. The mouth keeps the concentration and grin channels. The eyes sit lower under a small central step. The revised rig adds vertical eye movement with camera height during inspection and a smaller response to braking while driving. Original rigs without that extra value retain their original behaviour. The smile in the transporter sequence and the character’s gaze still differ from the film.

## Wheels and exhaust

The stamped red centre replaces the eight narrow webs. Eight openings now turn into the dish, with rolled edges, five lug seats, dark nuts, an inset gold pinstripe, valve and a domed central cover. Two banks of custom LIGHTYEAR letters follow the sidewall. The model rim radius is 64.2% of the tyre radius, up from 60.1%. The first trial let the stationary brake hardware protrude through this deeper dish. The revised disc and calliper sit farther inboard. The [decoded mesh test](../tests/mcqueen.py) found at least 17.896 mm of axial separation between the callipers and the red face inside their radial envelope, on all four hubs at both levels of detail. This is model geometry, not a surveyed dimension.

The original bright tubes appeared suspended under the sill. In trial A the body covered one outlet. The final pair sits farther out, with a darker bore, oval rim, heat shield and a gusset against the sill. The front wheel lettering, lower exhaust angle and sponsor panel can be checked together in frame 1394.

## Fixed-camera measurements

[Marked coordinates](../cars/mcqueen06.json) · [Estimated cameras](../cars/mcqueen06-camera.json) · [Positions, errors and 64 framing perturbations per group](McQueenMeasurement.json) · [Height sensitivity](McQueenHeight.json)

The table reports mean Euclidean distance in the original image’s pixels. Compare within each row. The scale differs between images. The body-space marks include the stay ends, two clear inserts, small vent, bumper ribbon, script, exposed bands and side outlets. Behind the car the camera fit excludes the wing bolts and the printed features being scored. The first rear cameras use outer body, tyre and bumper estimates. Promo 071 also uses the roof and wheel locations because the lap display obscures part of the rear. The 05 and 06 renders use the same camera. The marks and lens choices are estimates. These are diagnostic measurements on the design references.

Frame | Marks | 05 | 06 candidate | Trial at 86% of the vertical change
---|---:|---:|---:|---:
Promo 068 | 19 | 63.32 | 13.61 | 6.14
420 | 22 | 70.57 | 12.69 | 18.79
Promo 072 | 22 | 87.14 | 36.05 | 39.12
Promo 049 | 22 | 58.87 | 29.55 | 31.96
1394, side pipes | 2 | 21.83 | 12.53 | —
Promo 042 | 19 | 31.73 | 8.82 | 5.54
Promo 071 | 15 | 22.16 | 79.58 | 70.79

The top five bolts alone improve from 76.11 to 12.78 pixels in 068. Errors on the last oblique view point predominantly downward. The mean vertical offset is 75.51 pixels. Even cancelling the mean two-axis offset leaves 24.85 pixels of error there, up from 17.68. Reframing alone cannot account for the full discrepancy. The angle and height of the rear glass, the shoulder curve and the pose need another joint check.

I tested 131 amounts of vertical change at unchanged width and with fixed cameras. Each of the six rear images had equal weight after dividing mean error by the span of its bumper marks. Reducing the change to 86% brought this aggregate from 3.77% to 3.61%. It helped three views, including 071, but reduced precision in 420, 072 and 049. The score in 071 was still more than three times the original value. The gallery includes ten comparison views of the 86% trial. I kept the fully tested candidate in the race bundle for now. The smaller change is a starting point for the next body pass.

## Test laps and suspension

[Two eight-car grids](McQueenLaps06.json) · [Motion samples and percentiles](McQueenPose.json) · [Probe implementation](../tests/deck_pose.cjs)

The master contains 336,333 triangles. The race model contains 186,424. Both passed glTF validation with zero errors and warnings. The packed race file in the isolated test was 5,529,136 bytes. A new Rust WebAssembly build used the revised chassis measurements. All 16 entrants finished with zero sampled crossings of the road boundary. The smallest sampled margin was 0.8944 m. The two McQueen laps took 136.63 s and 132.91 s.

At 120 Hz I recorded 31,827 positions at 12 m/s and above. I applied the same body roll, pitch and vertical displacement to both sets of reference points with the cameras held fixed. The new geometry was closer in 31,789 samples for 420 but only 451 for 071. The best result for 071 in either run was 35.20 pixels, still above the old static error. Suspension movement on these two laps does not resolve the mismatch. The film car’s actual motion is unknown.

## Reproducing the checks

With the project toolchain, source meshes and maps installed, run from the project folder.

```sh
(cd cars && python src/mcqueen_measure.py)
python tests/mcqueen.py --save
python tests/deck_height.py --save
APEX_DECK_PROBE=1 python tests/trial_fleet.py docs/McQueenLaps06.json 4
node tests/check.cjs 'cars/revision06/Lightning McQueen.glb' cars/revision06/4.glb
```

The studio uses [mcqueen_render.py](../cars/src/mcqueen_render.py), [the Three.js stage](../tests/film-stage.cjs) and the [stored cameras](../media/film/06/mcqueen/views.json). The optional `--screens` test expects local renders and source photos. The 86% variant can be rebuilt separately from the cars directory with `RAYS=76 THREADS=3 python ../tests/mcqueen_height_trial.py`.
