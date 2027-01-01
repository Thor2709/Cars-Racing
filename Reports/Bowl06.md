# The banking, the rail and the verge at Gerlach

Workshop 06 D · 1 January 2027 · [Contact sheet](../media/updates/2027-01-01-0616-17.jpg) · [Previous infield study](Bank06.md) · [Photo index](CircuitLibrary06.json)

![The new verge, overhead case and safety fence at Gerlach](../media/track/06/bowl/gerreg-d.jpg)

The previous model was shallow on the outside of Hugenholtz and sometimes steep in the middle. Along the middle 60 m, **19 of the 21 local slope checks improved**. A second problem was visible from inside the corner. A television lift for a different section of track had its feet through the outer wall. The lift has moved clear.

## Road profile

[Ground returns and fits](Bowl06Study.json) · [Python solver](../track/refine06.py) · [Rust evaluator](../build/banking.rs) · [Mesh generation](../build/asphalt.rs)

The fit uses **48,303** class 2 returns between stations 727 and 866 m in the 2026 AHN6 circuit crop. Each sample lies at least 21 cm in from the nominal edge. The correction is active from 728 m until 864 m. It changes only elevation. The two edges retain their original heights. A 221 mm transition carries the corrected gradient across the painted edge to the old shoulder.

The first [polynomial experiment](../track/polynomial06.py) forced the centre height to stay fixed. It made the outside RMS error worse, from 24.19 to 25.45 mm in that trial. A second fit used separable cubic B-splines. Seven configurations then explored edge constraints, transverse spacing and neighbourhood slope weights. The chosen one uses 8 m between lengthwise knots, 1/12 of a half-width between transverse controls and an observation weight of 18 for the slope term. Extra endpoint coefficients have opposite signs so that height can stay fixed while the tangent changes.

| Measurement | C | D | Test |
| --- | ---: | ---: | --- |
| Height RMS | 23.224 mm | 21.339 mm | Shifted 5 m strips |
| Outer region height RMS | 24.188 mm | 22.969 mm | Same shifted strips |
| Gradient error RMS | 0.717° | 0.225° | Residual gradient in degrees, small-angle approximation |
| Mean absolute crossfall difference | 0.427° | 0.120° | 21 full-fit plane comparisons |
| Outside crossfall at 795 m | 17.681° | 18.303° | AHN6 estimate 18.283° |
| Centre crossfall at 795 m | 9.905° | 9.730° | AHN6 estimate 9.378° |
| Inside crossfall at 795 m | 4.526° | 4.548° | AHN6 estimate 4.586° |

Four folds of 2.5 m strips informed the choice. The first three rows above come from a separate five-fold test, each time withholding 5 m strips with a shifted start. The old polynomial already used data from the same survey. These results measure internal agreement. They cannot establish millimetre accuracy in the field. The inner checks at 775 and 785 m moved slightly farther from the estimated slope.

### Height used by the game

A 20 × 27 array of signed 16-bit coefficients costs 1,080 bytes. The largest sampled change in elevation was 38.06 mm. The extra error introduced by storing the grid at 10 micrometre intervals was below 0.004 mm. The renderer, tyre queries and camera use the same Rust surface. At Gerlach the raised orange and white mesh samples the actual substrate all the way to the kerb toes. The extra 6 mm clearance used to draw it is excluded from the comparison.

| Test | Result |
| --- | --- |
| [Rust versus Python](Bowl06Checks.json) | 714 probes. Maximum difference 0.0049 mm and maximum derivative difference below 0.0000008 |
| [Central bank mesh](Bowl06Coarse.json) | Same corrected surface with 20 spans, then 60. Maximum height discrepancy sampled at triangle centres dropped from 5.49 to 1.37 mm |
| Kerb flanks at Gerlach | 210 vertices. Maximum difference at stored coordinates dropped from about 6.61 mm to below 0.001 mm |
| [Seams](Bowl06Topology.json) | 184,240 non-degenerate asphalt triangles, no unmatched interior edge, 680 paired edges at the 32 sector joins with zero gap |
| Steel and concrete | 312 builds at all detail settings, 101,468 quads. Peak chunk uses 5,456 of 8,192 available vertices |

Only two sectors need the fine cross-section. Each end of the fine mesh uses triangles that join exactly to the 20 edges of its coarser neighbour. The bank test covers 8,052 vertices and 15,720 triangles in the corrected length. The discrete-to-continuous measurements above are implementation checks.

## What changed beside the road

![No longer obstructing the wall at Hugenholtz](../media/track/06/bowl/eyebank-d.jpg)

- [Equipment clearances](Bowl06Footprints.json) use oriented footprints against the continuous barrier guide lines in plan. The nearest rail to the TV lift used to be 0.365 m from its centre and intersected the stabiliser footprint. It is now 13.61 m from the centre and 10.17 m from the footprint. This check excludes vertical clearance and thickness of the rail.
- [Gerlach equipment](../build/infield.js) includes a suspended yellow face with its own steel tube, elbow, clips and cable. The two low boards sit on the verge. The booth area gained a weighted camera mast, electrical cabinet, PA horns, cables and two marshals. The signs visible to drivers at 100 m and 50 m retain their distance. The reverse camera sees their metal backs.
- The outside of the bank has a blue and green strip along the tarmac as well as on the vertical barrier, as in e006. The steel rail now has a ribbed reverse with hardware in place of the flat closing face. The wall data changed in 34 artwork fields and 67 texture-coordinate rows. A comparison against C found no change in rail locations, types, heights or openings.
- The [lighting table](Skylight06D.json) now covers 264 batches with 492,115 vertex or spectator entries, including 87,999 people. It was rebuilt and checked after the change. The first browser run flagged a shader declaration used too late in the new paint code. All captures below use the corrected version.

### Matching the photograph

[Measurements from the frames](Bowl06Readings.json) use the same fixed gates in a 1,280 px wide frame, measuring the yellow areas of the boards. A smaller error can result from lighting, occlusion or a different crop of the letters. This is the photograph used to place these fixtures. It is a registration check.

| Face | Photo width | C width | D width | Centre error C → D |
| --- | ---: | ---: | ---: | ---: |
| Far low | 80.0 px | 95.2 px | 80.4 px | 8.13 → 0.12 px |
| Near low | 107.0 px | 119.0 px | 106.7 px | 3.83 → 6.68 px |
| Suspended | 67.0 px | Absent | 67.3 px | New face within 1.09 px |

The nearer sign has a closer width and a worse vertical reading. Its face still overlaps the wall and wire. The paint under the high side of the turn also differs between event seasons. The safety fence remains in the fitted camera and there is an additional view over the fence. The crowd, lighting, open land to the left of the stand and the spacing of posts differ visibly from n087.

## 21 pairs of frames from the game

[Exact camera settings](Bowl06Cameras.json). Each earlier frame uses the C build and each later frame uses D. Thirteen earlier images were already available. Eight more were captured with the previous version for the new cameras. The main views at Gerlach and Hugenholtz are fitted to photos. The rest are paired game views with location or material references. The photographs remain in the private Drive comparison.

| View | Earlier | Revised | Photo | Inspection point |
| --- | --- | --- | --- | --- |
| Hugenholtz, from the exit | [C](../media/track/06/bowl/bankreg-c.jpg) | [D](../media/track/06/bowl/bankreg-d.jpg) | n087 | Registered to the location. Look at the outside paint, rail and canopy. |
| Gerlach at long focal length | [C](../media/track/06/bowl/gerreg-c.jpg) | [D](../media/track/06/bowl/gerreg-d.jpg) | e005 | Registered to the white lines. The safety fence is in the way. |
| Over the foreground fence | [C](../media/track/06/bowl/gerhigh-c.jpg) | [D](../media/track/06/bowl/gerhigh-d.jpg) | e005 | A second camera for unobstructed inspection. |
| Suspended case | [C](../media/track/06/bowl/eanchor-c.jpg) | [D](../media/track/06/bowl/eanchor-d.jpg) | e005 | Steel tube, clips and feed wire from the verge. |
| Blue tent | [C](../media/track/06/bowl/equip-c.jpg) | [D](../media/track/06/bowl/equip-d.jpg) | e005 | Marshals, PA horns, cabinets and support equipment. |
| Under the right kerb | [C](../media/track/06/bowl/eraised-c.jpg) | [D](../media/track/06/bowl/eraised-d.jpg) | e005 | Toe, tyre contact and transition to white. |
| Inside line | [C](../media/track/06/bowl/hueband-c.jpg) | [D](../media/track/06/bowl/hueband-d.jpg) | e006 | Compare sizes of the two painted bands. |
| Inside of the rail | [C](../media/track/06/bowl/subrail-c.jpg) | [D](../media/track/06/bowl/subrail-d.jpg) | e007 | Wave, overlaps and zinc. Different viewing directions. |
| Look past the apex | [C](../media/track/06/bowl/eyebank-c.jpg) | [D](../media/track/06/bowl/eyebank-d.jpg) | e006 | The TV lift in the earlier view intersected the safety barrier. |
| Outside paint | [C](../media/track/06/bowl/outpaint-c.jpg) | [D](../media/track/06/bowl/outpaint-d.jpg) | e006 | Registration of the logos on the bank. |
| Plan of the bank | [C](../media/track/06/bowl/bankgrid-c.jpg) | [D](../media/track/06/bowl/bankgrid-d.jpg) | e073 | The rail and the lift from overhead. |
| Near the outer edge | [C](../media/track/06/bowl/eoutside-c.jpg) | [D](../media/track/06/bowl/eoutside-d.jpg) | e006 | The final panels and exit markings. |
| Inside return | [C](../media/track/06/bowl/insider-c.jpg) | [D](../media/track/06/bowl/insider-d.jpg) | n087 | Slope and the outer stand. |
| From the back of the rail | [C](../media/track/06/bowl/highrail-c.jpg) | [D](../media/track/06/bowl/highrail-d.jpg) | e007 | Interior of the bowl and service surfaces. |
| Both turns from above | [C](../media/track/06/bowl/heli-c.jpg) | [D](../media/track/06/bowl/heli-d.jpg) | e073 | Temporary fixtures and tents. |
| Under braking | [C](../media/track/06/bowl/braking-c.jpg) | [D](../media/track/06/bowl/braking-d.jpg) | e004 | Upright signs, fasteners and inside verge. |
| Exit toward Hugenholtz | [C](../media/track/06/bowl/gerexit-c.jpg) | [D](../media/track/06/bowl/gerexit-d.jpg) | e005 | The opposite viewing direction to the race photograph. |
| Approach to the banking | [C](../media/track/06/bowl/huein-c.jpg) | [D](../media/track/06/bowl/huein-d.jpg) | e006 | The angle of the road as it climbs to the outside wall. |
| Rise toward turn four | [C](../media/track/06/bowl/hueout-c.jpg) | [D](../media/track/06/bowl/hueout-d.jpg) | e007 | Different angle to the photograph. |
| 944 on the inside line | [C](../media/track/06/bowl/bkclose-c.jpg) | [D](../media/track/06/bowl/bkclose-d.jpg) | e006 | Same car and camera to judge scale. |
| Sunset | [C](../media/track/06/bowl/banklate-c.jpg) | [D](../media/track/06/bowl/banklate-d.jpg) | n087 | The photo is in daylight. Compare the ends of the kerb and the rail. |

## Verification and next work

Run `node tests/bowl06.cjs`, `node tests/joins06.cjs`, `node tests/bank06.cjs`, `node tests/runoff.cjs`, `node tests/officials.cjs`, `node tests/venue06.cjs`, `node track/access.cjs --check` and `python tests/bowl_image06.py` from the project folder. Add `--reference` for the original images. The fit and [plan clearances](../track/footprints06.py) run in the track folder with the source survey cache. The tests covered 266,902 surface points, eight mixed races with 64 finishes, and no hit or off-track step recorded in those races.

The outer dunes, trees, equipment and later turns are next. Car and engine work continues separately. [Checkpoint 05](https://apex-run-zandvoort.givingsun2048.chatgpt.site) is still the private playable build. A complete Three.js ZIP, report and current site link in Drive are required for each playable checkpoint.
