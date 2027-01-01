# Zandvoort • Daylight around the lap

Workshop 06 B · 1 January 2027 · [The previous straight study](Straight06.md) · [Overview image](../media/updates/2027-01-01-0516-17.jpg) · [Camera parameters](Skylight06Cameras.json) · [Image measurements](Skylight06Readings.json) · [Per-structure data](Skylight06B.json)

![Gerlachbocht at driver height](../media/track/06/light/t02-b.jpg)

## Where the sunlight gets through

The outside of a grandstand had retained sunlit colour even at the back under the roof. A similar problem affected galleries, the pit awnings and the distant city skyline. The first three have identifiable surfaces and obstructions in the game. The city beyond the track is still a much simpler reconstruction.

A [Rust ray tracer](../track/access.rs) now tests the actual game triangles. It samples 24 directions in the upper hemisphere, a midday ray, a sunset ray and a dawn ray. It uses more samples on long or wide faces. The ray tracer also checks each spectator at torso level. Faces do not occlude themselves. People count as receivers only. A [shared placement function](../build/placement.js) assembles the event for both Three.js and the [offline calculation](../track/access.cjs). This preserves the barriers, animated cars, existing terrain masks and near-field shadow maps as separate systems.

The bake visits **100,204 four-sided surfaces and 87,997 spectator positions**. All 488,813 vertex and spectator records use one byte per channel. The resulting table compresses to 245,049 bytes with its batch description. The loader checks the ordered mesh and population names and counts. The build test also checks the geometry, the positions used for the three solar skies and the packed file by hash. Rebuild after changing the geometry or moving the sun.

| Spectators with a clear path to the simulated sun | Count | Midday | Sunset | Dawn |
|---|---:|---:|---:|---:|
| Main | 2,894 | 34.2% | 0.3% | 62.6% |
| Ben Pon | 5,599 | 100% | 4.6% | 92.0% |
| North side of the Arena | 2,947 | 92.6% | 59.2% | 13.6% |

These percentages describe the geometry's response to three fixed lighting presets. There are no measured irradiance values at these positions. Temporary fences, the movement of other people and trees outside the structure batches can all change the actual exposure. The night branch retains local lighting and uses the diffuse channel only. Neither the NASA and ESA imagery nor its sky coordinates changed here.

| Site | Earlier | Revised |
|---|---|---|
| Reverse straight | [Open](../media/track/06/light/tarzan-a.jpg) | [Open](../media/track/06/light/tarzan-b.jpg) |
| Main stand | [Open](../media/track/06/light/seat-a.jpg) | [Open](../media/track/06/light/seat-b.jpg) |
| Canopy | [Open](../media/track/06/light/roof-a.jpg) | [Open](../media/track/06/light/roof-b.jpg) |
| Turn 1 approach | [Open](../media/track/06/light/first-a.jpg) | [Open](../media/track/06/light/first-b.jpg) |
| Start stripe | [Open](../media/track/06/light/line-a.jpg) | [Open](../media/track/06/light/line-b.jpg) |
| Timing bridge | [Open](../media/track/06/light/gantry-a.jpg) | [Open](../media/track/06/light/gantry-b.jpg) |
| Wheel and its foundation | [Open](../media/track/06/light/wheel-a.jpg) | [Open](../media/track/06/light/wheel-b.jpg) |
| Gerlach aerial | [Open](../media/track/06/light/drone-a.jpg) | [Open](../media/track/06/light/drone-b.jpg) |
| Paddock | [Open](../media/track/06/light/paddock-a.jpg) | [Open](../media/track/06/light/paddock-b.jpg) |

## What to look for

![Pit complex from Tarzanbocht](../media/track/06/light/tarzan-b.jpg)

A lower density for the coastal haze keeps structures visible in the reverse view. The former version had lost the observation wheel against the bright sky. In the photo the brightness gap between the central disc and the sky above it was **62.89**. The two game captures at this lens give **11.58** and **34.44**. A higher value makes the wheel more distinct. These are 8-bit JPEG luma differences from two small circular samples. Clouds, exposure, season, fabric and event trim differ.

The ground at the wheel now has a compacted base and receives shadows. Farther along the track, the verge varies with mowing direction, vegetation density and distance to the line. The shader follows the geometry to orient the grooves in the gravel. It limits high frequencies when viewed at a distance. Surface wear, joints, folded metal, bolts and the bottom edges of printed panels now catch light differently. The tyre-contact material and driving surface in the simulation are unchanged.

A pale vertical line in the sky could be reproduced above the Arena at two different positions. Its position agreed with the discontinuity in the panorama coordinates at due west. Corrected the filter footprint to follow the short arc, as the night background already does. In the top 114 rows the brightness deviation from adjacent columns fell from 14.326 to 0.532 at Turn 11 and from 11.596 to 0.539 at Turn 12. This test isolates the four columns at each mapped location.

## Fourteen driver-height views

The cameras use 1.47 m eye height, a 56° vertical field of view and a target 31 m farther along the circuit. They are centred deliberately so that shoulder widths can be compared in the two game images. Each station is the working station in the game, with the eye 4 m behind it. The real photographs come from different lenses, positions and editions of the event. Their keys correspond to the [photographic index](CircuitLibrary06.json). The two image columns are 1,210 × 745. The nine views above are 1,740 × 1,158.

| Turn and station | Earlier | Revised | Photo | Field notes |
|---|---|---|---|---|
| 1 · Tarzanbocht, 264 m | [A](../media/track/06/light/t01-a.jpg) | [B](../media/track/06/light/t01-b.jpg) | e002 | The inside barrier and the wear entering the right-hander are clearer. Check the position and colour of the temporary outside boards. |
| 2 · Gerlachbocht, 588 m | [A](../media/track/06/light/t02-a.jpg) | [B](../media/track/06/light/t02-b.jpg) | e004 | The banks and crowd break up the silhouette on the left. The bank still needs taller straw-coloured cover and more gaps between clusters. |
| 3 · Hugenholtzbocht, 752 m | [A](../media/track/06/light/t03-a.jpg) | [B](../media/track/06/light/t03-b.jpg) | e006 | The contrasting grass and inner rail read more clearly. Check the painted runoff, panels, crown and the shape of the temporary stand against the reverse lens. |
| 4 · Hunserug, 968 m | [A](../media/track/06/light/t04-a.jpg) | [B](../media/track/06/light/t04-b.jpg) | e007 | A crest beyond the gantry. The shape of the hut, rail and gorse need an oblique view. |
| 5 · Slotemakerbocht, 1167 m | [A](../media/track/06/light/t05-a.jpg) | [B](../media/track/06/light/t05-b.jpg) | e008 | A long black mark is visible off the racing line. The transition between turf and sand remains quite regular. |
| 6 · Approach to Scheivlak, 1360 m | [A](../media/track/06/light/t06-a.jpg) | [B](../media/track/06/light/t06-b.jpg) | e009 | The rise and drainage strip are present. Check the event gantry, skyline crowd and anti-climb mesh. |
| 7 · Scheivlak, 1585 m | [A](../media/track/06/light/t07-a.jpg) | [B](../media/track/06/light/t07-b.jpg) | e010 | The outside gravel tapers into the corner. The dark retaining edge on the far side is still too featureless. |
| 8 · Mastersbocht, 1909 m | [A](../media/track/06/light/t08-a.jpg) | [B](../media/track/06/light/t08-b.jpg) | e011 | The photograph is partially obstructed. Use it for the tree line only. Treat the geometry as survey-led. |
| 9 · Turn 9, 2153 m | [A](../media/track/06/light/t09-a.jpg) | [B](../media/track/06/light/t09-b.jpg) | e012 | The tree boundary, kerbs and spectators are distinguishable. The trees repeat and the sky is unusually open. |
| 10 · Turn 10, 2383 m | [A](../media/track/06/light/t10-a.jpg) | [B](../media/track/06/light/t10-b.jpg) | e014 | Exposed dune to the right. Compare the local gravel colour, catch fencing and modular protection. |
| 11 · Hans Ernst entry, 2988 m | [A](../media/track/06/light/t11-a.jpg) | [B](../media/track/06/light/t11-b.jpg) | e016 | Look along the sky above the right fence. The longitude seam crossed the frame here. |
| 12 · Hans Ernst exit, 3082 m | [A](../media/track/06/light/t12-a.jpg) | [B](../media/track/06/light/t12-b.jpg) | e017 | Heavy braking lines, a low inside shoulder and spectators. Check the distribution of rubber and the gaps between stands. |
| 13 · Turn 13, 3402 m | [A](../media/track/06/light/t13-a.jpg) | [B](../media/track/06/light/t13-b.jpg) | e019 | Outside gravel and an offset bank. The ground needs closer inspection against the photograph taken from the opposite side. |
| 14 · Arie Luyendykbocht, 3740 m | [A](../media/track/06/light/t14-a.jpg) | [B](../media/track/06/light/t14-b.jpg) | e020 | The banking is visible, as are its orange-white kerbs. The upper hospitality deck and vegetation are still sparse. |

## Testing and limitations

- Two Rust tests check an isolated roof and 6,912 individual ray queries against a triangle-by-triangle implementation. The comparison exercises 288 different origins and 24 directions.
- The first offline run tried to evaluate two post groups before initializing the lap length. The offline tool now calls the engine's reset function in the same order as the game, and rejects non-finite positions. The invalid run was discarded.
- Verified 257 batches, 46 distinct captures and the image dimensions. The empty-circuit camera test now skips the reflection pass used only by car paint. The repeated Turn 3 JPEG differed by at most two codes in any colour channel with a mean absolute difference below 0.00005. The normal car, inspection and race paths retain reflections. Both Arena images were rendered again after the panorama correction.
- The lighting lookup affects the existing 06 development geometry. The private website continues to run checkpoint 05. Further passes will check the banked road, signage, trees, event ground and city. This remains a reconstruction with estimated details.

To check a downloaded working tree from the `apex` directory, run the following commands. The last one uses the recorded external photographic measurement. The JPEG files in the repository are sufficient.

```sh
rustc --edition=2021 -O --test track/access.rs -o /tmp/sky-test
/tmp/sky-test
node track/access.cjs --check
node tests/venue06.cjs
node tests/officials.cjs
python tests/lighting06.py
```
