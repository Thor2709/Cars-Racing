# Current Aston Martin Vantage · 4.0 V8

1 January 2027 · Workshop 06 · slot 13 · green production coupe

[80 views](../media/updates/2027-01-01-0416-13.jpg) · [Master GLB](../road/revision06/13-master.glb) · [Race GLB](../road/revision06/13-race.glb) · [Geometry](../road/am6.py) · [Camera measurements](AM6Cameras.json) · [Study data](AM6Study.json)

## What changed

The frontal photos show a narrow swept light wrapping around the top of the wing. The old panel joint ended at the wheelhouse, so the outboard end of the lamp was too far forward when viewed from the side. I carried the joint back over the bonnet, adjusted the curvature of the wing and cut a longer recess for the three upper cells, white blade and pair of dark projectors. The first trial exposed the tyre liners through the new bonnet. Subdividing the bridge in each tub and limiting its height under the local skin fixed those visible patches.

The face has five thin bright vanes, vertical supports behind them and a lower radar unit. I moved the parking sensors and camera, added a dark radiator screen and built up the wing openings with three vanes each. A folded lower return reduces the light reflecting back from under the grille. The new black sill and the leading fender strake follow the side views. I used the Dubai coupe for the two-tone five-pair wheel design and kept the green paint and a UK-style rear display plate. The Dubai front plate obscures part of the grille and is omitted. The opaque black finish and rims seen on some other cars are options.

The windscreen starts lower, and the two rows of side and upper glass meet at revised pillar sections. The rear has a separate tailgate light, fine corner prisms, a brake strip, reversing lights, a raised name in individually drawn letters and a new wing badge. I cut both outlet screens and the four tailpipes and reshaped the diffuser. A low-detail trial of the rear badge failed its mounting check. Adding stations behind the emblem gave the race mesh the detail needed to support it. The artwork is a new 4,096 px square atlas. The lighter version uses a 2,048 px derivative.

## How I checked it

The combined earlier and new libraries supplied 115 eligible files. I selected 76 for the working set. For the numerical comparison I fitted 19 new poses with 462 manual observations. Of those, 416 are two-axis marks. The remaining 46 are roof and contact-height checks, so their horizontal position carries negligible weight. The median two-axis reprojection distance is 1.47 px. The 95th percentile is 5.74 px and the worst is 23.75 px. Tight views of the rear badge and exhaust include few identifiable landmarks. Their absolute scale and angle are less certain.

The camera solver shares 3D marks between views, uses focal length metadata as a prior, and accounts for the camera centre even when the car extends out of frame. The comparison holds cameras, crop rectangles and lighting fixed for both models. Eleven earlier poses, including two factory press angles, are retained for inspection. Fifty crops reuse those photographs. There are 30 source exposures in the 80 pairs.

The [curve fitting tool](../road/am6_fit.py) projects both sides into several photos and searches for smooth, symmetric light and duct perimeters. I checked all five intermediate meshes and then measured the production exports independently. The [evaluator](../road/am6_check.py) reads the rim of each real opening, lamp face or inlay from the binary. It compares the projected silhouette with hand traces using distances in both directions. It identifies both projectors by their physical positions, since assigning them by beam mode would swap the older comparison. Occlusion, reflection and exposure can hide parts of a contour. A change of 0.01 px or less counts as unchanged.

This is a fit to the study photographs. Some of the same photographs informed the design. These values measure agreement in projection and cannot certify dimensions to a millimetre. Shadows, paint, glazing, wheel motion, the interior, the engine and exhaust effects need their own tests.

## Export measurements

| File | Triangles | Bytes | Before, px | Current, px | Improved | Mean mask overlap |
|---|---:|---:|---:|---:|---:|---:|
| master | 941,816 | 29,393,608 | 11.8175 | 2.4074 | 133 / 134 | 0.3366 → 0.7059 |
| race | 699,790 | 20,791,468 | 11.8056 | 2.4099 | 133 / 134 | 0.3365 → 0.7056 |

| Measured part | Traces | Master before, px | Master after, px | Race before, px | Race after, px | Improved on master |
|---|---:|---:|---:|---:|---:|---:|
| Cover perimeter | 15 | 9.3972 | 2.3865 | 9.3983 | 2.3877 | 15 |
| Outboard module | 15 | 14.0912 | 2.1164 | 14.0912 | 2.1162 | 15 |
| Inboard module | 15 | 11.7705 | 2.2295 | 11.7705 | 2.2298 | 15 |
| Bonnet badge | 8 | 14.2643 | 1.1226 | 14.2671 | 1.1572 | 8 |
| Grille | 7 | 14.3513 | 2.4534 | 14.3527 | 2.4509 | 7 |
| Front air inlets | 15 | 16.2542 | 3.3259 | 16.2539 | 3.3259 | 15 |
| Windscreen | 2 | 12.52 | 2.907 | 12.52 | 2.9065 | 2 |
| Plate opening | 4 | 14.861 | 1.4303 | 14.8643 | 1.425 | 4 |
| Rear badge | 5 | 2.9106 | 1.6806 | 2.9844 | 1.6812 | 4 |
| Rear lettering | 5 | 18.7646 | 3.8928 | 18.3324 | 3.8908 | 5 |
| Quarter air exits | 9 | 16.4759 | 2.0253 | 16.4856 | 2.026 | 9 |
| Rear reflectors | 9 | 10.688 | 1.9389 | 10.688 | 1.9402 | 9 |
| Tail light cut | 8 | 8.4115 | 3.1954 | 8.4136 | 3.196 | 8 |
| Inner exhausts | 8 | 3.7781 | 1.3346 | 3.7746 | 1.3322 | 8 |
| Outer exhausts | 9 | 6.8249 | 3.8043 | 6.8311 | 3.8141 | 9 |

All 45 front lighting tests improved on both meshes. The remaining regression is the wing badge in view D, from 0.807 to 1.711 px on the detailed mesh and 0.789 to 1.711 px on the race mesh. The other four wing-badge angles improve. The close-up of the outer exhaust in J and the name in N need further work even though each improved. The settings that lowered error at the centre of the rear vent in one trial distorted the pipe. The next trial corrected the most pronounced part of that change.

| Intermediate version | Main change | Improved | Mean, px |
|---|---|---:|---:|
| 1 | Extended joint, full optical assembly and new rear shape | 126 | 3.3951 |
| 2 | Wheel tub, machined wheel edges and badge materials | 127 | 2.9381 |
| 3 | Curves fitted to multiple photos and windscreen revision | 132 | 2.4425 |
| 4 | Recesses, dark screen below the radiator and side sill | 133 | 2.5296 |
| 5 | Revised outlet slope, badge and screen | 133 | 2.4113 |

On both final exports, the static dimension check reproduces the seven nominal inputs within the output precision of the test. The narrowest wheel-to-caliper gap in the static test is 21.029 mm. Window boundaries and roof seams have no unmatched edges in the test. The maximum difference between specified and measured badge mounting depth is 0.0002 mm. These are internal measurements of the generated geometry. They do not establish the construction tolerances on an actual car.

The glTF validator returned zero errors and zero warnings on both models. Each model passed 196 lighting combinations, including dipped beam, main beam, daylight elements, tail lights, braking and reverse. Each exports four nozzle positions. There is more work to do on the exhaust simulation, engine, sound, suspension travel and road tests.

## Reproduce the checks

From the prepared authoring environment under `apex`, run the commands below. The saved camera and study files can be replayed using just the game geometry and the tools in the repository. The private comparison additionally needs the reference pictures. A new build requires the shared road tools, Rust contact and raster libraries and art dependencies described in the project documentation.

```sh
python tests/am6.py --recompute
python tools/am6-review.py --renders
node tools/interval.cjs dev/reports/2027-01-01-0416-13.json
```

For the vehicle, regenerate the artwork and two exports with the following commands.

```sh
(cd road && APEX_COACHWORK=6 node insignia.cjs 13)
THREADS=3 RAYS=30 python road/am6.py road/revision06/13-race.glb 1
THREADS=3 RAYS=64 python road/am6.py road/revision06/13-master.glb 2
node tests/check.cjs road/revision06/13-race.glb road/revision06/13-master.glb
python tests/porsche_lights.py 13
```

## Sources and cameras

[Earlier reference library](ReferenceLibrary.json) and [additions](RoadReference06.json) give file hashes, usage notes and exclusions. Collecting Cars Dubai supplies the 19 measured views. Bramley and Aston Martin press supply the older controls. Each link below is an external photo, subject to the source's terms. No press or seller photograph is embedded in the game. Nominal sizes are from the [production data](../build/production.json).

| Pose | Original file | Size | Observations | Azimuth | Elevation |
|---|---|---:|---:|---:|---:|
| G | [dubai25-001.jpg](https://images.collectingcars.com/083710/SS1-5604.jpg) | 2000 × 1333 | 30 | -0.5° | 4.4° |
| H | [dubai25-009.jpg](https://images.collectingcars.com/083710/SS1-5609.jpg) | 2000 × 1333 | 30 | -0.7° | 2.4° |
| R | [dubai25-005.jpg](https://images.collectingcars.com/083710/SS1-5749.jpg) | 2000 × 1333 | 40 | 179.5° | 5.3° |
| W | [dubai25-042.jpg](https://images.collectingcars.com/083710/SS1-5753.jpg) | 2000 × 1333 | 40 | 179.5° | 1.9° |
| A | [dubai25-002.jpg](https://images.collectingcars.com/083710/SS1-5610.jpg) | 2000 × 1333 | 31 | -19.4° | 4.5° |
| B | [dubai25-008.jpg](https://images.collectingcars.com/083710/SS1-5620.jpg) | 2000 × 1333 | 31 | 22.0° | 1.8° |
| P | [dubai25-010.jpg](https://images.collectingcars.com/083710/SS1-5614.jpg) | 2000 × 1333 | 31 | -19.7° | 1.5° |
| Q | [dubai25-017.jpg](https://images.collectingcars.com/083710/SS1-5615.jpg) | 2000 × 1333 | 31 | 22.8° | 4.5° |
| S | [dubai25-003.jpg](https://images.collectingcars.com/083710/SS1-5662.jpg) | 2000 × 1333 | 9 | -89.3° | 1.4° |
| T | [dubai25-007.jpg](https://images.collectingcars.com/083710/SS1-5712.jpg) | 2000 × 1333 | 10 | 88.7° | 5.0° |
| D | [dubai25-004.jpg](https://images.collectingcars.com/083710/SS1-5764.jpg) | 2000 × 1333 | 37 | -159.0° | 1.2° |
| C | [dubai25-006.jpg](https://images.collectingcars.com/083710/SS1-5754.jpg) | 2000 × 1333 | 38 | 157.8° | 4.8° |
| K | [dubai25-051.jpg](https://images.collectingcars.com/083710/SS1-5625.jpg) | 2000 × 1333 | 26 | -21.3° | 3.9° |
| L | [dubai25-060.jpg](https://images.collectingcars.com/083710/SS1-5638.jpg) | 2000 × 1333 | 16 | 45.8° | 11.2° |
| M | [dubai25-115.jpg](https://images.collectingcars.com/083710/SS1-5728.jpg) | 2000 × 1333 | 7 | 92.2° | 2.4° |
| U | [dubai25-035.jpg](https://images.collectingcars.com/083710/SS1-5722.jpg) | 2000 × 1333 | 19 | 58.9° | 1.6° |
| V | [dubai25-012.jpg](https://images.collectingcars.com/083710/SS1-5672.jpg) | 2000 × 1333 | 20 | -122.2° | 1.3° |
| N | [dubai25-102.jpg](https://images.collectingcars.com/083710/SS1-5789.jpg) | 2000 × 1333 | 8 | 135.2° | 5.1° |
| J | [dubai25-091.jpg](https://images.collectingcars.com/083710/SS1-5772.jpg) | 2000 × 1333 | 8 | 141.8° | 5.1° |
| vta | [bm24-013.jpg](https://www.bramley.com/blobs/stock/14694/images/551db922-6ce6-4afc-8439-9c16e62603ba/untitled-22-of-25.jpg) | 2737 × 1826 | carried over | 88.7° | 3.9° |
| vtb | [bm24-010.jpg](https://www.bramley.com/blobs/stock/14694/images/a40e9f63-111f-4394-af19-40ee5b01d1ce/untitled-17-of-25.jpg) | 2737 × 1826 | carried over | -81.0° | 3.2° |
| vtc | [bm24-003.jpg](https://www.bramley.com/blobs/stock/14694/images/7d0e4708-cece-4285-8978-bee518a1709f/untitled-12-of-25.jpg) | 2737 × 1826 | carried over | 53.9° | 2.5° |
| vtd | [bm24-008.jpg](https://www.bramley.com/blobs/stock/14694/images/a3e829e0-8b49-494c-90e3-7c70a0b5dc0e/untitled-15-of-25.jpg) | 2737 × 1826 | carried over | 129.6° | 2.7° |
| vte | [bm24-011.jpg](https://www.bramley.com/blobs/stock/14694/images/822d5f61-e0fd-4420-8280-cab13fb7f39b/untitled-20-of-25.jpg) | 2737 × 1826 | carried over | 41.1° | 2.7° |
| vtf | [bm24-004.jpg](https://www.bramley.com/blobs/stock/14694/images/e4d8a367-f5a8-4f7f-bf7e-d924393316c9/untitled-14-of-25.jpg) | 2737 × 1826 | carried over | -0.0° | 8.9° |
| vtg | [bm24-007.jpg](https://www.bramley.com/blobs/stock/14694/images/e3a85436-5549-4747-91b9-cdeb64c67e6c/untitled-19-of-25.jpg) | 2737 × 1826 | carried over | 180.0° | 5.2° |
| vth | [bm24-005.jpg](https://www.bramley.com/blobs/stock/14694/images/74259f34-0665-44c9-9543-8eefa9641c80/untitled-16-of-25.jpg) | 2737 × 1826 | carried over | -56.1° | 2.1° |
| vti | [avpress3-009.jpg](https://media.astonmartin.com/wp-content/uploads/2024/10/f15adcdff6f0410c52a5871fc92b5ffd.jpg) | 8256 × 5504 | carried over | -35.4° | -3.3° |
| vtj | [bm24-012.jpg](https://www.bramley.com/blobs/stock/14694/images/c8639cc8-e150-4cb6-a183-4905647360cf/untitled-25-of-25.jpg) | 2737 × 1826 | carried over | 130.0° | 19.0° |
| vtk | [avpress2-009.jpg](https://media.astonmartin.com/wp-content/uploads/2024/10/5419d7d2236eb549680d648d43cd1330.jpg) | 8256 × 5504 | carried over | -33.1° | -0.2° |
