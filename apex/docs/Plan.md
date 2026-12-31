# Cars Racing development plan

Updated 31 December 2026 at 07:08 UTC. The milestones below can be checked independently. A single overall percentage would mix measurements, artistic judgements and work with different scopes.

## Original scope

- [x] Collect usable original models and genuine film and publicity references for Boost, DJ, Wingo, Snot Rod, Lightning McQueen, Sally, Doc Hudson and The King. Keep toy references out of the comparison set.
- [x] Preserve originals. Recover the supplied DJ asset as far as possible, keeping a note about the damaged image. Trace reference outlines, calibrate cameras, rework geometry, add details and prepare higher-resolution materials.
- [x] Integrate all eight as playable cars with separate wheel and body motion, suitable lighting, material response, exhausts, braking, suspension motion and an inspection mode.
- [x] Build aligned front and rear before-and-after review sheets for each vehicle. Keep the same camera and lighting in each pair.
- [x] Render all eight cars at 48 matching angles per stage, including a 24-stop orbit and close-up views. Verify the 1,152 4K studio images and deliver them on the main branch.
- [ ] Finish the sixteen posed portraits. Deliver three-stage, per-car comparison sets to Drive and review each against separately labelled reference material. Iterate where a reference clearly disproves the shape.
- [ ] Check the remaining movie discrepancies by feature. Priorities include Boost's low body and wing, DJ's audio hardware and lighting, Wingo's wing sections, Snot Rod's pitch, McQueen's printed details and expression, Sally's trim, Doc's alternate equipment and The King's decals. Verify light response and the individual outlet positions.
- [x] Process Zandvoort lidar, terrain, RGB imagery and building geometry. Reconstruct the circuit and the race-weekend surroundings in Three.js. Integrate a 120 Hz Rust simulation with tyre, surface, suspension, aerodynamic, driver and powertrain calculations.
- [ ] Maintain measurable checks on driving behaviour, lighting and geometric fit. Keep the distinction between survey resolution and actual reconstruction accuracy.

## Added scope recorded at 04:36 UTC

- [x] Report current progress, outstanding work and ChatGPT Sites plan limits. Explain which items are verified and which are estimates.
- [x] Install the latest verified Three.js version, 0.188.0, and publish a private development build. Keep the agreed URL for subsequent checkpoints.
- [x] Store the latest eight model comparison sheets, track pictures and initial reports in Drive. Update the collection after significant changes.
- [x] Publish the runtime, core assets, current images, credits, reports and authoring scripts to the requested Cars-Racing repository.
- [x] Add full-resolution source assets, supporting measurements and the latest comparison sets to the repository or its release assets. Keep sensitive data, credentials and local caches outside the public tree. For raw surveys above repository limits, provide retrievable source manifests and processed data.
- [ ] Build each of the seven real cars below. Use traceable reference photographs, wheel centres and dimensions. Capture a before-and-after pair for each. The starting point for an original model is its first geometry pass. Do not imply a downloaded original where none was used.
- [ ] Record horsepower units, torque and rpm, mass definition, drivetrain, wheelbase, tyre sizes, front/rear distribution and sources or uncertainties. Test the actual simulated outputs.

| Vehicle | Requested finish | Scope of the reference |
|---|---|---|
| Porsche 944 Turbo S | Classic red | 1988 model |
| Porsche 911 Turbo S, type 930 | Classic red | Late European high-output version, identify exact body and option codes |
| Aston Martin DB5 | Classic grey | Standard production coupe |
| Aston Martin V8 Vantage | Classic grey | 1977 production specification |
| Aston Martin V8 Vantage | Classic grey | 2005 4.3-litre production specification |
| Aston Martin Vantage | Standard green | Current standard coupe |
| BMW 730d xDrive M Sport | Grey | 2016 G11, short-wheelbase sedan |

## Direction recorded at 04:50 UTC

- [ ] Apply the same camera matching and reference-driven process to the whole circuit and its surroundings. Prioritise concrete landmarks, material variation, real lighting and local wear to address the smooth toy-like appearance. Review all 14 corners, both ends of the straight, the pit lane, paddock, banking, grandstands, skyline, roads, vegetation and distant coast. Directly compare viewpoints and document residuals and missing evidence.
- [x] Place a clickable private Site link in Drive. Leave workspace URLs and account-specific identifiers out of the public repository.
- [ ] Keep the hosted game accessible through 30 January 2027, local circuit time. Enforce an access cutoff for the web edition at the start of 31 January in Amsterdam. The offline archive is separate. Record any limits on the ability to unpublish the hosting provider's page.
- [ ] During active development read project instructions deposited by the owner in Drive. Stop work on an unambiguous stop instruction. Keep private instructions out of public files unless they are project requirements intended for documentation.
- [ ] Keep the plan, dated log and report synchronized with each significant checkpoint. Repeat the Drive, GitHub and Site checks after publishing. No autonomous monitoring continues when the active session ends.

## Acceptance checks

An image set must open, have the claimed dimensions and show the claimed model. Each comparison needs identical camera settings within a pair. The game must load its complete asset manifest, render from the actual geometry, allow model changes, start a race and finish a lap. Check all roster entries for finite simulation values and stable wheel loads. Inspect the primary public sources for each real vehicle. Track images should expose the same physical landmarks as their references. Record view, crop and lighting differences. Unverified details stay on the open list.

## Archive requirement added at 04:54 UTC

- [ ] Archive every playable checkpoint as a complete, versioned Three.js project ZIP in Drive, beginning with the first hosted revision. Capture the entire build folder, including dependencies, the Rust and JavaScript sources, model and texture data, offline HTML and the matching static site output.
- [ ] Verify each file's digest against the original, test ZIP integrity and confirm the remote file name and size. Retain earlier ZIPs and append the results to the log. A documentation-only commit does not supersede a playable build.

## Sky and time of day requested at 05:04 UTC

- [x] Check existing controls. The first release offers Day, Sunset and Night via the displayed time or T.
- [x] Add a separate Dawn setting. Keep the low sun and shadow direction distinct from Sunset. Verify headlights, bodywork, illuminated signs, circuit structures, reflections and applied lighting at all four times.
- [x] Register the celestial sphere to the circuit. Use NASA and ESA imagery and catalogues for the Milky Way, individual stars, the lunar surface and identifiable galaxies and nebulae. Record the observer location, viewing time, texture resolution, source credits and any artistic exposure changes. Check all skies in real in-game captures.
- [x] Give the player a way to look up and inspect the actual detail from the circuit without disrupting a race.

Checkpoint 01 was archived and independently verified. The Drive connector accepts files up to 100 MiB. Where needed, A, B and C are normal ZIPs with disjoint contents and shared directory paths. Extract them into one directory. Retain a single-download archive of the same tree on GitHub.

Checkpoint 02 added the night sky. The Drive set and the single [GitHub ZIP](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-02) were both verified. Repeat that check for every checkpoint. 

## Reference checks for the circuit

- [x] Calibrate the first two views at Tarzan and Gerlach. Check the sight line, timing bridge, lane wall, gallery, garage roof, rear office and service vehicles.
- [x] Measure the large-scale colour variation of the asphalt around a whole lap. Test the revised materials under the different lighting presets.
- [ ] Extend the comparisons to the banking, dune section, arena and sea-facing skyline. Revisit the circuit edges, roof geometry, glazing, spectator spacing, ground cover and temporary fencing. Check both driver and spectator views.
- [x] Repeat the image, archive and deployment checks for checkpoint 03. Compare all extracted files against the same playable revision.


## Studio and road-car work after checkpoint 03

- [x] Supply all 384 Current 4K renders separately in Drive. Keep the three model generations aligned, with a downloadable comparison viewer for all eight characters.
- [ ] Finish the higher-sample lit portraits at the film and publicity angles. For each pair, test the offline viewer on desktop and mobile and verify each full-resolution archive on Drive.
- [x] Trace the seven side elevations, preserve the first geometry, construct the detailed bodies and compare their silhouettes against a second photographed angle. Record axle, rim, tyre and body-envelope checks from exported files.
- [ ] Correct the additional details that these views reveal. Review the results against other views, including the back, then issue 360° and close-up sets and the playable build. The normal checkpoint ZIP, image, report, repository and site procedures still apply.
