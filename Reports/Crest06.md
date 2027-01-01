# The crest above Slotemakerbocht

Workshop 06 E · 1 January 2027 · [Comparison sheet](../media/updates/2027-01-01-0646-17.jpg) · [Previous study](Bowl06.md) · [Photo library](CircuitLibrary06.json)

![Red shelter, darker clubhouse and trackside boards](../media/track/06/crest/slotroof-e.jpg)

The race photograph at Turn 5 shows a tensile roof against a dark glazed building. The previous game view showed blank grey walls. The new facade occupies the measured footprint and the three high points in the red canopy now stand out from the road. The near bank still needs denser grass. The access road at the next turn is closer in shape, though the camera sits higher than the photographer did.

## Matching the track and architecture

[Camera solver](../track/crest06.py) · [Fitted values and coordinates](Crest06Survey.json) · [Scene checks](Crest06Checks.json)

We traced the road edges and outside wall in e008. Then we added four corners of the upper storey. The model uses the national 3DBAG building shell. Its 39 upper points survive a round trip through the local coordinate frame with a maximum difference of 0.63 mm. This measures conversion and rounding. The source model and our choice of photo points have their own errors.

| Feature in the 955 px view | Traces | Median with road only | Median with roof | Largest with roof |
| --- | ---: | ---: | ---: | ---: |
| Left white line | 8 | 0.97 px | 1.54 px | 6.84 px |
| Right kerb | 11 | 2.20 px | 1.75 px | 5.05 px |
| Outside wall | 4 | 4.28 px | 2.16 px | 12.58 px |

Including the roof made the white line fit slightly worse. It improved the kerb and wall. The four roof ties have an RMS error of 7.89 px. The chosen camera is 1.26 m above the ground. The ridge runs almost in the viewing direction, so the projected width depends heavily on the position of the lens.

### At the club

[Terrace geometry](../build/ridge.js) · [Plant placement](../build/marram.js) · [Lighting file](Skylight06E.json)

- The curved fabric follows a grid of 16 by 12 panels in each of three spans. Masts, tie lines and braces support the edges. The deck has chairs, wicker partitions, furniture, guests and a pair of potted trees. The upper storey uses two banks of dark shutters and timber cladding.
- New barriers at the service opening lead the eye back toward the track. The blue panels follow the existing rail. The artwork and texture coordinates changed on 244 rows of the rail file. A binary comparison confirms the same rails, support positions, fence heights, types, arc lengths and collision gaps.
- The new batches contain 6,014 quadrilaterals, 44 guests, three marshals and 2,638 clumps. The nearest new clump is 9.23 m from the edge. After rounding the root coordinates and projecting back onto the road frame, the largest measured height difference is 15.95 mm. The lighting bake now has 272 groups and 516,218 samples across the track.

### Toward Scheivlak

![Climb and branch from the raised camera](../media/track/06/crest/cresthigh-e.jpg)

The short course merges beside a tricolour kerb. The new branch has a taper, white separator and crossing tyre marks. Two freestanding signs and the outside panels use the darker blue treatment in e010. The branch and tyre stains are visual details. Race limits, the physical kerb and the line of the safety barrier are unchanged.

A fit with a low viewpoint put the camera only 49 cm above the surface and the guardrail blocked the shot. We raised and advanced it. At 2.09 m clearance the outer line has a median offset of 20.62 px and the inner kerb 16.60 px. The largest outer error is 100.06 px. We kept the obstructed result in the [survey](Crest06Survey.json) for comparison.

The low sign is placed at station 1312.18 m, 5.52 m beyond the edge. Its projected foot is 1.35 px from the point used to place it. This is an internal check. The photo does not independently establish that position.

## What still looks different

[Image measurements](Crest06Readings.json) · [Measurement code](../tests/crest_image06.py)

| Region | D | E | Reference |
| --- | --- | --- | --- |
| Club frontage, median sRGB | 168, 172, 184 | 51, 46, 54 | 59, 52, 39 |
| Club frontage, luma standard deviation | 11.30 | 48.39 | 42.92 |
| Bank, median sRGB | 157, 145, 97 | 146, 134, 93 | 80, 59, 35 |
| Wall, median sRGB | 99, 104, 118 | 25, 32, 50 | 40, 41, 49 |
| Red area near shelter, px² | 683 | 9,411 | 12,889 |
| Dark blue area near low sign, px² | None detected | 8,816 | 8,708 |

The colour tests include other objects inside each rectangle. For example the original red flags also trigger the shelter threshold. Lighting, lens, event layout and exposure differ from the photographs. The masks help locate problems, and do not give a score for realism.

The tent still has sharper peaks than the reference. Its valance should sit lower between them. People and chairs look simplified at the terrace camera. On the bank, a second set of rays reaches ground up to 28 m beyond the edge. The new clumps mostly sit on a nearer strip. Extend them toward the dry bank behind the opening and keep the access path clear. The sign at the crest needs more ground shadow. The entry stripe and wear are still too clean.

## Reproduction and frames

The register contains **19 pairs** at 1488 × 992. Each row uses the same lens, pose and light in both versions. The source photographs are in the owner's review. The public comparison uses the game renders. Only the first view jointly fits the roof and road. The other angles are inspections. The evening row uses a daytime photo as a structural reference.

| Scene | Photo family | Before | After |
| --- | --- | --- | --- |
| Telephoto over the left-hand bend | e008 | [D](../media/track/06/crest/slotroof-d.jpg) | [E](../media/track/06/crest/slotroof-e.jpg) |
| Road-only match | e008 | [D](../media/track/06/crest/slotreg-d.jpg) | [E](../media/track/06/crest/slotreg-e.jpg) |
| On the terrace, looking along the tent | e008 | [D](../media/track/06/crest/slotdeck-d.jpg) | [E](../media/track/06/crest/slotdeck-e.jpg) |
| Raised, long lens | e010 | [D](../media/track/06/crest/cresthigh-d.jpg) | [E](../media/track/06/crest/cresthigh-e.jpg) |
| Second camera from below | e010 | [D](../media/track/06/crest/crestnear-d.jpg) | [E](../media/track/06/crest/crestnear-e.jpg) |
| Footprint from above | e008 | [D](../media/track/06/crest/slotair-d.jpg) | [E](../media/track/06/crest/slotair-e.jpg) |
| Front of the terrace | e008 | [D](../media/track/06/crest/slottest-d.jpg) | [E](../media/track/06/crest/slottest-e.jpg) |
| Shelter, crown and fence | e008 | [D](../media/track/06/crest/sunshade-d.jpg) | [E](../media/track/06/crest/sunshade-e.jpg) |
| Marshal opening | e008 | [D](../media/track/06/crest/booth-d.jpg) | [E](../media/track/06/crest/booth-e.jpg) |
| The slope behind the fence | e008 | [D](../media/track/06/crest/slope-d.jpg) | [E](../media/track/06/crest/slope-e.jpg) |
| From the low guardrail | e008 | [D](../media/track/06/crest/wires-d.jpg) | [E](../media/track/06/crest/wires-e.jpg) |
| Into Slotemaker | e008 | [D](../media/track/06/crest/slotline-d.jpg) | [E](../media/track/06/crest/slotline-e.jpg) |
| Inside kerb and fence | e008 | [D](../media/track/06/crest/slotrail-d.jpg) | [E](../media/track/06/crest/slotrail-e.jpg) |
| Toward the short circuit | e010 | [D](../media/track/06/crest/cutout-d.jpg) | [E](../media/track/06/crest/cutout-e.jpg) |
| Beside the low sign | e010 | [D](../media/track/06/crest/centregap-d.jpg) | [E](../media/track/06/crest/centregap-e.jpg) |
| Access lane from above | e010 | [D](../media/track/06/crest/service-d.jpg) | [E](../media/track/06/crest/service-e.jpg) |
| Side view of the raised verge | e010 | [D](../media/track/06/crest/lsummit-d.jpg) | [E](../media/track/06/crest/lsummit-e.jpg) |
| Branch from an offset angle | e010 | [D](../media/track/06/crest/crossing-d.jpg) | [E](../media/track/06/crest/crossing-e.jpg) |
| Evening over the terrace | e008 | [D](../media/track/06/crest/slotdusk-d.jpg) | [E](../media/track/06/crest/slotdusk-e.jpg) |

[Poses](Crest06Cameras.json) · [Capture](../tests/capture.cjs) · [Sheet builder](../tools/crest06-review.py) · [Geometry test](../tests/crest06.cjs)

The regression suite checks 266,902 surface queries, 680 pairs of seam edges with a maximum reported gap of zero, both road detail levels, 312 barrier builds and race timing for eight drivers. Run the solver from the track directory with the survey caches. For the browser checks run from apex with the pose list in the order above.

```sh
node tests/crest06.cjs
node tests/runoff.cjs
node tests/joins06.cjs
node tests/bank06.cjs
node tests/venue06.cjs
node tests/officials.cjs
node track/access.cjs --check
python tests/crest_image06.py
```

Checkpoint 05 remains the playable build. This is an intermediate comparison. Every playable checkpoint includes the full Three.js folder as a ZIP in Drive.
