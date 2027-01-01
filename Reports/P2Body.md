# Volvo V70 R P2 · Workshop E

31 December 2026. **The private game still runs checkpoint 05.** These are proposed 06 assets for the 2004 right-hand-drive automatic in Magic Blue. The [race GLB](../road/revision06/15-race.glb) and [inspection GLB](../road/revision06/15-master.glb) open independently. The car is still outside the playable selector.

[Open the full comparison sheet](../media/updates/2026-12-31-2346-15.jpg) · [Earlier measurements](EstateEngineering.md) · [Additional sources](EstateReferences06.md) · [Nine-view edge data](P2Contours.json) · [Export checks](P2Mesh.json)

## What changed

The first body had a gap on the left of the tailgate. A signed odd power in a curve made one end of the return fold around the wrong side. I corrected both sides, placed the interior mirror behind the windscreen and used the same mapping at the shared panel edges. The tail overrun before final dimension fitting dropped from 14.611 mm to 1.437 mm. The sampled continuous surfaces meet along their boundaries. Triangles can sample the same curve at different intervals, which can still leave fine cracks in grazing views.

I drew the early car's clear headlamp, separate dipped and main bowls, rectangular reflector, prismatic indicator, pivot, washer blade and stop. The grille has individual webs, the diagonal strip and the small right-hand R. The lower air openings have their own returns, fins and fog lamps. The rear lamp towers have red and clear sections, reflectors, ribbing and separate lit materials. The rear wiper, heated screen, upper brake strip, parking sensors and twin left exhausts follow the blue car. Eight panes sit behind seals. The meshes also contain a right-hand cabin study, five-spoke Pegasus-style wheels, separate calipers, discs and tread.

A new [4096 × 4096 material sheet](../road/textures/15.png) contains the display registration, tyre marks, emblems, instrument drawings and centre caps. The inspection mesh retains that resolution. The race copy uses 2048. The gauges still need to be mounted and driven. The number plate is fictional. The body uses a clear coat and a visual approximation to Magic Blue. Its appearance varies with the studio and the track's environment map.

## Independent camera check

The original [blue car](https://collectingcars.com/for-sale/2004-volvo-v70-r) remains the target. Another 26 downloads from the [Edinburgh car](https://collectingcars.com/for-sale/2003-volvo-v70-r) were inspected. Use 23 of those for the specific features listed in the [extension](RoadReference06.json). Three distant views were excluded. Together the two catalogs contain 2,650 records with 2,644 distinct file hashes. Similar views can occur in different files.

The [original point model](P2Bundle.json) was projected onto ten photographs of this second R. Six controls per view located the cameras. The 126 other marks were hidden from that registration. At 1500 × 1000 the median held distance was 9.519 pixels, the 90th percentile 30.113 and the worst 58.106. Camera controls themselves had a median miss of 2.242 px. Some marks refer to reflector corners in one photo and lens boundaries in another. The windscreen and side-light corners are also easy to confuse. The [unmodified results](P2Cross.json) retain the errors. The second car has different trim, open windows in some frames and no matching roof rails.

## Following the edges

I measured 31 outlines on nine of the frames from the two cars. The body traces exclude wheels, mirrors and the far side of the wheel wells. The screen test uses glass triangles. The lamp test uses clear or tinted covers. These render through the same camera transforms as the photographs. I sampled 512 points around each boundary in each direction and measured the distance to the closest point on the other curve. All four revisions share their cameras. The photographs informed the fit.

| Mean distance in image pixels | Outlines | First | Reflectors | Glass and wings | Race E | Improved |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Body | 4 | 6.03 | 5.88 | 5.20 | 4.69 | 4 |
| Glass | 17 | 4.11 | 4.11 | 2.26 | 2.18 | 16 |
| Lamp | 10 | 6.42 | 6.08 | 4.27 | 3.11 | 10 |

The B-pillar moved aft. The rear screen reaches farther up. The front wings turn inward above the bumper and the rear shoulders taper into the lamp columns. The one regression is the right cargo pane on frame 059, up from 2.238 to 2.451 px. The two grids are 777 × 517 and 1500 × 1000. Use these means solely to compare versions. Lens distortion, unknown ride height, camera roll, manual selection and different trim all affect the results.

## File checks and remaining work

| Export | Triangles | Vertices | Bytes | glTF warnings | glTF errors |
| --- | ---: | ---: | ---: | ---: | ---: |
| Race | 572,702 | 365,010 | 17,443,088 | 0 | 0 |
| Detailed | 758,550 | 475,681 | 23,599,804 | 0 | 0 |

Each shell measures 4,709 × 1,803 × 1,452 mm in the exported file. Wheelbase is 2,756 mm. The assumed front overhang is 939 mm. All four tyre bottoms meet the nominal floor. These are model targets. The dimensions and 235/40 R18 tyre choice still need verification for the exact UK car. The mesh has separate light positions, brake lamps and two tailpipe markers. It has no verified engine sound or drivable calibration yet.

Inspect the remaining hard bumper edges, mirror support, wipers, arch-to-door clearances, lamp optics, underbody and roof rails against additional references. Finish the cabin controls, animated engine and bonnet. Check collision bounds and run the actual packed vehicle with braking, suspension, steering, light switches, cockpit cameras, sound, opponents and a complete lap before release. The 350 Nm automatic and preliminary mass data are discussed in [Estate engineering](EstateEngineering.md).

## Reproduction

Use the existing road toolchain, including the Rust contact and visibility libraries, Shapely 2.1, SciPy, NumPy, OpenCV and the project's Node dependencies. Run from apex. The raw photos are unnecessary for these checks.

```sh
export OPENBLAS_NUM_THREADS=1
python refs/additions06.py
python road/p2_check.py
node road/estate_art.cjs
python road/estate_p2.py --out road/revision06/15-race.glb
python road/estate_p2.py --master --out road/revision06/15-master.glb
python tests/estate_mesh.py
python tests/estate_traces.py
node tests/check.cjs road/revision06/15-race.glb road/revision06/15-master.glb
PX=1800 python road/estate_view.py road/revision06/15-race.glb dev/estate06/report 4 7 8 10 13 176 lamp tail
```

The two vehicle galleries inform geometry and scale only. Original images are confined to the review copy. The public comparison contains renders and projected outlines.

### Additional rolling checks · 1 January 2027

The rotating castings at all four corners clear the rigid calipers by 4.030 mm. Minimum disc clearance is 0.909 mm on the race mesh and 0.819 mm on the master. No unpaired tyre edges were counted outside the bead on either. These are rigid geometry checks. No Volvo geometry changed in this test.
