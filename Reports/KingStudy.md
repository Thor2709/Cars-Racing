# The King · revision G

**Checkpoint 06 development model.** The private site still runs 05. [Open the matching views](../media/film/06/king/README.md) or download the [detailed GLB](../cars/revision06/The%20King.glb) and [race GLB](../cars/revision06/7.glb).

## Findings

The supplied model read well in front view. The larger misses were in the 43, the missing cover above it, the rear wordmark, hub depth and the way the painted fender moved over the tyre. The number now sits below the handle. Both digits have revised sides, corners and shadow. All 19 door samples are closer in the fitted side view. Of the 45 marks across 11 views, 40 moved closer. The raised centre of the new wheel is modelled separately from the five studs. The lettering remains stationary on the tyre itself and rotates with it.

[Projected points and export checks](KingMeasurement.json) include the full unfavourable results. Each row below is in pixels at the original resolution. The two columns share the same camera. Compare values within a row.

Area | Samples | 05 median | 06 median | Closer
---|---:|---:|---:|---:
Door 4 | 10 | 121.05 | 13.51 | 10
Door 3 | 9 | 101.15 | 20.86 | 9
Nose on banking | 2 | 23.41 | 2.93 | 2
Press | 2 | 27.71 | 14.32 | 2
Promo 053 | 2 | 23.57 | 12.68 | 2
Confetti | 2 | 29.53 | 27.09 | 2
Overhead | 2 | 36.15 | 22.88 | 2
High finish | 2 | 5.37 | 11.80 | 0
Fuel side lettering | 6 | 45.23 | 28.74 | 4
Opposite side lettering | 6 | 18.64 | 17.52 | 6
Rear numbers | 2 | 9.11 | 9.16 | 1

These marks guided the revision. They measure the projected graphic placement, with no independent physical scale. The digit corners and selected points of a curve are easier to locate than an edge blurred in motion. Letter samples track corresponding UV centres. The high finish line view and the two worse driver-side letters remain useful controls. The apparent shift of the nose figures is sensitive to how the camera sees the hood.

## Source and review

- Used the supplied slot 7 model. Attribution and source terms are retained in its GLB metadata. The comparative study is restricted to the 19 selected frames in [the frozen reference set](ReferenceLibrary.json) and [the frame index](../refs/film-checks.psv). The public gallery shows the created models. The owner edition uses source crops for visual comparison.
- Fitted 14 cameras from wheel, wing, seam, body, glass and roof supports. See [image measurements](../cars/king06.json) and [camera residuals](../cars/king06-camera.json). The 14 median support errors span 8.35–65.55 native pixels. Frame 00370 shows the door well but its window and door edges constrain the camera poorly. It has 65.23 px median camera error. The 01367 and 01374 views show the fender and the top of the tyre together. The 00392, 015 and 066 shots give opposite quarter and wheel checks. Most are partial views. The damaged body in 12211 was excluded from normal fit. A crop from the same image adds detail without adding an independent camera.
- Compared 75 neutral views and 60 registered crops, then 22 Three.js pairs across daylight, dark stage, controls and moving expression. Seven more comparisons use the race geometry and detailed geometry in the same renderer. The expression and steering of the reference are not forced onto the unposed studio views. The King has a passive rear strip. Neither the stills nor the existing race trim established powered headlamps, brake lamps or a visible exhaust flare. Brake and exhaust commands check that there is no stray glow.
- The compressed race asset is 3,449,520 bytes in the isolated trial. The 307,792-triangle detailed file uses a 4096 × 2048 paint and metal/roughness set, 4096-wide gaze and sidewall, and separate lettering. Smaller graphics use their own resolutions. The race file has 140,929 triangles and a 1024-wide main paint map. Both passed glTF validation with zero errors and warnings.

## What changed after inspection

1. Narrowed the resting mouth to a slit, removed the tooth stripe, moved both irises and revised the central eyelid notch. Smile is now asymmetric. Recalibrated blue gloss, paint grain, glare, front numbers and hood scale. Removed the stray orange traces under the old side lettering.
2. Replaced faded marks and brass dots with fitted cover plates, seals, fasteners and blanking discs. The first plate overlapped the 3. Further passes moved it away, added the dark recess behind the seam, shifted the filler across the C and adjusted the paired pipes. Reworked the nose ducts and red strip above the stepped rear bumper.
3. Rebuilt each steel rim as a rolled lip, tapered barrel and stamped dish, plus cap, five studs and valve. Replaced stray tyre symbols with the two blocks of lettering visible at rest. Removed the duplicated fixed axle, exhaust and suspension pieces. The new brake assembly remains on its own upright.
4. The initial strip was clipped at a UV seam. The following mesh covered all four unit squares but buried the P of Piston Cup by up to 8.98 mm after the fender changed shape. Revision G projects the strip onto the final body. At a second sampling pitch all four patches now sit above the metal on both files. The smallest measured separation was 1.58 mm in the detailed file and 2.37 mm in the race version. This offset prevents depth fighting. It does not estimate the real thickness of film lettering.

## Wheel travel and racing

The original right front tyre overlapped the floor with straight steering. Its worst margin at 41 rack settings was −47.91 mm. Narrowing the undertray exposed interference with the duplicate axle. Removing that obstruction passed the stationary check, but suspension compression still pushed the inside shoulder up to 43.58 mm into the arch. The final arch carries the main lift inboard. The visible lip, ducts, shoulder and stickers follow the same deformation.

The [steering study](KingSteering.json) gives worst static margins of +16.44 mm right and +21.48 mm left on both final files. The [120 Hz replay](KingPose.json) and [coverage test](KingCoverage.json) checked 64,026 front wheel positions in 15,969 single-class and 16,044 mixed-grid ticks. A rigid-pose bound transported the sampled tread clearance between measured poses. The Rust pass used a conservative 427 mm radius and a 30 mm cap on each witness. All 34 uncertain positions passed direct geometry retests. The smallest initial moving sample measured +17.562 mm. This covers the tested body samples and two driving traces, with no claim about every point in the mesh, every kerb or all steering and suspension combinations.

[The King trial](KingLaps06.json) finished 16 car-laps. The [eight-car set](FilmLaps06.json) finished 128 car-laps in 16 one-lap races with a 0.4395 m minimum edge margin. The original test labelled an excursion beyond the far edge as a hit. It did not measure contact between cars.

The new [contact replay](FilmContacts06.json) recorded **33,067 overlapping pair-steps**, 8,536 transitions into contact and 30,842 speed exchanges, with no barrier corrections. At 120 Hz, a pair can separate and immediately touch again. Multiple solver events can refer to the same encounter. The contact probe ran inside a temporary build. Every previously reported timing, margin and edge result was identical on replay. AI spacing needs correction before the next playable checkpoint.

## Reproduce

With the survey cache and credited model staged as in the build instructions, run from the cars folder.

```sh
python src/king.py
python src/king_measure.py
APEX_CANDIDATE_DIR=revision06 RAYS=76 python src/pack.py 4096 7
APEX_CANDIDATE_DIR=revision06 RAYS=36 python src/pack.py 1024 7
python src/king_markings.py revision06
cd ..
node tests/check.cjs 'cars/revision06/The King.glb' cars/revision06/7.glb
python tests/king_model.py --save
APEX_TYRE_ALL=1 APEX_TYRE_PROBE=1 python tests/trial_fleet.py docs/KingLaps06.json 7
APEX_CONTACT_PROBE=1 python tests/trial_fleet.py docs/FilmContacts06.json 0 1 2 3 4 5 6 7
```

The remaining visible work includes rear window tint and braces, the shape of the shadow along the rocker, wheel shading, the shoulder and upper arch in steep views, wing rake and pylon taper, nose marks from the finish line, precise rear script and unconfirmed small sponsor lettering. No full 1:1 match is established.
