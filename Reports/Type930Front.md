# 930 Turbo S · Bonnet, lamps and side details

1 January 2027 · Workshop 06 · Slot 9

[Before and after, 38 views](../media/updates/2027-01-01-0116-09.jpg) · [Previous rear study](Type930.md) · [Cameras and points](Type930FrontCameras.json) · [Measured results](Type930FrontStudy.json)

The upright, 330 PS four-speed WLS remains the driving specification. The red 1989 British Limited Edition supplies a visual guide to the shaped spoiler, lamp bowls, ducts, wheels and trim. The British car has right-hand drive. The game mesh keeps left-hand drive. The combination is a modelling choice. Different 930s have different equipment, including transmission, bodywork and oil cooling.

## How the nose changed

The previous workshop export combined a newly made rear with the leading panels from 05. At the front, the two painted faces stopped short of the bumper. The lamps looked like black rings on a flat shelf. A duplicated bonnet seam, missing painted strips between the intakes, block-like indicator ends, outboard auxiliary lights and a misplaced crest were visible even without magnification.

- The front wings and bonnet now share a continuous curved surface. A lower central valley rises into the fresh-air inlet. There is one shut line per side and a rolled edge above the top bumper strip.
- Two inclined lamps have body-colour retainers, a dark seal, a lower screw, a bright seat, a separate dome and groups of optical flutes. Reflector normals break up the reflected light. The simulated prisms approximate the appearance, without a measured photometric distribution.
- Two narrow apertures are cut through the painted front skirt. Each has rolled returns, diamond mesh and a darker surface behind. Auxiliary lamps have a black frame, reflector, glass, edge ribs and screws. Raised amber prisms follow the impact bar around the corners.
- The flag mirrors have tapered supports and base joints. Two articulated wiper shapes meet the glass. Three thin guides cross each side duct. The red Fuchs-style wheel centres have five through-openings, raised spokes, dark fasteners and a turned outer dish. Narrow sill trim exposes the red panel underneath. Light seats replace the brown front seats.
- A low section of the first revised bonnet intersected a wheel liner. The new inner return has extra stations and follows the underside of the bonnet. A global change to window width made the rear fit worse. The last revision narrows the effect to the front pillars and rechecks the rear.

## Sources, observation and uncertainty

All 16 source photos used in the comparison are from [the reviewed library](ReferenceLibrary.json) and [the additions for 06](RoadReference06.json). Source links, use limits and digests remain with each record. The private sheet includes the photographs. The public sheet contains the geometry renders and measured lines. No donor photograph is an in-game vehicle texture. The artwork is 4,096 pixels square, including the emblem and fictional registration. Its size does not describe the resolution of every source detail.

| Photographs | Use |
| --- | --- |
| Collecting Cars, le89-008 and 000 | Low and high frontal views. Glass edges, lamp spacing, number plate, central grille, painted returns and base of the windscreen |
| le89-007, 014, 015 and 017 | Obliques. Wheels, spoiler depth, crest and indicator offsets. A wall occludes the wheels in 015 |
| le89-018, 020 and 022 | Near views. Local cut lines and lens seats. The pose for 020 has the largest residuals |
| le89-001, 002, 006, 009 and pr89r-003 | Reuse of earlier locked camera estimates. The standard Turbo has other lower trim |
| Richmonds, rs930b-002 and rs930e-006 | Blue 1987 and white 1985 cars. Exclude market-specific trim. Their main lamp outlines were withheld from camera fitting |
| Additional close studies, le89-024, 026, 028, 030, 032, 034, 036, 038, 040, 042, 070, 076, 078, 082 and pr89r-055, 056 | Lamp projection, washer, screw locations, side return, mirror, interior, vanes, wheels and bumper construction. The non-LE cars have different fog-lamp carriers |

Independent markings in two frontal, four oblique and three near views constrain a shared set of body points. The camera fit uses nominal sensor width, lens focal length, available cropping information, height and axle priors and a nominal 520 mm plate. The physical centre of each wheel is distinct from the centre cap. The model of perspective omits individual camera distortion and does not recover surveyed dimensions from photographs. A separate ellipse fit informed the rake and radii of the glass. The older oblique camera estimates remain locked, even when they disagree.

Both stages use identical poses and materials are segmented directly from each GLB. Each visible lens is assessed separately, excluding the bezel. Centred crops reduce computation without changing the image coordinate system. Every outline gets the same weight. Distances run both ways between the two outlines. The main images are 1,120 pixels wide, earlier obliques 800. The machine-readable log also expresses errors per 1,000 pixels of image width. Some landmarks and annotations describe the same parts, so this is partly a fit score. The studio reflections do not reproduce a specific photographic environment.

## Results

| Area | Traces | Earlier px | Current px | Improved |
| --- | ---: | ---: | ---: | ---: |
| Master front | 62 | 7.020 | 1.976 | 56 |
| Main glass | 25 | 2.964 | 2.428 | 19 |
| Amber covers | 11 | 11.864 | 1.688 | 11 |
| Fog lamp glass | 13 | 7.507 | 1.692 | 13 |
| Plate | 6 | 3.185 | 1.354 | 6 |
| Crest | 5 | 21.239 | 1.841 | 5 |
| Windscreen | 2 | 3.862 | 1.960 | 2 |
| 1985 and 1987 lamp check | 4 | 1.405 | 1.321 | 2 |
| Older oblique camera check | 6 | 3.707 | 4.229 | 3 |
| Master rear and side retest | 34 | 4.126 | 4.098 | 4 |
| Race front | 62 | 7.023 | 1.977 | 57 |
| Race rear and side retest | 34 | 4.126 | 4.098 | 5 |

The 1985 and 1987 checks and the older oblique checks are subsets of the main glass total. The rear and side retest uses 34 additional traces from the preceding study. Many of those body surfaces are unchanged. The fitted frontal views improve more than the older oblique estimates. The largest remaining deviations are around the earlier camera fits. Do not interpret these pixel distances as millimetres or percentages of completion.

The first revised liner had 216 above-skin samples with up to 5.24 mm of breakthrough. Revised vertical ray tests at the liner vertices and inside the triangles use the actual exported paint mesh. The sampling range covers 635 to 1,255 mm aft of the front, spans of 338 to 716 mm each side, and heights over 653 mm. These gaps are local vertical distances.

| Export | Triangles | GLB bytes | Minimum wheel gap to caliper | Liner samples | Minimum bonnet gap |
| --- | ---: | ---: | ---: | ---: | ---: |
| Master | 865,207 | 26,121,836 | 12.928 mm | 16,662 | 10.353 mm |
| Race | 654,863 | 19,215,124 | 12.926 mm | 11,604 | 7.674 mm |

Both GLBs passed glTF validation with zero errors or warnings. Their nominal body dimensions, axle positions and track widths match the inputs at the 0.001 mm reporting precision. This checks the authoring pipeline, not the true dimensions of every panel on an actual car. Wheel, glass, roof, mounted trim, rear surface orientation and 196 light states passed on each export. The exact pre- and post-change traces, regressions and hashes remain in the measured results.

## Reproduce the exports

The two controls are the rear revision at commit [bceba6d](https://github.com/Thor2709/Cars-Racing/commit/bceba6dc7b31b416ca0be2701f3ff97ca1bfb96a). The earlier commands in Type930.md reproduce that stage. Use different output paths for a local comparison. From the apex folder, with the normal authoring dependencies installed, the current sequence is

```sh
APEX_COACHWORK=6 node road/insignia.cjs 9
python road/type930_front_view.py
python road/type930_front_check.py
THREADS=3 RAYS=30 python road/type930_nose.py road/revision06/9-race.glb 1
THREADS=3 RAYS=64 python road/type930_nose.py road/revision06/9-master.glb 2
node tests/check.cjs road/revision06/9-race.glb road/revision06/9-master.glb
for level in master race
do
    input=road/revision06/9-$level.glb
    output=dev/road06/face-$level
    python road/type930_front_check.py "$input" "$output/measures.json"
    python road/porsche_check.py 9 "$input" "$output/audit.json"
    python road/type930_check.py "$input" "$output/metrics.json"
    python road/type930_wells.py "$input"
done
python tests/porsche_lights.py 9
PX=1860 python road/type930_front_view.py road/revision06/9-master.glb dev/road06/front6 U J K N O P B E pgd pgf pgg pgh pgi
```

The combined log also includes intermediate trials from the working directory. Those rows are retained in the JSON so that comparisons do not depend on a private cache of discarded iterations. The study does not evaluate lamps in motion or on the night track. Steering clearance at all loads, material response under track lighting, closer alignment of the oblique views, engine internals and an opening cover remain open. Checkpoint 05 is the current playable version.
