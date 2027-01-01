# Sally · stance, light and travel checks

**31 December 2026 · 06 development model.** Checkpoint 05 is still the playable release. The trial asset uses the owner's supplied Sally GLB. Its calibration uses the [frozen reference index](ReferenceLibrary.json).

[Compare the 05 and 06 models](../media/film/06/sally/README.md) · [Master](../cars/revision06/Sally.glb) · [Race](../cars/revision06/5.glb) · [GLB checks](SallyMeasurement.json)

## What the camera shows

The clearest stationary wheel is in frame 12700. The top of each spoke runs into a curved, wider shoulder. Five inset fasteners surround the crest. The previous wheel had a second group of dark holes, a stepped lip and a disc that filled much of each opening. The replacement has five crowned webs with continuous lighting over the roots. One narrow bead meets the tyre. It has a larger cap, a valve, five fasteners and a deeper, smaller disc. Both sides keep an independent stationary calliper attached to their own steering pivots.

The two front hubs in the source-based rig sat 25.13 mm apart along the length of the car. I placed both on their mean axle line. This preserves the mean wheelbase. These figures are physical units within the model, without any claim to millimetre accuracy in a film still.

I checked all twelve Sally entries, using six film views, two promotional frames and the clean studio view for the registered comparisons. The three small French gallery scenes remain useful for context. The neutral photographic matches keep their cameras fixed. The additional steering test changes only the front wheel and upright pose. The owner sheet includes reference crops. The public gallery includes our renders and a camera record.

[Reference marks](../cars/sally06.json) · [Camera parameters](../cars/sally06-camera.json) · [Steering poses](SallyTurn.json)

| View | Rim height in reference, px | 05 height error, px | 06 height error, px | 05 marker error, px | 06 marker error, px |
|---|---:|---:|---:|---:|---:|
| 12700 | 218 | 13.39 | 5.82 | 12.73 | 5.49 |
| 12733 | 93 | 1.09 | 2.49 | 4.31 | 4.79 |
| 12765 | 97 | 4.17 | 0.57 | 3.83 | 3.21 |
| Studio 010 | 265 | 36.04 | 26.94 | 44.81 | 39.36 |
| Promo 020 | — | — | — | 6.87 | 5.88 |

Rim height is the projected height of the sidewall at the outboard bead. The marker metric uses the mean absolute error of the four bounding edges of the luminous material. The old car also has amber ink outside that material. The two metrics apply to different features. Compare within each row because magnification differs. The marks are manual and the camera estimates still carry perspective uncertainty. Changes near a pixel may be within marking error.

The front wheel in Studio 010 is turned. With the camera locked I tried 41 rack positions from the game's Ackermann function. The candidate projects to 78.22 pixels wide at rest. A rack input of −0.90 turns the visible wheel by −22.32° and gives 159.30 pixels against the target of 160. Height remains 239.06 against 265. The mean error across centre X, centre Y, width and height drops from 33.24 to 10.55 pixels. This steering value is fitted to the picture. It does not establish the original camera or rack travel. See the [turned view](../media/film/06/sally/06-turnrosette.jpg) and [straight view](../media/film/06/sally/06-rosette.jpg).

## Lens, face and door

- A curved reflector replaces the lower circular lamp. A lighter cover joins the main and inboard projector elements. The grooved reflector and warm lower return are separate surfaces.
- Each front side marker follows the measured lens bounds on the fender. The original strips extended onto paint below the lens. The master has 24 by 5 reflecting cells per side and the race version has 16 by 4.
- The new painted pull, recessed grip and lock follow the supplied UV outline. Their surfaces cast and receive light independently at close range.
- The irises are lower and flatter. A smaller centre crease joins the new lids. Short vertical gaze motion follows the garage camera and reacts to braking. A narrower opening follows the upper and lower lip through both expressions. The first open smile turned down at its corners. I revised the motion and compared both in Three.js. [The export comparison](SallyDelta.json) shows exactly which position and normal targets changed. The 100 neutral images still apply to the identical resting mesh. I rerendered the animated Three.js shots and added seven steered comparisons.
- Both rear photographs show the lid down. I corrected the neutral render setup and added separate half-travel and raised views for the existing animated lid, inlay and light handover. The original plate and oval tips remain. The close-up of the Carrera rear badge is byte-identical in the two neutral renders. It serves as an unchanged control. No flame was added to this stock car.

## Checking the front wheel wells

[Static sweeps and sampled supports](SallySteering.json) · [Lap results](SallyLaps06.json) · [Recorded poses](SallyPose.json) · [Full replay coverage](SallyCoverage.json)

The stock undertray overlapped the inside of the tyre even at zero steer. The inner wall overlapped the tread near maximum lock. I narrowed the front of the tray, set back both walls and inset the lower wishbones. Both front wheels passed a 41-position steering sweep. The smallest static support margin on the race mesh was 6.69 mm. The minimum axial gap from the spinning webs to the calliper assemblies was 30.54 mm.

A static test missed a second problem. Under compression, the shoulder passed through the top of the tub. The first moving check found 42 overlaps in 606 front-wheel poses. A raised crown left three near the rear of the well. Extending the blend in that direction cleared those three. The smallest of the 606 final sampled margins was 17.209 mm.

Both class and mixed grids ran with the repacked car and rebuilt Rust WebAssembly. All 16 starters finished. There were zero far-edge hits. The smallest track margin in the two runs was 0.5816 m.

I then checked both front wheels for every physics tick in the two player runs. The two lap records contain 16,450 and 16,962 steps. At 120 Hz that gives 66,824 wheel positions. The Rust test bounds movement between recorded poses using the wheel centre displacement and the change in axle direction over the radius of a 411 mm enclosing sphere. The tyre envelope is axisymmetric. A 30 mm cap keeps the bound inside the geometry filter. The first pass left 155 positions inconclusive. Direct checks at those positions found no intersection, with 25.865 mm or more of measured support in those retests.

This measures sampled front body surfaces against a conservative tread envelope at the simulated instants. It does not test every continuous triangle contact, rear suspension travel, tyre flex, collisions between vehicles or all possible driver inputs. The reported support margin is a separating-plane measurement. It differs from the exact closest distance.

## Reproduction

Run the following from the project root with the local build prerequisites, candidate models and baseline in place. The complete sweep uses the isolated repack and a native Rust executable. The browser proof uses the separate studio stage.

```sh
python tests/sally06.py --save
python tests/sally_steering.py --save
APEX_TYRE_PROBE=1 APEX_TYRE_ALL=1 python tests/trial_fleet.py docs/SallyLaps06.json 5
node tests/check.cjs cars/revision06/Sally.glb cars/revision06/5.glb
(cd cars && python src/sally_measure.py && python src/sally_turn.py)
```

For new geometry, collect the pose record first with `APEX_TYRE_PROBE=1` and repeat the sweep. Check the posed and straight versions separately. `sally_steered.py` adds seven steered poses after `sally_render.py` builds the neutral list. `tests/sally_delta.py` audits the two development exports when the intermediate cache is available.

## Remaining visual work

Three of four height measurements and four of five marker measurements improved. At 12733 both slipped slightly. The headlamp perimeter remains too angular at the top, the lower flutes are still conspicuous, the cabin is dark in the desert scene and the mouth has sharper corners than the studio pose. Check the upper arch and the windshield in motion before any further wheel scaling. More validation of glass, paint, body seams, the turntable and the 3D interior remains. Exact film equivalence is unverified.
