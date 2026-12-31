# Lamp housings and the 4.3 Vantage rear panel

[All seven cars in one sheet](../../../../updates/2026-12-31-1346.jpg) · [In-game night photographs](circuit/) · [Studio pairs](housing/) · [Distance tests](far/)

## What changed

On the 1977 V8, the bumper insert was obstructing the inboard pair. The 2005 V8 now has shallower shrouds, a revised hatch edge and a new rear panel. A small edge of the roof return was visible through the lamp on an intermediate mesh. The return now ends under the deck. The BMW's light guides and projector seats leave more of the lenses clear.

The green Vantage has a new set of three two-row running lights, two separate dark projectors, flutes, a curved rail, and a band of 164 four-facet prisms per side. [The press photo shows the daytime setting.](https://media.astonmartin.com/wp-content/uploads/2024/10/b932afe83b02a831df6b20e83f7c858e.jpg) Compare the [old game view](circuit/13/before-projector.jpg) with the [new one](circuit/13/after-projector.jpg) for low beam.

[The full visibility counts](exposure.json) compare the same opaque piece in isolation and behind the bodywork on the actual mesh. The camera is straight ahead or behind, 1,780 pixels wide. The depth test ignores transparent covers. A bezel or a reflector shield can hide some area by design. The measurement cannot tell us the luminous output in the real world.

| Exposed part | Earlier | Revised |
| --- | ---: | ---: |
| 1977 spotlights | 34.82% | 58.03% |
| 2005 dipped lamp | 49.57% | 71.76% |
| 2005 high beam | 20.24% | 38.56% |
| 2005 reversing lamp | 87.91% | 100% |
| 2005 rear guides | 96.92% | 94.98% |
| Current daytime lights | 67.31% | 81.12% |
| BMW main beam | 45.36% | 78.83% |
| BMW reversing cells | 42.88% | 91.81% |

## Did the tail move closer to the real car?

![Outline comparison with individually marked photo points](geneva/geometry.svg)

The source series shows the same yellow car from [behind](https://commons.wikimedia.org/wiki/File:2005-03-04_Motorshow_Geneva_135.JPG), [beside it](https://commons.wikimedia.org/wiki/File:2005-03-04_Motorshow_Geneva_136.JPG) and [ahead](https://commons.wikimedia.org/wiki/File:2005-03-04_Motorshow_Geneva_137.JPG). All three Canon PowerShot A95 pictures measure 2,592 × 1,944. Normalise to 800 × 600. Use each photo's focal length and sensor scale, hub and rim marks, camera roll and the bounds of the stored checkpoint 04 body. The camera is fixed for each comparison. The front photo only checks overall extent. The [camera file](../../../../../road/geneva-cameras.json) records residuals of the wheel fit.

The chart plots the exported edge of the cut in the sheet metal, including the hidden return on the far side. Gold dots are hand marks on visible edges only. For each dot, measure the nearest point on the projected aperture and average the distances. The two fully marked outlines also have an opposite-direction check using 256 evenly spaced samples in the JSON. The values below are pixels at 800 pixels wide. These are fitting observations on the same photos used to guide the work. Lens distortion, poses, exact wheel sizes and contour choice remain sources of uncertainty.

| Mesh | Near lamp | Far lamp | Side return | Exhaust |
| --- | ---: | ---: | ---: | ---: |
| [Earlier](geneva/baseline-geneva.json) | 20.28 | 3.53 | 25.96 | 10.45 |
| [Raised deck](geneva/trial-geneva.json) | 8.81 | 11.02 | 24.79 | 5.68 |
| [Corner revision](geneva/corner-geneva.json) | 9.57 | 7.81 | 20.39 | 5.71 |
| [Current](geneva/revised-geneva.json) | 8.66 | 8.09 | 19.68 | 5.71 |

The near side and outlet improved. The far lamp lost alignment, and the side return remains too short in this projection. The original separate check on the four light centres moved from [10.99 px](geneva/baseline-lights.json) to [11.22 px](geneva/revised-lights.json). Recheck both sides with another rear photo. The [brake reflection](circuit/12/after-brake.jpg) on the painted tongue is too localised.

## What changes down the straight?

The 45 switched primitives in the seven road cars now use their original index streams at both distances. [The binary audit](lamp-distance.json) decoded the previous streams and found 84 replacements to omit. On the same seven new models the reduced-index package fell from 2,851,764 to 2,802,192 bytes. This saves 49,572 bytes and increases the triangle count on distant cars. It is a component result. Measure the entire website separately after packing.

The [far pairs](far/) enlarge just the previously simplified lamp geometry and hold every other part, view and light state constant. At actual driving distance the difference is smaller. In contrast, the [circuit images](circuit/) show actual WebGL draws on the track, and the [housing views](housing/) use the studio renderer with the [game's lamp states](states.json). We tested 1,372 switch combinations and 90 more frames for the 944's pop-up lamp interlock.

Use `road/geneva.py`, `road/opticcheck.py`, `tests/light-distance.cjs` and `road/lampstudy.py` for the component checks. For the distance pairs set `LAMP_DISTANCE=1` and give the same mesh folder for both inputs. `tools/lamp-report.py` assembles these development results from the local intermediate folders. The paired images and exported data here can be read without those folders.
