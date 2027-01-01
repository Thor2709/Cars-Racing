# DJ · speaker and hatch study

31 December 2026 · Development model for checkpoint 06. Checkpoint 05 is still the version on Sites.

[Inspection gallery](../media/film/06/dj/) · [High-detail GLB](../cars/revision06/DJ.glb) · [Race GLB](../cars/revision06/1.glb) · [Full comparison](../media/updates/2026-12-31-1846-01.jpg)

The current GLBs include revision E. The first rebuild, called D below, is retained in [the previous commit](https://github.com/Thor2709/Cars-Racing/tree/8fb85ca1f6bee6e4bd094a8cf37b4ceb01664474/apex/cars/revision06). [23 additional comparisons](../media/film/06/dj/lighting/) and the [second review](../media/updates/2026-12-31-1916-01.jpg) compare D with E.

## What changed in D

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

## Export checks for D

Asset | Indexed triangles | File bytes | Moving bass vertices | Minimum side gap | Minimum sampled rear cover gap
---|---:|---:|---:|---:|---:
High detail | 564,978 | 39,447,592 | 15,827 | 4.38 mm | 12.83 mm
Race | 276,650 | 12,197,900 | 8,704 | 6.12 mm | 13.57 mm

Both assets keep 21 drivers, 63 moving sections, the four expression and bass channels, two headlights, two rear lamps, two jets and 17 glow locations. Mirroring and grouping use 13 of the renderer’s 14 close-range lighting entries. The master includes a 4,096 square atlas. The race model uses a 1,024 square main atlas and separate detail maps. These figures describe texture dimensions and do not imply new film detail.

[Clearance data](DJClearance-D.json) measures deformed rest positions in the generated model. The side test covers 17,040 lens vertices on the master and 4,816 on the race version. The rear test covers 41,510 and 14,463 samples. The rear lamp faces have at least 21.7 mm to the backing. The ribbed housing extends through the acoustic lining into the cabinet. Its signed depth is recorded separately and is negative. This is an inset render assembly without a manufactured internal cutaway. The test does not measure every possible self-intersection, the hidden mechanisms or deformed contact under a crash.

## Lighting limits in D

The night captures use the game’s Three.js vehicle shader, timed lamps, flame shader, local lights, half-float lens passes and exposure in a controlled test space. The fixed key follows the game’s Moon direction. A separate studio rim light, floor and reflection card make the parts readable. These are inspection scenes, separate from the playable circuit. The paired images use the same host, lens, camera, time and light state.

In the smaller circular centre masks, pixels with all three encoded channels over 88% rose from 1.2% to 25.3% in the close view. The reference has none under the same threshold. The light guides need a further reduction in white clipping. Their appearance, ring hue and dot pattern still differ. [Colour check](DJColour.json) records the violet and cyan masks and the result of switching the lamps off. It is sensitive to exposure, motion, variation in material and reflections. It cannot establish calibrated luminance.

## Revision E · lamp colour through the side glass

The side centres had become nearly white under bloom. I tried [18 paired settings](DJLightingTrials.json) on D in the game renderer. The trial score adds the average absolute error of the three median RGB channels to 84 times the difference in near-white fraction and 20 times the difference in target-colour fraction. Each circuit has its own comparison. The lowest scores came from trial 17 for the hub and 11 for the ring, counting from zero. E combines those two colours with a wider cyan face, slimmer violet rim, deeper slot and revised standoff. The resulting light passes through the same printed glass.

Frame | Centre D → E | Rim D → E | Near-white centre area D → E
---|---:|---:|---:
2260 · selection view | 80.26 → 25.23 | 53.68 → 6.59 | 25.32% → 0%
2255 · same take | 76.29 → 23.02 | 38.47 → 8.48 | 24.37% → 0%
2320 · different moving view | 61.89 → 18.06 | 38.89 → 25.08 | 27.09% → 0%

A smaller score indicates a closer screen colour. [Rechecking each view](DJLightRevision.json) with 10% smaller and 10% larger masks kept all six comparisons in the same direction. In frame 2260 the violet median went from (220, 57, 251) to (122, 4, 247), near the film’s (128, 6, 243). Violet coverage fell too far, from 68.2% to 38.5% against 51.4% in the film. The selected centre median is (121, 215, 228) against (109, 253, 245). The rear cabinet remains a control. The next work includes the printed pattern, warm band, reflections, brightness of the centre, outer wing surface, wheel stance and expression.

The [new clearance test](DJClearance.json) reports 6.55 and 11.60 mm at the two sides of the high-detail model and 7.98 and 13.22 mm in race detail. Both pass the same glTF, count and movement checks. The new master is 39,447,588 bytes, with the same triangle and moving vertex counts. The race file remains 12,197,900 bytes.

### Detail used during play

[Four additional pairs](../media/film/06/dj/race/) compare E’s master and race geometry through identical Three.js lenses. Across the wide frame the average channel difference is 1.45 out of 255. The rear cabinet has the highest difference, 3.60, with 4.90% of the full frame changing by more than 25 in at least one channel. The background is included, so inspect the close-ups before judging detail retention. See [the raw results](TunerDetail.json).

## Repeat the review

Use the D source revision linked above to regenerate the older images. For E use the current source and substitute `e` for `final` below. For the colour study render both at the same fixed exposure with `FX=1 PX=770 node tests/film-stage.cjs dj 1 final,e "macro track small otherstack wide press tail plate:off"`. With the local frame library staged, run `python tools/dj_revision.py` and `python tools/film_record.py djlight`. For the original trial bank use `CABINET=1 FX=1 PX=675 node tests/film-stage.cjs dj 1 final "macro"` with the D assets and `python tools/dj_trials.py --save`.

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
