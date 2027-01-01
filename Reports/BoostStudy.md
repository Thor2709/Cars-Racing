# Boost · rear hardware and light study

31 December 2026 · 06 development model. The playable version remains checkpoint 05.

[48 paired views](../media/film/06/boost/) · [Whole-car review](../media/updates/2026-12-31-1916-00.jpg) · [High-detail GLB](../cars/revision06/Boost.glb) · [Race GLB](../cars/revision06/0.glb)

## Evidence

The base geometry was supplied through Drive. The GLBs retain the source credits. All reference images come from the fixed [library](ReferenceLibrary.json) and [shot log](../refs/film-checks.psv). The owner’s comparison has the reference between each pair. The public gallery contains the model renders.

Image | Why this one | Limits
---|---|---
Film 2272 | Bottle sleeves, rolled ends, stencil centres and the wing’s top edge | Portions of the end circles disappear behind the wing. Camera distance reached the 4 m lower limit.
Film 2274 | Two bright stripes, end plate, lamps and registration | The fast pass obscures the far bank and casts strong coloured light across the plate.
Film 2277 | Low bumper, diffuser, two jet mouths and illuminated recess | Several lamp rims leave the frame. Flames occupy most of the right outlet.
Group 022 | Full car from the front with the old and new wing | Expression differs from the neutral model. The group limits the silhouette check.

The film frames are 1,920 × 800. [Observations](../cars/boost06.json) use native pixels. The [saved cameras](../cars/boost06-camera.json) fit the plate corners with weak pose constraints for the two rear angles. The sleeve view uses the visible ends and successive arcs. The full car reuses the earlier [registration](FilmAngles.json). The lamps, labels and wing edges were excluded from camera calibration. They were used to shape the test model, so they measure the design fit. None of the comparisons proves real dimensions in millimetres.

## Changes from 05

- Each of the three pressure bottles has a new woven sleeve and wound edge. Two helical bands, tracer threads, roughness and reflected highlights vary separately. A new N₂O splash wraps around the curved surface. Both small cylinders keep mirrored placements.
- Both foil profiles were raised and the upper chord was extended. Each trailing edge now carries alternating red and blue cells. The taller tip plates have an illuminated rear return. The two glowing stripes in the reference were interpreted as the two trailing edges. Their exact depth is uncertain.
- New amber cartridges sit in the rear recess. The three rings have staggered lenses, formed caps and a dark mounting band. The bar has three rows and rounded ends. The registration has narrower letters, a four-stud holder, a black shield, a purple perimeter and a rear-light feed through its printed texture. The game switches the plate and the stop circuit independently.
- The first trial flared the bottom corners of the surround and left high carbon arches above the outlets. The final test keeps the corners inside the flat area. Blue ceramic fairings, a lower apron and a thin curved carbon bridge wrap the jet nozzles. Both outlets keep the existing game flame shader. The flame views verify location and visibility, not simulated combustion.
- The first complete export had a dark plate, excess wing occlusion and mean rear lamp offsets of 7.49 and 6.46 pixels. A second pass adjusted the socket positions, both wing profiles, lamp intensity, edge cell spacing and the registration.

## Fixed-view results

Mean distance in original image pixels. Wing rows use vertical offsets at six columns. Other rows use Euclidean distance.

Observation | 05 | 06 test
---|---:|---:
2277 · low view, three ring centres and bar | 21.07 | 2.54
2274 · higher view, same marks | 18.71 | 4.75
2272 · three graphic centres | 39.99 | 12.59
2274 · upper edge | 122.39 | 35.69
2274 · lower edge | 61.85 | 9.95

[Measurements](BoostMeasurement.json) include the residuals. Perturbing each plate corner by up to 2 pixels and refitting 64 times per view still favoured the revision in every trial. The closest two graphics are 3.25 and 2.49 pixels from their picks. The far label is still 32.02 pixels out. The upper edge sits low. The wing tip shape, pylon connections, lighting spread, front lip, expression and wheels need another inspection with the driving camera.

## Export and lighting tests

File | Triangles | Bytes | Main texture | Sleeve
---|---:|---:|---:|---:
Boost.glb | 437,356 | 38,806,048 | 4,096² | 2,048²
0.glb | 219,627 | 10,575,372 | 1,024² | 768²

Both exports passed glTF validation without errors or warnings. The [raw asset checks](BoostChecks.json) record SHA-256, bounding dimensions including the wing, texture assignments, mirrored jet positions and nozzle directions. The test reads normals, index bounds, expression channels, light counts, trim textures and registration materials from the GLB itself.

The neutral studio checks the mesh. Night views run the actual Three.js rig, local lighting, exposure and post-processing in a controlled inspection scene. In the projected centre of the plate, the median encoded luma rose from 38.19 in 05 to 163.87 in the candidate. With lights off it fell to 23.02. The 10th to 90th percentile spread rose from 35.78 to 139.53 with lights on. These JPEG measurements show readable contrast under one exposure, not a photometric calibration. A bright pink reflection on the lower wing needs investigation. Neither race distance nor frame time on a user’s device is verified by these stills.

### Race model

[Four views](../media/film/06/boost/race/) compare both detail levels using the same lens. The first race version replaced each moulded amber cap with a flat hexagon. The [straight](../media/film/06/boost/race/discs-bars.jpg) and [oblique](../media/film/06/boost/race/discs-wing.jpg) images show how much light disappeared. The final low-detail version has a shallow seven-sided cap. Relative to that first race version this adds 6,864 triangles and 185,352 bytes before delivery compression.

View | Master amber pixels | First race | Revised race
---|---:|---:|---:
Straight | 3,539 | 2,549 | 3,263
Oblique | 2,034 | 1,089 | 1,865

The same rectangular masks on each frame count pixels with red above 180, green above 64, red minus blue greater than 80 and green minus blue greater than 22. The results describe colour area through the game camera, not optical power. See the [exact rectangles, medians and frame differences](TunerDetail.json).

## Repeat

The saved projection test requires no film imagery. Source assets and the normal project build dependencies are needed to rebuild the models. Use an isolated directory to protect the 05 baseline.

```sh
cd apex
python tests/boost.py --repeat
cd cars
python src/boost_measure.py --save
python src/boost_check.py
export APEX_CANDIDATE_DIR=../dev/film06/builds/boost2
RAYS=76 THREADS=3 python src/pack.py 4096 0
RAYS=36 THREADS=3 python src/pack.py 1024 0
HI=1 PX=1410 python src/boost_render.py boost2
unset APEX_CANDIDATE_DIR
HI=1 PX=1390 python src/boost_render.py live
cd ..
node tests/check.cjs dev/film06/builds/boost2/Boost.glb dev/film06/builds/boost2/0.glb
FX=1 PX=780 node tests/film-stage.cjs boost 0 live,boost2 "wing lamps plate tanks bars vent:jet blade low:jet press wide regular:brake plate:off"
# The final race pass was recorded under a separate tag.
mkdir -p dev/film06/builds/boost3
cp dev/film06/builds/boost2/0.glb dev/film06/builds/boost3/
FAST=1 FX=1 PX=780 node tests/film-stage.cjs boost 0 boost3 "bars wing vent:jet wide"
python tests/boost.py --repeat --screens
python tools/film_record.py boost
```
