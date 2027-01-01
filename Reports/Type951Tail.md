# Porsche 944 Turbo S · Rear body, lighting and glazing

1 January 2027 · Workshop 06 · Slot 8

[44 comparisons](../media/updates/2027-01-01-0216-08.jpg) · [Camera fits and crops](Type951TailCameras.json) · [Measurements and model hashes](Type951TailStudy.json) · [First 06 front](Type951.md) · [Detailed GLB](../road/revision06/8-master.glb) · [Race GLB](../road/revision06/8-race.glb)

The earlier column already includes the new pop-up headlights. The latest pass rebuilds the other end of the same Guards Red European car. On the detailed GLB the mean distance to the reference outlines fell from **14.13 to 2.66 pixels** at a reference width of 1,072 pixels. 105 of the 105 traces improved. The visible rear window improved from 6.39 to 4.04 pixels across six photographs. Close-up evidence still shows differences at the outer edges of the lamps and the side of the lower apron.

## Which car supplied which details

| Views | Evidence | Limits |
|---|---|---|
| T, L, M, R, P, K, J, V, X | 1989 UK Turbo with M030. The same car shows both sides, the plate recess, six cells, lower spoiler, registration lighting, and one oval tailpipe. A tenth close-up, m30new-062, shows the parked blade and heater wires. | A related European car. Its model year, paint, registration and driving position have no bearing on those choices here. Its trim illustrates one installation. |
| A, E, F, G, H | US 1988 Silver Rose Turbo S, including the high right rear. | Shared shell and light contours only. Exclude the US impact pads, plate, outlet, reflectors on the sides, lettering, market ride height and missing rear wiper. |
| B, C, D, I | Three Australian Turbo examples from Richmonds. | Separate controls for the common lights, spoiler, glass and script. Equipment varies by car. |
| pgc, pge | Earlier profile cameras for the US car. | Visual checks at the end of the gallery. |

The [base reference list](ReferenceLibrary.json) and [additions](RoadReference06.json) identify the images, original resolutions, source links, hashes and limits. I checked 42 rear and profile candidates, then verified 21 full-size sources for detail work. The private comparison keeps the selected photographs beside both renders. The public image contains the renders and contour diagrams. No car photograph supplies a texture.

The Euro plate uses a fictional registration. The reference UK tail has a **painted ledge with thin outline lettering**, a separate black bumper insert and a small embossed name on the spoiler. The adjacent [930](Type930.md) uses a different illuminated-area layout with red reflective material between its lights. Transferring that bar onto this car would hide the plate well.

## Physical changes in the GLB

- The quarter panel now bends down from the deck into the flange above the lenses. The earlier body had a separate ledge intersecting the side. The hatch glass turns down toward the waist at each side. The seal, heater grid, left spindle, arm, spring supports and blade follow that curvature.
- The rubber lip ends in a tapered return. The small name moulding is 244 mm across in the model. Above the lenses sit a separate lock and a 223 mm silver-coloured joined script. The painted face below the lenses carries a drawn 837 mm outline wordmark with independent returning lines. Thickness, size and depth are modelling choices from the photographs.
- Each cluster has a separate frame, dividers, a darker inboard upper cell, clear reverse lens and amber corner. The lower row carries a stop, passive central reflex panel and tail. Angle-dependent highlights come from physical facets and outer covers. A photograph of an unlit lens cannot verify the original wiring. The stop, tail, reverse and small registration lamps have separate game controls. Rear fog and indicator lens detail is present but there is no new turn-signal or rear-fog switch.
- A yellow plate, visible screws, two downlights, the two-piece impact bar, towing cover, open lower return, stay, single oval pipe, rolled rim and muffler replace the broad lower bar and round tube. The export reuses the front's wheel and rotary headlamp assemblies. The master embeds a 4,096-pixel artwork atlas. The race variant carries the smaller 2,048-pixel copy.

## Measurements

Focal lengths, sensor widths and a crop factor fix each field of view. The fit uses the wheelbase, wheel and body heights, symmetric points and a nominal 520 mm plate. Nine European photographs supply the joint estimate. The other nine camera fits hold the fitted landmarks fixed. They add separate cars and angles, but some of the lens corners are also registration points. Results describe agreement with the drawings under those cameras. They cannot certify a physical tolerance or independent sub-millimetre accuracy.

Both GLBs use the same projection for each pair. The measurement program rasterises the labelled triangles at double resolution. It measures distances in both directions between the two edges. The outer assembly, wing and script use convex envelopes. That makes the script result a placement check, without claiming an exact glyph match. Counts overlap spatially because the amber and clear lenses are also in the light envelope. Every trace carries equal weight, including the larger close-ups.

| Detailed export | Traces | Earlier px | Revised px | Improved |
|---|---:|---:|---:|---:|
| Entire lens assembly | 27 | 13.896 | 2.419 | 27 |
| Reverse lens | 27 | 13.876 | 1.870 | 27 |
| Amber lens | 27 | 14.047 | 3.039 | 27 |
| Number plate | 4 | 12.429 | 1.745 | 4 |
| Visible script perimeter | 9 | 16.361 | 1.806 | 9 |
| Spoiler edge | 5 | 18.535 | 2.256 | 5 |
| Full rear screen | 6 | 10.873 | 7.849 | 6 |
| **All seven groups** | 105 | 14.133 | 2.661 | 105 |

| Cross-check | Traces | Earlier px | Revised px | Improved |
|---|---:|---:|---:|---:|
| UK rear and details | 39 | 19.692 | 2.529 | 39 |
| US and Australia | 66 | 10.849 | 2.739 | 66 |
| Entire race export | 105 | 14.133 | 2.664 | 105 |
| Previous front controls | 66 | 1.472 | 1.472 | 0 |

The four trial averages in sequence were ra8 3.065 · rb8 3.073 · rc8 2.704 · rd8 2.661. The first glass measurement got worse. I preserved it and added a separate test that keeps the visible aperture only. It uses reciprocal camera depth against the painted shell, rubber and gloss trim. A small closing filter bridges the blade. The full-pane row above still includes glass behind the spoiler. The six visible results, in pixels, are T 5.80 → 3.61 · L 8.34 → 3.94 · A 5.72 → 2.33 · B 2.34 → 2.09 · D 6.94 → 6.96 · G 9.21 → 5.33. The D view is still sensitive to camera elevation and the difference between the two cars.

The four largest remaining outline gaps were A glass 10.47 · D glass 10.19 · T glass 9.43 · L glass 8.14. Some photo corners are obscured or reflect the sky. The rear glass shape near the C-pillar, shut lines at the very end of each wing, overlap around the apron, rear-lens transmission and exhaust height still need real track-lighting comparisons. There is no measured reflectance curve, verified wiring diagram or open engine compartment.

## Verification

| Export | Triangles | GLB bytes | Quarter faces checked | Wheel to caliper mm | Worst seating error mm |
|---|---:|---:|---:|---:|---:|
| Master | 836,175 | 25,317,476 | 3,268 | 5.03 | 0.0002 |
| Race | 631,595 | 18,651,692 | 2,016 | 5.03 | 0.0002 |

The seating error is distance from an inlay to its own carrier, measured against the chosen mounting depth. It measures construction consistency. Neither export has a reversed quarter face, open rail seam or unmatched window-gasket edge in these tests. The wheel and tyre checks passed. glTF validation returned no errors or warnings. Both pop-up assemblies were sampled at 121 positions each per export with no detected contact. This discrete test cannot rule out every possible intermediate collision.

The first light test still expected the old single reflector material. The update requires the four actual passive layers and checks them for unintended light in every state. The plate lamps follow the running lights. Both 944 exports passed 196 switch combinations and 90 additional animation frames each. The other workshop cars were run through the same lamp harness. The remaining game integration checks include the compressed car, moving night reflections, and rear geometry under suspension travel.

## Reproduction

Use the dependencies and native helpers in the [front study](Type951.md). Run these commands from the apex directory. Keep the previous pair from [the front revision](https://github.com/Thor2709/Cars-Racing/tree/4c08492ce6a927bcc2b843ee7bd901a0797d1b6d/apex/road/revision06) in dev/road06/r80 before rebuilding. The earlier hashes in Type951Study.json select that pair. The camera calculation and edge tests do not require private images.

```sh
set -e
mkdir -p dev/road06/r80 dev/road06/r80-r road/revision06
APEX_COACHWORK=6 node road/insignia.cjs 8
python road/type951_tail_view.py
rustc --edition 2024 -O --crate-type cdylib road/intersection.rs -o dev/road06/hinges.so
for name in master race
do
    folder=dev/road06/r80
    if [ "$name" = race ]; then folder=dev/road06/r80-r; fi
    file=dev/road06/r80/8-$name.glb
    python road/type951_tail_check.py "$file" "$folder/score.json"
    python road/type951_tail_glass.py "$file" "$folder/glass.json"
done
export THREADS=3
RAYS=30 python road/type951_tail.py road/revision06/8-race.glb 1;
RAYS=64 python road/type951_tail.py road/revision06/8-master.glb 2;
node tests/check.cjs road/revision06/8-race.glb road/revision06/8-master.glb


python tests/porsche_lights.py 8
for k in race master;do
 file=road/revision06/8-$k.glb;dst=dev/road06/tail8-$k
 mkdir -p $dst
 python road/type951_tail_check.py $file $dst/score.json
 python road/type951_tail_glass.py $file $dst/glass.json
 python road/type951_check.py $file $dst/front/score.json
 python road/porsche_check.py 8 $file $dst/audit.json
 python road/type951_motion.py $file 121 --out $dst/motion.json
done
python road/type951_tail_table.py
PX=1830 python road/type951_tail_view.py road/revision06/8-master.glb dev/road06/r86 T K left right prism fog script key stamp strip insert shelf can oval L glass wiper base G hatch R P M apron side blade A clear E quarter F rear B red C dark D euro H lid pgc pge under flare
```

Checkpoint 05 remains the live game. Workshop 06 is a development build.
