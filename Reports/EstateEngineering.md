# The two estates · Source study for 06

31 December 2026, 16:11 UTC. The current private game is checkpoint 05 with 15 cars. These are measurements for two proposed additions. The next build should keep the cars out of the selector until they have geometry, collision bounds, a powertrain, competent opponents and a complete lap test.

## What changed

| Test | Earlier result | Current result | Limit |
| --- | ---: | ---: | --- |
| Volvo median error, 145 fit marks | 5.86 px | 1.62 px | Seven cameras on one car |
| Median error, 37 reserved marks | 6.36 px | 3.64 px | Twelve other marks locate the two check cameras |
| 90th percentile error on the reserved marks | 16.88 px | 7.90 px | Worst remaining miss is 12.53 px |
| Holden whole Sportwagon outlines in this study | 0 | 2 | Front and rear quarters at 1,490 × 841 original resolution |
| New engine timing checks | 0 | 5 passing | Timing and piston kinematics only |

## Volvo V70 R · Magic Blue, UK automatic

![Projected points on two profiles and two reserved angles](../media/road/06/p2-fit.jpg)

The four [body outlines](../media/road/06/p2-guides.jpg) originally followed each image independently. The new [solution](P2Bundle.json) shares 26 positions across views. Each camera can vary in bearing, elevation, roll, aim, scale and range. The fit balances a robust pixel loss with provisional 3D positions, a 2,756 mm wheelbase and an assumed 520 mm UK plate. A feature can be occluded or appear at a different depth on the opposite side. The calculation assumes left-right symmetry.

The test frame from the front resembles one training angle. It improved from 3.94 to 1.55 px median. The more challenging rear frame improved from 11.73 to 5.00 px, with the largest remaining discrepancies at the far lamp and mirror. The reference and fitted pixel list includes the misses. Removing one training view at a time displaced the upper rear side-glass corner by up to 77.5 mm and the front lip by 72.2 mm. Those values are sensitivities of this calculation. Another camera or a manufacturing drawing may correct them substantially. The next pass needs an independent high rear-quarter view and a ruler or fixture of known size near the glass. Avoid moving the model solely to close a perspective gap.

The [Magic Blue gallery](https://collectingcars.com/for-sale/2004-volvo-v70-r) establishes the early automatic body and RHD layout. The auction lists 295 lb-ft. The [2004 engine specification](https://charm.li/Volvo/2004/V70R%20AWD%20L5-2.5L%20Turbo%20VIN%2052%20B5254T4/Repair%20and%20Diagnosis/Specifications/Mechanical%20Specifications/Engine/System%20Specifications/Specifications%2C%20Mechanical/) gives 350 Nm for the automatic in its metric row. This is consistent with 220 kW at 6,000 rpm within rounding. The manual has 400 Nm and reaches 220 kW at 5,500 rpm. The rpm ranges printed in the two unit systems differ slightly. Use the metric row. The [2005 specifications](https://www.volvoclub.org.uk/tech/r-05-specs.shtml) distinguish 258 and 295 lb-ft but give an inconsistent engine speed for the automatic. The [2006 table](https://www.volvoclub.org.uk/tech/r-06-specs.shtml) describes a later configuration. Reject the 2,715 mm wheelbase and 400 Nm combination from the second automatic catalogue until independently reconciled.

The service alignment chart specifies total toe across both wheels of 0.10° front and 0.16° rear for the R models, each ±0.10°. Camber and caster come from the broader AWD rows. The 55 percent front estimate and 3,757 lb curb figure are from a different market. Keep them labelled as estimates and obtain axle loads from the exact car before calibration.

## Holden VF II SS V Redline Sportwagon · Red Hot

![Separate Sportwagon, engine and bonnet guides](../media/road/06/vf-guides.jpg)

[CarsGuide](https://www.carsguide.com.au/car-reviews/2016-holden-commodore-ss-v-redline-sportwagon-review-road-test-39993) supplies the two whole wagon photographs. Keep the front and rear views together when checking glass, the D-pillar, rear aperture, light clusters, fuel flap and both exhaust exits. Perspective foreshortens the far wheels considerably. Avoid extracting paint from this shadowed car. The desired finish is Red Hot. A second left-side, overhead and tail-on photo set with confirmed paint is still necessary. Earlier SV6 and Calais cars supply possible common body sections only.

The black 2017 automatic and blue 2016 manual galleries show Redline sedans. They provide detailed LS3, lamp, pivot, trim and wheel references. The upper and lower spring points show a single raised position. Check the hinge axis under movement, verify the gas spring's free length and mounting, allow for hood insulation and check closed-panel collisions against the entire engine envelope. The boot and tail of a sedan cannot define the Sportwagon.

The MY16 wagon record gives 304 kW at 6,000 rpm, 570 Nm at 4,400 rpm, a 2,915 mm wheelbase and a 1,822 kg tare mass. The broader VF II V8 wagon family spans 1,855–1,867 kg kerb mass and includes several tyre options. No specific ready-to-drive mass or axle split has been verified. Keep the separate mass fields in [EstateSpecs](EstateSpecs.json). The 6L80 family ratios and LS3 crate-engine documents support component work. Production Holden calibration, final drive, converter map, exhaust valves, idle and rev limit need direct evidence.

## Repeated photographs

The [library](ReferenceLibrary.json) grew from 1,189 to 1,370 files, of which 1,368 are byte-distinct. The added 181 are primarily photographs of related parts. One variant in a car catalogue can be a different colour of the same image. The [comparison](EstateRepeats.json) covers 371 Volvo and Holden candidates across 35,785 within-subject pairs. There is one identical file pair, 40 likely repeats and 66 similar views. Do not count flags as unique angles or blindly remove all flagged images. Lighting changes can be valuable. The two versions of the road-test and launch LS3 detail have 219 geometrically consistent matches out of 225 in the repeatable test. A separate 512-feature check yielded 224 out of 240. Both support counting this photograph once.

## Crank timing and sound

The [Rust bench](../road/crank.rs) integrates a linear change in engine speed, splits events at fractional sample positions, preserves four-stroke phase and identifies the active collector. It calculates true slider-crank travel and chamber volume for a supplied rod length. Test lengths are deliberately varied and do not establish production dimensions.

| Engine | Bore × stroke | Order | Spacing | Compression events per second at 6,000 rpm |
| --- | --- | --- | ---: | ---: |
| Volvo B5254T4 | 83 × 93.2 mm | 1 2 4 5 3 | 144° | 250 |
| GM LS3 | 103.25 × 92 mm | 1 8 7 2 6 5 4 3 | 90° | 400 |

Two revolutions at 6,000 rpm take 20 ms. The Volvo has 4 ms intervals. An LS3 collector sees uneven intervals even though successive cylinders fire every 2.5 ms across the full engine. At 120 Hz, several events happen within one physics step. Scheduling them all at the nearest tick would introduce audible timing errors.

The tests compare constant, accelerating and slowing shafts at 120 steps per second, 375 audio blocks per second and 44.1, 48 and 96 kHz. They also check displacement, compression ratio, dead centres, bank order, stationary shafts and invalid inputs. No waveform or engine mesh is included here. Actual ignition advance, exhaust valve timing, load, combustion pressure, passage lengths, intake and exhaust transfer functions, shifts and tyre slip still need measured data. Use clean, attributable recordings across rpm and load to assess them. Never play copyrighted music from a source recording.

## Reproduction

Run from the apex directory. Python needs NumPy and SciPy. The visual guide script needs Node and sharp. The standalone Rust tests use the standard library.

```sh
OPENBLAS_NUM_THREADS=1 python road/p2_bundle.py
node tools/estate-study.cjs
python tests/estates.py
rustc --edition=2021 -O --test road/crank.rs -o /tmp/apex-crank
/tmp/apex-crank
```

The reference URL lists and code are public. For a separate local photo library, set PHOTO_REVIEW to its parent folder and place source images under photos with the indexed filenames. Run `python refs/repeats.py 15 16` with OpenCV to screen the files. Use the output alongside the manual notes. The public plates contain only marks and lines. High-resolution photographs and private review sheets stay outside the release.

