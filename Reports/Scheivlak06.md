# Scheivlak, Masters and the North Sea

Workshop 06 G · 1 January 2027 · [Comparison sheet](../media/updates/2027-01-01-0746-17.jpg) · [Turn 9](TurnNine06.md) · [All downloads before play](Startup06.md)

![North Sea from an in-game aerial camera near Scheivlak](../media/track/06/dunes/allsea-g.jpg)

The aerial photograph shows a blue sea, a thin light beach and a dark line of dune bushes around several ponds. In the [earlier scene](../media/track/06/dunes/allsea-f.jpg), much of the pit straight disappeared in midday haze. Several buildings and trees also disappeared as the camera gained altitude. The earlier image made it difficult to judge either the coast or the nearer corner.

The revised scene keeps the larger buildings and trees at longer distances, reduces midday haze and extends the far plane above the circuit. The water responds to viewing height, sky, wind ripples and distance. The renderer still uses the actual mapped shore and inland water boundaries. It retains race-day grandstands where the source photograph has open asphalt.

## Checking a common view

[Photograph index](CircuitLibrary06.json) · [Camera fit](../track/sea06.py) · [Trace errors](Scheivlak06Survey.json) · [20 viewpoints](Scheivlak06Cameras.json) · [Colour readings](Scheivlak06Images.json)

The circuit operator photograph n276 has 5,281 × 3,520 pixels. The test uses a 1,314 × 876 copy, 82 marks on nine sections of the course, and a fitted camera height of 451.02 m in the local coordinate system. The distance to the nearest projected segment has a median of 2.66 pixels along Scheivlak and 1.39 at Masters. Turn 10 has the largest median at 5.23 pixels. The marks were used to place the camera. These distances describe alignment within the picture.

The comparison uses the same 15 small rectangles in the game and reference image. It averages the absolute difference of the three channel medians across those areas. The score fell from **47.60 to 15.13** on the 0–255 sRGB scale. All 15 improved. These are the areas used to tune the view, so this result describes that photograph alone.

| Region | Photo RGB | Earlier RGB | Revised RGB |
| --- | --- | --- | --- |
| Far water | 90, 129, 192 | 196, 205, 212 | 60, 118, 179 |
| Main inland pond | 29, 49, 80 | 106, 128, 142 | 37, 51, 86 |
| Golf course | 110, 116, 62 | 144, 162, 132 | 103, 116, 60 |
| Outer dune | 67, 71, 39 | 88, 103, 96 | 57, 65, 31 |
| Tarmac near Masters | 107, 106, 116 | 120, 124, 133 | 94, 94, 101 |

The sea is still too dark and saturated near the shore, the hotel needs window detail, and too much of the low depression near Masters shows as open water. Dark areas against the beach, seasonal vegetation, the tone of the inner bank, parked cars and the race-weekend setting also need a separate pass.

## Five kerbs shared by the renderer and tyres

[Fit and mesh counts](Scheivlak06Fit.json) · [WebAssembly check](Scheivlak06Checks.json) · [Builder](../track/scheivlak06.py) · [Validation](../tests/turn_nine06.py)

The comparison keeps the fitted main road and tests the profile outside the white lines, from 85 mm to 2.18 m beyond half width. Each of five folds excludes strips 3.5 m long. A finer fit beat the smoother alternative in all five zones. Values are vertical root mean square differences in millimetres from AHN6 2026 class 2 points. The runtime column uses the full local fit, including the reserved strips. Ground return class, base road fitting, spatial correlation and LiDAR uncertainty all limit interpretation.

| Section, lap metres | Returns | Earlier | Smoother, held out | Revised, held out | Runtime |
| --- | ---: | ---: | ---: | ---: | ---: |
| Approach 1448.92–1471.26 | 977 | 31.19 | 14.41 | 14.22 | 13.62 |
| Scheivlak inside 1646.12–1698.27 | 3,860 | 106.55 | 19.68 | 18.97 | 18.18 |
| Exit 1746.95–1806.04 | 4,287 | 45.85 | 17.07 | 15.65 | 14.82 |
| Outside 1836.52–1881.82 | 1,550 | 63.53 | 15.77 | 15.18 | 14.25 |
| Masters inside 1963.21–1987.09 | 592 | 80.65 | 29.56 | 21.70 | 18.06 |

The rebuilt terrain has 1,435 extra vertices and 126 adjusted heights. All 8,192 seam positions and guardrail margins were retained. The tyre surface now uses 201 revised kerb width rows and 156 changed material bins. The test samples 1,344 rendered points and removes the 6 mm rendering bias when comparing heights to the engine. Additional checks covered 104 road chunks at two detail levels, 266,902 runoff probes, eight classification and timing traces and 277 lighting groups.

The 8 cm PDOK orthophoto supports a repeat of about 1.60 m on the approach, 2.00 m on the inside and 1.64 m after the exit. At the wide exit and at Masters the phase test was weak. Longer painted blocks, the tricolour end, rubber streaks, the sand tongue and raked lanes are visual estimates. The game keeps the survey for height. Worn paint does not add a collision ridge.

| Scheivlak | Masters |
| --- | --- |
| ![Inside apex](../media/track/06/dunes/scright-g.jpg) | ![Paint at Masters](../media/track/06/dunes/masterpaint-g.jpg) |
| ![Dune at sunset](../media/track/06/dunes/scgold-g.jpg) | ![Night approach](../media/track/06/dunes/masterglow-g.jpg) |

## Reproduction

Keep a pristine F cache when repeating the surface solve. In `track`, run `python scheivlak06.py --smooth --source ../dev/circuit06/sourceF`, repeat with `--rebuild` in place of `--smooth`, and run `python sea06.py`. Recompress the land and recompile the Rust engine. Run `node tests/turn_nine06.cjs --dunes` from the project root. The comparison script uses the operator photo under `dev/circuit06` and the game views in this repository. Use `python tests/scheivlak_image06.py`. Source photographs appear in private reviews only.

The owner asked for the private site to catch up with the latest build. Integrate all 17 cars and verify the download, physics and browser tests before deployment. Resume the remaining photographic checks through the final banking after this release. Keep a complete Three.js ZIP in Drive with every numbered checkpoint.
