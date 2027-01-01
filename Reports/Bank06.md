# Gerlachbocht and Hugenholtzbocht

Workshop 06 C · 1 January 2027 · [Overview](../media/updates/2027-01-01-0546-17.jpg) · [Earlier lighting study](Skylight06.md) · [Camera list](Bank06Cameras.json) · [Photographic selection](CircuitLibrary06.json)

![Hugenholtz from the exit](../media/track/06/bank/bankreg-c.jpg)

The old kerbs repeated an orange and a white panel every 4.72 m. That is almost three times the distance measured in the first infield. The revised version uses the 2025 Dutch aerial survey for the spacing and AHN6 ground returns for the height of the low transition at Gerlach. The printed sponsor panels, equipment, rubber deposits and the colour of the ground are interpretations of race photographs. They can change between sessions.

## Measurements

| Test | Earlier | Revised | Basis |
| --- | ---: | ---: | --- |
| Opposite colours over a full pair, left at Gerlach | 4.720 m | 1.638 m | 33 orange centres |
| Opposite colours over a full pair, inside the banking | 4.720 m | 1.656 m | 52 orange centres |
| Paint position error, RMS across 18 accepted strips | 0.290 cycles | 0.040 cycles | 362 centres in the fitting image |
| Full-width right kerb, first 5 m window | 44 mm | 12.94 mm | 47 ground returns |
| Full-width right kerb, window centred at 634.5 m | 44 mm | 39.31 mm | 61 ground returns |

[Paint results](Bank06Kerbs.json) · [Surface heights](Bank06Heights.json) · [Camera and crossfall tests](Bank06Study.json) · [WebAssembly checks](Bank06Checks.json) · [Image readings](Bank06Readings.json)

For the paint, [kerb06.py](../track/kerb06.py) samples the PDOK orthophoto at 8 cm per pixel, follows the middle of each kerb in the horizontal plane and estimates the period and origin of the orange channel. The measure of fit comes from those same samples. It precedes quantization to 1/256 of a repeat. It cannot establish installation accuracy. Eleven of the 29 intervals did not pass all of the contrast, consistency, sample count and alignment checks. Those retain the existing repeat. White ends and the red, white and blue finish at Gerlach use the race photograph.

The [height study](../track/bank06.py) uses AHN6 class 2 returns from the circuit crop in RD New and NAP. There are 59,933 on the road between 720 and 895 m. Their differences from the current surface span **−29.8, −0.8 and +26.5 mm** at the 10th, 50th and 90th percentiles. These returns also informed the existing road. A tighter independent accuracy claim would require another survey.

### The banking changes from side to side

At 795 m, five-metre plane fits on the same portion of the corner give the following values. The outside and inside windows are centred at 82.8% of the distance to that edge. The full seven-window breakdown is in [the study](Bank06Study.json).

| Section | Returns | AHN6 | Current model | Model minus survey |
| --- | ---: | ---: | ---: | ---: |
| Inside | 179 | 4.586° | 4.526° | −0.060° |
| Centre | 253 | 9.378° | 9.905° | +0.527° |
| Outside | 290 | 18.283° | 17.681° | −0.602° |

This is why one constant banking angle would be a poor approximation. The current surface follows the main shape. It still needs work on the outside slope and through the transition. This pass changed the kerb heights at Gerlach and kept the underlying road model through Hugenholtz unchanged.

### Field of view

The two best constrained cameras are [e005](../track/bowls.py) and n087. The former uses the lines through Gerlach, the latter the Hugenholtz roof and road edges. The median error on the two white lines at Hugenholtz is 1.73 and 1.50 pixels in a 1080-pixel image. A roof corner is off by almost 12 pixels in the vertical direction. The median offsets on three lines at Gerlach are 24.82, 2.84 and 4.88 pixels. The first line is a poor match.

The two low boards at Gerlach are positioned from the e005 photograph. With the camera fitted to other features, the box centres in the rendered image lie about 8.13 and 3.83 pixels away from their marks in the 1280-pixel photograph. The yellow spans are about 95 and 119 pixels wide, compared with 80 and 107. The upper sign still appears too far away. The high board, canopy, television gear and some fence details are approximations. The fence crossing the original virtual camera is visible in the comparison. A second elevated view is included to show the road unobstructed.

At the foot of Hugenholtz the old grass read RGB (124, 129, 81) in a small strip between the white line and the inside rail. The revised exposed soil reads (80, 73, 73) against (79, 67, 66) in n087. This checks one region only. The photo shows another event and sun direction. The canopy is too bright, the inner rail too dark in places and the service area behind it is sparse. The new screen and lift positions leave the main canopy visible. A red lift can still be seen at the left of the picture.

## Full game captures

Each pair shares the same camera, time and settings. The reference keys identify the original photographs in the combined selection. The private Drive comparison includes the photographs alongside the renders. The game images here come directly from Chromium and Three.js. Clicking a link opens the complete frame.

| View | Earlier | Revised | Photo | What to check |
| --- | --- | --- | --- | --- |
| Outside of Hugenholtz | [B](../media/track/06/bank/bankreg-b.jpg) | [C](../media/track/06/bank/bankreg-c.jpg) | n087 | Fitted view from the exit. The inside is still lighter than in the photograph. |
| Long lens on Gerlach | [B](../media/track/06/bank/gerreg-b.jpg) | [C](../media/track/06/bank/gerreg-c.jpg) | e005 | Fitted to road edges. The near catch fence stays in view. |
| Clear view over the fence | [B](../media/track/06/bank/gerhigh-b.jpg) | [C](../media/track/06/bank/gerhigh-c.jpg) | e005 | A second position, nearer the cars. Compare the two signs and the patch of green. |
| Low entry | [B](../media/track/06/bank/lowcut-b.jpg) | [C](../media/track/06/bank/lowcut-c.jpg) | e004 | Look at the front edge of the grass on the left. |
| Gerlach from the road | [B](../media/track/06/bank/gerphoto-b.jpg) | [C](../media/track/06/bank/gerphoto-c.jpg) | e005 | Reverse direction relative to the photograph. |
| Braking into turn two | [B](../media/track/06/bank/braking-b.jpg) | [C](../media/track/06/bank/braking-c.jpg) | e004 | The lateral tyre marks and the new short paint repeats. |
| Exit at 649 m | [B](../media/track/06/bank/gerexit-b.jpg) | [C](../media/track/06/bank/gerexit-c.jpg) | e005 | Height transition back to the straight. The exit view faces away from the photo. |
| Above the first infield | [B](../media/track/06/bank/heli-b.jpg) | [C](../media/track/06/bank/heli-c.jpg) | e073 | The interior of the banking and the width of the paved service areas. |
| Entry to turn three | [B](../media/track/06/bank/huein-b.jpg) | [C](../media/track/06/bank/huein-c.jpg) | e006 | The temporary screen previously blocked the far grandstand. |
| Kerb line | [B](../media/track/06/bank/hueband-b.jpg) | [C](../media/track/06/bank/hueband-c.jpg) | e006 | Look at the outside wall through the safety fence. |
| Above the inner rail | [B](../media/track/06/bank/highrail-b.jpg) | [C](../media/track/06/bank/highrail-c.jpg) | e007 | Material boundary and open space beside the permanent buildings. |
| At the foot of the banking | [B](../media/track/06/bank/insider-b.jpg) | [C](../media/track/06/bank/insider-c.jpg) | n087 | Driver view just outside the inner kerb. |
| Uphill exit | [B](../media/track/06/bank/hueout-b.jpg) | [C](../media/track/06/bank/hueout-c.jpg) | e007 | Slight changes in the rail finish and placement of the event equipment. |
| Approach to Hunserug | [B](../media/track/06/bank/climb-b.jpg) | [C](../media/track/06/bank/climb-c.jpg) | e007 | Reverse angle relative to the reference. The open areas still need more planting. |
| Across the infield | [B](../media/track/06/bank/bowlwide-b.jpg) | [C](../media/track/06/bank/bowlwide-c.jpg) | n087 | The two sides of the bend, press lift and roof line. |
| Beyond the rise | [B](../media/track/06/bank/crestdip-b.jpg) | [C](../media/track/06/bank/crestdip-c.jpg) | e008 | Control view toward Slotemakerbocht. The vegetation is still too uniform. |
| Scale and race surface | [B](../media/track/06/bank/bkclose-b.jpg) | [C](../media/track/06/bank/bkclose-c.jpg) | e006 | The same road car and camera. No vehicle changes in this study. |
| Sunset on the banking | [B](../media/track/06/bank/banklate-b.jpg) | [C](../media/track/06/bank/banklate-c.jpg) | n087 | Check paint, bare earth, edge contrast and the line of the rail. The photo is in daylight. |

## Implementation and verification

- [Rust surface](../build/tarmac.rs), [triangle generator](../build/asphalt.rs), [tyre sampling](../build/engine.rs) and [terrain substrate](../build/runoff.rs) now use the same seven-point crest at Gerlach. The renderer keeps a 6 mm separation to avoid surface overlap. After removing that offset from the comparison, centre heights agree within 0.003 mm numerically. The sloped sides still differ by up to 6.61 mm at sampled vertices. Numerical agreement compares two pieces of code. It does not establish lidar accuracy.
- [Terrain packing](../track/land.py) now stores high station bits beside the pit-area flag. It preserves 1/64 m steps in the same 16-byte vertices. The old encoding clipped 73,010 of 101,702 local vertices at its lower or upper limit. The revised stream covers all 169 tiles and 180,502 triangles. It costs 95,717 additional compressed bytes before the distribution passes.
- [Barrier art](../track/panels06.py) reuses the surveyed rail coordinates, openings and support depths. [Byte comparisons](../tests/bank_bytes06.py) found 214 changed artwork identifiers and 71 rows with changed texture coordinates. The remaining fields are identical. The additional [verge signs and temporary shelter](../build/infield.js) are outside the lane. The refreshed sky table covers 100,526 four-sided surfaces and 87,997 spectator positions across 260 batches.
- The first browser run failed because the shader used a reserved word. The runoff test exposed a difference between the modelled substrate and the terrain under the crest. Both were corrected. The rerun checked the 57,344 kerb vertices and 62 joins, 266,902 surface points, all timed gates, the canopy and cabin tests, and eight mixed grids. Sixty-four finishers, zero measured steps across the edge in those runs.
- The public files are the implementation, measurements, game imagery and sources. The 06 changes are still in the workshop. [Checkpoint 05](https://apex-run-zandvoort.givingsun2048.chatgpt.site) remains the private playable release.

Run the checks from the project folder with `node tests/bank06.cjs`, `node tests/runoff.cjs`, `node tests/officials.cjs`, `node tests/venue06.cjs`, `node track/access.cjs --check` and `python tests/bank_image06.py`. The optional `--reference` test requires the separately held original photographs. Survey tools run from the track folder using the survey cache and source data described in each script. Preserve the next playable build as a full Three.js ZIP in Drive, together with the site link and release notes.
