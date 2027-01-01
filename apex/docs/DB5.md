# Aston Martin DB5 · Front coachwork

1 January 2027 · Workshop 06 · Car 10 · Silver Birch

[48 matched views](../media/updates/2027-01-01-0246-10.jpg) · [Detailed model](../road/revision06/10-master.glb) · [Race model](../road/revision06/10-race.glb) · [Camera estimates](DB5Cameras.json) · [Measurements, checksums and exceptions](DB5Study.json)

The previous car had a high, blunt chrome blade, a bonnet badge too far up the panel and raised lamp assemblies. The new front forms one curved pressing around six openings. The leading edges of the wings now roll over two independent layers of lamp glass. Each flank has a separate vent cut through the side panel.

## What changed

- Eleven rolled grille blades span seven vertical supports. The upper corners turn back into the leading edge of the bonnet. The blades sit inside a polished surround with a dark joint, with radiator fins behind them.
- A clear sloping cover seats under a narrow stainless ring on each wing. The mounting hardware includes three screws, a lower clip and a rubber seal. Behind the cover is a round, fluted sealed beam with a reflector, shield and central bulb. The small white position lamp below has a chrome cup and concentric glass ridges.
- A swept bumper changes section over the corners. The vertical overriders have a split bead and packing around the blade. The cooler and the two smaller openings beneath the bumper have their own walls.
- The scoop has a rolled edge, throat and raised skin on the bonnet. The David Brown wings and two Superleggera scripts use drawn artwork with solid bevels. A chrome spear crosses each wing vent. Each sill has a dark two-level badge with raised DB and 5 strokes.
- The detailed model uses a 4,096 × 4,096 atlas. The race export downsamples that atlas to 2,048 × 2,048. The studio comparisons use the two detailed models. The exposure and camera are fixed within each pair.

## How to read the evidence

These measurements compare projected component edges, in pixels, against manual outlines on 1,070-pixel working frames. Lower is closer. The score averages nearest contour distances in both directions. An outline has equal weight whether it describes a small badge or a long bumper. The before column is the published 05 model. Trial is the first front revision. A second intermediate model reached 2.71 px before the last changes to the crest, vents and lower intake.

| Component | Outlines | Before | Trial | Current | Improved |
|---|---:|---:|---:|---:|---:|
| Clear covers | 16 | 4.68 | 4.47 | 3.44 | 10 |
| Inner lamp glasses | 8 | 3.56 | 3.08 | 1.95 | 7 |
| Small position lamps | 16 | 5.07 | 2.50 | 1.40 | 16 |
| Grille rim | 8 | 3.39 | 2.41 | 2.38 | 8 |
| Bumper blade | 5 | 9.31 | 2.56 | 2.52 | 5 |
| Cooler mouth | 2 | 4.12 | 4.50 | 3.98 | 1 |
| Bonnet emblem | 9 | 38.22 | 4.55 | 2.36 | 9 |
| Windscreen control | 2 | 3.17 | 3.17 | 3.17 | 0 |
| **All outlines** | **66** | **9.34** | **3.40** | **2.43** | **56** |

The emblem's large correction affects the headline average. Excluding the emblem and windscreen, 47 of 55 front outlines improved and the mean fell from 4.84 to 2.41 px. Across the 40 lamp outlines the mean fell from 4.61 to 2.33 px. Both the race and detailed versions reached 2.43 px overall. Overlap increased from 0.453 to 0.625 for the detailed model.

The full results retain the ten weaker outlines. Six are fairings in oblique views. One elevated view of a distant cover rose from 3.62 to 5.33 px. One beam and the cooler mouth also got worse head-on. The two control windscreen deviations are each under 0.01 px of change. Inspect the lower corners of the windscreen and the plan curvature of the lamp rims next.

### What these numbers can establish

The ten fitted cameras use 260 hand-placed image points, EXIF where available, approximate focal lengths elsewhere, bilateral symmetry and nominal wheel positions. The camera and the mesh share some fitting points. The study measures alignment. Independent validation and a millimetre survey would require separate evidence. Estimated stations are intermediate constraints. The final surface has to join the side, enclose the lamps and remain smooth. Seven previously registered views and 31 detail crops complete the 48 comparisons. Crops do not increase the number of independent photographs.

The selected references are in the [photo catalogue](ReferenceLibrary.json). Additional groups are recorded in the [supplement](RoadReference06.json). The private edition presents the reference view alongside each render pair. The public edition carries the renders, traces, source identifiers and study. Source imagery is excluded from the GLBs and from the public review sheet.

- **Gooding 2021** · The [low front](https://media.goodingco.com/image/upload/c_fill,g_auto,q_90,w_1590/v1/Prod/PB21%20-%20Pebble%20Beach%20Auctions%202021/719_1965%20Aston%20Martin%20DB5/1965_Aston_Martin_DB5_005_tfnhjo) and both quarters, good65-000, 006, 007 and 008, guide white pilot lamps, overriders and the unobstructed lower intake. This is a left-hand-drive example. The project retains its existing driving position and the two mirrors seen on the press car. The front registration board has been omitted to expose the cooler.
- **Collecting Cars** · The [silver 1963 car](https://images.collectingcars.com/016416/edited-3685.jpg) supplies the gate and close details including db63-010, 012, 014, 016, 019, 023, 042 and 078. The [green 1965 car](https://images.collectingcars.com/019480/DSC02587.jpg) supplies the alternative front corners, db65-035, 036, 074 and 075, and the script and side badge in 086 and 090. Both have modifications. Use their shared bodywork. Exclude the engine conversion, different auxiliary lamps and private registration marks when deciding the game specification.

## Export checks

Both GLBs passed the validator with zero errors and warnings. The detailed mesh has 725,276 triangles, the race mesh 476,554. The stored body envelope is 4,570 × 1,676 × 1,320 mm with a 2,489 mm wheelbase. Agreement with these authored dimensions says nothing about the precision of the intervening panels.

The glass test clips projected front and inner glass triangles against one another and evaluates their fore-aft separation at each overlap vertex. The closest gap changed from 85.53 to 19.32 mm on the master and from 85.58 to 19.39 mm on the race model. Both lenses remain within the cover footprint to rounding. The measurement covers only the glass surfaces. It excludes the seal, reflector housing, beam photometry and physical verification on an actual DB5.

The tests report 196 electrical combinations per DB5, no unpaired window or open rail edges, 9.149 mm minimum wheel-to-caliper clearance and 0.0002 mm maximum badge mounting residual on each mesh. The road rig was exercised at both model levels. These are checks of the game representation.

## Reproduction

Run the checks from `apex` with the road modelling environment available. The saved trace checks require no photo download. The full replay needs the compiled silhouette rasterizer. It operates on the GLBs and saved measurements. The studio renderer also needs its headless OpenGL environment.

```sh
python tests/db5.py
python tests/db5.py --recompute
python tests/porsche_lights.py 10
python road/db5_view.py road/revision06/10-master.glb dev/db5-review G Q K A D lights pilot crest
```

To regenerate the public comparison without any photographs, first run the replay above. Then use `python tools/db5-review.py --renders` and `node tools/interval.cjs dev/reports/2027-01-01-0246-10.json`. These commands generate the 48 pairs and the study sheet. The private layout separately requires local access to the listed photographs.

The model source is [db5.py](../road/db5.py), with the common [panel trimmer](../road/pressing.py) and [enamel artwork](../road/insignia.cjs). Rebuild the atlas with `APEX_COACHWORK=6 node road/insignia.cjs 10`. Export a separate draft with `RAYS=8 THREADS=3 python road/db5.py dev/db5-test.glb 2`. Detail 1 produces the race geometry. The saved builds use 64 and 30 occlusion rays for master and race respectively.

## Remaining work

The rear quarters, cabin, mirrors and shut engine bay still require their own passes. Check the brightness and optical depth of the covers in track lighting, the scallop outside the grille, the bonnet leading edge, wing highlights, door cut lines and glass. Repeat matched views on the packed racing models. This work is a candidate for checkpoint 06. Checkpoint 05 remains the deployed game.
