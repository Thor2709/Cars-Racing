# Apex Run 13 A · Workshop report

**Zandvoort · 2 January 2027 · Road-car shapes, rendering and delivery**

[Play offline](https://codeload.github.com/Thor2709/Cars-Racing/zip/refs/tags/13a-offline) · [4K garage models](https://codeload.github.com/Thor2709/Cars-Racing/zip/refs/tags/13a-masters) · [Website bundle](https://codeload.github.com/Thor2709/Cars-Racing/zip/refs/tags/13a-site) · [All packages](https://codeload.github.com/Thor2709/Cars-Racing/zip/refs/heads/downloads-13a)

## What changed

Nine real road cars went through a detailed review. Eight received new full geometry relative to 12 A. The 944 had already received its main correction before the grouped review. Seven others changed during the grouped correction pass. The 930 retained its existing body because the available photograph depicts a different trim. All 17 driving models then received selective polygon reduction, including the eight original racers. The high-detail garage models remain separate.

| Measure | Starting point | Delivered result |
|---|---:|---:|
| Near driving meshes, sum across 17 cars | 7,129,020 triangles | 3,975,166 triangles |
| Nine road cars alone | 5,539,345 triangles | 2,659,015 triangles |
| High preset, first measured frame | 1,705 draws | 688 draws |
| High preset, submitted geometry | 2,702,118 triangles | 1,673,873 triangles |
| Low preset, first measured frame | 1,131 draws | 494 draws |
| Low preset, submitted geometry | 949,111 triangles | 970,748 triangles |

The game retains its 17-car selection, track, existing driving simulation and local audio. The reduction in the sum of stored near geometry is **44.2%**. The High test used **59.6% fewer draws** and **38.1% fewer submitted triangles**. Low used **56.3% fewer draws** with **2.3% more triangles**. Those counter readings do not predict frame rate on a laptop. The test used software rendering.

**Delivery status.** The offline pair and static website reproduced byte for byte on rebundling. The GitHub download packages were fetched and matched against the tested files. The separate private Sites deployment remains unconfirmed. [Publish 13 A](Publish13.md) identifies the exact web files and checks. The existing record of Sites version 13 refers to game **12 A**.

## How to use the evidence

- [Photo and mesh method](PhotoMesh.md) explains the two passes, independent camera checks, feature spacing, surface inspection and caching.
- [Review measurements](Review13.json) give the photograph and model identifiers, point counts, eligible residuals, camera coverage, guide counts, cell rejections, convergence and timing data.
- [Render measurements](Render13.json) give per-view errors, GLB fingerprints, diagnostic validation, shell reductions and workload by rendering pass. The silhouette numbers refer to reduction of the same vehicle.
- [Offline test](Offline13Check.json), [website startup](Startup13Check.json) and [SHA-256 manifest](Downloads13.json) establish which bytes were tested and which user flows completed.

There are three distinct comparisons. The first compares a photographed shape with a projected mesh. The second compares a proposed correction with a previous draft using the same evidence. The third compares a full mesh with a simplified version under the same inspection shader. A 0.05% silhouette difference in the third comparison says nothing about whether a tail lamp resembles the real one. The individual draft changes below use the car-specific controls recorded during the work. They do not represent one universal 12 A baseline.

## Nine cars at a glance

Each sheet links to six clean inspection views. The comparison links show the full and simplified driving models side by side. Start with these views, then inspect the contour evidence and code where something looks wrong.

| Car | Six views | Reduction | First place to inspect |
|---|---|---|---|
| DB5 | [Sheet 1](../media/updates/13/sheet-01.png) | [Slot 10](../media/updates/13/10.png) | Backlight to deck, painted pockets and plate |
| V8 Vantage 1977 | [Sheet 2](../media/updates/13/sheet-02.png) | [Slot 11](../media/updates/13/11.png) | Nose lead, roof fall and bumper roll |
| V8 Vantage 2005 | [Sheet 3](../media/updates/13/sheet-03.png) | [Slot 12](../media/updates/13/12.png) | Bonnet crown and lamp apertures |
| Vantage 2026 | [Sheet 4](../media/updates/13/sheet-04.png) | [Slot 13](../media/updates/13/13.png) | Projectors, guide and duct rims |
| BMW 730d xDrive | [Sheet 5](../media/updates/13/sheet-05.png) | [Slot 14](../media/updates/13/14.png) | Bright grille blades and sill |
| Volvo V70 R | [Sheet 6](../media/updates/13/sheet-06.png) | [Slot 15](../media/updates/13/15.png) | P2 pillar, cargo glass and optical clearances |
| Holden SS V Redline | [Sheet 7](../media/updates/13/sheet-07.png) | [Slot 16](../media/updates/13/16.png) | Mirror span, rear shoulder and sensor locations |
| Porsche 944 Turbo S | [Sheet 8](../media/updates/13/sheet-08.png) | [Slot 8](../media/updates/13/8.png) | Hatch edges, rear shoulders and pop-up lamps |
| Porsche 930 Turbo S | [Sheet 9](../media/updates/13/sheet-09.png) | [Slot 9](../media/updates/13/9.png) | Trim-specific chin, mirror and fog lamps |

## DB5 · A silhouette can hide an inverted surface

![DB5 in six views](../media/updates/13/sheet-01.png)

The problem was visible in the rear three-quarter photograph. The panel below the backlight has a raised centre that loses width as it meets the flatter rear deck. A tracing of the outside of the car, window, handle and plate could all look plausible while the middle of the surface curved inward. The revised surface in [db5_tail.py](../road/db5_tail.py) uses a continuous crown that fades into the deck. The extra curved strip is gone. The lid joint follows the surface intersection. The handle moved up 4 mm and the plate moved up 6 mm.

Across a 600 mm transverse chord at station 4,400 mm, the centre changed from **7.70 mm below** the chord to **3.06 mm above**. All 13 tested sections from 3,750 through 4,420 mm ended positive. The worst sampled normal step at the lower flank fell from 7.78° to 0.75°. Each rear light pocket now has an actual 7.5 mm recess with body paint on the wall and floor, a narrower carrier and red, amber and clear lenses from top to bottom.

On the newer hand guides, the mean joint distance fell from 1.95 to 0.88 native px in view 21 and 5.99 to 4.27 in view 25. The older view 21 definition got worse, 2.90 to 3.53 px. View 25 still has a 15.55 px mean on its left lid boundary. Keep both definitions with their original coordinates. Inspect the left edge again under a matching rear-quarter camera before changing the whole crown.

## Vantage models · Different defects on three generations

### 1977 V8 Vantage

The roof stayed too high near the rear glass and fell too abruptly into the trailing panel. The lower lip and lamps also appeared to lead the top of the nose. The revision changed the roof fall, buried the ends of the bolt-on lip, returned the lamps 9 mm with their wired sources and reconstructed the bumper rolls. Extra stations were concentrated around the changing surface. Retaining existing pressing stations protected the badge bevel.

On guide 02 at x = 1,331, the canopy moved from 9.5 px high to 2.5 px high. Two alternative focal lengths put it 3.5 px high. At x = 467, the scoop crest went from 5.2 px low to 1.2 low. The 95th percentile difference in normals along the upper front seam dropped from 15.2° to 3.3°. Preserve the distinction between the wing, the lower lip and the centre undertray when reading a side silhouette.

### 2005 V8 Vantage

A transverse dip in the bonnet was visible under a moving highlight. [vh43.py](../road/vh43.py) now uses a common spline for the principal crown while retaining the local vent channels. Across 240 mm chords at stations 320 to 970, the minimum centre height moved from −4.29 to +1.81 mm. The same envelope and wheel locations were retained.

The mean of 124 historic opening measurements improved from 5.21 to 3.54 px. The clear cover improved from 7.29 to 3.56, the beam from 6.83 to 2.70 and the drive lamp from 5.48 to 1.85 px. Those are historic image-coordinate checks. Keep the separate oblique photograph when judging door glass and the rear recess.

### 2026 Vantage

The uploaded front view showed the outer light shape, the internal projector arrangement and the side ducts. [am6.py](../road/am6.py) now fits both housings, three distinct cells above a tapered guide and the bright rims around the two switched projectors. The lamp median gaps on view 05 fell from 2.06 to 1.03 and 5.07 to 2.83 per 1,000 image pixels. The intake median stayed at 1.90.

The apparently worse windscreen median illustrates a selection effect. The draft had 100 eligible samples and the revised version had 137. The all-sample normalised median went from 4.60 to 7.41. Re-evaluating the common 100 in native pixels gave 5.20 to 5.15. Treat the new coverage separately and avoid pulling the entire windscreen toward a reflection.

## BMW and Volvo · Check depth inside every aperture

### BMW 730d xDrive

[dingolfing.py](../road/dingolfing.py) replaces overlapping bright and gloss faces with a rolled 6 mm bright nose and dark flanks on each kidney blade. The light guides now sit under the clear covers. The sill breather opens on the traced side of the bright return. These corrections removed 22,464 triangles from the unreduced driving mesh, taking it from 674,676 to 652,212 before the fleet reducer ran.

The two front lamp means moved from 6.07 and 5.87 px to 5.78 and 5.59. The oblique mean rose from 6.98 to 7.02. Inspect both projectors at low grazing angles before revising the clear lens again. The available 740d close-ups inform shared construction only. Preserve the 730d trim.

### Volvo V70 R AWD

The useful lesson from the original two-point A-pillar was the absence of independent interior observations. The revised guide follows both sides of the pillar with 12 outer and 11 inner marks. The 2008 wagon references are a later generation. In [estate_p2.py](../road/estate_p2.py) the P2 body, cargo glass and vertical light arrangement remain the controlling features. The later car is weak evidence for general glass treatment.

A section through the original headlamp showed intersecting reflectors and an indicator crowding the seal. The three corrected optical openings have 5.60 mm and 13.92 mm of separation on the working plane. The smallest housing clearance is 9.69 mm. Inspect the stop bar, fog bezels, passenger-side wiper, bumper strips and tailpipe bores from low angles as well as head on.

The archived rear strip centrelines in views 004 and 009 improved from 12.35 and 13.20 to 5.35 and 5.97 px. The old view 11 hatch glass result went the other way, from 4.85 to 6.67 px. Primary new evidence should be a square P2 rear view and a matching P2 side with uncropped roof, tyres and glass.

## Holden · Separating camera errors from panel errors

![Holden wagon in six views](../media/updates/13/sheet-07.png)

A square-looking front image can still have a significantly different viewing distance or crop from the in-game view. The front fit used a focal length of about **1,251 image pixels** and a range of about **5.90 m**. The rear needed its own solution, about **2,797 pixels** and **10.35 m**. These are effective fits, not EXIF readings.

With the front viewpoint and range refitted at each focal length, a 1,000 px lens projected the mirror caps 481.67 px apart. At 1,251 px they were 513.67 px apart. At 1,532 px they were about 540 px apart. The photograph measured 490.21 px. The span discrepancy can change sign. This is insufficient evidence to narrow the cabin, widen the roof or stretch the image. The modest cap and rear rim correction retained the validated cabin dimensions.

The inner rear sensors gave a more decisive test. Their centres were observed at x = 241 and 445 px. The old projections landed at 273.7 and 414.0. The revised centres landed at 240.9 and 446.9. The old span was short by 60.0, 63.7 and 66.3 px across three fitted cameras. Residuals after correction were +7.3, +2.1 and −1.6 px. That supports a physical change.

[estate_vf.py](../road/estate_vf.py) also revises the bonnet folds, extractors, projector and brow, lower garnish, side glazing, rear shoulder, wiper, hatch press, spoiler underside, sensor seats and four outlet liners. In the matched-camera correction, the body median fell from 11.80 to 8.41 per 1,000 image pixels and the lamps from 5.55 and 5.71 to 3.38 and 3.83. The upper grille median rose slightly from 5.16 to 5.26. Keep the pose fixed when revisiting that grille.

## Porsche · When to stop changing the body

### 944 Turbo S

The early corrections addressed the lower nose, wing roll, rear shoulders, hatch opening and hinge, roof seam, mirror shape, round filler door, stock lip, lamp chambers and tailpipe. The approved surface was retained in the grouped correction pass. The top view with raised lights and front photograph with closed lights need different assembly states. The red rear view is useful for wheel coverage, stance, bumper and outlet. A high-wing variant or a narrow-bodied 924 should never silently control a 944 quarter panel.

The lesson from the pinching was to inspect the transition under the paint. Follow the quarter shoulder toward the bumper independently of the rising sill. End a crease before the wheel tub unless its continuation is visible. Inspect tangents across the arch from two obliques. Outward curvature is a useful starting hypothesis. The owner withdrew the suggestion of a universally flatter upper arch. Preserve that correction in future work.

![944 before and after selective polygon reduction](../media/updates/13/8.png)

### 930 Turbo S

The available front-quarter photograph is a normal Turbo 3.3. The model follows the upright Limited Edition specification. Its chin, cooling apertures, fog lamps, plate position, ducts and wheels differ in documented ways. The [prior specification](Type930Front.md) and studio views supported keeping the body. The front image can pair a mirror sample with the pillar. Recheck that correspondence and the comparatively bright glass with a matched example before changing the windscreen. Its driving mesh still underwent the fleet reduction.

## Where polygon reduction worked

Compare the triangle counts at the same near level. The last column is the **largest view-specific silhouette difference** between original and reduced meshes. Each comparison uses the same projection and inspection renderer at 768 px width. The metric counts silhouette disagreement relative to combined occupied pixels. It cannot see a badge printed inside the silhouette.

| Slot | Car | Full | Reduced | Removed | Worst silhouette |
|---:|---|---:|---:|---:|---:|
| 0 | Boost | 219,627 | 195,637 | 10.9% | 0.0300% |
| 1 | DJ | 276,650 | 249,842 | 9.7% | 0.0313% |
| 2 | Wingo | 208,211 | 180,706 | 13.2% | 0.0214% |
| 3 | Snot Rod | 156,707 | 134,310 | 14.3% | 0.0605% |
| 4 | Lightning McQueen | 186,424 | 153,502 | 17.7% | 0.0257% |
| 5 | Sally | 182,838 | 141,792 | 22.4% | 0.0313% |
| 6 | Doc Hudson | 218,289 | 149,970 | 31.3% | 0.1142% |
| 7 | The King | 140,929 | 110,392 | 21.7% | 0.0217% |
| 8 | 944 Turbo S | 633,643 | 331,452 | 47.7% | 0.0655% |
| 9 | 930 Turbo S | 654,863 | 312,939 | 52.2% | 0.0728% |
| 10 | DB5 | 496,190 | 241,484 | 51.3% | 0.0670% |
| 11 | V8 Vantage ’77 | 519,122 | 243,639 | 53.1% | 0.0433% |
| 12 | V8 Vantage ’05 | 565,068 | 269,757 | 52.3% | 0.0650% |
| 13 | Vantage | 719,066 | 337,991 | 53.0% | 0.0697% |
| 14 | 730d xDrive | 652,212 | 309,501 | 52.5% | 0.0680% |
| 15 | V70 R | 626,870 | 295,437 | 52.9% | 0.0460% |
| 16 | SS V Redline | 672,311 | 316,815 | 52.9% | 0.0386% |

Across 103 views, including a separate raised-lamp 944 view, the mean silhouette difference was 0.0305%. The largest was 0.1142% in the slot 6 front view. The largest on a road car was 0.0728% for the 930 front. The more conservative original-racer reduction kept the animated assemblies and detail intact. View the full measurements in [Render13.json](Render13.json).

## How the reducer was chosen

The controlled comparison covered the **painted body shell** of each of nine road cars at two distance levels. Blender 5.3.1 ran through its Python module. The comparison used eight views at 640 px per car with triangle counts matched to within one face. Each number averages the view statistics over the nine cars. Lower is better for each column. The reference levels came from the established game pipeline.

| Shell method | Silhouette mismatch | Depth p95, mm | Normal p95, degrees | UV p95, px |
|---|---:|---:|---:|---:|
| Existing level 1 | 0.0857% | 1.429 | 1.611 | 0.340 |
| Blender level 1 | 0.0235% | 0.453 | 1.253 | 1.063 |
| Existing level 2 | 0.3834% | 4.995 | 5.346 | 1.065 |
| Blender level 2 | 0.1576% | 2.476 | 6.003 | 3.139 |

Blender preserved the outline and depth well. Its texture-coordinate deviation was about three times larger on these shells. At the farther level its normal error was also higher. The narrower shell comparison does not establish a winner on full cars, switchable lights or moving parts. Simplygon, InstaLOD and Houdini PolyReduce were not available to run in the build environment. No commercial reducer results are claimed. The three remain candidates for a licensed comparison.

The delivered process in [fleet.mjs](../lab/render13/fleet.mjs) uses meshoptimizer 1.3 for authoring. It preserves hard extrema and decal ranges, considers normals, UV and vertex colour, and allows a less aggressive target for optical parts. Targets start at 44% for eligible geometry and at least 62% for optics. Protected parts and error limits determine actual totals. Original full meshes and 4K inspection models remain available. Further distance levels are generated from the matching reduced meshes. The packer preserved chassis data and all 62 switched groups.

### Two faults a silhouette test missed

1. The 944 lettering lost its inlay ranges during compaction. Preserve the old ranges, lock the necessary vertices and remap their indices. The validation now checks that the badge geometry and ranges survived.
2. The DB5 plate showed gloss through the artwork. The fix retains the separate backing island at the tail and protects it at both distance transitions. Near detail increased from 231,201 to 241,484 triangles. The rear mean colour error fell from 5.27 to 1.69 intensity levels. Middle and far levels use 112,741 and 44,308 triangles. A small local cost avoided retaining the whole gloss surface.

| Earlier plate at three distances | Corrected plate at three distances |
|---|---|
| ![Before](../media/updates/13/db5-plate-before.png) | ![After](../media/updates/13/db5-plate-fixed.png) |

## Renderer and engine findings

[road-batches.js](../build/road-batches.js) combines compatible, rigid, untextured material groups. Per-vertex material terms retain the surface response. Keep transparent lenses, paint, switchable lights, gauges and any part with a different pivot separate. The directional shadow pass can use a simpler caster for compatible parts. This change reduces CPU submission work and repeated shadow geometry without lowering the camera resolution.

The test fixed the viewport at 960 × 540, player slot 8, grid slots 8–15, camera and tick 920. The table compares the first sample after warm-up. The full release repeated High with 688 draws and 1,674,975 triangles on the second sample. Compare identical indices when animation changes a frame.

| State | Low draws | Low triangles | High draws | High triangles |
|---|---:|---:|---:|---:|
| Initial control | 1,131 | 949,111 | 1,705 | 2,702,118 |
| Batching experiment on control fleet | 483 | 949,111 | 677 | 1,966,115 |
| Final geometry, batching and LODs | 494 | 970,748 | 688 | 1,673,873 |

The intermediate test isolates batching. The final result includes changed bodywork, lighting details and level selection. Do not attribute the entire improvement to one algorithm. The Low increase of 21,637 submitted triangles is worth profiling by pass. Test this on the laptop with hardware acceleration, warm shaders and fixed quality. Compare median, 95th and 99th percentile frame times on a full grid, a wet start, a night race and a busy mirror. A 60 Hz frame has a 16.67 ms budget. Shader compilation, thermal throttling and allocation spikes matter independently of geometry.

The current delivery stays on Three.js 0.188.0. [BatchedMesh](https://github.com/mrdoob/three.js/blob/631b2cbac5456bc34d128fdb139f682f29c2da7b/src/objects/BatchedMesh.js), the [WebGL shadow renderer](https://github.com/mrdoob/three.js/blob/631b2cbac5456bc34d128fdb139f682f29c2da7b/src/renderers/webgl/WebGLShadowMap.js) and [meshoptimizer simplification](https://github.com/zeux/meshoptimizer/blob/f098fa617d9e063e47b1729a05bd15ba6e1db9e7/src/simplifier.cpp) were useful implementation references. Treat a future WebGPU path as a measured prototype. Check feature parity for reflections, headlamp illumination, tyre spray, instruments and the offline launcher before changing backends. A broad physics, tyre or sound rewrite remains separate from this release.

## Acceptance record

| Check | Observed result |
|---|---|
| Photo and geometry helpers | 35 tests passed, including cropped/full raster checks and cache invalidation |
| Full road assemblies | All nine race and nine garage GLBs validated without errors or warnings |
| Delivery GLBs | All 51 full, reduced and packed assets validated without errors or warnings |
| Wheel movement | 36 wheel positions per road fleet checked at rest, steering lock and in travel for full, master and reduced sets |
| Lights | 1,764 states and 90 extra pop-up frames per road set, plus 126 shader states covering 277 lit segments |
| Offline race | Network disabled, 17 choices, DB5 in a wet race at 90% wear, eight finishes over 27,450 steps |
| Website race | 101 startup files, 98 payload checks, 17 standard and 17 garage choices, four skies, eight finishes over 20,835 steps, no requests after the garage opened |
| Deadline | Six boundary assertions passed for Amsterdam midnight. Offline files have no date limit |

The offline test used Chromium with only two local response bodies served by the test harness. It did not exercise a physical Windows laptop or double-click a Windows file URL. The website test held one master packet at 97/98 and observed the menu remain locked. The startup log retained 12 early aborted request signals. All expected files and payload checks completed, and the race worked after disconnecting the browser. Those signals should remain visible in future cold-start comparisons.

The website contains 237,668,783 bytes. Transported game assets account for 80,764,686 and the master transfer for 155,460,536. The decoded master data totals 447,894,144 bytes. This is a substantial first load. Any future lazy-loading experiment must preserve the intended ability to disconnect after startup. An optional lighter start would need an explicit change to that contract.

## Reproduce and extend

The source sequence starts from `ae22d5b`. `6c54cc2` introduced the review tools and body changes. The next four commits carry the revised race and inspection meshes. `3119e94` contains the reducer and renderer integration. `552f7cb` and `99c8594` carry the packed original and road fleets. For an exact download, use the release snapshots instead of rebuilding against a floating dependency.

From `apex/` with the project dependencies installed, the following stages inspect a candidate without replacing the committed assets. Use a new empty staging directory. The [review guide](PhotoMesh.md) contains the optional native build and camera commands.

```sh
python3 -m unittest discover lab/review13
node tests/window.cjs
npm ci --prefix lab/render13
stage=$(mktemp -d)
node lab/render13/fleet.mjs build/models "$stage/models"
node lab/render13/stage.cjs "$stage"
node lab/render13/check.mjs build/models "$stage"
python3 lab/render13/compare_fleet.py build/models "$stage/models" "$stage/visual"
```

Inspect the images and light checks before using [promote.cjs](../lab/render13/promote.cjs). To rebuild the current committed delivery, leave the packed files in place and use the ordinary bundle and website steps from the working tree.

```sh
(cd build && node bundle.cjs && node site.cjs dist)
node tests/hosted.cjs build/dist
python3 tools/verify13.py site build/dist
APEX_TEST_OUT="$stage/browser" node tests/startup12.cjs build/dist
APEX_VERSION='13 A' APEX_CAR=10 node tests/offline12.cjs build/play.html "$stage/offline.json"
SWIFT=1 PROFILES=low,high FRAMES=2 node tests/frame13.cjs build/dist "$stage/workload"
```

The historical filenames of the two browser tests are retained. Read the tested checkpoint in the output. The delivery scripts [package13.py](../tools/package13.py), [download-trees13.py](../tools/download-trees13.py) and [verify13.py](../tools/verify13.py) separate packaging, Git snapshots and verification. GitHub recompresses downloads. Compare file hashes after removing the enclosing directory.

## Hand-off priorities

1. Publish the exact [verified 13 A web tree](Publish13.md) in the existing private Sites project and record the live receipt. Retain the current time window and access settings.
2. Review the nine sheets with the owner. Collect the vehicle, angle, specific part and direction of change for each new observation. Preserve baseline images and rejected variants.
3. Obtain the missing archive if available. Deduplicate and screen by generation and trim before spending time on dense traces. Prioritize the P2 Volvo, correctly equipped 930 and another full Holden front with known camera data.
4. Profile the laptop hardware. Investigate the Low triangle increase, cold startup signals and peak memory when switching 4K masters. Keep unrelated changes out of a matched test.
5. Compare future reduction methods at equal triangle budgets on the same materials and cameras. Require acceptable silhouette, depth, normal, texture, motion, lamp, decal and small-gap performance before replacing this delivery.
