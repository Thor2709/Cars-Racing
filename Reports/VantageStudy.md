# Two generations of the Aston Martin Vantage

31 December 2026 · Research for checkpoint 06

[Early 4.3 comparison](../media/updates/2026-12-31-1746-12.jpg) · [Current coupe comparison](../media/updates/2026-12-31-1746-13.jpg) · [Reference register](ReferenceLibrary.json) · [Cameras](VantageCameras.json) · [Lamp and outlet readings](VantageLamps.json) · [Split pane test](VantagePartitions.json)

**Start with the early coupe's side windows.** The 05 body follows the external profile better than 04. Its rear side window, however, barely overlaps the quarter light in the Australian profile. Use the 04 window position and the 05 roof shape as starting points. Test the door edge, lower seal, mirror, front triangle, quarter glass and trim together. The independent pane experiment still falls short of the older car.

**On the current coupe, narrow the rear glass and review its top edge.** A 33 mm and a 170 mm frame agree on the sign of both errors. The height of the exhausts disagrees. Resolve the shape of the tail and the eye height before changing those pipes. The trials here use copies of the 04 and 05 releases. The live build stays on 05.

## Which images help

The new collection adds 247 candidates. All counts describe the entire photograph. A large shot can still contain a small subject.

| Car | Additions | At least 3840 × 2160 | Exterior views | Details | Diagrams and cutaways |
| --- | ---: | ---: | ---: | ---: | ---: |
| Early 4.3 | 124 | 39 | 57 | 67 | 0 |
| Current coupe | 123 | 28 | 62 | 53 | 8 |

- [Black 2005 UK V8](https://collectingcars.com/for-sale/2005-aston-martin-v8-vantage) has both profiles, a front, a rear and several heights, plus intake, bonnet, light, engine, brace and cabin details. A dark area on the right side is the far window seen through the glass. Use the outer bright surround and fixed divider. Enlarged crops corrected the initial marks on several cars. The front triangular pane and the moving glass form one door opening in the test.
- [Australian 4.3](https://collectingcars.com/for-sale/2005-aston-martin-v8-vantage-2) supplies a separate 8459 × 5639 side, 7296 × 4864 rear and 6215 × 4143 front. Do not transplant its modified wheels. The 9193 px cabin is useful for seat and console shapes. The two PCARMARKET high views show the mirrored surfaces of another modified car, with no verified lens information. Their assumed 32 mm equivalent and front roll at the fit limit reduce confidence in any exact displacement.
- [Bramley silver](https://www.bramley.com/stock/2024-aston-martin-vantage/14694) and [Dubai grey](https://collectingcars.com/for-sale/2025-aston-martin-vantage) cover different lenses. The [yellow](https://media.astonmartin.com/aston-martin-vantage-cosmopolitan-yellow-spain-photography/) and [Ion Blue](https://media.astonmartin.com/aston-martin-vantage-ion-blue-spain-photography/) press cameras show how the shape reads in sunlight. Use the [manufacturer's component views](https://www.astonmartin.com/en/models/vantage-coupe) and silver press photographs for brake, strake, steering, engine and cabin detail. Launch equipment and paint may differ from the later green configuration.
- [Repeat check](VantageRepeats.json) compared 58,446 pairs across 306 earlier and 154 current Vantage candidates. One byte match, 31 likely repeats and 46 similar projections. Only two flagged pairs appear within the 28 photo set. Both share scenery but show opposite ends of the UK car. They are genuinely different angles. Never treat all 460 records as independent cameras. The searchable register now holds 2327 candidates for the 17-car roster, including related models and excluded frames.

## What the windows reveal

The table reports intersection over union of visible areas. Each percentage is the mean of seven side cameras kept out of the window fit. The comparison cameras use body outlines and hubs, so the outer shape numbers describe alignment under a fitted pose. They do not measure absolute vehicle accuracy. The held side cameras are b, e, h, i, j, k and l. Camera selection is fixed between builds.

| Area | 4.3 04 | 4.3 05 | 4.3 test | Current 04 | Current 05 | Current test |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Body | 92.5% | 94.0% | unchanged | 92.2% | 93.5% | unchanged |
| Whole side glass | 73.5% | 64.3% | 70.8% | 73.4% | 74.2% | 79.2% |
| Door | — | 66.5% | 71.0% | — | 76.6% | 82.2% |
| Quarter | — | 18.4% | 58.4% | — | 50.4% | 61.2% |

A simpler single transformation reaches 69.5% and 77.2%. The split proposal uses three displacement stations shared by the two panes. It improves five of seven views for each car. It hurts the 4.3 on the opposite rear and low front, and the current car on the other right front and Ion Blue poses. The remaining weakness of the early quarter is most pronounced in the elevated front. Several traces use an estimated boundary where a mirror covers the seal.

[Early projection](VantageGlass-12.json) · [Current projection](VantageGlass-13.json)

## Camera checks

Each of the 20 side cameras also has a second solution. With fixed focal length, the observed hub rays and measured centre separation determine depth, roll and translation for a trial yaw and elevation. Optimisation then uses the perimeter. Exact alignment of the two wheel centres changes the mean 05 glass readings from 64.3% to 60.9% and from 74.2% to 73.1%. On the Australian side the readings are 54.3% and 53.3%. The early opening error survives the alternate camera. Metadata cannot establish that a source crop retained its horizontal field. The Sony frame uses a 9504 px starting width as an assumption. No measurements in this study justify millimetre precision.

The comparison renderer now adapts its near clipping plane to the camera distance. With the old setting a total of 573735 vertex instances in 10 of 32 close camera cases would have been cut off. The other 22 had no clipping. Zero vertices fail the new check. The per-view table covers all 28 primary comparison cameras as well as the side solutions.

## Independent light and screen marks

The front and rear cameras exclude the glass, lamp and outlet boxes when fitting. Each has two extra trials at ±5% focal length. The camera heights remain estimates. Units below are pixels in the 800 px frame.

- 4.3 rear glass reaches 80.4% and 80.5% on separate cars. The tail lamps sit about 7–12 px too high through the lens trials. The front cover height error changes sign, as does the tailpipe error. Retest grille and bonnet before changing the projectors.
- Current rear glass reaches 38.7% on the wide view and 63.3% farther away. Its outer edges are about 36–46 px too wide per side. The top edge sits 16–20 px low. Both lower reflectors sit about 13 px too far inboard. The tail arc and the four outlets have large changes of sign between the two cameras. A broad vertical translation would worsen one view.
- The clear or smoked cover and the light-producing area differ, particularly between 04 and 05. The auxiliary box checks use the rolled edges of the 05 outlet components and the separate 05 reflectors. A missing measurement does not imply zero error.

## Reproduction

Run `python tests/vantage.py` from apex with NumPy and SciPy. This checks the recorded evidence without a photo download. The 28 poses are in `road/vt[a-n].json`, with matching lens files. See `road/newview.py`, `road/axle_lens.py`, `road/vantage_cameras.py`, `road/glass_study.py` with `--vantage`, `road/aston_windows.py` with `--vantage`, `road/vantage_lamps.py` and `road/vantage_diagram.py`. Rebuilding the measurements needs both stages of the GLBs. The two review images on Drive include the actual photos for comparison. Public sheets show the mesh renders and traced measurements. No photo redistribution or model licence is granted by a link.
