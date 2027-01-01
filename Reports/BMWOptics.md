# BMW 730d xDrive M Sport · Glass, lamp bodies and switching

31 December 2026 · development comparison for 06. [05 remains playable](https://apex-run-zandvoort.givingsun2048.chatgpt.site). [View the matched renders](../media/updates/2026-12-31-2316-14.jpg). The private owner sheet places source photographs between the two model renders.

## Why the lower light and tail changed

The [earlier investigation](BMWStudy.md) identified three repeated errors. It registered cameras on body outlines and wheel centres and marked the lamp edges separately. I kept the 21 viewpoints and their alternatives fixed through three subsequent builds. Every end view uses both visible lamps at 800 px frame width. The entries below average the absolute width errors of the two boxes before averaging the three photographs for that end.

| Race mesh | Lower clear lens | Rear lamp | Reflector |
|---|---:|---:|---:|
| 05 | 13.83 px | 22.16 px | 6.05 px |
| First wider lamp | 2.94 px | 12.65 px | 1.18 px |
| Less wrap, revised leads | 2.04 px | 4.95 px | 0.86 px |
| Current candidate | 1.81 px | 1.28 px | 0.92 px |

The first rear cut went too far around the wing. Two more cuts kept the inner point by the plate, moved the outer edge and refined the inside of the assembly. The split follows the boot lid. The lower guide now turns upwards to meet the upper one. Separate brake cells, position guides and a reversing strip can switch independently. The lower front lens has three fluted bowls and a dark seal. The projector shades and the bent inboard running light changed without moving the main headlamp opening.

All 27 camera variations per part improved in width over 05, on each version of the car. These alternatives share the photos that informed the shape. They are a sensitivity check. Width alone masks remaining problems. On the race car, mean absolute errors for the four edges of the front lower lamps fell only from 12.99 to 11.94 px. Rear lens height error grew from 3.39 to 4.13 px and the last reflector was 0.06 px worse in width than the preceding one. Camera height, road slope and trim differ. The main lights still need internal detail, transmission and glare work. The bumper divider and exhaust trim need a smoother transition into the paint. Revisit the split and outer height against the next approved rear views.

## Windows and measurements

Both meshes use the eight physical panes in the [glass study](BMWStudy.md). Mean profile overlap is 83.9% compared with 77.6% before. Rear screen overlap rose from 73.3% to 88.3%. Side glass improved under 52 of 60 pose trials. BMK and BMO remain weaker. No global windscreen change was justified.

| Check | Race | Detailed |
|---|---:|---:|
| Triangles | 641,262 | 871,182 |
| Paired glazing edges | 2,530 | 3,012 |
| Roof rail segments | 762 | 940 |
| Joined shell boundaries | 6 | 6 |
| Exposed interior pixels in 34 opaque glass views | 0 | 0 |

Both exports match their design values for the 5,098 mm length, 1,902 mm width, 1,478 mm height, 3,070 mm wheelbase, 890 mm front overhang and the 1,621 and 1,622 mm tracks. This verifies the authored dimensions. Small local bodywork remains unsurveyed.

The lighting harness passed 196 BMW states and 1,372 across the current road cars. Seven switched BMW materials kept their full faces through both distance changes. The studio shots use the game's Three.js loader, lights, film response and bloom on the packed race files. Twenty captures included both complete cars, high beam, the low beam control, fog, braking, reversing, unlit lenses and the position lamps. The geometry and the render checks do not establish calibrated luminance, beam spread or long-distance driving quality.

## Repeat the checks

The [numerical record](BMWOptics.json) includes all marked views, coverage scores, camera indices and the geometry hashes. From the project folder, run `python tests/optics06.py --meshes`. This compares the two committed models with the stored observations without downloading pictures. Use `python tests/bmw.py` for the earlier study. Rebuild with the normal road-car dependencies and visibility library from the road directory.

```sh
RAYS=30 THREADS=2 python -c 'import bmw06; bmw06.build("raceE",1,True)'
RAYS=64 THREADS=2 python -c 'import bmw06; bmw06.build("masterE",2,True)'
python bmw_lens_fixture.py
cd ..
python tests/stage06.py
node tests/lamps.cjs ../dev/game06/models dev/bmw06/lighting.json
node tests/light-distance.cjs ../dev/game06/models dev/bmw06
FAST=1 FX=1 PX=1190 node tests/film-stage.cjs g11 14 live,next 'front:fog aft:brake fog:dipped fog:fog head:on head:day cluster:off cluster:on cluster:brake cluster:reverse'
```

Use the pre-promotion 05 race pack for the older frames. [Master candidate](../road/revision06/14-master.glb) · [Race candidate](../road/revision06/14-race.glb) · [Original glass iteration](../road/revision06/14.glb).
