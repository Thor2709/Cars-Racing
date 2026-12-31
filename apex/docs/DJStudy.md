# DJ · speaker and hatch study

31 December 2026 · Development model for checkpoint 06. Checkpoint 05 is still the version on Sites.

[Inspection gallery](../media/film/06/dj/) · [High-detail GLB](../cars/revision06/DJ.glb) · [Race GLB](../cars/revision06/1.glb) · [Full comparison](../media/updates/2026-12-31-1846-01.jpg)

## What changed

The starting mesh belongs to the eight cars supplied through Drive. Its source information is embedded in both GLBs. The comparison starts with the actual checkpoint 05 master. The new model revises the speaker system, glazing and light guides. The body and running gear still need further work. No site, tyre, engine sound or track change is represented in this comparison.

- Repositioned the two small speakers in each quarter window. The larger pair set the camera. Built split cyan lenses with rounded ends, four separate violet light pipes and darker bridges. Adjusted the glass standoff, retained the printed pattern and closed the returns behind both windows.
- Rebuilt the ten upper rear and three lower speaker faces. The cross braces frame pale annular lenses. The lower bank sits slightly lower. The arch now has alternating rib finishes, a lower record spindle and a second inner green line. The diaphragm, surround and dust cap share a bass deformation. The mounting hardware stays fixed.
- Formed a shallow curved rear cover, set the arch deeper into the cabinet, closed the recess, and extended a light guide around the shoulders and exhaust cutout. Added the blue rear edge of the wing, light on its inside faces and short returns at both rear wheel arches. The original red stop lamps, amber indicators, pipes and flame simulation are retained.
- Removed translucent printed glass from the ray set used to bake contact shadows. One trial hid the smallest speaker behind the left side of the backing. Another left the arch and spindle sticking through the rear cover by roughly 7 cm. Both outer intersections were corrected before the final exports.
- Added independent candidate exports and a repeatable Three.js light test. Counting the index buffers exposed an overcount in the export summary. Future counts exclude the collapsed triangles rejected before writing.

## What the images establish

Sources are restricted to the fixed [library](ReferenceLibrary.json) and [shot log](../refs/film-checks.psv). The side close-ups have the highest priority for the printed glass and lens shapes. The moving shot checks a different camera. The two promotional rears supply weak evidence for fine measurements. The full front uses the earlier [body camera](FilmAngles.json) for promo06-061. A glass pattern, body roll, steering, expression, rendering and lens effects differ between the references and the test stage.

The reported numbers are mean distances from manually marked centres in the original source pixels. A smaller value is better. Each row uses one frozen camera for both bodies. The two large side units and violet radii determine each side lens. Neither of the smaller centres participates in camera fitting. The two amber lamps and ten upper rear speakers set the rear poses. The lower three units, spindle and four stop strips are scored. These are design comparisons. They cannot establish physical millimetre accuracy.

Frame | Pixels in source | Scored locations | Live | Test
---|---|---|---:|---:
2260 | 1,920 × 800 | 2 small side hubs | 26.36 | 2.46
2255 | 1,920 × 800 | Same take five frames earlier | 32.07 | 6.69
2320 | 1,920 × 800 | 2 hubs from a different moving view | 8.55 | 6.81
064 | 1,388 × 781 | 8 rear marks | 7.67 | 6.48
060 | 1,422 × 800 | 8 distant rear marks | 2.54 | 2.38

All five means fell. The lower hub in the separate moving shot got slightly worse. The pitch fit on 2255 reached its 12° bound. The 0.16 pixel gain in 060 is smaller than plausible annotation uncertainty. The screen-left red strips in 064 remain about 12 pixels from their marks. [Camera measurements](DJMeasurement.json) include all residuals. The user’s Drive sheet includes the matched photo crops. The repository gallery contains the generated renders.

## Export checks

Asset | Indexed triangles | File bytes | Moving bass vertices | Minimum side gap | Minimum sampled rear cover gap
---|---:|---:|---:|---:|---:
High detail | 564,978 | 39,447,592 | 15,827 | 4.38 mm | 12.83 mm
Race | 276,650 | 12,197,900 | 8,704 | 6.12 mm | 13.57 mm

Both assets keep 21 drivers, 63 moving sections, the four expression and bass channels, two headlights, two rear lamps, two jets and 17 glow locations. Mirroring and grouping use 13 of the renderer’s 14 close-range lighting entries. The master includes a 4,096 square atlas. The race model uses a 1,024 square main atlas and separate detail maps. These figures describe texture dimensions and do not imply new film detail.

[Clearance data](DJClearance.json) measures deformed rest positions in the generated model. The side test covers 17,040 lens vertices on the master and 4,816 on the race version. The rear test covers 41,510 and 14,463 samples. The rear lamp faces have at least 21.7 mm to the backing. The ribbed housing extends through the acoustic lining into the cabinet. Its signed depth is recorded separately and is negative. This is an inset render assembly without a manufactured internal cutaway. The test does not measure every possible self-intersection, the hidden mechanisms or deformed contact under a crash.

## Lighting limits

The night captures use the game’s Three.js vehicle shader, timed lamps, flame shader, local lights, half-float lens passes and exposure in a controlled test space. The fixed key follows the game’s Moon direction. A separate studio rim light, floor and reflection card make the parts readable. These are inspection scenes, separate from the playable circuit. The paired images use the same host, lens, camera, time and light state.

In the smaller circular centre masks, pixels with all three encoded channels over 88% rose from 1.2% to 25.3% in the close view. The reference has none under the same threshold. The light guides need a further reduction in white clipping. Their appearance, ring hue and dot pattern still differ. [Colour check](DJColour.json) records the violet and cyan masks and the result of switching the lamps off. It is sensitive to exposure, motion, variation in material and reflections. It cannot establish calibrated luminance.

## Repeat the review

Use the project’s standard mesh, texture and native tooling prerequisites. Work in a disposable candidate directory to retain checkpoint 05.

```sh
cd apex/cars
export APEX_CANDIDATE_DIR=../dev/film06/builds/final
RAYS=76 THREADS=3 python src/pack.py 4096 1
RAYS=36 THREADS=3 python src/pack.py 1024 1
python src/dj_measure.py --save
HI=1 PX=1440 python src/dj_render.py final
unset APEX_CANDIDATE_DIR
HI=1 PX=1440 python src/dj_render.py live
cd ..
python tests/dj.py dev/film06/builds/final
FX=1 PX=770 node tests/film-stage.cjs dj 1 live,final "macro tail far:jet press plate plate:off wide"
python tools/film_record.py dj
```

The optional colour study requires the locally cached frame 2260. The optional original camera fit requires all five locally staged frames. Neither step is required to use the exported GLBs and saved camera tables. Use the fixed IDs in the library. Do not replace a missing photograph with an unlabeled new source.
