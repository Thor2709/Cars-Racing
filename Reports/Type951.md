# 944 Turbo S · Pop-up headlights and front panels

1 January 2027 · Workshop 06 · Slot 8

[38 comparison views](../media/updates/2027-01-01-0146-08.jpg) · [Registered cameras](Type951Cameras.json) · [All measurements](Type951Study.json) · [GLBs at this stage](https://github.com/Thor2709/Cars-Racing/tree/4c08492ce6a927bcc2b843ee7bd901a0797d1b6d/apex/road/revision06) · [Revised front and rear](Type951Tail.md)

The 1988 Porsche 944 Turbo S remains left-hand drive in Guards Red with a European bumper. In the earlier version, the game hid both lamps at the closed stop. A sheet of painted bodywork ran underneath. It had two conflicting shut lines. The upright lamp sat high on the wing, and the auxiliary lamps looked like identical boxes.

## What changed

- The hinged assembly now includes the painted lid, folded rim, shroud, screws, optical bowl, stepped retainer and convex glass. The same rigid part closes the aperture. Its pin is an estimated 319.5 mm from the nose and 688.5 mm above the ground. The lift is 0.965 radians, about 55.3 degrees. These are modelling choices from the photographs. No factory hinge drawing was available.
- Both wing openings are cut through the shell. A dark, expanding return clears the rear of the reflector. The main beam stays off initially. The electrical test verifies the interlock, including a change of viewing mode.
- The raised H4 lens has vertical flutes, a separate lower pattern, a fan of etched guides, a raised H4 mark and a clear outer surface. The indicator occupies its own rounded recess. An inboard reflector and an outboard fluted light sit behind the same lower cover. High beam and fog use separate circuits.
- The bumper has two narrow air slots with rolled edges, support ribs, a centre opening, a plate bridge and two washer nozzles. A new bonnet surface meets the front wings and has two pressed lines running back towards the windscreen. The glass opening is wider at the bottom.
- The seven windows of the Club Sport wheels and their finish changed. A moulding in the body colour replaces the heavily outlined side strip. The repeater sits ahead of it.

## Through the lift

The [Three.js rig](../build/rig.js) reads the hinge travel from the GLB. The studio renderer applies the same eased rotation around the exported pivot. Frames show progress through the normalised switch travel. The 05 cover disappears at rest. Reflections and brightness here are studio shading, with no road projection or headlight bloom.

| Lift | 05 | 06 workshop |
| --- | --- | --- |
| 0% | ![Earlier, 0 percent](../media/road/06/951-before-000.jpg) | ![Current, 0 percent](../media/road/06/951-after-000.jpg) |
| 25% | ![Earlier, 25 percent](../media/road/06/951-before-025.jpg) | ![Current, 25 percent](../media/road/06/951-after-025.jpg) |
| 50% | ![Earlier, 50 percent](../media/road/06/951-before-050.jpg) | ![Current, 50 percent](../media/road/06/951-after-050.jpg) |
| 75% | ![Earlier, 75 percent](../media/road/06/951-before-075.jpg) | ![Current, 75 percent](../media/road/06/951-after-075.jpg) |
| 100% | ![Earlier, 100 percent](../media/road/06/951-before-100.jpg) | ![Current, 100 percent](../media/road/06/951-after-100.jpg) |

## What the photographs establish

The comparison uses 20 distinct files from the [original library](ReferenceLibrary.json) and [reviewed additions](RoadReference06.json). The camera file retains their identifiers, optics and registration errors. The source records give the individual URLs, SHA-256 and use limits. Full private comparisons belong to the Drive review. Public images use the rendered meshes and hand-traced measurements.

| Views | Evidence | Limits |
| --- | --- | --- |
| U D N O J K | The same 1989 UK Turbo with M030, both headlight positions and close views of the wing, aperture, washer and lower lamps | Related European shape. Its colour, registration, driving position and model year do not set the 1988 specification. |
| A B C E | US 1988 Turbo S, raised and closed | Check common surfaces. Exclude impact pads, covers, plate, ride height, side markers and glare. |
| F G H | Three additional Australian-market Turbo views from Richmonds | Shared lenses and panel proportions only. These are related cars. |
| pgd | Existing low US quarter camera | Check both lamp windows. The bright border makes the cut-off uncertain. |
| pgc pge pgf pgg pgh pgi | Earlier side, front and rear perspectives | Visual controls. No points from these six views are counted in the front table. |

The six UK photos have one joint fit with bilateral symmetry, focal lengths from the source files and soft constraints on the estimated panel stations. The other frontal cameras register to the same features, which include the crest and indicator centres. They are additional views of similar hardware, not an independent survey. The old oblique camera stays fixed. Each camera is reused unchanged on the earlier and revised meshes. Some details use a crop from a wider image. A larger crop cannot recover missing optical detail.

The check projects the exported GLB surfaces and measures the nearest edge in both directions at twice the working resolution. Each traced outline counts once. The six UK and seven additional front cameras use 1,072-pixel-wide copies. The older oblique uses 800 pixels. The JSON also reports normalised errors per 1,000 pixels of image width. A result of one pixel can still hide a significant depth error. It also says nothing about paint colour, specularity or perceived realism.

## Results

| Area | Count | Earlier px | Revised px | Improved |
| --- | ---: | ---: | ---: | ---: |
| Detailed model | 66 | 8.527 | 1.472 | 64 |
| Raised lamp glass | 9 | 16.473 | 2.742 | 8 |
| Indicator covers | 24 | 8.394 | 1.089 | 24 |
| Lower cluster covers | 15 | 6.850 | 1.779 | 15 |
| Windscreen | 2 | 3.961 | 2.068 | 2 |
| Number plate | 4 | 10.293 | 0.900 | 4 |
| Crest | 12 | 5.103 | 0.996 | 11 |
| Race model | 66 | 8.530 | 1.472 | 64 |

All 33 UK outlines improved. Thirty of 31 outlines on the US and Australian front views improved. The crest in view F moved from 1.11 to 1.33 pixels. Both low-angle lights remain in the results. The nearer one improved, while the far lamp worsened from 1.40 to 7.42 pixels. Recheck that depth using a second low view with the lamps off.

The first scored revision averaged 1.660 pixels. Moving the hinge and widening the screen reduced it to 1.478. The latest pass improved the indicators but slightly worsened the lower covers, from 1.55 to 1.78 pixels. The master and race variants both improved 64 of the 66 contours.

## Mechanical checks

A small Rust triangle-intersection test builds a spatial tree over the fixed body and walks the rotating triangles against it. The test considers the two face normals, cross products of edges and in-plane separating directions. One early draft crossed the paint at all seven poses in its initial sweep. After the pivot moved and the back of the well opened, the complete model still hit a short strip at the inner corner in 12 of 17 sampled positions. The shortened strip clears the cover.

| Export | Triangles | GLB bytes | Wheel to caliper | Intersections |
| --- | ---: | ---: | ---: | --- |
| Master | 729,633 | 22,312,496 | 5.030 mm | None in 242 poses |
| Race | 553,125 | 16,386,796 | 5.030 mm | None in 242 poses |

Both exports passed glTF validation with zero errors and zero warnings. The two lamps each passed 121 evenly spaced angular positions on each export. This is a sampled check of the nearby fixed shell, including the trim. It does not certify continuous mechanical clearance, lamp self-contact or clearance from future engine components. The clamps on the body envelope, wheelbase and track targets passed at the 0.001 mm reporting precision. Glass boundaries, roof joints, mounted details and rolling assemblies passed their local checks. Each export also passed 196 lighting states for this car and 90 frames of switching.


## Reproduction

Use the normal authoring dependencies and the checkpoint 05 controls in `road/output` and `road/models`. Use separate folders for these controls after promotion. From `apex`, the following commands reproduce the main checks.

```sh
mkdir -p dev/road06
rustc --edition 2024 -O --test road/intersection.rs -o dev/road06/hingetests
dev/road06/hingetests
rustc --edition 2024 -O --crate-type cdylib road/intersection.rs -o dev/road06/hinges.so
python road/type951_view.py
python road/type951_check.py road/output/8.glb dev/road06/old8/score.json
python road/type951_check.py road/models/8.glb dev/road06/old8-r/score.json
THREADS=3 RAYS=30 python road/type951.py road/revision06/8-race.glb 1
THREADS=3 RAYS=64 python road/type951.py road/revision06/8-master.glb 2
node tests/check.cjs road/revision06/8-race.glb road/revision06/8-master.glb
python tests/porsche_lights.py 8
for level in race master
do
    input=road/revision06/8-$level.glb
    output=dev/road06/8-$level
    python road/type951_check.py "$input" "$output/score.json"
    python road/porsche_check.py 8 "$input" "$output/audit.json"
    python road/type951_motion.py "$input" 121 --out "$output/motion.json"
done
python road/type951_table.py
PX=1130 python road/type951_sequence.py
PX=1840 python road/type951_view.py road/revision06/8-master.glb dev/road06/u86 U D K glass holder J lid housing aux lamp jet crest valance air N O sides front pgh profile pgd pgg lights beam closed shut F fog G bumper H tabs pgc pge pgf pgi other rear
```

The results file also preserves the intermediate design trials. The comparison script can reuse stored trial results from this file when building the table outside the workshop. The script does not need the original photographs to measure GLB edges. The earlier and revised panels each need their own GLB.

The [rear study](Type951Tail.md) now covers the hatch, spoiler, rear lighting, exhaust and bumper. Check the wheel faces and lower grille under track lighting, too. The engine cover is fixed and the engine bay is unfinished. The complete Three.js release remains at checkpoint 05 while the workshop builds, controls, traffic changes, sky and performance are tested together.
