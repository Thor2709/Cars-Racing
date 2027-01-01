# Progress log

<!-- close12 -->
## Final verification of 12 A

[Play](https://apex-run-zandvoort.givingsun2048.chatgpt.site) · [Download the full game](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-12) · [Verification report](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Delivery12.md) · [Fleet and brakes](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Fleet12.md) · [Illustrated comparison](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1546-all.pdf)

The release engine reproduced all 544 finish times, every minimum road margin and 12,393 one-second vehicle samples in 68 high-wear races to the recorded precision. The deployed files and offline game are unchanged. The two-file browser check completed a wet race with the network disabled. The managed browser blocked opening a file URL directly, so this check supplied the two files through Playwright. The development cutoff is 1 January 2027 at 14.55.23 UTC. Final transfer and verification follow the cutoff. There is no further development scheduled.
<!-- /close12 -->

<!-- release12 -->
## 12 A · Using the grip that remains

**1 January 2027 · 15.46 CET review · evidence as of 14.40 UTC**  
[Play the private game](https://apex-run-zandvoort.givingsun2048.chatgpt.site) · [Physics report](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving12.md) · [All 17 cars and the circuit in one PDF](https://drive.google.com/open?id=1eDstQinVo19uJ-QAKQvpB0i00stx9yFX) · [Fleet settings and braking](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Fleet12.md) · [Screenshots](https://github.com/Thor2709/Cars-Racing/tree/main/apex/media/race/12) · [Complete releases](https://github.com/Thor2709/Cars-Racing/releases)

**12 A is on Sites version 13.** In Settings → Driving, select Cold and 90% wear, then let Auto take the wheel. Press Y for tyre and brake readings. The starting setup applies to your car. All 17 choices are covered. The previous strategy ran off the track in six of 17 dry trials on these tyres. In the matched rerun there were no departures or recorded contacts. The median paired cost was 8.20 seconds over one lap. The automatic driver plans for lost grip. The eight fictional vehicles have individual mass, power scale and hardware data, but still share a 50/50 static load split and a simplified drive force law. Manual braking and setup results matched in all 748 comparisons.

The 12 A high-wear set covers 68 one-lap races with 544 finishers, 0 races with road departures and 0 contact episodes. In a separate 11 A experiment, 34 three-lap runs recorded heat, pressure, brake fade and roll on fresh cold tyres. Median end-of-third-lap tread reached 66.5 °C on the dry day and 40.5 °C in colder rain. These are simulated values. 75 Rust tests passed. Once the 101 site files had loaded, the browser ran both garage resolutions, all sky settings, sound and an entire eight-car race with no further requests.

### Owner instruction and unresolved work

The owner stopped visual development and redirected work to dynamics, validation and procedural sound. The later owner instruction fixes the end of development at **14.55.23 UTC on 1 January 2027**. The only remaining actions after that time are the final Drive and GitHub transfers and their verification. This supersedes earlier rolling development and half-hour requests. No later work is scheduled.

The following limits are recorded for any future independent assessment. They do not represent scheduled changes.

- Compare with measured combined-slip sweeps, aligning moments, hot pressures and thermal images from the actual tyre sizes. Repeat with other pavement temperatures and a separate tyre. The previous cooler-shoulder error remains.
- A measured wet friction map, texture spectra at tyre scale, puddle depths, force and moment traces on each corner, suspension rig data, wind-tunnel maps and manufacturer control software are unavailable. The present estimates cannot establish factory handling.
- The worst 10 A departure exposed errors in the representation of distant terrain and recovery. Check unconstrained spins well outside the ribbon before using that case quantitatively. One fast automated lap does not establish safety over every race or manoeuvre.
- Audio is generated from a physical model. Real microphone and dyno traces, impulse responses and load sweeps would be needed for a matched engine. The linked demonstration was unavailable. Both nominated repositories were reviewed.
- The visual comparison archive predates this physics-only phase. Exact film geometry and a fully photorealistic circuit remain unfinished. Existing asset licences and character rights still apply. Private site availability and billing depend on the hosting service. The browser checks the requested 30 January end date in Amsterdam time.
<!-- /release12 -->

<!-- release11 -->
## 11 A · Faster tyre calculation and grid instruments

**1 January 2027 · 15.15 CET site update** · [Private game](https://apex-run-zandvoort.givingsun2048.chatgpt.site) · [Speed study](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving11.md) · [Earlier setup study](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving10.md)

The Rust solver used 18.3% less CPU time at the median of 384 matched blocks on this host. The earlier and revised solvers produced identical vehicle state at all 375,960 steps in 17 eight-car races. Four-wheel tyre and road readings now start at the correct temperature before the car moves. All 73 Rust tests passed. The browser race and both detail levels for every car worked offline after loading the 101 hosted files.

**Known issue in this version** — Auto can run wide on very worn tyres. We found 6 affected races in 17 cold starts at 90% wear on a dry surface, including 2 car contacts and 53 barrier contacts. Use fresh tyres with Auto while the planner revision is being verified. The experiment used a separate instrumented copy of the previous build. 11 A retains that driving policy.
<!-- /release11 -->

<!-- release10 -->
## 10 A · Starting tyres and braking · 1 January 2027 · 15.16 CET review

[Play on the private site](https://apex-run-zandvoort.givingsun2048.chatgpt.site) · [Offline edition](https://drive.google.com/open?id=1z_3FetGgXSbA3ZkPbTVostBptVlZydEY) · [17 car tests and track sheet](https://drive.google.com/drive/folders/1P6ol8tbZIF8Mg9Peo0VvqMeRze8RaB80) · [Driving report](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving10.md) · [What changed in Rust](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Thermal10.md)

Sites confirmed version 11 for 10 A at 14.03 UTC. All 17 cars now support a warm, cold or overheated set and starting wear. Set these in **Settings → Driving** before the race. In the race, press **Y** to see tread, rim, gas and road temperatures. The initial download includes the entire grid, both detail levels and sound. The disconnected test finished a full race with zero later requests.

The 306 setup and recovery trials and 119 sudden or split-grip runs complement the original 323-stop comparison. The calibrated physics candidate completed 272 eight-car circuit races. The closest measured pair was 0.055 m apart. Reading the road temperature before the first contact step in 10 A can briefly show zero. An instrument correction and faster wheel calculation are being tested separately. The body and track art remain unchanged.
<!-- /release10 -->

<!-- tyres1446 -->
## Physics review · 1 January 2027 · 14.46 CET · 10 A laboratory version

**09 A is live on private Sites version 10.** [Play](https://apex-run-zandvoort.givingsun2048.chatgpt.site) · [Complete 09 A ZIP](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-09) · [Measured tyre comparison](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Thermal10.md) · [New code and traces](https://github.com/Thor2709/Cars-Racing/tree/main/apex/lab/heat10) · [All 18 comparison sheets](https://drive.google.com/drive/folders/1P6ol8tbZIF8Mg9Peo0VvqMeRze8RaB80)

The 10 A experiment tracks three tread zones, carcass, gas, rim, disc and pads at each wheel. On the later 94 seconds of a published cornering test, three-zone temperature error fell from 37.8 °C in the previous model to 6.6 °C. The first version of the new model was worse at 41.3 °C. The data covers one tyre. Estimated lateral force still has significant cold error. We ran 323 braking trials per version across 17 cars and 70 Rust checks on the revised candidate. Earlier car and circuit artwork remains unchanged.
<!-- /tyres1446 -->

<!-- release09 -->
## Checkpoint 09 A · 1 January 2027 · 14.16 CET review

**09 A has passed local release tests.** The Rust sound engine is connected to the driving model. Listen for the power cut on a shift, the pitch after lifting and four tyres under braking. A revised steering controller passed 442 completed one-lap trials with 0 sampled road-edge excursions and 0 vehicle contact starts. These are automated trials on a subset of conditions. The first eight vehicles use hypothetical engine designs.

[Private game](https://apex-run-zandvoort.givingsun2048.chatgpt.site) · [All 17 driving recordings and traces](https://drive.google.com/open?id=1gUoEumA3bnRRaD1hJQWOLBBe9A-yoeLi) · [Comparison sheets](https://drive.google.com/drive/folders/1P6ol8tbZIF8Mg9Peo0VvqMeRze8RaB80) · [Sources](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/AcousticsSources09.json) · [Read the test results](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving09.md)
<!-- /release09 -->

<!-- lab1346 -->
## 09 A sound and steering trials · 1 January 2027 · 12:41 UTC

[Study](Acoustics09.md) · [Source register](AcousticsSources09.json) · [Steering results](Candidate09.json) · [Audio samples](https://drive.google.com/open?id=1seye0vANyPhtOxNNutUy1WiNWtupXNHL) · [Illustrations](https://drive.google.com/drive/folders/1P6ol8tbZIF8Mg9Peo0VvqMeRze8RaB80)

**08 A is live.** The new Rust sound and steering modules are being tested separately. The review covers 17 engines, 136 thermal tests, two sets of 75 audio tests, 18 comparisons at rated engine operating points and five matched steering replays. Car and circuit artwork stays on hold.

The 08 A test has completed 748 of 1,632 races, with 5,984 finishes and 542 individual samples across the edge. The separate steering candidate has completed 238 of 544 races, with 1,904 finishes, 4,032 passes, 0 samples across the edge, 0 vehicle contacts and 0 barrier contacts. Tests count each 120 Hz frame outside the line. One excursion can account for many samples. The illustration was captured earlier, after 170 candidate races.

The first 09 A power comparison found a 14.3% mean absolute error across the 18 points. Leave the measured and estimated driving curves in control. Continue with flow and pressure checks before any change in how power reaches the wheels.
<!-- /lab1346 -->

All times are UTC. Related entries appear in [the development report](Development.md) and [the active plan](Plan.md).

## 30 December 2026

- The original brief called for an accessible Rust and Three.js driving game with a high-detail Circuit Zandvoort, the four tuners, Lightning McQueen, Sally, Doc Hudson and The King. The preferred evidence is the film, professional publicity imagery, laser surveys and other 3D data. Toy photography was rejected. The current work uses the eight GLBs supplied to the project.
- The review scope calls for 4K paint work, silhouette correction, movie-reference comparisons, high-resolution views around each car, close-ups, detailed lighting, flames and fine body and decal revisions. Direct measurements are preferred. Inferences must remain identifiable.
- 23:36. Began the current revision pass alongside an untouched copy of the previous build.

## 31 December 2026

- 00:00–02:15. Integrated car and circuit work. Surveyed track profiles, added registration and validation tools, connected road and terrain geometry, reconstructed barriers and pit architecture, mapped crowd and marshal zones and added regional scenery and light effects.
- 02:15–03:50. Refined mechanical and visual details across the eight models. Updated active equipment, wheel attachment, exhaust response, reflections, gestures, tyre pickup and materials. Produced alternate mesh levels, game files and 4K master exports.
- 03:52. Began rendering the 1,152-view high-resolution comparison set. Each camera is repeated on three model stages.
- 04:14. Began full-resolution posed portraits under lighting derived from the corresponding references.
- 04:26. Verified all eight 4K game switches after correcting the previous graphics-resource error. Added the coastal horizon, sea, town and 3D grass. The terrain boundary joined with all tested edges present.
- 04:31–04:36. Matched the paddock to a race-weekend aerial and the georeferenced apron. Added transporters, access, service details and the rear gallery. Corrected an exposed sunset boundary. Generated a circuit-scale light map with an offline Rust program. The first seven views show the track and structures under review.
- 04:36. The scope expanded to seven real cars, variant-specific power and torque, kerb mass and distribution, a private Site, pricing clarification, Drive updates, public GitHub checkpoints and a complete report. Variant choices and the full assignment list are in the plan.
- 04:38–04:43. Registered the private Site and created the Drive review folders. Confirmed the current npm version of Three.js and upgraded from 0.170.0 to 0.188.0. Split the static website into a small bootstrap and independent cached resources. Kept an offline single-file build.
- 04:47. Sites confirmed private deployment. The managed preview relay had timed out. The corresponding offline game rendered in Chromium. All eight paired comparison sheets and initial track review images were sent to Drive. The first development and sources reports followed.
- 04:50. The brief now gives reference-matched surfaces, scenery and structures the same priority as car modelling. It also adds an end date of 30 January 2027, a Drive link, instructions and a stop signal during active work, and durable records of previous and current assignments.
- 04:51. Created a native start page in Drive and verified the game link and instructions folder. Checked the remote main branch against the first two Git commits. The game, images, tools, attribution and initial reports are present at 71de5b2.
- 04:52. Prepared separate asset transfers for the large masters, earlier model stages and geographical data. Kept the original survey archive links in the source register. The next track pass will use camera-by-camera comparisons to identify corrections.

- 04:54. Added the requirement to deliver a complete Three.js project ZIP to Drive for every playable checkpoint. The first archive uses the game that was already published. A separate Drive folder holds the numbered ZIPs.
- 04:55–05:06. Archived 2,099 game, web and report files plus the index and instructions. Checked the SHA-256 of every member. Verified the 68,117,888, 83,069,544 and 93,046,969 byte ZIPs with Drive's own SHA-256 metadata. The combined contents restore the whole folder. The remote main branch at c9992e9 includes the revised masters, source model stages and circuit data.
- 05:04. Checked the existing time control. Added the separate dawn and astronomy scope, including the stars, Moon, galaxies and nebulae using ESA and NASA data. Recovered NASA's 8K celestial map, the camera mosaic from the Lunar Reconnaissance Orbiter, Gaia imagery and Hubble photographs.
- 05:06. Finished the first 3,840 × 2,304 path-traced portrait of the revised Lightning McQueen. The matching presentation pose and the remaining cars are in production.

- 05:11–05:13. Published the first release as a complete, isolated project tree. Downloaded its GitHub ZIP, 239,160,740 bytes, and verified all 2,101 files. Use [Source code (zip)](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-01). The extra outer directory is added by GitHub.
- 05:14. Aligned a third photographic panorama to a low morning sun east of the circuit. Projected 128,698 structure triangles and the terrain and canopy into a fresh first-light mask. The downloaded game keeps the same selectable lighting as the Site.
- 05:16–05:22. Added the sky survey, lunar disc, galaxies and nebulae. Checked the 8K star map in the game. An early Andromeda test exposed the boundary of a partial telescope mosaic. Switched M31 to the larger GALEX field and feathered the other exposures. Checked the new controls and the earlier release's scene at the same grid station.
- 05:18. Tested all six website access checks around 31 January at midnight in Amsterdam, including off-by-one millisecond cases, a wrong device clock, missing server time and a tab left open. These checks govern the hosted client. The offline version stays independent.
- 05:23–05:27. Loaded the actual static package in a local Chromium instance, using the web loader, and verified Day, Sunset, Night, Dawn and the return to Day. Checked the eight sky targets, full-screen view, and the 390 × 844 phone layout. Confirmed the previous vehicle and lighting returned on exit. The passing run yielded 13 screenshots.
- 05:25. Added manufacturer and specialist references for the new cars. BMW's November 2015 production data confirms the short-wheelbase 730d xDrive's 195 kW, 620 Nm, 1,825 kg DIN and 1,900 kg EU. Maximum axle loads cannot establish the unladen front/rear balance.

- 05:29. Deployed checkpoint 02 to the existing private site. The launch document on Drive still points to that URL. The public source mirror uses the same game files.
- 05:30–05:35. Checked each of the three Drive ZIPs against its local SHA-256 digest, size, file name and parent directory. Published [the complete second checkpoint](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-02) and verified a fresh 269,061,177-byte download. Its 2,127 files match the assembled project byte for byte.
## Third checkpoint in testing

- 05:36–05:40. Calibrated two cameras in the surveyed world. Fit a long-lens view from Tarzan and the higher aerial looking along the garage roofs. Captured both in checkpoint 02 for fixed-angle comparisons. The photos show different event configurations.
- 05:40–05:53. Removed the estimated cross-track bridge at station 219.1 m and continued the real starting beam over the pit lane. Added a clock gantry, light housings, airline booms, loops of hose, service trolleys, updated team fascias and a working-area boundary. Changed the green lane wall, paint and return markings following the racing photos. Rebuilt the gallery, its set-back central bar, overhung decks, brackets, dining terrace and furniture. Corrected the length and position of the top deck over the pits and added the rear of the control office and peaked tents.
- 05:48. Completed the second 3,840-pixel McQueen portrait. The pair shows the Piston Cup race and a separate publicity pose. The 4K viewer uses these two posed and lit renders for the references, and the same camera for the three neutral stages.
- 05:54–05:59. Tested McQueen’s comparison viewer in Chromium, including the 390-pixel layout. Switched to small strip thumbnails to avoid decoding 24 large photos for navigation. Tested fixed angles, wipe, zoom and keyboard movement through the five sections. The check ran from a local HTTP server because this machine restricts direct file navigation. Requests to outside sites were blocked. Uploaded three 4K ZIPs and verified all three SHA-256 digests on Drive.
- 05:59–06:01. Finished the eight full studio sets. Each has 48 views of the supplied model, the earlier remodel and the current body. Verified a total of 1,152 3,840 × 2,304 renders within those sets, including the 24 positions on every orbit and twelve closer positions. The extra path-traced reference portraits are a separate job.
- 06:00–06:07. Found some pieces of van and transporter trim in the straight by casting rays from the comparison camera. The geometry functions had used the longitudinal coordinate as a transverse one. Fixed the axes. The new test checks vertices, triangle edges and centroids against the surveyed road width and height. It found no obstruction across 170,852 triangles in 167 structure groups. This sampled check does not certify every possible collision.
- 06:02–06:07. Traced the asphalt colour variation across all fourteen turns using the Dutch orthophoto. Measured 32,512 cross sections with 160 samples each, excluding conspicuous winter shadows, vehicles, painted markings and the lane borders. The final filter kept 87.7% of samples and filled rejected regions. Loaded the result alongside the scanned small-scale aggregate and procedural tyre wear. Rebuilt 150,906 shadow-casting triangles at three sun angles. Expanded the spectator image set to include helmeted crew members and kneeling mechanics.
- 06:12. Finished publishing the three sets for all eight cars in the public repository. There are 144 studio images per car. Individual comparison albums and portraits are being added to Drive as their final image pairs finish.
- 06:14. Checked the two fixed cameras using actual gameplay assets. The timing beam, new sight line, gallery terrace and revised paddock are visible. A byte comparison of the candidate website and the staging folder passed.
- 06:16. Rendered nine views of the static build at 1,448 × 968 in Headless Chromium. Checked Tarzan, Gerlach, the pit lane, McQueen and Doc in daylight, DJ at dawn, Boost at sunset, Sally at Tarzan and Wingo at night. The game reported 2,497 stellar and planetary points for the night frame. Generated fifteen images including the two three-panel comparisons, before frames and original game captures.
- 06:18. The private ChatGPT Site confirmed deployment of checkpoint 03 from the verified source commit 38fa2a9919c93eb83a74dd5f318002ef7ce6ea17 on Three.js 0.188.0. The archive includes the same static build, editable project, offline edition, dependencies and reports.
- 06:18–06:24. Built the checkpoint 03 ZIP, then separated it into three ordinary Drive archives with disjoint contents and verified the full union of 2,129 files. The Drive SHA-256 hashes, lengths, names and parent folders all matched. The downloadable [GitHub release](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-03) was fetched independently. All files in the 271,424,082-byte download matched. The release has one extra outer directory.
- 06:20–06:24. Measured side profile, window and door traces for seven road cars. Calibrated the source views with the tyre contact line, both axles, longitudinal ends and roof height. Began building the body surfaces and wheel openings. The road cars are still in development outside checkpoint 03.

- 06:24–06:49. Built the first seven road-car lofts and preserved them under road/first. Added cabin geometry, trim, lighting parts and wheels to the development meshes. Finished uploading the separate Current images for all eight film cars. Tested the combined Geometry.html viewer and uploaded it to Drive. It contains smaller previews, three stages of geometry, and the film and publicity comparisons.
- 06:42–06:54. Verified DJ’s two posed renders, comparison package and three archive parts after McQueen’s. The remaining posed pairs run separately.
- 06:50–07:02. Corrected initial lamp, grille and body shapes. Checked dimensions against actual vertices and wheel nodes in the exported GLBs. Applied smooth local corrections to the body ends, sides and roof. Axle centres and tyres are kept separate.
- 07:02–07:05. Found a 19.9 mm excess in the BMW’s outside tyre width. The initial build used the stock centre tracks with staggered 19-inch tyres. Checked the factory 17-inch and optional 647M offsets and recalculated the wheel positions. Fitted instrument markings and separate front and rear tyre lettering.
- 07:05–07:08. Solved cameras for the Porsche, Aston Martin and BMW photographs. Compared each detailed body and its first loft with one fixed lens. Small outline differences remain. Added independent readouts for the metal body width and the lower envelope including sidewall relief.

- 07:08–07:31. Built and validated the seven full-precision and seven race GLBs. Updated the 4.3-litre Vantage to the 19-inch seven-spoke option. Added the physical catalogue, ratio tables, full-load torque curves, variable front drive and suspension values to Rust. Ran static axle tests, acceleration and brake checks. Finished the two Boost portraits and published their comparison set.
- 07:32–07:38. Tested all 15 starting selections on the class and mixed grids. The first run showed a crest where the line was too ambitious. Factored the vertical curvature and shoulder clearance into the AI speed plan. The next 240 entries finished with zero sampled body-envelope crossings. These were pre-rework results. Added two-file offline packaging and losslessly packed optional 4K downloads.
- 07:39–07:44. Added the four car groups, mixed grid, interactive power and torque readouts and liftable 944 lamps. Captured the first game views. Tested the four lighting controls in the browser. The first two production-car 4K studios completed.
- 07:44. Player feedback changed the priority to driving, independent manual steering, camera response, adjustable race distance, settings and menu usability. Keep racing against AI as the only event. Further photo matching for road cars and circuit realism remain active. Effective immediately the Drive folder receives only the required reports, complete checkpoint ZIPs and concise before/after comparisons. The detailed galleries belong in the code repository.

### 07:46–08:21 UTC · Controls and race length

- Removed the manual steering term linked to road curvature. Reworked tyre contact, slip and rotational dynamics, braking, handbrake, reverse drive and the suspension calculation. Added wheel telemetry and explicit assist settings. Retained a separate AI driver.
- Replaced the old follow camera with six vehicle-based views, damped movement, barrier and ground checks, a rear view and speed-sensitive field of view.
- Added the 1–72 lap setting, four opponent pace levels, timing, running order and finish results. Integrated all 15 models into the browser. Added mixed and class grids, a car data panel with an interactive power curve, sharper optional 4K downloads and a cancellable grid loader. Spectate uses the same AI race.
- Added adaptive render scale, controller input, touchscreen steering slider and arrows, separate engine, tyre and rival levels and procedural engine effects. Verified the new menu at eleven sizes and touch layout at five sizes. The browser started a 730d race from the two offline files. The WebGL test loaded each high-detail model and confirmed at least one 4,096-pixel map per car.
- Ran 30 one-lap starts, ten additional endurance runs and one full 72-lap field. Verified 1,192 car-laps in all. See the 04 engineering review for limits. Added matched before/after boards to Drive as the road-car studio sets finish. Full packages and per-angle sets stay on GitHub under the revised delivery instructions.
- The full project ZIP for checkpoint 04 must include both offline files, the entire Three.js directory with dependencies, the hosted build with full-resolution masters and the reports. Check the restored paths and hashes before confirming the release.
- 08:21–08:37. Verified the previous Drive ZIP sets again. The new site exceeded two separate transfer limits, so the source upload was divided into smaller pushes and its runtime payload compressed. The revised 216 MiB site payload passed byte-level verification of 15 standard models, 15 masters and the circuit assets. Each compressed 4K download was also tested in the browser. The earlier oversized candidate was never live. Its unpublished test packages were superseded by the corrected build.

### 08:38–08:48 UTC · Release and new priorities

- 08:43. Confirmed that the owner-only game is now running checkpoint 04. Captured a second studio portrait of Wingo. Verified the first six production-car comparison sets of 96 frames each at 3,840 × 2,304. The final 730d angles are rendering.
- 08:47. Received a further project instruction after deployment. Complete five substantial comparison and correction passes on each of the seven road cars and three measured size-reduction passes before deploying checkpoint 05. Seek a 10–20-fold reduction without sacrificing detail. Report actual transfer and archive sizes. Repost the site link in the Drive report and in chat when published. Retain the existing driving, circuit and distribution work.
- 08:48. Verified the tag for checkpoint 04 against all 2,207 files in the playable archive. Each earlier archive was separately rechecked against its stored project files and every corresponding Drive ZIP.

- 08:49–08:50. Confirmed the sizes, SHA-256, folder and filename of all five Drive archives for 04. Downloaded the complete single ZIP from GitHub and compared the paths and file hashes of all 2,207 entries. All matched. Verified the Wingo portrait viewer and posted its two lit views and matching references. Began publishing full-resolution road-car comparisons to the repository.

### 08:53–09:02 UTC · Studio and size tests

- Finished 672 production-car studio frames at 3,840 × 2,304. Checked the last 730d pair and zoom controls, sent the BMW comparison as the seventh concise Drive board, and verified a combined local viewer spanning all seven cars. The full and portable views are for the repository.
- Measured 41,088,565 bytes opening the 04 grid on a clean browser profile, 64,899,202 bytes cumulative at the first eight-car race, and 226,524,851 bytes in the full hosted directory. Measurements count file bodies served on loopback before optional HTTP text compression. Caching and server-specific header overhead are separate.
- The 19:59 project note clarified that the goal is smaller physical files. Both unpublished experiments that deferred downloads have been set aside and do not count toward the three optimization passes. Restored the existing grid, loading order and complete night-sky startup assets from the 04 archive. Verify the output of the compression work against the same source files before publishing.
### 09:03–09:31 UTC · Smaller physical files

- Compared lossless gzip, Zstandard, unchanged and LZMA2 streams for 66 individual files. Built the Rust and WebAssembly transport decoder and collected redistribution notices. Added reversible JPEG compression for the full and race models. No scheduled download moved between the opening screen, race or sky.
- Separated exact vertex streams and repacked 719 tiles of surveyed plants. Browser tests caught a generator reference left in launch.js and the fix was retested. Verified all 30 GLBs and the circuit data. Compared all three stages against the same 04 content. The measured cold grid reduction is 6.4%, the first race is down 12.6%, the hosted directory 19.4%, and the offline pair 37.4%. The requested 10–20× reduction has not been achieved.
- Preserved both 04 mesh sets, reference cameras and measurements before the five new rounds of production-car work. No checkpoint 05 has been deployed. The first of two reference-lit portraits for The King has finished rendering.

### 09:54 UTC · Bodywork and wheel housings

- Matched seven additional photographic angles to the previous car meshes and locked those cameras. Traced body, wheel and window landmarks and built the silhouette and upholstery tests.
- Completed the first of five passes on all seven vehicles. Published the shape data, modelling source, six comparison views and outline plots per car on GitHub. The King’s 4K portrait pair and viewer are also complete. Work on the windows is under way.

### 10:09 UTC · Cabin outlines and joined roofs

- Replaced the canopy and glass geometry of the seven road cars and used the frozen cameras for before-and-after measurements. Added a continuous tangent and joined the triangle edges at the two roof rails on each car, then checked the GLB triangle index buffers.
- Finished the first 4K Sally portrait. The second is rendering. Began comparing 31 headlamp, brake and light-guide positions with the photographs in preparation for the front and rear work.

### 11:03 UTC · Front and rear details

Validated 21 of the 35 planned road-car passes. Rebuilt the fascias and wired their physical light positions. Mean lamp offset 16.59 → 5.50 px. All 6,713 tested opening edges and 4,984 roof edges are paired. Found and corrected offsets into the GLB vertex data for two Astons and the G11. Exported the comparison with fixed cameras. See the [third pass](../media/road/05/03/README.md).

### 11:33 UTC · Movie comparisons

Published and tested the final Snot Rod references and portraits. Bundled the 16 finished renders and all eight playable model comparisons. The standalone viewer passed at 1,456 and 390 pixels wide.

### 11:48 UTC · Half-hour visual updates

Added the owner's request for compact visual progress every 30 minutes. Saved and verified the first [comparison sheet](../media/updates/2026-12-31-1146.jpg). Next comparisons cover only changes in their interval.

### 12:11 UTC · Suspension and the view from the driver’s seat

The 22:53 project note requests all changed topics in the fewest possible files. Use one comparison image per half hour. Rebuilt the tubs, added caster and camber kinematics and corrected cockpit sight lines. The complete 120 Hz check found no intersections over seven recorded laps. The driver view exposes 598 of 598 printed scale marks at the standard seating position. Nine races added 208 finished car-laps.

### 12:13 UTC · Fourth correction on all seven road cars

Completed pass four on all seven production cars. [70 views and metrics](../media/road/05/04) plus [HD checks](Wheel-sweep-HD.json). Both resolutions cleared the wheel and gauge tests. The fifth pass still needs seam repairs, correct badge orientation, surface finishes, lighting and a new game build.

### 12:43 UTC · Body seams and metal badges

Verified [26 matched detail pairs](../media/road/05/details). Both exterior test sizes passed. Corrected the 944 and 930 script and crests, Aston wing graphics and BMW badges. The 3,840 px verification is under way.

### 12:44 UTC · Full-car views in interval comparisons

Added full car views to the compact progress images as requested in the 23:42 Drive note. The new layout has paired wide views, detail crops and the results of each test in one file.

### 13:10 UTC · Lamps, paint and saved lighting

The seven revised cars now have separate light circuits and individual paint settings. Confirmed 1,372 switch states, 90 additional pop-up frames and nine browser viewport sizes. The 944 had a visual obstruction after its electrical test passed. Opened both housings and rechecked the stills. The previous window-seal revision passed its 238-view test at 3,840 pixels across. See the [lighting comparison](../media/road/05/lamps/README.md) and [13:16 sheet](../media/updates/2026-12-31-1316.jpg).

### 13:43 UTC · Lamp fit, body outlines and distance checks

Compared the closer range and distance geometry for seven road cars. The [13:46 sheet](../media/updates/2026-12-31-1346.jpg) shows the same three angles of all seven, plus the four changed lamp assemblies, farther-view examples and two pairs of night screenshots. The [Geneva overlay](../media/road/05/lamps/fit/geneva/geometry.svg) keeps both the gains and the far-lamp regression visible. Building the final race meshes is underway.

### 14:12 UTC · One car per comparison and a new reference collection

- The two latest project notes refine the reference policy, split Drive reviews by car and add a Volvo V70 R P2, a Holden VF SS V Redline Sportwagon, detailed engine bays and physics-linked audio for all cars. See the plan for unresolved variant choices.
- Rebuilt the light returns of all seven road models from their emitted geometry. Verified 58 sections, 126 nearby and distant states and 266 active section assignments. Checked 84 paired studio files. Four cars have additional on-circuit pairs in this review. Separate files are under [half-hour comparisons](../media/updates).
- Started the new photo index with 195 distinct originals or source renditions. Use the qualified subset only for future body fits. Recheck the 2005 Vantage handle, current Vantage handle and BMW filler flap. No change to the published version or track this interval.

### 14:42 UTC · New photo comparisons and the packaged 05 build

The independent photo check found four side-window regressions. The early Vantage is the first priority for a second profile. Seven HD masters and seven race models passed 1,046,056 combined wheel-position checks. Local 05 passed all 30 car byte comparisons and 15 full model loads. Cold race used 57.43 MB. No track changes or new playable cars. The 14:46 Drive edition adds comparison photographs and separate Volvo and Holden reference sheets.

### 15:06 UTC · Private checkpoint 05 and individual film checks

Checkpoint 05 is live on the private site. Verified the source tree, closed the five mobile layout failures, restored all named masters and measured eight new comparisons. Four projected areas improved and four fell. Freeze the models while collecting independent additional angles. The next delivery steps are the matching GitHub release, Drive archive set and verification.

### 15:18 UTC · Complete release verified

Verified all 2,234 files in the GitHub download and the five Drive ZIPs. The published tag is checkpoint-05. Complete Three.js and hosting snapshots remain available. The owner received eight car studies and one mobile layout comparison in the 15:16 UTC update. No circuit geometry changed this interval.

### 15:40 UTC · New reference measurements for 06

Checked 30 held-back detail marks against eight existing film meshes, compared the early V8 Vantage through four additional cameras and measured both sides and ends of the dark-blue P2. The 15:46 set contains ten individual review sheets. These are cumulative model comparisons and new reference tests. No track or game mesh changes were made during this interval. All five glass reference angles and four P2 drawings passed the data checks.

### 16:12 UTC · Two estates, 3D reference points and engine timing

The nine-camera P2 study reduced the error in both test views. In the worst sensitivity test the upper corner of one window shifted 77.5 mm. The latest [two-estate review](EstateEngineering.md) records this issue along with the 2004 service values, VF II shared-part studies, photographic repeat checks and five passing timing tests. The public 05 source, its complete Drive ZIP set and the private release remain unchanged. Two private photo sheets cover the current interval.

### 16:41 UTC · Porsche optics, trim and engine timing

Added [318 Porsche images and the six-gallery study](PorscheStudy.md) to the reference audit. Screened 83,036 pairs, calibrated seven matched angles per car, checked four withheld window views per model, measured the projected clear lamp covers and repeated the camera fit at two other focal lengths. Tested four engines after extending the Rust timing bench. Prepared one owner comparison per Porsche for 16:46. The 05 site and ZIP remain current.

### 17:13 UTC · DB5 and 1977 Vantage · Independent cameras and lamp tests

Indexed 392 photographs including independent Gooding, Works, RS Williams and Dylan Miles views. Checked 68,278 same-subject pairs on all 489 classic Aston candidates. Fitted ten cameras per car. Verified both pane trials plus eye positions and 18 lamp projections. Retain 05 in production. The new evidence concerns the body audit. No claim of millimetre accuracy.

### 17:42 UTC · Vantage glazing, lights and camera checks

[Two generations of Vantage](VantageStudy.md). Two sheets covering 28 views, 12 insets and independent rear diagrams. 247 further files in the register. No clipped vertices remain across 32 close renders. Early quarter overlap is 18.4% and reaches 58.4% in the projected trial. The live slot 12 and 13 models are still 05.

### 18:10 UTC · G11 glass and the 17-car reference audit

[BMW, G11](BMWStudy.md). Two exported bodies and 114 paired projection tests. All seven primary profiles and three straight rear views improved. Two close corners lost overlap. No changes to gameplay or public availability in this interval. The next changes address the measured discrepancies in the supplied film-car meshes.

### 18:41 UTC · DJ · speaker rebuild and controlled night inspection

Built and read back both DJ candidates. Saved the [five-camera measurements](DJMeasurement.json), [clearance and glTF checks](DJClearance.json), [light measurements](DJColour.json) and [comparison](DJStudy.md). The high-detail GLB has 564,978 triangles. The race GLB has 276,650. Checked the actual index buffers and moved the count in the exporter past the collapsed-triangle filter. Both upper rows are visible. The rear cover clears all 41,510 detailed and 14,463 race samples tested. The impression of cyan still differs under full game lighting.

### 19:12 UTC · Boost and DJ · light and mesh comparisons

[Boost](BoostStudy.md) and [DJ](DJStudy.md) have new master and race candidates. There are 48 Boost pairs, 23 DJ pairs, eight size comparisons and individual sheets. Verified the lamp switches and source projection calculations. Both test cars need driving and performance tests before release.

### 19:43 UTC · Wingo · lighting, expression and wing geometry

Wingo now has a 424,342-triangle master and a 208,211-triangle racing model. [Study and outstanding details](WingoStudy.md) · [Comparison](../media/updates/2026-12-31-1946-02.jpg) · [Gallery](../media/film/06/wingo/). Sampled optics and aerofoil ends fit within the surrounding surfaces. Six source images guided the work. Exact glare, wing profile, body proportions and the driving view are still open.

### 20:09 UTC · Snot Rod · blower and eight separate exhaust pulses

Measured all seven selected Snot Rod views, made three trial builds and exported the 345,698-triangle master and 156,707-triangle race model. Checked 12,960 open and closed valve positions. Tested three archived before frames byte for byte and inspected six race renders. The 2327 outlet position regressed and the intake is still dark. [Full results](SnotStudy.md).

### 20:13 UTC · Combined tuner race test

All 64 cars finished across four class and four mixed races in an isolated build with the four new tuners. None crossed the projected road edge. The minimum sampled clearance was 0.5403 m. Snot Rod recorded 133.1 and 133.0 seconds. The wheel and axle measurements stayed unchanged. These are simulation checks. [Dimensions, sizes and laps](TunerLaps06.json).

### 20:40 UTC · Lightning McQueen · five rear views closer, one farther away

Five of the eight revised film-car candidates now have a 06 master, race mesh and paired review. Lightning McQueen has 336,333 triangles on the master and 186,424 on the race model. The [121 marks and the two checked exports](McQueenMeasurement.json) cover six rear views and the exhaust pair. Both eight-car grid tests finished with zero sampled boundary crossings. See the [remaining issues and height trial](McQueenStudy.md).

### 21:10 UTC · Sally · matching the stance and testing both front wheel wells

[Sally comparison](SallyStudy.md) covers nine registered views, the full body, daylight and night details, both spoiler positions and the half-travel state. Fitted five-spoke wheels, grips, amber lenses and a new expression. Corrected the 25.13 mm front hub offset. Found and resolved static and moving tyre overlap at the tested surface points. Class and mixed fields finished. Two of the eight film bodies remain for this round of inspection.

### 21:43 UTC · Doc Hudson · measured grille, wheels and on-track clearance

Seven of the eight supplied character GLBs now have 06 candidates. Doc has a new grille, lamp assemblies, wheels, hardware and tyre clearances. His wheel tests cover 132,596 positions for the red and chrome alternatives. The 58 closer marks describe component placement in five views. They cannot measure movie accuracy as a percentage. A closer look at the wheel travel and glass is still needed. The King is next. [Results](DocStudy.md) · [Render pairs](../media/film/06/doc/README.md).

### 22:11 UTC · The King and the first combined 06 film grid

[The King comparison](../media/film/06/king/README.md) · [Study](KingStudy.md). Completed the first post-survey changes to all eight supplied models. Retained a wider negative result for the nose numerals in the elevated finish shot. The 16-grid replay returned identical timings with separate contact counters enabled. The edge test passes, while close following repeatedly triggers the car-pair solver. The owner’s 22:16 sheet includes full views and detail crops. Retain checkpoint 05 until the replacement passes the driving and delivery checks.

### 22:38 UTC · Passing, braking and stopped-car tests

Reproduced 33,067 pairs of cars requiring corrections across ticks in the 16 benchmark races. Added measured following and passing rules without changing the contact solver. Retested the identical field, all four pace settings, road-edge clearance, body envelopes, a blocked player, manual steering and the chase camera. The revised 16 races and 120 longer races recorded zero contact solver calls requiring corrections. The stationary tests cover 1,580 scenarios. The complete audit and reproduction commands are in [Passing and braking](Traffic.md). A separate 72-lap mixed race at Expert pace finished with all eight cars, 19 changes of order, no contact corrections and no measured track excursions.

### 23:12 UTC · BMW glass and lights, first compression results and additional wagon photographs

Read the additional owner note at 23:03 UTC. Combine the earlier library with reviewed new photos for all nine road cars, examine the fronts, lamp construction and Porsche red panel, then use the same comparisons around the inside and outside of Zandvoort. Maintain 30-minute review sheets per changed car or track during active development.

The latest BMW has eight glazing assemblies, 641,262 race triangles and 871,182 detailed triangles. All 81 width trials improved on both exports. Main lamp alignment, reflections, height and the two weaker glass poses remain open. Checked 1,372 road-car light states, inspected 20 WebGL frames and verified all 30 model transfers using three compression approaches. Added 15 Edinburgh Volvo and 23 Holden files to the original register with per-view limits. Preserve the current 05 play link until a verified build replaces it.

### 23:41 UTC · Volvo V70 R · first model and four revisions

The first Volvo body went through a corner repair, trim, new optics, a glass and wing fit and a tail refinement. The final race export has 572,702 triangles. The master has 758,550. Both have eight glazed openings, four rolling assemblies and five raised marks. Both glTF checks have zero errors and warnings. In nine matched views 30 of 31 measured contours improved. The private sheet covers both ends, profiles, corners and details. The [study](P2Body.md) records the remaining work. No change to the live roster.

### 1 January 2027 · 00:12 UTC · Holden SS V Redline Sportwagon

The Holden now has a [race mesh and master](VFBody.md). Their 645,220 and 832,574 triangles include four rotating wheels, fixed calipers, separate light clusters and the estate tailgate. Both pass the glTF validator. Wheel clearance is about 7 mm on the Holden and 4 mm on the Volvo. The [10-camera study](VFContours.json) still shows roof and end differences. Neither estate is on the live selection grid yet.

### 1 January 2027 · 00:39 UTC · Type 930 reflector, rear glass and lid

The [930 rear comparison](Type930.md) now covers two exports and 34 studio pairs. The 4K master passed 196 lighting checks, with no reversed upper rear quarter triangles or unpaired window edges. The centre reflector error fell from 13.78 to 2.78 pixels. The quarter-view plate and spoiler regressed on the old camera. Keep both projections. Verify the headlights and upper body before integration.

### 1 January 2027 · 01:08 UTC · 930 bonnet, lamps, wheels and sides

The late upright 930 now has new front, side and wheel geometry on top of the revised rear. See the [38-view report](Type930Front.md). The two GLBs pass validation, wheel, fitting, rail, glass and 196 lighting-state checks each. Traces from two independent front views of other 930s are mixed. The old oblique lamp error is still high. The wider windscreen treatment is confined to the front pillars after a regression in the backlight. The workshop car has 654,863 triangles in the race mesh and 865,207 in the master. Verify browser performance before release. Checkpoint 05 remains live.

### 1 January 2027 · 01:37 UTC · 944 Turbo S pop-up lights and front panels

The [1988 944 Turbo S front study](Type951.md) records a working pair of hinged covers and 38 comparisons. Mean projected contour error changed from 8.53 to 1.47 pixels, with 64 of 66 outlines improved. The two exports passed 484 sampled cover positions in total and 196 illumination states per model. One crest and the low far-side lamp remain worse. The rear and the full on-track test remain open. The next complete Three.js archive and site promotion are still pending.

### 1 January 2027 · 02:05 UTC · 944 liftback, European lighting and apron

Compared the prior 06 front revision with the rebuilt European rear using 44 fixed-camera pairs and 105 rear outlines. [Rear measurements](Type951Tail.md) show a mean of 2.66 px on both the detailed and race versions. The tests retain the glass hidden under the spoiler and also measure the visible part separately. Both lights open without detected contact in 121 steps per side. The 66 front contours stayed unchanged. Verify the rear when packed and lit on track.

### 1 January 2027 · 02:30 UTC · DB5 front, sealed beams and trim

The [DB5 front study](DB5.md) includes 48 locked views across 17 cameras. The latest master and race exports each improve 56 of 66 traces. The master mean fell from 9.34 to 2.43 px. A second run reproduced the results directly from the files. The physical glass gap, mounting and wheel checks pass in model space. Continue with oblique lamp profiles, mirrors, glass, cabin, rear, opening bonnet and circuit lighting.

### 1 January 2027 · 02:58 UTC · 1977 V8 Vantage body, lighting and wheels

The [1977 Vantage study](V540.md) has 62 comparisons from 18 cameras. Of 161 measured edges, 156 improved on both builds. The mean on the master fell from 13.72 to 2.00 pixels. Re-running the four comparisons from the two pairs of files reproduced every trace. Next are both newer Vantages, further work on glazing and the rear corners, race rendering, opening bays, sound, handling and the circuit.

### 1 January 2027 · 03:27 UTC · V8 Vantage 4.3 manual, 2005

[2005 V8 Vantage](VH43.md) · 72 matched views and 124 checks on both exported meshes. The master and race each improved 122 outlines. The detailed model's mean front lighting error fell from 10.70 to 1.76 px. All 196 light states passed per mesh. The current Vantage is next, then further circuit, vehicle, engine bay, audio, controls and publication work. 05 remains live.

### 1 January 2027 · 03:52 UTC · Current Vantage, 4.0 twin-turbo coupe

[Current green Vantage](AM6.md) · 80 comparisons, 134 traced outlines per mesh, 133 improved on each, including 45 of 45 front lighting checks. Projector identity is now determined by position. The nine regular vehicles and eight supplied cars all have 06 candidates. Integration and circuit, engine, sound and driving work continue. 05 stays live.

### 1 January 2027 · 04:20 UTC · Grid, main grandstand and Tarzanbocht

[Zandvoort, straight and first turn](Straight06.md) · 123 selected references. Eight matched pairs plus detail crops. The wheel appears in the intended rear view. Added a lossless previous-event surface layer, six joined roof panels, terrace, grass and race hardware. Haze, seating and shadows remain open. Checkpoint 05 stays available.

### 1 January 2027 · 04:48 UTC · Lighting and all fourteen turns

[Lighting and lap comparison](Skylight06.md) · Added the Rust sky visibility bake for 257 batches and 87,997 spectator positions. Compared fourteen driving views and nine detail cameras. The two sky seams are resolved. Track cameras now omit car reflection draws on wholly empty views. The wheel, banks, signage, barriers and vegetation still need review. The 17-car release is in development.

### 1 January 2027 · 05:16 UTC · Gerlach, banking and grip surface

[Gerlach and Hugenholtz](Bank06.md) · Added the orthophoto paint table, seven measured changes in kerb height and recovery of clipped ground distances. Verified 260 lighting batches, the rail geometry, 169 terrain tiles, 62 sector joins and 64 finishes. The two yellow markers are within 9 pixels of their locations in e005. The reference includes different sun, fence and crowd arrangements. The upper sign, outer slope and kerb sides remain open.

### 1 January 2027 · 05:43 UTC · Hugenholtz crossfall and Gerlach trackside equipment

[Hugenholtz and Gerlach](Bowl06.md) · Revised crossfall, toe heights, verge signs, wall panels, steel, the camera platform footprint and event equipment. The continuous surface and the fine local mesh differ by up to 1.37 mm at sampled triangle centres. The previous mesh over the new surface differed by 5.49 mm. Nineteen of 21 slope estimates improved. Check high-side venues, the T2 fence, near marker, remaining foliage and most of the outer track before release.

### 1 January 2027 · 06:10 UTC · Slotemaker clubhouse and the uphill junction

[Slotemaker and the climb](Crest06.md) · 38 game frames and 27 comparisons. Replaced the club walls, added the roof and terrace and revised signs at the short course branch. Comparison with a second camera showed the low dune still had sparse cover above the path. Check those plant roots in the next revision.

### 1 January 2027 · 06:44 UTC · All downloads before the garage and a new Turn 9 profile

[Turn 9](TurnNine06.md) and [startup](Startup06.md) · 34 matching game frames, 27 comparisons, two startup screens and a new check for the launcher. The 15-car test site is 202.51 MB up front. The offline test passed with zero later web requests. The two new wagons and refreshed fleet still require full integration. Continue through Scheivlak and Masters.

### 1 January 2027 · 07:00 UTC · Five shoulder profiles, the coast and the site update request

[Scheivlak and Masters](Scheivlak06.md) · 20 paired cameras and 27 comparisons. Five local kerb profiles improved on reserved strips. The 15-patch error fell to 15.13. The owner requested immediate release integration. The 17-car test build passed 22 Rust checks and needs further work on wagon calibration, packaging and gameplay before replacing live 05.

### 1 January 2027 · 07:24 UTC · Interim 06 G is live

Published the integrated 17-car game on the owner’s instruction. Logged site revision 7, 34 model transfers and 34 clean one-lap class and mixed races. Sent the site link and the first lineup image and began the requested illustrated change list.

### 1 January 2027 · 07:29 UTC · Owner requests a full vehicle-dynamics review

Verified 17 standard models and 17 full-detail models after disconnecting the browser. The 26-page illustrated progress report has 51 model comparisons and nine circuit pairs. Added the request for substantially improved driving, starting with tyres and tarmac.

### 1 January 2027 · 07:40 UTC · Downloads verified and collision test repeated

All seven ordinary project ZIPs and restoration notes verified on Drive. Checked the single ZIP from the published GitHub tag. Preserved the pre-upgrade 06 G engine as a control. A second 34-race pass measured the car contacts directly and confirmed zero for these runs.

### 1 January 2027 · 09:24 UTC · Checkpoint 07 A

The request was to investigate the engine against real tyre, road, suspension, brake and aerodynamic modelling practice, then improve the driving experience broadly. The resulting 07 A is on the private website as version 8. The 97-entry reference index records how each source was used. Added four corner states with tyre deformation, thermal and hydraulic feedback, a coupled vertical model, axle coupling, road-load fits, yaw and platform aerodynamics, water, paint, wear, and HUD access to the measurements. Repaired two missing vehicle camera definitions, expanded the numerical view test and restored the truncated development record.

All 37 native tests passed. All 17 standard and detailed models loaded from the upfront transfer. A replay after disconnect used 22,138 ticks with zero subsequent requests. All 408 eight-car test races finished with one car contact and no track exits. The dry Rookie incident and a weak tall-tyre comparison remain recorded. The split-grip controller sacrifices too much straight-ahead deceleration. No new body shape or circuit structure is claimed for this build.

The Drive progress sheets cover component work and measured results at the time of each set. The 10:16 local set shows 204 completed test races. The final count incorporates the 204 additional runs, including the incident. The next development trial cleared that specific replay. Its fleet rerun is separate from 07 A. Keep updates to the code, reports, comparison images, complete checkpoint ZIPs and private site synchronized. Keep the January 30 Amsterdam site cutoff and monitor owner stop and instruction files during work.

### 1 January 2027 · 09:37 UTC · Complete 07 A delivery and traffic rerun

Published the full 07 A GitHub release, verified 2,483 files in the downloaded copy, checked seven separate Drive ZIPs and uploaded the [illustrated driving report](../media/updates/Apex-Run-07-A.pdf). A subsequent run of all 408 grids tested a closing-speed preview. There were no vehicle or rail contacts in the trial. The minimum projected clearance across the runs was 89 mm.

## 08 A rolling status

1 January 2027 · 12:41 UTC. **08 A is live on the private site**, Sites version 9. [Study](Dynamics08.md) · [Test results](Fleet08.json)

- Followed the request for a second, extensive dynamics comparison covering tyres, tarmac, braking, aero, springs and control. Recorded 182 public references. Captured tyre rigs, four-post inputs, hydraulic sweeps, crosswind tests, split surfaces, tracking and steering reversals.
- Fixed the false parking transition and unintended reverse braking after a 72 km/h sideways test. Retained the unassisted results and road-data uncertainties. All 59 native tests passed. All 17 cars loaded offline in both detail options.
- Received the new direction to pause car and track visuals and work on car-specific physics, engine and tyre sound in Rust. Reviewed both linked code projects. The 30-minute report and whole-game update now includes Drive and GitHub. The source audit distinguishes extrapolated data from measurements.
- The one-lap campaign has completed **748 of 1,632 races**. So far there are 5,984 finishes and 14,710 passes, 0 car contacts, 0 barrier contacts, 542 vehicle samples across the nominal edge and 0 overlaps. Counts include completed groups of 34 only. A single edge excursion can span multiple samples.
