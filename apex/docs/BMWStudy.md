# BMW 730d xDrive M Sport

31 December 2026 · G11 short-wheelbase body · Candidate for checkpoint 06

[05 and 06 comparison](../media/updates/2026-12-31-1816-14.jpg) · [Download the new master](../road/revision06/14.glb) · [Live 05 master](../road/output/14.glb) · [Measured apertures](BMWOpenings.json) · [Camera assumptions](BMWCameras.json) · [Reference register](ReferenceLibrary.json)

The new rear window follows substantially more of the roof. The opening visible between the rear pillars was too narrow in both parked cars. The revision also gives each rear door a fixed quarter light with its own cut edge, a separate window for the moving portion, a formed divider and two seals. Both windows are static in this mesh. Electrical window animation remains open.

**The best result is in the seven profiles.** Each fits the marked glass more closely. The least convincing view is still the white car photographed from close to its rear bumper. In that view the side windows shift towards the boot and the fit deteriorates. Further work should check this alongside the opposite rear quarter before shipping. The playable build remains 05.

## Choosing the reference cars

The register adds 259 files from the following [European cars](../refs/motor99), [walkarounds](../refs/motor101) and [details](../refs/motor102). There are 257 distinct additions by file content, 34 at least 3,840 by 2,160. The full BMW group has 406 files with 404 distinct hashes. All were available for the [pair screen](BMWRepeats.json). Among 82,215 possible pairs it flagged two identical files, eight likely repeats and 60 other similar projections. These flags require visual confirmation. No camera count is inferred from file count.

| Photograph group | Reason to use it | Limit |
|---|---|---|
| g11uk | 67 London press images. Use 012 and 013 for opposite profiles, 017 and 018 for the ends, 058, 059 and 062 to check the stance. 063 through 066 show lamp, engine and grille features. | RHD, moving suspension in some shots, 1,920 px wide. |
| g11iaa | 33 launch-stand shots including separate headlight, 730d script, tail strip, wheel and cabin views. | Show-car options and reflections. |
| g11sample1 | August 2016 white M Sport. Six matched exterior views up to 5,712 px wide. Primary check on the bumper, trim and unlit lamps. | Close wide-angle framing, uncertain in-camera processing. |
| g11sample10 | January 2017 pre-facelift xDrive. Opposite profiles, two illuminated ends, rear camera, M sill, outlet and the engine bay in 042. | Companion vehicle with equipment differences. |
| g11sample5 | November 2015, two clean opposite studio profiles. | Ignore black wheels, red brake finish and raised sunroof panel when setting the target shape. |
| g11sample4 | Seat, door and memory trim, up to 8,064 px wide. | Despite the title of the advert the outer trim differs. Excluded from the shape test. |
| g11eu, g11italy, g11sur, g11laser and remaining galleries | Check laser script, sidewall, trim, door cards, lamp construction and instruments. | Different option, registration or bumper. Use only the parts confirmed in another view. |

The [view index](../refs/bmw_views.py) records component names and compatibility cautions. Dates are advertised registration dates. The full photographic comparison is restricted to the owner's review. The public sheet uses the measured lines and renders of the project meshes. Source photos stay out of the distributable assets.

## Three attempts at the window geometry

1. A [uniform warp](BMWGlass.json) fitted to a left profile and two corners failed. Held-view mean overlap slid from 73.50% to 72.40%. A tiny rear camera shared the tinted-window material and could pull a support line towards the bumper. Filtering it before fitting corrected the measurement. The remaining loss still rules out a single overall correction.
2. The [two-part fit](BMWPartitions.json) reached 74.86% on the twelve remaining side views. Its geometry was never exported. Moving the rear door and fixed glass as one would still put the divider in the wrong place.
3. [Projecting seven profile traces onto the current skin](BMWIntersections.json) gave starting points for a fresh set of cut-outs. The first complete body improved all seven primary profiles but only 25 of 28 profile projections. The second body refined the divider, gloss caps, rubber joint, rear return and screen. It improved all 28. This is development evidence. The final body was informed by the photographs, so the twelve held views in steps 1 and 2 are no longer an independent test of step 3.

The new backlight spans about 1,487 mm of model width, up from 1,177 mm. The heater grid and the aperture are generated on the same roof surface. The number describes the mesh. The physical width remains unmeasured. The front windscreen was deliberately left alone.

| Part or view | Primary views | 05 overlap | New overlap | Primary views better | All camera trials better |
|---|---:|---:|---:|---:|---:|
| Profile glass | 7 | 77.62% | 83.89% | 7 | 28 of 28 |
| Quarter views | 8 | 69.77% | 70.87% | 6 | 24 of 32 |
| All side windows | 15 | 73.43% | 76.94% | 13 | 52 of 60 |
| Rear screen | 3 | 73.27% | 88.26% | 3 | 23 of 27 |
| Front screen | 3 | unchanged | unchanged | 0 | 0 of 27 |

Overlap is intersection divided by union of the rasterized regions, measured in an 800 px reference frame at double sampling. Profile and quarter rows together make up the side row. BMK falls from 81.69% to 73.51%. BMO drops from 85.37% to 84.33%. The front and rear edges of the glass both move in the same direction in BMK. Check yaw, near-side depth and barrel distortion before making another global change.

The 21 camera fits were locked using the earlier 04 and 05 outlines. The 15 side observations use both wheel centres. Alternatives constrain both rays exactly with 80%, 100% and 120% of the assumed equivalent focal lengths. The six end views use their own eye-height priors with ±20 cm and the three lens choices. The 114 projections share the photographs. There is no surveyed lens, tripod or suspension position.

## Lamps and trim

The live headlight width is close in the long front view. The lower clear strips are too short by about 12–16 px in the three primary images. The rear lamp assemblies are narrow by about 12, 22 and 33 px per side. These two signs persist across every tested lens and height. Rear reflectors are too wide. Outlet height changes direction across the views and remains uncertain. Inspect the mirror base, wiper, upper edge of the door, continuous shoulder brightwork and front face of each intake. The window change does not correct the lamps or wheels.

## Verification and reproduction

- [Mesh verification](BMWMesh.json) includes 819,476 triangles, eight window joints with 3,012 fully paired edges, 940 roof rail segments, six body joins and 34 opaque-glass checks with no exposed interior pixels. The authored length, width, height and wheelbase remain 5,098 × 1,902 × 1,478 mm and 3,070 mm. Agreement with those four specifications does not establish millimetre panel accuracy.
- From `apex`, run `python tests/bmw.py` to recheck the committed body, marks and measurements. The test needs the normal mesh-analysis dependencies. No online photos are required.
- To rebuild from `apex/road`, compile the project's visibility library as for 05, then run `RAYS=64 THREADS=3 python bmw06.py revB`. The candidate goes to `../dev/bmw06/revB/14.glb`. Default assembly of 05 keeps its previous drawing. The new test body is also stored in `revision06/14.glb`.
- For the comparison run `python bmw_inverse.py`, `python bmw_openings.py revB` and `python bmw_diagram.py`. The opening script uses the current master, candidate and saved camera table. Its raw result goes into the candidate directory. Full optical recalibration additionally requires the 04 master, the earlier 05 study renders and their framing. The new renderer reuses those camera files.
- Before integration, resolve the weak close quarters, check the seals in motion and repeat the same tests on the reduced meshes. Preserve the working 05 release until the complete checkpoint passes its game and download checks.
