# From a photograph to a corrected car

A repeatable first pass and one combined correction pass for the road fleet. For the results see [Workshop 13](Workshop13.md) and the [per-view measurements](Review13.json).

## Decide what the picture can establish

Start with the generation, body, trim, model year, wheels, market, ride height and state of moving parts. Store the original source, attribution, file digest, crop rectangle, orientation and pixel dimensions. Keep screenshots of a comparison separate from independent photographs. Annotate on the photograph side. Generate the game side from the mesh that is actually under review.

Use the lowest resolution that still distinguishes the feature. A thumbnail can establish body style and camera direction. Return to native pixels for the edge of a projector or a narrow bright strip. Check for reused pictures with different crops. Ten crops of one exposure count as one camera observation.

Classify evidence before tracing.

| Class | Permitted use | Example from this release |
|---|---|---|
| Measurable source | Calibrate the camera, follow visible edges, score supported correspondences | The two uploaded Holden end views |
| Manual guide | Mark known features and compare visually. Keep interpolated samples labelled | The four separate panels of the Vantage montage |
| Archive coordinates | Reproject the saved points under the recorded camera. Reopen the source if a new edge is needed | Older V70 R camera fits |
| Different trim or generation | Use shared details only. Record what differs | Volvo P3 versus P2, normal 930 versus Limited Edition |
| Unresolved, obstructed or cropped | Mark the visible span and leave the rest open | A bumper outside a tight headlamp crop |

The review included 36 layouts containing 2,471 recorded feature paths, 12,715 picked marks, 292 oval constructions and 19 exclusions. Paths include negative examples. The ten pixel-backed pairs comprise seven existing reference photographs and three uploaded AVIFs. The other 26 guides have 1,508 paths from 7,849 picks and 182 ovals. Their 110,572 samples are for display and correspondence. Those samples do not create additional observations. A prior catalogue can supply links, hashes and historic points even when it contains no source pixels. The larger Windows archive was unavailable here. The counts do not imply that every possible detail of every photograph was recovered.

## First pass

1. **Freeze the comparison.** Record the slot, generator revision, unreduced GLB hash, camera, state of lamps and suspension, and a plain render. Work in one car's staging directory. Freeze shared tools before parallel vehicle work.
2. **Solve the camera.** Place control points on reliable, well-spaced physical locations. Include different depths, two heights and both sides. Start with known wheelbase, track, wheel centres and ground. Solve yaw, pitch, roll, position, effective focal length and the principal point for a crop when evidence supports it. Keep independent landmarks back. Report their residuals. Never use a horizontal stretch to fix a mismatch.
3. **Trace by function.** Draw landmarks on real changes of direction and named joints. Keep outer and inner edges separate. Follow openings and parts with different depth separately, including both sides of each pillar, the inner tyre edge, arch lip, steps in a bumper, glass corners, lamp chamber boundaries, dark seals and chrome outlines. Split at occlusions. Record which part owns each edge.
4. **Build broad surfaces.** Use physical stations through the hubs, belt, cowl, roof peak and deck. Match sections across views. Check crown, taper and tangents before cutting windows or lamps. Start with a gentle outward crown on broad exterior sheet metal where references support it. An inward scoop, an undercut or the waist above the sill may be intentional. Use the actual arch in profile, end and quarter views. No rule says its top has less bulge than its bottom.
5. **Inspect without lines.** Walk around the car under grazing light and broad reflection bands. Compare the silhouette, negative space between parts, highlights crossing panel cuts, wheel openings and continuity at transitions. Inspect section functions, shared boundaries, sampling changes, normal directions, overlapping surfaces and material ownership in source. Save front, rear, side and both quarter views plus one view chosen for the defect.
6. **Consolidate.** Group residuals by probable cause. Categorize each as camera, variant, occlusion, uncertain correspondence, body, trim, material, articulation or delivery. Prefer a single change that explains multiple views. Review each car's findings together before generating another expensive master.

## Why dense tracing helps

Two points specify one straight segment. Subdividing it into eight preserves the same line. In the synthetic curve test the sparse chord and its fourfold subdivision both had a median error of 1.710 px. Searching for edge evidence at the denser stations reduced that median to 0.073 px. The distinction matters most on a subtly bowed pillar.

[edgefit.py](../lab/review13/edgefit.py) preserves hard corners, limits sample spacing with a fourfold target, estimates a local radius from turning angle and reduces the step near curves. The small-arc estimate is `sag ≈ step² / (8 × radius)`. The default chord allowance is 0.28 px with local overrides for source scale. Step growth is limited to a factor of 1.4. Sparse spans have a maximum step and short spans have a sampling floor. Do not demand exactly four times as many vertices in every part.

Search a short distance along each local normal. Use the directional colour gradient in Lab space and a continuity penalty across the path. A global path choice reduces jumps to an adjacent reflection. Preserve ambiguous, weak and unsupported samples for inspection without turning them into measured errors. Repeat at twice the requested density with a tighter tolerance. Check displacement at corresponding stations.

| Image | First samples | Finer samples | Comparable | 95th percentile shift in source px | Above 1 px |
|---|---:|---:|---:|---:|---:|
| Vantage front 05 | 1,396 | 2,706 | 810 | 0.230 | 0 |
| Holden front 14 | 1,700 | 3,297 | 1,517 | 0.169 | 0 |
| Holden rear 16 | 1,654 | 3,231 | 1,301 | 0.159 | 3 |

Convergence shows repeatability. A stable edge may still be the wrong edge. The three rear outliers deserve local inspection. A low score never overrides a visually incorrect part.

## Which meshing rules transfer

The useful analogy with CFD is control of sampling, spacing growth, feature boundaries and cell quality. An aerodynamic solver would require a three-dimensional flow domain, boundary conditions and physical scales. A velocity field on a photo cannot identify the bonnet edge.

[warp.py](../lab/review13/warp.py) orders homologous points on the measured photo curve and on the projected game curve. It checks loop phase and orientation, then uses monotone matching. Pin the boundaries, create a constrained triangulation and extend displacement smoothly through the interior with a harmonic solve. Show the same triangle connectivity on both images. Reject folds, extreme area changes and slivers. Both views must have triangle quality above 0.095 and the signed area ratio must lie between 0.15 and 6. The ten pairs accepted 40,694 of 41,409 cells. The other 715 need review or masking.

The 963 detail paths on the ten photographs aid inspection. The 66 additional principal contours had 11,342 samples, with 7,893 eligible for the normal-distance calculation. Only supported, visible correspondences count. Report median and 95th percentile absolute normal distance per 1,000 pixels of image width, with eligible counts and exclusions. Preserve signed displacements for deciding which way to move. Never score a harmonic interior point as a measured 3D target. Never treat the 2D comparison triangles as game topology.

## Correction pass

- **Camera first.** Vary focal length and refit range and pose. With pinhole projection, apparent size is proportional to focal length divided by depth. Cropping changes the principal point. A dolly changes the relative depths of roof, bonnet and mirrors. Changing focal length at a fixed camera location scales a rectilinear projection uniformly about its principal point. The depth effect appears when framing is matched by moving the camera. Report focal length in image pixels unless sensor size and crop are known.
- **Check a second view.** Move a feature only when the direction of error survives a plausible camera range or has independent evidence. The Holden inner rear sensor span retained its error sign across the tested range. The front mirror span could cross the observed target through camera changes alone.
- **Work from the metal out.** Correct roof, deck and shoulder profiles, then apertures, then housings, glass, trim and finishes. Re-evaluate attached hardware on the corrected skin. Keep a hard cut at a real seam. Use continuous derivatives across a fair panel. Check symmetry where intended.
- **Check common observations.** Keep the old and new visibility masks. Compare the intersection as well as reporting both populations. A longer visible rim can worsen an all-points score while improving every shared station.
- **Review the actual shipping path.** Render the unreduced build and the reduced models in identical views. Inspect inlays, gloss, normal breaks, light functions, wheel travel, LOD switches and overlapped islands. Keep a detailed master. Re-run the merged fleet checks before promoting the reduced files.
- **Record the decision.** Save the evidence, rejected alternatives, residuals, known regressions and a next observation that could reverse the decision. A documented decision to keep good geometry is a useful outcome.

## Make the next cycle faster

The largest time savings come from doing expensive work once. Cache the image observations separately from a car projection. Key by content, calibration and sampling settings. Invalidate a render after a model change while keeping valid image measurements. Use [evidence.py](../lab/review13/evidence.py) for atomic cache writes and [spot.py](../lab/review13/spot.py) for a bounded region while retaining the full camera origin. Compare the fast result against whole-frame evaluation before accepting a correction.

| Holden test, five-run median | Original | Accelerated | Ratio |
|---|---:|---:|---:|
| Ordered path, 631 points | 13.509 ms | 0.374 ms | 36.2× |
| Rim match, 633 points | 78.083 ms | 7.765 ms | 10.1× |

The Rust paths matched the control arrays in the tests. The 204-coordinate lamp check took 1.46 s internally, 3.38 s including startup, compared with an 11.12 s full cold comparison. Different scopes matter. There is no tenfold end-to-end claim. Keep the compiler optional, retain the reference implementation and measure time to the accepted car, including artist review, for future comparisons.

## Sources and implementation choices

- [OpenCV pose estimation](https://github.com/opencv/opencv/blob/4.x/modules/calib3d/doc/solvePnP.markdown) describes intrinsics, perspective and world-to-camera pose. The vehicle workflow additionally tests different focal lengths and withheld landmarks.
- [Gmsh size fields](https://github.com/live-clones/gmsh/blob/268652b492e642e9ce1145c285686844bbafba18/tutorials/python/t10.py) and [OpenFOAM mesh quality controls](https://github.com/OpenFOAM/OpenFOAM-dev/blob/9f156417d6ec1e658e1520d9c12a2b0a0661d596/etc/caseDicts/mesh/generation/meshQualityDict) informed local spacing and cell rejection. The thresholds here are project choices.
- [SU2 mesh movement](https://github.com/SU2code/SU2/blob/f2ebfbeda3a0a95a0ea42bb530d495ff732b698c/Common/src/grid_movement/CVolumetricMovement.cpp) and [libigl harmonic interpolation](https://github.com/libigl/libigl/blob/6ef11ac680bb75910698443206ef8de21899f03d/include/igl/harmonic.cpp) informed displacement propagation from matched boundaries.
- [Ninja dependency tracking](https://github.com/ninja-build/ninja/blob/c81aa3f9d4656974ddff6fa108705dc266b7cebf/doc/manual.asciidoc), [Salsa recomputation](https://github.com/salsa-rs/salsa/blob/18f1f7c12bd9f9b87f19abc02958943ada377d1e/book/src/reference/algorithm.md) and [Segment Anything's image predictor](https://github.com/facebookresearch/segment-anything/blob/dca509fe793f601edb92606367a655c15ac00fdf/segment_anything/predictor.py) informed separation of image work from repeated queries. No external inference service is required.

## Minimal local checks

Run from `apex/` with the scientific Python environment for review installed. The optional native libraries are local build outputs.

```sh
python3 lab/review13/features.py
python3 -m unittest discover lab/review13
rustc --edition 2024 -C opt-level=3 -C strip=symbols --crate-type cdylib lab/review13/fast.rs -o lab/review13/fast.so
rustc --edition 2024 -C opt-level=3 -C strip=symbols --crate-type cdylib lab/review13/raster.rs -o lab/review13/raster.so
python3 -m unittest discover lab/review13
```

For the three supplied images use `python3 lab/review13/measure_uploads.py MODEL_DIR IMAGE_DIR OUT_DIR 05 14 16 --details`. Check [uploads.json](../lab/review13/uploads.json) for the source mapping. A repeat into a separate directory with `--density 2` provides the convergence comparison. Keep originals private unless their redistribution is authorized.
