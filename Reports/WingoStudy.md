# Wingo · optics, paint and blade geometry

31 December 2026 · Checkpoint 06 development. Checkpoint 05 remains the playable build.

[Before and after](../media/updates/2026-12-31-1946-02.jpg) · [69 pairs and detail tests](../media/film/06/wingo/) · [4K master](../cars/revision06/Wingo.glb) · [Race GLB](../cars/revision06/2.glb) · [Source index](ReferenceLibrary.json)

## Reference study

The model starts with the owner’s upload. Both versions retain the original credits. The Drive comparison places selected images from the frozen reference library between the paired renders. The repository contains the GLBs, renders, measured points and source identifiers.

View | What was measured | Main uncertainty
---|---|---
2301 | 30 front lamps, centres of the mirrors, two roof glints and visible eye widths | Glare merges the centre of each bank.
2297 | Right headlamp cluster, roof tip, fender graphic, mesh inlet, wheel and handle | The frame cuts into the innermost lamps.
2291 | Both tail assemblies, four plate corners, pipe and mirror | Fire covers part of the pipe and tints the right bank.
2294 | Front and rear edges of the lowest four blades, side fasteners | A top corner falls outside the frame. One fitted camera parameter reaches its bound.
2320 | Five front edges, two shoulder lights and stance | Moving car and a distant, dark wing.
Promo 064 | Ten rear blade ends, light clusters, plate and top of wing | Low rear view, partial overlap and small scale.

## What changed

* Lowered the two shelves, removed the 30 old socket backs and made 30 new reflectors. Each side has a single primary lamp, four shaped crescent masks and ten secondary diffusers under the original outer glazing. The two outermost reflectors turn to follow the lens. Their retaining wires are master-only.
* Moved the irises lower and closer together, changed the brown colour and flattened the moving lid. Its shallow centre crease follows the blink. Added two contour lights with shoes at the roof edges. The green mirror loops now face rearwards.
* Cut the dark jade teardrops and turquoise outlines against the painted fender triangles in UV space. Both fronts also gain a recessed green hex grid. A second inner light ring and a hub ring turn with each widened rim light.
* Replaced concentric tail-light dots with alternating columns of amber chips on dark red sockets. The six smaller cups on each side have a wider row gap and an inward stagger. The new registration circuit uses the existing plate artwork. The outlet and its flame origin moved together, 13 mm inward and 39 mm down in model space.
* Kept the source crown. Each of the five blades now follows two different support tapers. A revised camber, leading and trailing heights, closed ends, seated fasteners and diffuse green return on the underside replace the former profile and point-like highlights.

## Same-camera comparisons

Measurements are mean distances in each source image, in pixels. An image coordinate cannot establish a real-world dimension. The reference points in the table guided the changes. The camera parameters were kept fixed for comparison.

Source and points | n | 05 | 06
---|---:|---:|---:
2301 left lamp centres | 13 | 20.06 | 4.92
2301 right lamp centres | 13 | 18.79 | 3.67
2297 right lamp centres | 12 | 10.10 | 4.65
2291 near small lenses | 6 | 16.27 | 2.05
2291 far small lenses | 6 | 10.14 | 3.14
2291 nozzle centre | 1 | 44.46 | 1.23
2320 blade fronts | 10 | 10.44 | 7.06
064 blade backs | 10 | 8.29 | 5.89
2294 close front edges | 4 | 39.42 | 33.81
2294 close back edges | 3 | 23.96 | 23.45

The first 2301-only pass reduced the head-on mean to 3.45 px but the angled error rose to 10.19. The second solve used depth and both angles. The final adjustments addressed lens and support intersections. The two outer lamps on each side and the quarter-view controls are omitted from those rows. The fitted mark errors themselves were 7.42 px for 2301, 10.07 for 2297, 4.68 for 2291, 31.89 for 2294 and 0.95 for 064. Frame 2320 uses the earlier vehicle camera.

For each fitted camera I varied every image control within two pixels on each axis and refit 64 times. Each of the five lamp groups improved in every trial. The small change at the 2294 back edge is overshadowed by camera uncertainty. Four of the six far rear lens marks improved. The new roof lights are 4.56 px out at the front, 17.39 in the angled shot and 10.28 in 2320.

[Landmarks](../cars/wingo06.json) · [Cameras](../cars/wingo06-camera.json) · [Points, errors and perturbation results](WingoMeasurement.json)

## Mesh checks

Part | Triangles | Bytes | Body paint
---|---:|---:|---:
Master | 424,342 | 26,583,340 | 4,096
Race | 208,211 | 8,073,532 | 1,024

Both GLBs passed the Khronos validator with zero errors and warnings. Both have two beam mounts, two stop mounts, nine decorative points, one exhaust, four moving wheels and focus, smile and blink targets. The measured envelope including the wing and side skirts is about 2.56 m wide, 2.74 m tall and 4.52 m long in game coordinates. These are model dimensions.

At 20,295 optical surface samples on the master and 7,772 on the race model, all visible faces lie between the housing and the glass. The smallest sampled longitudinal clearance at the cover was 6.4 mm before the final deformation. This excludes hidden tails of the lamp barrels that join the backing panel. The blade check sampled the centre line and both skins at 65 chord locations on all ten ends. No sample missed a fence. These are construction checks in the asset’s coordinates.

[GLB checksums, clearances and screen measurements](WingoChecks.json) · [Image measurements](WingoImageCheck.json)

## What the renders show

I measured left and right iris widths and centres along six rows in 2301. I used a threshold of 62% of the local white in each row for both the game and the reference. The centre error fell from 17.01 to 2.68 px and the width error from 24.73 to 6.38 px. These are visible spans in the neutral expression. Gaze and blinking change them in play.

The first optical pass preserved crescent masks but made the lit area too small. Two trials changed the transmission on the cover with the camera and geometry fixed. The final shader follows the line of sight through the glazing to each actual emitter. It fades toward the side, excludes the side glass and switches off with power.

Threshold, all RGB channels | Film | 05 | 06 without scattering | First scattering | Selected
---|---:|---:|---:|---:|---:
205 | 32,222 | 19,120 | 15,804 | 25,999 | 29,376
225 | 23,419 | 15,205 | 12,834 | 19,263 | 23,017
235 | 19,234 | 11,291 | 12,061 | 15,155 | 19,544
244 | 15,997 | 9,188 | 11,354 | 12,462 | 15,017
250 | 13,356 | 8,353 | 6,925 | 7,948 | 8,813

Areas are in equivalent source pixels in the right-hand headlamp window. This is a comparison of JPEG values after tone mapping. It cannot establish luminous flux. The selected result stays within 2% at 225 and 235 but still lacks roughly a third of the brightest area at 250. The streaks and exact shape of the film glare remain open.

A second check projected the plate interior onto the rear browser capture. The median encoded luma changed from 26.74 to 200.19 with power. The low and high deciles with power were 140.69 and 219.04. The plate and the stop lights use separate circuits.

## Repeating the checks

1. In `apex/cars`, use `python src/wingo_measure.py --report` with the fitted car files available. The saved lenses keep the baseline fixed. `--save` re-fits them. `wingo_layout.py` holds the final parameters after the fit and the clearance edits.
2. Build both meshes using `APEX_CANDIDATE_DIR=revision06 RAYS=76 THREADS=3 python src/pack.py 4096 2` and the same invocation with size 1024 and 36 rays. The exporter uses atomic replacement. Use the car build environment and assets listed in the repository build guide.
3. From `apex`, run `python tests/wingo.py` and `node tests/check.cjs cars/revision06/Wingo.glb cars/revision06/2.glb`. The optional `--screens` comparison uses the local browser captures. `tests/wingo_image.py` also needs the original close-ups in the local library. The repository includes the measured values and model-only captures.

## Still open

The dark window reflections, exact livery edges, underside of the tall wing, rear bumper aperture, hood vents, jet shape, motion blur, chassis outline and intensity of the ground lighting still need inspection on the circuit. The static QA scene uses the game light and camera effects on a separate stage. These comparisons do not establish a one-to-one film match. The candidate is kept separate from the released checkpoint, its Drive ZIP and its website.

## Race detail

At the same 810 × 486 browser resolution the race mesh retained 99.47% of the master’s white headlight area, 91.21% of the warm rear lamp area, 97.99% of the green whole-car mask and 98.34% of the green blade mask. The thresholds appear in the screen test. The rear lamp coverage is the weakest of these checks. The comparison uses stand-alone meshes. Packed delivery and the race scene still need separate tests.
