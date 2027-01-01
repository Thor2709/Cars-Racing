# Turn 9 and the clubhouse bank

Workshop 06 F · 1 January 2027 · [Before and after](../media/updates/2027-01-01-0716-17.jpg) · [Previous study](Crest06.md) · [Download changes](Startup06.md)

![Measured shoulder, paved cut and gravel at Turn 9](../media/track/06/nine/t9drone-f.jpg)

The asphalt access road had disappeared into grey and green ground in the game. The aerial photograph shows its narrow tip meeting the outside line near the apex. A light sandy strip then separates the tarmac from a broad gravel bed. On the inside, the guardrail follows an irregular service path below a dry dune.

The revised game uses the traced apron, the chalked shoulder and paler gravel. The narrow strip has its own surface classification in the tyre model. A second view across the fence checks the road profile. The game still depicts a race weekend. Several visual differences come from the older, quiet circuit in the operator photographs.

## Registering the photographs

[Photo index](CircuitLibrary06.json) · [Camera solver](../track/turn_nine06.py) · [Residuals](TurnNine06Survey.json) · [17 camera settings](TurnNine06Cameras.json)

Both cameras use 780 pixels across the frame during fitting. Each road trace is compared against continuous projected line segments. The aerial uses a 439 pixel working height and 40.5 pixels of extra vertical space on each side in the 520 pixel game crop. The side view has 520 working rows. The renders use 1,350 × 900 pixels. The private sheet contains centre photographs and 27 paired views including detail crops. The public sheet uses the 34 original game frames and links to the photo catalogue.

| Photo | Line | Samples | Median error | Largest error |
| --- | --- | ---: | ---: | ---: |
| e013 aerial | Outer | 25 | 1.03 px | 4.33 px |
| e013 aerial | Inner | 23 | 1.43 px | 3.20 px |
| e013 aerial | Inner fence | 16 | 3.89 px | 16.03 px |
| e012 slope | Outer | 14 | 2.31 px | 5.42 px |
| e012 slope | Inner | 10 | 1.44 px | 2.38 px |
| e012 slope | Inner fence | 7 | 2.21 px | 4.64 px |

The two paint ties on the hillside have an RMS error of 6.54 px. The largest discrepancy in the aerial is at the inside fence. Seasonal planting, changing equipment and alignment uncertainty affect the comparison.

## The edge of the road

[Local surface fit](../track/shoulder06.py) · [Height, material and paint report](TurnNine06Fit.json) · [WebAssembly check](TurnNine06Checks.json)

Four AHN6 2026 point cloud tiles supplied 2,465,644 returns in the working rectangle. We selected class 2 ground returns and measured offsets relative to the existing road profile. The fitted surface is a robust cubic spline in distance along the circuit and distance beyond the road edge. Corrections fade over 6 m along the road and into the existing terrain on both sides of the measurement zone. The corrected kerbs have up to 4 mm of remaining rib height on top of their new bed.

The table compares RMS height differences in millimetres, for points 0.085–2.18 m outside the road. Five folds withhold alternating 3.5 m strips from the new local fit. The original road fit is shared. The final column replays all selected samples against the rebuilt Rust engine in WebAssembly.

| Section | Ground returns | Earlier | Held out | Runtime, full fit |
| --- | ---: | ---: | ---: | ---: |
| Outside approach, 2,025–2,193 m | 6,105 | 52.052 | 15.059 | 14.559 |
| Inside apex, 2,191.24–2,219.66 m | 696 | 79.589 | 16.604 | 16.010 |
| Outside exit, 2,279–2,315 m | 1,310 | 36.078 | 21.505 | 17.991 |

These errors describe local agreement with the airborne survey. Absolute survey accuracy, the exact cross-section between samples and the true height of individual ribs remain uncertain.

- The bright paint samples in the 8 cm PDOK orthophoto run from 2,191.6 m to 2,219.2 m. The revised inner kerb spans 2,191.24–2,219.66 m with a full width of 0.836 m. The old span was 2,189–2,214 m at 0.92 m. Ten paint centres support a 1.5735 m repeat in the main strip. Phase RMS fell from 0.291 to 0.070 cycles. The final 3.39 m have a pale finish.
- Changed 29 width samples and 578 material bins. The geometry added 1,457 terrain vertices and revised 129 existing heights. The terrain now has 183,416 triangles. All 8,192 road seams and 8,192 rail clearances were retained.
- The [runtime check](../tests/turn_nine06.cjs) covered 1,561 kerb vertices, with a maximum discrepancy below 0.001 mm after removing the 6 mm rendering offset. That measures the consistency of two code paths. The physical height residuals are in the table.
- The panel order, timing sectors, eight-car finishes, road boundaries, runoff, kerb phase and prior Gerlach checks passed again.

## Trackside detail

[Cabinets and pad](../build/turnNine.js) · [Planting](TurnNine06Roots.json) · [Light rebuild](Skylight06F.json) · [Colour measurements](TurnNine06Readings.json)

The new apron, rib wear, rubber arcs, yellow timing mark, worn chalk, shingle and interior path use road coordinates. Four service cabinets and a pad sit behind the rail. Their shapes and placement are estimates based on the images. The two new dune patches have 6,477 plant clumps. A further 7,761 cover the remaining bare face below the clubhouse. Each root sits just below the triangulated surface. The plant positions are generated from the slope and cover constraints. A revised canopy and marshal placement accompany the new bank colour.

![Slotemakerbocht with the extended bank](../media/track/06/nine/slotroof-f.jpg)

Recalculated lighting across 277 groups, 107,850 scenery quadrilaterals, 88,046 people and 519,446 receiver samples. The first packaged test exposed a dependence on JavaScript function names for the paddock. Permanent group identifiers now survive minification. Both the normal and minified geometry checks agree with the stored lighting table.

### Where the images still differ

The following values are the mean absolute differences between median red, green and blue levels in the same small regions, on a scale of 0 to 255. Brightness and cloud conditions differ. A single colour reading says little about geometric accuracy.

| Region | Earlier | Revised |
| --- | ---: | ---: |
| Asphalt triangle | 78.33 | 21.00 |
| Gravel edge | 78.33 | 16.67 |
| Entry verge | 30.33 | 8.00 |
| Gravel bed | 7.00 | 5.00 |
| Club bank | 66.00 | 7.00 |
| Aerial dune | 12.00 | 25.33 |
| Aerial tarmac | 6.33 | 8.00 |
| Distant trees in the hillside view | 132.00 | 132.00 |

The new vegetation darkens the dune too much. Revisit the colour balance and repetitive clumps. A pale distant horizon replaces the much darker tree line behind the fence. Retain these weaker results in the next survey. The kerb paint and presence of sponsors and spectator stands also differ from the quiet-day photograph.

## Reproducing the checks

Start in the apex folder. The camera and data scripts use the survey caches described in the track sources. Use a separate copy of the E caches for a full refit. A release with the revised data already includes the runtime tables.

```sh
(cd track && python turn_nine06.py)
node tests/turn_nine06.cjs
(cd track && python ../tests/turn_nine06.py ../dev/circuit06/Fpoints.npy)
node track/access.cjs --check
node track/access.cjs --minify --check
node tests/joins06.cjs
node tests/runoff.cjs
node tests/bank06.cjs
node tests/officials.cjs
python tests/turn_nine_image06.py --reference --save
```

The full comparison pairs follow. All game renders at the same named camera share the same aim, lens and daylight in both columns.

| Camera | Earlier E | Revised F |
| --- | --- | --- |
| Aerial fit | ![Earlier t9drone](../media/track/06/nine/t9drone-e.jpg) | ![Revised t9drone](../media/track/06/nine/t9drone-f.jpg) |
| Hillside fit | ![Earlier t9slope](../media/track/06/nine/t9slope-e.jpg) | ![Revised t9slope](../media/track/06/nine/t9slope-f.jpg) |
| Wide hillside | ![Earlier t9wide](../media/track/06/nine/t9wide-e.jpg) | ![Revised t9wide](../media/track/06/nine/t9wide-f.jpg) |
| Entry | ![Earlier t9edge](../media/track/06/nine/t9edge-e.jpg) | ![Revised t9edge](../media/track/06/nine/t9edge-f.jpg) |
| Kerb paint | ![Earlier t9paint](../media/track/06/nine/t9paint-e.jpg) | ![Revised t9paint](../media/track/06/nine/t9paint-f.jpg) |
| Exit | ![Earlier t9exit](../media/track/06/nine/t9exit-e.jpg) | ![Revised t9exit](../media/track/06/nine/t9exit-f.jpg) |
| Verge | ![Earlier t9verge](../media/track/06/nine/t9verge-e.jpg) | ![Revised t9verge](../media/track/06/nine/t9verge-f.jpg) |
| Ridge | ![Earlier t9ridge](../media/track/06/nine/t9ridge-e.jpg) | ![Revised t9ridge](../media/track/06/nine/t9ridge-f.jpg) |
| Approach | ![Earlier t9in](../media/track/06/nine/t9in-e.jpg) | ![Revised t9in](../media/track/06/nine/t9in-f.jpg) |
| Access taper | ![Earlier t9branch](../media/track/06/nine/t9branch-e.jpg) | ![Revised t9branch](../media/track/06/nine/t9branch-f.jpg) |
| Outside | ![Earlier t9left](../media/track/06/nine/t9left-e.jpg) | ![Revised t9left](../media/track/06/nine/t9left-f.jpg) |
| Reverse view | ![Earlier t9back](../media/track/06/nine/t9back-e.jpg) | ![Revised t9back](../media/track/06/nine/t9back-f.jpg) |
| Exit line | ![Earlier t9under](../media/track/06/nine/t9under-e.jpg) | ![Revised t9under](../media/track/06/nine/t9under-f.jpg) |
| Club roof | ![Earlier slotroof](../media/track/06/nine/slotroof-e.jpg) | ![Revised slotroof](../media/track/06/nine/slotroof-f.jpg) |
| Marshal post | ![Earlier booth](../media/track/06/nine/booth-e.jpg) | ![Revised booth](../media/track/06/nine/booth-f.jpg) |
| Clubhouse side | ![Earlier slottest](../media/track/06/nine/slottest-e.jpg) | ![Revised slottest](../media/track/06/nine/slottest-f.jpg) |
| Dawn | ![Earlier t9sun](../media/track/06/nine/t9sun-e.jpg) | ![Revised t9sun](../media/track/06/nine/t9sun-f.jpg) |
