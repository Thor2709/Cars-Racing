# Pass 1 · Body sections and wheel housings

These are development meshes in the same studio as checkpoint 04. The seven primary lenses and seven additional photographic angles are held fixed. The first view has a hand-traced perimeter. The second has additional traces for door glass and the front or rear screen. The reference photo, trim and limitations of each secondary view are recorded in [oblique.json](../../../../road/oblique.json).

Each pair gives silhouette intersection over union, from the checkpoint 04 master to this pass. The two cameras can reveal competing constraints. The score covers a single projection on an 800-pixel observation grid. It does not establish overall realism. Vehicle dimensions are checked against [the model specifications](../../../../road/dimensions.json) after reading each GLB back. A locked camera can still have lens or measurement error.

| Model | First view | Second view | Door glass | Screen | Exterior test |
| --- | ---: | ---: | ---: | ---: | ---: |
| [944 Turbo S](08/measure.json) | 95.3% → 95.2% | 93.8% → 93.6% | 75.4% → 75.5% | 77.6% → 77.6% | 33 |
| [930 Turbo S](09/measure.json) | 94.5% → 94.7% | 92.5% → 92.5% | 66.3% → 66.6% | 50.7% → 50.7% | 35 |
| [DB5](10/measure.json) | 94.6% → 94.6% | 93.0% → 93.2% | 63.9% → 63.9% | 33.4% → 33.4% | 3 |
| [V8 Vantage ’77](11/measure.json) | 95.1% → 95.2% | 93.8% → 93.9% | 71.7% → 71.6% | 90.8% → 90.8% | 9 |
| [V8 Vantage ’05](12/measure.json) | 93.0% → 94.0% | 93.1% → 92.5% | 49.1% → 49.1% | 49.9% → 50.0% | 6 |
| [Vantage](13/measure.json) | 93.9% → 94.0% | 92.8% → 94.1% | 71.3% → 71.3% | 73.0% → 73.0% | 2 |
| [730d xDrive](14/measure.json) | 95.3% → 95.5% | 95.1% → 95.0% | 67.5% → 67.2% | 59.3% → 59.3% | 15 |

The exterior test counts pixels of upholstery visible when all 34 cameras are rendered with the glazing set to opaque at 1,000 × 600. A single pixel at an edge can come from sampling or a subpixel seam. Use the largest connected group and the source view to investigate. The dark outline plots show the drawing in cyan and the mesh in yellow.

Across 238 images, the three upholstery checks returned 108,482, 657 and 103 pixels. The first check uses the initial trial of this revision. It is separate from the 04 silhouette baseline. The main issues were leather piercing the V8 Vantage’s rear lamps and door linings extending through the rear wheel tubs.

### Reproduce the measurements

Use the commit that first contains this folder. The hashes in [sources.json](sources.json) identify the modelling and review files. To produce the body, use Python with NumPy, SciPy, Shapely 2.1 or later, Pillow and the project’s native visibility tracer. The comparison scripts also use OpenCV, ModernGL with EGL and the native silhouette scanner. Run these checks from the road source folder after rebuilding the corresponding GLBs.

Use `python progression.py draft verify` and `python leaks.py draft verify` after compiling the local Rust helper as described in [leaks.py](../../../../road/leaks.py). Each path under `dev/road05/verify` is a fresh measurement. Published checkpoint masters are available separately in the [game releases](https://github.com/Thor2709/Cars-Racing/releases).

## 1988 Porsche 944 Turbo S

![Secondary view](08/Oblique.jpg)

[Front](08/Front.jpg) · [Oblique](08/Oblique.jpg) · [Photo](08/Photo.jpg) · [Profile](08/Profile.jpg) · [Rear](08/Rear.jpg) · [Top](08/Top.jpg) · [outline](08/outline.png) · [second](08/second.png) · [measure](08/measure.json)

## Porsche 911 Turbo S • 930

![Secondary view](09/Oblique.jpg)

[Front](09/Front.jpg) · [Oblique](09/Oblique.jpg) · [Photo](09/Photo.jpg) · [Profile](09/Profile.jpg) · [Rear](09/Rear.jpg) · [Top](09/Top.jpg) · [outline](09/outline.png) · [second](09/second.png) · [measure](09/measure.json)

## Aston Martin DB5

![Secondary view](10/Oblique.jpg)

[Front](10/Front.jpg) · [Oblique](10/Oblique.jpg) · [Photo](10/Photo.jpg) · [Profile](10/Profile.jpg) · [Rear](10/Rear.jpg) · [Top](10/Top.jpg) · [outline](10/outline.png) · [second](10/second.png) · [measure](10/measure.json)

## 1977 Aston Martin V8 Vantage

![Secondary view](11/Oblique.jpg)

[Front](11/Front.jpg) · [Oblique](11/Oblique.jpg) · [Photo](11/Photo.jpg) · [Profile](11/Profile.jpg) · [Rear](11/Rear.jpg) · [Top](11/Top.jpg) · [outline](11/outline.png) · [second](11/second.png) · [measure](11/measure.json)

## 2005 Aston Martin V8 Vantage 4.3

![Secondary view](12/Oblique.jpg)

[Front](12/Front.jpg) · [Oblique](12/Oblique.jpg) · [Photo](12/Photo.jpg) · [Profile](12/Profile.jpg) · [Rear](12/Rear.jpg) · [Top](12/Top.jpg) · [outline](12/outline.png) · [second](12/second.png) · [measure](12/measure.json)

## Aston Martin Vantage • 4.0 V8

![Secondary view](13/Oblique.jpg)

[Front](13/Front.jpg) · [Oblique](13/Oblique.jpg) · [Photo](13/Photo.jpg) · [Profile](13/Profile.jpg) · [Rear](13/Rear.jpg) · [Top](13/Top.jpg) · [outline](13/outline.png) · [second](13/second.png) · [measure](13/measure.json)

## 2016 BMW 730d xDrive M Sport

![Secondary view](14/Oblique.jpg)

[Front](14/Front.jpg) · [Oblique](14/Oblique.jpg) · [Photo](14/Photo.jpg) · [Profile](14/Profile.jpg) · [Rear](14/Rear.jpg) · [Top](14/Top.jpg) · [outline](14/outline.png) · [second](14/second.png) · [measure](14/measure.json)
