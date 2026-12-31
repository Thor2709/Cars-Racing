# Progress log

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
