# Red Hot · Holden Commodore VF II SS V Redline Sportwagon

1 January 2027 · Workshop D for the sixth checkpoint

[28 comparisons](../media/updates/2027-01-01-0016-16.jpg) · [Master GLB](../road/revision06/16-master.glb) · [Race GLB](../road/revision06/16-race.glb) · [Measurements](VFContours.json) · [Body checks](VFMesh.json)

This is an independent estate body built from the MY16 wagon dimensions and photographic evidence. The cabin has a right-hand wheel. The requested Red Hot finish is an estimate under studio lights. The master has 832,574 triangles and a 4096² hand-authored material sheet. The race cut has 645,220 triangles and a 2048² derivative. The model is in development. The live game still has 15 cars.

![High front three-quarter from the master](../media/road/06/VF-orb315p34.jpg)

## Walk around the master

These 2,160 × 1,296 images use the actual 3D master. The camera orbits at a common elevation, then looks down at the roof. Open individual frames for detail.

| Front | Front right | Right front |
| --- | --- | --- |
| [0°](../media/road/06/VF-orb0.jpg) | [30°](../media/road/06/VF-orb30.jpg) | [60°](../media/road/06/VF-orb60.jpg) |
| [90° · Right](../media/road/06/VF-orb90.jpg) | [120°](../media/road/06/VF-orb120.jpg) | [150°](../media/road/06/VF-orb150.jpg) |
| [180° · Rear](../media/road/06/VF-orb180.jpg) | [210°](../media/road/06/VF-orb210.jpg) | [240°](../media/road/06/VF-orb240.jpg) |
| [270° · Left](../media/road/06/VF-orb270.jpg) | [300°](../media/road/06/VF-orb300.jpg) | [330°](../media/road/06/VF-orb330.jpg) |
| [Roof](../media/road/06/VF-orb90p90.jpg) | [High rear](../media/road/06/VF-orb135p37.jpg) | [High front](../media/road/06/VF-orb315p34.jpg) |

## Which evidence applies

Use [ReferenceLibrary](ReferenceLibrary.json) together with [RoadReference06](RoadReference06.json). The two stock [CarsGuide images](https://www.carsguide.com.au/car-reviews/2016-holden-commodore-ss-v-redline-sportwagon-review-road-test-39993) are the principal wagon references. The originals are 1,490 × 841. The eight files re-read at original size for detail review match the indexed hashes. No car photograph was turned into a texture. The plate is fictional.

The [modified wagon](https://www.streetmachine.com.au/events/drag-challenge/11-second-holden-vf-commodore-ssv-redline-sportwagon-wins-the-k-n-dial-your-own-class-at-drag-challenge-2018) supports the side-window profile and common panels. It has different tyres, trim, suspension and mechanical parts. Other VF II wagon images cover shared surfaces. Redline sedans support the front lamps, wheels, brake hardware, grille, vents and most forward fittings. They cannot define the rear body of this car. The two stock photos are insufficient to determine a complete surface.

Nine more candidates were reviewed. Five distinct related views passed. The 1,198-pixel picture fell below the cutoff. Three larger files reproduced views already available. The normalized grayscale correlations at 500 × 250 were 0.9980 for VFbody-087 and vfad2-006, 0.9992 for VFbody-089 and vfad2-007, and 0.9983 for vfsv-077 and vfad2-008. The catalog records the decisions even where hashes differ.

## What changed in the workshop

| Version | Glass · 36 outlines | Lamps · 10 | Body · 2 | Change |
| --- | ---: | ---: | ---: | --- |
| A | 9.011 | 6.707 | 15.526 | First wagon with projectors, 8 cut panes, individual rolling assemblies, strips and liftgate |
| B | 6.700 | 4.676 | 14.956 | Rear pillars moved aft. Smaller backlight. Refit the front and rear lamps and bonnet seam |
| C | 6.621 | 4.394 | 14.820 | Projector shield, corner fluting, turn light, reflectors, tail guides, V and flag, raised spoke edges |
| D race | 7.278 | 4.892 | 15.806 | Recessed handles, restored wing width, revised lamp gasket, rear undertray and outlets |
| D master | 7.278 | 4.892 | 15.804 | Finer tessellation, larger artwork and additional grille, wheel and brake detail |

These are **mean distances in image pixels**. [Ten camera estimates](VFCameras.json) remain fixed. Each trace is compared to the projected glTF triangles with 512 samples along each contour in each direction. Distances use the nearest boundary. The grids are 800, 900 or 1,000 pixels wide. The means support comparisons of revisions using exactly these traces. They do not express physical error. The photos informed both geometry and camera estimates. They are not a blind test. View 19 reaches the assumed distance and pitch bounds, so the side projection needs independent confirmation. Head-on registration gives very low weight to the partially obscured tyres. The two silhouette traces include stylised closures at the wheel arches and ambiguity over the lower edges.

On D, 25 of 36 window outlines and 7 of 10 lamp outlines improved against A. Both body contours were worse. The mean increased by 0.280 px. All regressions are retained by view in the measurement file. The right rear lamp on the production car moved from 8.362 to 2.131 px. The rightmost rear glass, the height of the roof, the forward corner and aperture seals still differ across several oblique views.

![Rear, production-based layout](../media/road/06/VF-orb150.jpg)

Version C scores better on several outlines. Its projecting grips forced a 30.1 mm lateral correction on each side, leaving the rear tyre 16.85 mm beyond the painted wing in the vertical section through the axle. D stamps recesses behind the handles, leaving 2.2 mm per side to correct. The top of the arch now extends 29.55 mm beyond the front tyre and 13.06 mm beyond the rear. Both are straight-ahead static values sampled within 20 mm longitudinally of the axle at heights of 684 to 810 mm. Inspect full jounce, rebound, squat and steering lock separately.

## Export checks and limitations

- Both variants validate with zero glTF errors and warnings. Sampled analytic seams and symmetry match to the recorded precision. Each shell reaches the nominal 4,937 × 1,898 × 1,474 mm and wheelbase of 2,915 mm. The 879 mm front overhang is estimated. Aerial and mirrors are separate parts. Overall height includes the aerial. No roof rails are inferred on this car.
- Both versions carry staggered 245/40 R19 and 275/35 R19 tyres on 1,593 and 1,590 mm tracks. The initial 355 and 360 mm disc diameters, widths, offsets and body clearances require confirmation. A full revolution of the exported castings leaves 6.999 mm to the fixed calipers. The minimum rigid disc clearance is 0.819 mm on the finer version. No unpaired tyre edges were detected outside the beads. Six raised marks supply 592 measured vertices per export. Maximum seating error is 0.0002 mm in the files.
- Finish the door and tail corner shapes, optical materials, cabin controls, mesh cuts, the LS3, bonnet and engine-bay inspection. Confirm transmission, running mass, brake geometry and axle split. Then validate the actual packed car at night and on circuit including sound, handling, steering and long-run behaviour. See [estate engineering](EstateEngineering.md). The lamp and exhaust locations are ready for integration.

From the apex folder, use the compiled native libraries described in the vehicle tools, then run the following. Regenerating the camera file is unnecessary unless reviewing the registration.

```sh
node road/estate_art.cjs 16
THREADS=3 python road/estate_vf.py --out road/revision06/16-race.glb
THREADS=3 python road/estate_vf.py --master --out road/revision06/16-master.glb
node tests/check.cjs road/revision06/16-{race,master}.glb
python tests/estate_mesh.py --vf
python tests/vf_traces.py
```
