# Pass 3 · Nose, rear panels and optics

These are development meshes in the same studio as checkpoint 04. The seven primary lenses and seven additional photographic angles are held fixed. The first view has a hand-traced perimeter. The second has additional traces for door glass and the front or rear screen. The reference photo, trim and limitations of each secondary view are recorded in [oblique.json](../../../../road/oblique.json).

Each pair gives silhouette intersection over union, from the checkpoint 04 master to this pass. The two cameras can reveal competing constraints. The score covers a single projection on an 800-pixel observation grid. It does not establish overall realism. Vehicle dimensions are checked against [the model specifications](../../../../road/dimensions.json) after reading each GLB back. A locked camera can still have lens or measurement error.

| Model | First view | Second view | Door glass | Screen | Exterior test |
| --- | ---: | ---: | ---: | ---: | ---: |
| [944 Turbo S](08/measure.json) | 95.3% → 94.9% | 93.8% → 92.5% | 75.4% → 91.4% | 77.6% → 82.2% | 0 |
| [930 Turbo S](09/measure.json) | 94.5% → 93.8% | 92.5% → 91.8% | 66.3% → 96.8% | 50.7% → 90.4% | 0 |
| [DB5](10/measure.json) | 94.6% → 95.2% | 93.0% → 94.4% | 63.9% → 94.5% | 33.4% → 89.3% | 0 |
| [V8 Vantage ’77](11/measure.json) | 95.1% → 95.5% | 93.8% → 94.0% | 71.7% → 94.2% | 90.8% → 91.2% | 0 |
| [V8 Vantage ’05](12/measure.json) | 93.0% → 93.3% | 93.1% → 92.4% | 49.1% → 86.4% | 49.9% → 68.3% | 0 |
| [Vantage](13/measure.json) | 93.9% → 93.7% | 92.8% → 94.6% | 71.3% → 94.5% | 73.0% → 81.7% | 0 |
| [730d xDrive](14/measure.json) | 95.3% → 95.5% | 95.1% → 94.7% | 67.5% → 90.6% | 59.3% → 81.5% | 3 |

The exterior test counts pixels of upholstery visible when all 34 cameras are rendered with the glazing set to opaque at 1,000 × 600. A single pixel at an edge can come from sampling or a subpixel seam. Use the largest connected group and the source view to investigate. The dark outline plots show the drawing in cyan and the mesh in yellow.

### Glazing

The seven equally weighted side-window projections changed from 66.5% to 92.6%. Front or rear screen overlap changed from 62.1% to 83.5%. The photographs and the fitted surface constrain the opening, but one angle cannot resolve every depth. The 2005 Vantage rear opening still differs at the near corner. The door opening score includes the fixed quarter glass and does not include the gasket.

Each car has a new roof profile, a rolled corner at the roof rail, different windscreen and backlight apertures, recessed panes, two-layer seals, heater elements, revised pillars and panel joins. The 944 has a broad hatch, the 930 a tapered rear screen, the DB5 a short backlight, and the early Vantage a pair of front quarterlights. The two later Aston roof sections use different pillar slopes, sill rises and transverse crowns. The BMW has a distinct fixed pane and a separate rear door.

Before joining the tessellated surfaces, different sampling along each patch boundary could leave a separation of up to 7.48 mm. Read back all 4,984 edges in the fourteen joined roof rails. Each has exactly two triangles and opposite index order. The largest measured tangent discontinuity in the authoring surfaces is 0.050°. This test covers the named seams only. It does not establish that the vehicle is watertight or within a given manufacturing tolerance.

To check the exported index buffers use `python stitch.py draft verify` and run `python railcheck.py verify` to check the underlying panel slope.

### Light placement

These are the optical centres used for headlights and brake-light spill. The camera and reference points in [lamps.json](../../../../road/lamps.json) remain fixed. The units are pixels at 800 pixels across. Targets can be uncertain, especially around hidden corners. The 1977 Vantage has two front views. The current Vantage has only one clearly measurable front array. Also inspect the renders for housing shape, alignment and reflections. Run `python lightcheck.py draft verify` to repeat the projection.

| Model | Mean offset before | This pass | Largest residual |
| --- | ---: | ---: | ---: |
| 944 Turbo S | 13.83 | 5.60 | 10.86 |
| 930 Turbo S | 12.87 | 3.98 | 10.11 |
| DB5 | 17.33 | 2.44 | 3.58 |
| V8 Vantage ’77 | 7.16 | 5.00 | 6.37 |
| V8 Vantage ’05 | 28.08 | 10.99 | 19.42 |
| Vantage | 15.33 | 6.64 | 8.29 |
| 730d xDrive | 30.67 | 4.62 | 6.13 |

All 31 measured light centres together moved from 16.59 to 5.50 pixels of mean error. Centres have equal weight here. Their alignment with the marked photographs is a fit measurement, not an independent test.

### Front and rear changes

- **944 Turbo S**. Retractable glass and reflectors, separate signal and fog chambers, bumper corners and rubber inserts, six rear lens sections, wiper, spoiler, undertray and bent single pipe.
- **930 Turbo S**. New raised lamps, flared bonnet shoulders, cooler and fog lamps, rubber bellows, wraparound lamp band, turbo grille and the thick perimeter of the tea tray tail. Special editions differ in the lower valance and vents.
- **DB5**. Fairings over the lamp buckets, indicator housings, revised oval intake, chrome bumper, separate rear lamps at three heights, boot and paired pipes to the left.
- **1977 V8 Vantage**. Four front lenses, blanked grille, raised intake, boot spoiler, rear light chambers and new apron. The first cars and later revisions have different wings and intakes.
- **2005 V8 Vantage**. Seven steel louvres, enclosed reflectors, U-shaped rear lenses and body inserts, inset registration plate and individual rear exhaust openings.
- **Current Vantage**. Three projector modules per side and two light guides per cluster, scalloped intake, corner brake ducts, split tail light housings, outer air exits and carbon lower panel.
- **730d xDrive**. Eleven blades in each kidney, paired projectors in both clusters, lower mesh, corner lamps, L-shaped rear lights, inset diffuser and trapezoidal finishers. The detail comparison uses shared pre-facelift 740d M Sport trim. Engine and badges remain 730d.

### Recessed panels

The later two Astons and the BMW have 36 cut openings in six front and rear panels. Measured all 6,713 rim edges in the exported GLBs. Exactly two faces meet at each edge with matching coordinates and opposite order. This is an exact float32 position check on the contact between panel and return. It does not test the rest of the mesh. The individual records include the design depth and minimum, median and maximum distance from the opening to the back of its tapered wall, in millimetres. Run `python presscheck.py draft verify`.

Use [motor24](../../../../refs/motor24) for additional Porsche photographs. The two cameras in the [local comparison tool](../../../../tools/match-board.cjs) use the original photo files when present. Only the renders, traces, measurements and source links are published here.

### Reproduce the measurements

Use the commit that first contains this folder. The hashes in [sources.json](sources.json) identify the modelling and review files. To produce the body, use Python with NumPy, SciPy, Shapely 2.1 or later, Pillow and the project’s native visibility tracer. The comparison scripts also use OpenCV, ModernGL with EGL and the native silhouette scanner. Run these checks from the road source folder after rebuilding the corresponding GLBs.

Use `python progression.py draft verify` and `python leaks.py draft verify` after compiling the local Rust helper as described in [leaks.py](../../../../road/leaks.py). Each path under `dev/road05/verify` is a fresh measurement. Published checkpoint masters are available separately in the [game releases](https://github.com/Thor2709/Cars-Racing/releases).

## 1988 Porsche 944 Turbo S

![Secondary view](08/Oblique.jpg)

[Front](08/Front.jpg) · [Nose](08/Nose.jpg) · [Oblique](08/Oblique.jpg) · [Photo](08/Photo.jpg) · [Profile](08/Profile.jpg) · [Rear](08/Rear.jpg) · [Tail](08/Tail.jpg) · [Top](08/Top.jpg) · [outline](08/outline.png) · [second](08/second.png) · [measure](08/measure.json)

## Porsche 911 Turbo S • 930

![Secondary view](09/Oblique.jpg)

[Front](09/Front.jpg) · [Nose](09/Nose.jpg) · [Oblique](09/Oblique.jpg) · [Photo](09/Photo.jpg) · [Profile](09/Profile.jpg) · [Rear](09/Rear.jpg) · [Tail](09/Tail.jpg) · [Top](09/Top.jpg) · [outline](09/outline.png) · [second](09/second.png) · [measure](09/measure.json)

## Aston Martin DB5

![Secondary view](10/Oblique.jpg)

[Front](10/Front.jpg) · [Nose](10/Nose.jpg) · [Oblique](10/Oblique.jpg) · [Photo](10/Photo.jpg) · [Profile](10/Profile.jpg) · [Rear](10/Rear.jpg) · [Tail](10/Tail.jpg) · [Top](10/Top.jpg) · [outline](10/outline.png) · [second](10/second.png) · [measure](10/measure.json)

## 1977 Aston Martin V8 Vantage

![Secondary view](11/Oblique.jpg)

[Front](11/Front.jpg) · [Nose](11/Nose.jpg) · [Oblique](11/Oblique.jpg) · [Photo](11/Photo.jpg) · [Profile](11/Profile.jpg) · [Rear](11/Rear.jpg) · [Tail](11/Tail.jpg) · [Top](11/Top.jpg) · [outline](11/outline.png) · [second](11/second.png) · [measure](11/measure.json)

## 2005 Aston Martin V8 Vantage 4.3

![Secondary view](12/Oblique.jpg)

[Front](12/Front.jpg) · [Nose](12/Nose.jpg) · [Oblique](12/Oblique.jpg) · [Photo](12/Photo.jpg) · [Profile](12/Profile.jpg) · [Rear](12/Rear.jpg) · [Tail](12/Tail.jpg) · [Top](12/Top.jpg) · [outline](12/outline.png) · [second](12/second.png) · [measure](12/measure.json)

## Aston Martin Vantage • 4.0 V8

![Secondary view](13/Oblique.jpg)

[Front](13/Front.jpg) · [Nose](13/Nose.jpg) · [Oblique](13/Oblique.jpg) · [Photo](13/Photo.jpg) · [Profile](13/Profile.jpg) · [Rear](13/Rear.jpg) · [Tail](13/Tail.jpg) · [Top](13/Top.jpg) · [outline](13/outline.png) · [second](13/second.png) · [measure](13/measure.json)

## 2016 BMW 730d xDrive M Sport

![Secondary view](14/Oblique.jpg)

[Front](14/Front.jpg) · [Nose](14/Nose.jpg) · [Oblique](14/Oblique.jpg) · [Photo](14/Photo.jpg) · [Profile](14/Profile.jpg) · [Rear](14/Rear.jpg) · [Tail](14/Tail.jpg) · [Top](14/Top.jpg) · [outline](14/outline.png) · [second](14/second.png) · [measure](14/measure.json)
