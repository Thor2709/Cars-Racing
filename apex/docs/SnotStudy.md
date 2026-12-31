# Snot Rod · supercharger, side pipes and V8 pulses

31 December 2026 · Checkpoint 06 development model. The site is still on checkpoint 05.

[Summary image](../media/updates/2026-12-31-2016-03.jpg) · [80 pairs, six race comparisons and five trials](../media/film/06/snot/) · [High detail](../cars/revision06/Snot%20Rod.glb) · [Race model](../cars/revision06/3.glb)

## What changed

The car is built from the owner's supplied mesh. The original credits remain embedded. The film and promotional frames used in the private Drive review come from the [frozen reference index](ReferenceLibrary.json). Both sides of each pair use the same camera, scene and exposure. The neutral studio shows the surface, while the night stage uses Three.js, the game lamps, reflections, exposure and bloom. The car is stationary on that stage. It receives controlled throttle, crank and flame inputs.

The previous semicircular ends and deep front return obscured the third valve in the low view. The revised air box has rounded rectangular cheeks and a short rolled lip. A common inset panel joins three machined bores. Six screws turn with the continuous spindle. The bright strip on the lacquer follows the throttle, with a separate braided hose over the driven pulley. A second shading pass reduced the red cast. The width, arch and recess of the bumper opening follow the two road views. The corners retain separate expression controls.

Each side has four parallel exit sections. The pipe axis and the plane of the cut are independent. The first trial put the observer on the blind side of the opening. Reversing the bias of the cut revealed the dark centre in both close-ups. A further pass changed the collector sweep, lip profile, colour response, light on the sill and tyre, spread of the plume and its direction at part load. The existing 4096 body paint is unchanged. The moving valves use a small 256-square procedural colour map.

## Screen-space checks

[Marked pixels and limits](../cars/snot06.json) · [Fixed cameras](../cars/snot06-camera.json) · [Geometry and sensitivity](SnotMeasurement.json) · [Actual GLBs and renderer samples](SnotChecks.json)

All distances below are in each source frame's native pixels. Lower is closer. Centre measurements use four outlets. The first-cut rows compare top and bottom around their own midpoint to separate the oval's shape from the camera offset. Rim distance uses eight marks and the nearest point on the projected lip section. These frames informed the design and provide no independent accuracy guarantee.

Source | Feature | 05 | 06 | Interpretation
---|---|---:|---:|---
2280 | Outside lip | 30.53 | 12.73 | Shallower return exposes the third valve
2284 | Outlets | 91.40 | 27.89 | One open lip is clear, three are partly hidden
2284 | First cut | 20.32 | 3.72 | Height now 134 of the marked 141 px
2287 | Outlets | 117.92 | 40.54 | The front wheel is partly out of view
2287 | First cut | 24.46 | 7.54 | Height now 162 of the marked 174 px
2327 | Outlets | 13.46 | 21.74 | Worse. The pipes project too low and too far back
2331 | Outlets | 19.40 | 9.64 | Heavy motion blur during the burst

The two close cameras have mean wheel-anchor errors of 26.46 and 39.50 px. The moving view in 2287 requires extrapolation beyond the frame. The registration of the blower weights the three spindle positions more heavily than the back corner and pulley. Promo 022 is a distant frontal check on the four lamps and mouth. Promo 060 gives a high view of the rear deck. Its flame state differs from the boost demonstration.

A repeatability study applied the same small camera changes to both models. Each of 160 trials per view varied the three angles by up to 1°, 0.8° and 0.5°, camera range and scale by 0.7%, and the origin and markings by up to 8 px in the close shots or 3 px in the wide shots. Both close views and 2331 improved in all 160 trials each. The 2327 error increased in every trial, with a median increase of 8.13 px. The wheel and body poses need to be separated before another change to the pipe locations.

## Moving parts and effect

The 4K master has 345,698 triangles. The race version has 156,707. Both passed Khronos glTF validation with zero errors and zero warnings. Each contains four headlight anchors, two stops, eight independent jets, moving valves and a driven pulley. The enclosure check swept 12,960 rim samples from closed to 1.411 radians, undoing the cage displacement at each position. The smallest computed gap in the design frame was 4.20 mm at the bore and 16.58 mm to the rear. Axial spacing at the straight exit sections leaves 1.38 mm between adjacent cylinder surfaces. These are internal geometry checks. The full assembly has no physical survey or complete collision certificate.

The Rust [outlet model](../build/headers.rs) uses an assumed cross-plane V8 sequence of 1, 8, 4, 3, 6, 5, 7, 2. The display receives a delayed pulse at each of eight ports over 720 degrees. It integrates eight samples for the exposure and blends the pulses into sustained flow at high boost. The 133° event offset, 1.04 m path, 487 m/s propagation and mixture response are modelling choices. The flame is a volume shader. This pass makes no claim to simulate exact chemistry, measure exhaust temperature or reproduce the soundtrack.

The [922-step driving test](SnotEngine.json) covered idle, launch, boost, lift-off and braking. The crank crossed the two-revolution boundary 325 times. All 58 low-pulse samples had at least one weak and one strong outlet. All eight were strong on 178 peak samples. No jet was active during the idle and brake blocks. The 19 Rust tests and existing acceleration, braking and eight race tests passed.

## Render measurements

The table uses the intersection divided by the union of bright or warm areas in fixed crop windows at 810 by 486. These are simple thresholded regions. Camera pose, artistic lighting and blur affect the numbers. A value of one would mean identical binary regions. The last column compares race to master area for the new model.

Frame | Region | 05 overlap | 06 overlap | Race / master
---|---|---:|---:|---:
2280 | Part-open amber discs | 0.000 | 0.566 | 100.01%
2284 | Short flame | 0.150 | 0.395 | 99.85%
2287 | Next pulse | 0.186 | 0.308 | 100.09%
2331 | Power burst | 0.225 | 0.581 | 99.93%
2327 | Side flame | 0.329 | 0.101 | 99.75%
Promo 022 | Headlight area | 0.439 | 0.436 | 103.39%

The central 90% of the bright burst spans 102 pixels in the earlier render and 178 in the revision, compared with 202 in the film crop. The new intake is still too dark on average. The side-view overlap falls, and the distant lamp overlap is essentially unchanged. Next inspect wheel motion, the silver blur on the rims, the suspension pose, eye direction, shading on the door and distortion of the trailing flame. The separate stage has no moving road or camera blur.

## Repeat the checks

From the apex directory, with the project build environment and pinned reference images available, run the following. The measurements and GLB checks without the screens do not need private JPEGs.

```sh
(cd cars && python src/snot_measure.py)
python tests/snot.py
node tests/check.cjs 'cars/revision06/Snot Rod.glb' cars/revision06/3.glb
rustc --test -C opt-level=1 build/engine.rs -o /tmp/apex-motor-test
/tmp/apex-motor-test
node tests/headers.cjs
(cd build && node test.cjs)
```

The neutral rendering script is [snot_render.py](../cars/src/snot_render.py). The review used HI=1 and PX=1420. The browser tests used FX=1, PX=810, and FAST=1 only for the race version. Run the live and sd tags separately. For the old Snot Rod pass the test reads the old lighting code from Git revision 7554a60. APEX_05_REPO can point to a local clone containing that revision. The intake at part throttle, full boost from the side and short flame were re-rendered from the pinned code with byte-identical JPEG results. The [review publisher](../tools/film_record.py) lists every pose and setting. With the images and comparison renders available, run `python tests/snot.py --screens` for the extra image checks. Original photographs stay in the private review.

## Class and mixed grid check

[Measured chassis, compressed sizes and lap data](TunerLaps06.json) · [Repeatable isolated test](../tests/trial_fleet.py)

A temporary build replaced the four tuner race GLBs together, packed all fifteen models and compiled a separate Rust engine with their measured dimensions. The replacement left the original seven wheelbase, track and wheel-radius entries unchanged to five decimal places. The four packed files total 21,847,308 bytes. The compressor checked the decoded buffers against its quantized inputs. These sizes precede transfer compression.

Model | Previous length × width (m) | Revised length × width (m) | Class (s) | Mixed (s)
---|---|---|---:|---:
Boost | 4.72795 × 2.39014 | 4.73002 × 2.38987 | 131.9 | 131.0
DJ | 4.06126 × 2.24134 | 4.06126 × 2.24262 | 137.4 | 132.7
Wingo | 4.51306 × 2.55878 | 4.51488 × 2.55878 | 136.3 | 133.9
Snot Rod | 4.77775 × 2.43451 | 4.76496 × 2.46554 | 133.1 | 133.0

These are automated in-game lap times on the default setup for the car in the player slot. Different traffic changes the times. The lap test monitored projected body width and heading against the local road edges. All 64 entrants finished. The smallest sampled edge margin was 0.5403 m. This check does not determine collision accuracy or performance on a consumer GPU. Reproduce from the apex directory with `python tests/trial_fleet.py docs/TunerLaps06.json 0 1 2 3`.
