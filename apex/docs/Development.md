# Development report · 1 January 2027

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

**08 A is live.** The new Rust sound and steering modules are being tested separately. The review covers 17 engines, 136 thermal tests, two sets of 75 audio tests, 18 comparisons at rated engine operating points and five matched steering replays. Car and circuit artwork stays on hold.

[Study](Acoustics09.md) · [Source register](AcousticsSources09.json) · [Steering results](Candidate09.json) · [Audio samples](https://drive.google.com/open?id=1seye0vANyPhtOxNNutUy1WiNWtupXNHL) · [Illustrations](https://drive.google.com/drive/folders/1P6ol8tbZIF8Mg9Peo0VvqMeRze8RaB80)

Across the 17 idle tests, energy above 800 Hz fell from 70.15 to 99.68% in the first prototype to 0.15 to 6.14% in the revised one. The 75 revised renders had zero pressure resets, zero frames above 0.93 full scale and a maximum output of 0.817.

Mean absolute error across 18 comparison points is **14.3%**. The mean is 12.8% at torque peaks and 15.7% at rated power. The Volvo misses the automatic version’s torque limit at low speed even though its rated power agrees to within 1 kW. The DB5 is about 65 kW low at rated speed. The results rule out letting this first sound model set wheel torque.

The 08 A test has completed 748 of 1,632 races, with 5,984 finishes and 542 individual samples across the edge. The separate steering candidate has completed 238 of 544 races, with 1,904 finishes, 4,032 passes, 0 samples across the edge, 0 vehicle contacts and 0 barrier contacts. Tests count each 120 Hz frame outside the line. One excursion can account for many samples. The illustration was captured earlier, after 170 candidate races.

The full 13.46 project contains the playable 08 A files and both laboratory modules. The game still uses the 08 A sound. In the comparison sheets, the car views identify the vehicle and the graphs show the new work.
<!-- /lab1346 -->

## Driving build 08 A · 1 January 2027 · 12:41 UTC

**08 A is live on the private site**, Sites version 9. [Play](https://apex-run-zandvoort.givingsun2048.chatgpt.site) · [Offline ZIP](https://drive.google.com/open?id=1mnODGyoe7tOF_bBh0FkuBO1dTCF4rdVh) · [Physics study](Dynamics08.md) · [Fleet data](Fleet08.json) · [Race results](Grid08.json) · [Browser check](Startup08Check.json) · [Source index](DynamicsSources08.json)

The physics update adds a choice of calm weather, a 5 m/s westerly or easterly, or gusts from the southwest. Try the V70 R with Comfort, Sport and Advanced damping. Compare the same turn on dry, damp and wet asphalt. Cars now disturb the water and leave rubber and grit. The surface responds to heat. Brake pedal and caliper geometry, tyre construction and the coupled 600 Hz suspension all affect the result. The former low-speed shortcut no longer traps cars sliding sideways. The race still runs at 120 Hz in Rust/WebAssembly.

All **59 Rust tests** passed. In the new steering-reversal sweep, stability control gave zero flags out of 408, down from 58 in an early 08 trial. With assistance off there were 140 flags. The 340 separate slide cases returned no unwanted parking commands. The one-lap campaign has completed **748 of 1,632 races**. So far there are 5,984 finishes and 14,710 passes, 0 car contacts, 0 barrier contacts, 542 vehicle samples across the nominal edge and 0 overlaps. Counts include completed groups of 34 only. A single edge excursion can span multiple samples.

The cold start totalled 235,639,614 bytes in 100 requests. With one detailed car file withheld, the garage stayed locked at 96 of 97. After all 97 checks the disconnected browser selected every standard and detailed car, visited all four time settings, opened the sky and finished an eight-car race. No more requests followed.

**Scope decision.** The latest project instruction pauses vehicle and circuit art. Use the available time for a professional simulator comparison, vehicle-specific dynamics, combustion-driven audio and tyre squeal in Rust. Keep the earlier body review images for orientation. Report changes and update the whole game on Drive and GitHub every half hour. A stop file or direct instruction still takes precedence. The open engine project and Community Edition were reviewed separately. The demo was inaccessible. 08 A still contains the prior sound system.

A measured fit to all 17 cars is pending. Full tyre rig files, K&C curves, engine pressure traces, aero maps and local road friction are incomplete. The 37.45 m and 36.31 m V70 R braking runs use different test surfaces. Their difference is not a before-and-after improvement. [930 correction](../media/updates/2027-01-01-1316-09.jpg) · [Circuit comparison](../media/updates/2027-01-01-1316-17.jpg)

## Development build 07 A · 1 January 2027

**[Play Apex Run on ChatGPT Sites](https://apex-run-zandvoort.givingsun2048.chatgpt.site)** · [Vehicle dynamics study](Dynamics07.md) · [Sources](DynamicsSources07.json) · [Dry and wet screenshots](../media/race/07) · [Offline verification](Startup07Check.json)

The private site previously ran **07 A**, Sites version 8. The deployment was verified at 09:14 UTC. It includes all 17 vehicles, the seven driving views, all 14 turns, seven opponents and races of one to 72 laps. A new wet road model, updated Rust suspension and tyre forces, brake feedback and a new telemetry panel now work together. Use **B** to switch between dry, damp and wet tarmac before the start. **T** cycles the four lighting presets and **N** opens the sky on the grid. The settings allow an axle pressure change of up to 30 kPa in either direction.

The server delivered 100 files totalling **235.63 MB**. Chromium checked all 97 payload hashes. With the network disconnected it opened all 34 vehicle variants, tried all four times, opened Sky and finished an eight-car race. The tests caught a camera table missing the two wagons. A repeated test confirmed a visible wet race and seven wheel pages. The [before](../media/race/07/q8d2-running.jpg) and [after](../media/race/07/q8f-running.jpg) show the actual difference.

### What is measured

- **Driving.** The Volvo reached 100 km/h in 7.61 s against 7.7 s specified for the selected variant. Its controlled 80 km/h stops were 23.75 m dry, 30.33 m in a 1 mm film and 34.91 m on the same film with 98% of the usable tread worn.
- **Racing.** All 3,264 entries finished across 408 one-lap races. One contact occurred between Doc and Boost in a dry Rookie mixed grid. There were no measured boundary crossings or rail hits in this matrix. The [incident trace](Merge07.json) and [entire matrix](Grid07.json) preserve the failure. These figures describe computer-driven one-lap grids.
- **Limits.** The 255/55 tyre example is still a weak match. Holding the steering straight on the split-friction pad costs too much distance. All 17 vehicles stayed in the lane but fell short of the 50 km/h braking-rate proxy with the rack held straight. All 17 met it with a test driver countersteering. The wet film is synthetic. Real circuit friction and production tyre data are missing. This is an engineering model for a game.
- **Art.** 07 A retains the 06 G body geometry and surrounding structures. It changes grip, road water shading, vehicle response and cameras. Close-ups, body reference work, convincing reflections, wheel spray, later circuit sectors, cabins and sound remain open. A detailed model can still take time to decode after the network phase.

The previous development report had lost part of its first page to an output truncation marker. That passage has been restored from the earlier saved revision. The dated entries below describe the build being discussed at the time.

### 1 January 2027 · 09:37 UTC · Complete 07 A delivery and traffic rerun

[Read the 26-page driving report](../media/updates/Apex-Run-07-A.pdf) or [download checkpoint 07 A](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-07). The report compares the earlier geometry and 06 G bodies, the same cars on dry and wet asphalt, the tyre rigs, a repeated-stop test and the incident replay. The body geometry is unchanged in this pass. The GitHub ZIP was downloaded and checked against all 2,483 master files, including 2,160 in ThreeJS. All seven Drive ZIPs passed their SHA-256 checks. Part A runs alone. Extract all seven into the same parent folder for the full tree. [Transfer record](Checkpoint07.json).

**After 07 A**, a development branch changed the fixed 0.42 s lateral preview to a 0.42–1.48 s window. It depends on the closing speed and estimated relative braking on the selected road. The window grows only where the vehicles might meet. In the dry Rookie replay the minimum projected separation over the lap changed from −0.209 m to +0.232 m. Across all 408 repeats, 3,264 entries finished with no measured boundary crossings, barrier hits, vehicle contacts or projected overlaps. The narrowest margin anywhere was 0.089 m. Dimensions, yaw and road coordinates enter the body test. A pass here does not establish clearance for the rendered mirrors or for a human driver. The [development result and source change](Closing07.json) and [07 A results](Grid07.json) are kept side by side. The published 07 A binary still includes the original behaviour.

## Checkpoint 06 G · Historical record

**Checkpoint 06 G shipped on the private ChatGPT Site.** It had 17 drivable cars, one to 72 laps against seven opponents, seven camera choices, with incomplete wagon coverage and the time of day control under **Settings → Race**. Use **T** to switch between midday, golden hour, night and dawn. Choose **Sky** on the grid or press **N** to examine the Moon, star field and astronomical imagery. The sky is a dated observation with selectable lighting presets. It does not advance as a live planetarium.

[26-page illustrated comparison](../media/updates/Apex-Run-06-G.pdf) · [All 17 cars](../media/updates/Apex-Run-17-cars.jpg) · [Full disconnected test](Full06.json) · [Storage tests](Transfer06G.json)

**[Complete download](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-06)** · [File verification](Checkpoint06.json) · [Collision checks](Traffic06G.json). Choose **Source code (zip)**. Unpack it and open `ThreeJS/play.html` alongside `vehicles.js`.

### Released on 1 January · 07:21 UTC

The loading page shows **APEX RUN · 06 G**. Select **Wagons** for the Volvo V70 R P2 and Holden VF II SS V Redline Sportwagon. This interim release includes the first 06 revisions of all eight film models, the nine road cars, the revised Rust drivers, the circuit through Scheivlak, Masters and Turn 9 and the new lighting. The site has a single download phase of **235.62 MB** on a cold start. This includes the 17 detailed models. Choosing one later still needs time for decoding and graphics memory.

In the packaged game I verified 34 model transfers against their source files and disconnected Chromium after startup. I could select the wagons, cycle the lighting, use Sky and complete a mixed eight-car race. A separate simulation test completed all 272 entries in 34 one-lap races with zero reported contacts. The Volvo accelerated to 100 km/h in 6.56 s against a 7.7 s target. This needs work. The cabin prototypes and further bodywork, sound and circuit revisions are in development. The current priority is a measured revision of tyre contact, tarmac, braking, suspension and aerodynamics.

**Latest workshop comparisons** · [Boost](BoostStudy.md) · [DJ](DJStudy.md) · [Wingo](WingoStudy.md) · [Snot Rod](SnotStudy.md) · [Lightning McQueen](McQueenStudy.md) · [Sally](SallyStudy.md) · [Doc Hudson](DocStudy.md) · [The King](KingStudy.md) · [BMW](BMWStudy.md) · [Holden Sportwagon](VFBody.md) · [Volvo model](P2Body.md) · [Estate engineering](EstateEngineering.md) · [Fixed reference library](ReferenceLibrary.json). The latest game includes these revisions. The earlier workshop notes below are a dated record.

### 22:38 UTC · Passing, braking and stopped-car tests

I replayed the same 16 races with the old and revised Rust drivers. The earlier rules saw the nearest leader, even when a different car blocked the path. The revised rules check the other cars, account for their widths and speed, hold a passing side and leave room before turning in. Separate contact starts fell from 8,536 to zero. All 128 entries finished. Passes fell from 327 to 254 and the mean finish moved from 141.358 to 143.233 seconds.

Across all four settings, 960 cars finished 3,840 individual laps with 3,172 passes, no body envelope overlaps, no road-edge violations and no recorded solver contacts. A stopped player facing forward was passed 9,800 times. With the player turned across the road, 1,110 drivers passed and 150 waited where there was too little space. A separate 72-lap mixed race at Expert pace finished with all eight cars, 19 changes of order, no contact corrections and no measured track excursions. Neutral manual steering produced zero rack command on all 15 cars. The camera test covered 8,192 frames, and all 22 Rust tests passed.

These are repeatable test results for the 06 candidate. A human can still cause a collision. The test does not certify every scenario or a subjective driving feel. The owner site continues to run checkpoint 05. [Read the method, individual results and limitations](Traffic.md) or [see the controlled before-and-after cameras](../media/race/06/README.md).

### Earlier release · 05

All seven road vehicles received five rounds of body, glass, lamp, running gear and finishing work. See the [matched road-car review](AngleReview.json) and the separate [eight film-car checks](FilmAngles.json). The film cars retain their supplied geometry as the base, with the earlier revisions in place. They are playable, and all eight still need visual work. The two additional estate cars are in the reference collection stage. No track mesh changed in this release. The circuit, steering and handling are still under review.

The complete deployed directory is **201.76 MB**, including the optional full-detail catalogue. A clean browser fetched **39.13 MB** to reach the grid and **57.43 MB** through the first eight-car race. Entering Night and Sky required no further data. The two offline game files total **95.44 MB**. Compared with 04, the site is 10.9% smaller, the race transfer fell 11.5% and the offline pair fell 31.4%. These numbers include the new models.

### Controlled compression study · 04 content held constant

The following measurements keep the models and circuit fixed to isolate the three lossless compression passes. The complete website in this controlled test dropped from 226.5 to 182.6 MB. The requested 10–20× reduction with immediate loading remains out of reach. The existing WebP images alone use 25.85 MB of the 38.44 MB required for the test grid. A tenfold reduction would allow just 4.11 MB total. None of the lossless methods tested reached that budget.

| File bodies, decimal MB | Delivered 04 | Second pass | Third pass | Saved from 04 |
| --- | ---: | ---: | ---: | ---: |
| First visit to the grid | 41.09 | 39.17 | 38.44 | 6.4% |
| Through the first eight-car race | 64.90 | 59.13 | 56.75 | 12.6% |
| Further requests for Night and Sky | 0 | 0 | 0 | — |
| Complete static site with every 4K option | 226.52 | 186.70 | 182.64 | 19.4% |
| Offline game and vehicle files together | 139.20 | 92.53 | 87.09 | 37.4% |

1. Tested lossless encoders on 66 files comprising the original 76.04 MB of vehicle, circuit, simulation and image assets in the web directory. The best per-file streams total 69.79 MB before including a decoder. The benchmark compares bytes for these streams only.
2. Encoded the images inside the cars with Lepton and compressed the geometry and other data with LZMA2. The game uses a Rust decoder in a worker. The photo data is restored to the exact source JPEG. The 4K vehicle files remain available individually as in 04.
3. Split vertex attributes into streams, stored integer differences and put the 630,756 plant records back in their original 719 tiles after decode. Tested all 15 full and 15 race GLBs, scene and simulation binaries and the newly separated course JSON. The reconstructed files matched the originals byte for byte. A browser test caught a startup fault in the initial candidate. The corrected build passed the cold grid, first race, night and telescope tests. It required 60 GETs at the grid versus 57. Both builds downloaded the same visual assets at each step.

These are body sizes on a clean browser profile over loopback before any HTTP text compression, headers or caching. Decoding needs additional computation and temporary memory. Measurements do not predict download times over an individual connection. The offline pair excludes project source, the full master catalogue and the rest of the checkpoint ZIP. A [machine-readable comparison](Compression.json) includes per-file counts and original SHA-256 hashes.

The original checkpoint 04 models and reference cameras are retained for comparison through five rounds of work per road car. Each release includes a complete Three.js archive with all files verified independently from the playable website.

### 09:54 UTC · Bodywork and wheel housings

**Pass 1 of 5 is complete for all seven road vehicles.** The [first bodywork review](../media/road/05/01/README.md) pairs two photographic angles per car with the new geometry. Rebuilt the lower shells, sills, fenders, turned wheel lips, wheel tubs and interior returns. A native Rust scan caught leather piercing the doors and tail lights. With the glass made opaque, visible upholstery fell from 108,482 pixels on the first draft to 657 and then 103 over 238 images. The largest remaining patch contained eleven pixels. These are counts of projected pixels, not separate defects.

Both views are held fixed. Overlap on the first angle ranges from 94.0 to 95.5%. Some second angles lost a fraction of a point. In particular, the 2005 Vantage still needs work on the rear and window pillars. A silhouette score does not measure fine detail, realism or fit in an unseen view. The dimensions agree with the target table to within 0.001 mm on the meshes, which checks export precision only.

### 10:09 UTC · Cabin outlines and joined roofs

**Pass 2 of 5 is complete on all seven road vehicles.** The [glass and pillar review](../media/road/05/02/README.md) shows the two reference views with the new roof sections, seals, screens and side windows. Mean overlap with hand-traced side glass increased from 66.5% to 92.6%. The front or rear screen seen in the second photograph rose from 62.1% to 83.7%. These are averages of the seven individual scores. The 2005 Vantage rear screen is still the least accurate at 68.3%, and the outer silhouette at that angle fell from 93.1% to 91.1%. The rear quarter and bumper need further work.

A sharp reflection on that car revealed a crease where the pillar joins the rear wing. Smoothed the profile and joined all fourteen roof rails. Before joining, two different mesh spacings produced discrepancies of up to 5.02 mm along the corresponding samples. All 4,984 edges on these joins now have exactly two triangles in the exported GLBs, both oriented correctly. The same upholstery check as in pass 1 found sixteen isolated pixels in 238 images.

### 11:03 UTC · Front and rear details

**Pass 3 of 5 is complete on all seven road cars.** The [nose, tail and lighting comparison](../media/road/05/03/README.md) includes eight renders per car, two overlays and the individual measurements. The centres of 31 beam and brake lights now miss the marked positions by a mean of 5.50 pixels in an 800-pixel-wide view, down from 16.59 on 04. These points guided the work. Other photographs can still reveal errors. The two largest offsets, 17.23 and 19.42 pixels, occur in the 2005 Vantage tail lights. That car’s rear silhouette improved from 91.1% in pass 2 to 92.4%, still below the 93.1% starting point. Both Porsches also lost some overall silhouette overlap. A closer lamp fit does not guarantee a better outline.

The later Vantages and BMW now have 36 openings cut through curved front and rear panels. All 6,713 rim edges meet the return without a gap. The BMW common trim photographs show a pre-facelift 740d M Sport. The model retains a 730d badge and its own engine. Three isolated pixels of upholstery remained in the 238-view test, all on the BMW. This pass also fixed the GLB inspection data after panel trimming. The three affected exports retained identical binary data. All 4,984 roof edges were checked again. The live site and complete archive remain at checkpoint 04.

### 11:33 UTC · Movie comparisons

**All 16 posed portraits are now available.** Download the [combined viewer](https://raw.githubusercontent.com/Thor2709/Cars-Racing/main/apex/show/Compare.html) (93.4 MB) and open the saved file. Choose a car, then compare its game geometry in the studio with the original movie image or publicity artwork. The portraits use separate studio lighting and posed parts. They are not screenshots of the game. Camera estimates, animation timing, foreground objects and source resolution limit a direct match.

The combined viewer includes 3,840-pixel portraits and 695-pixel previews. The [eight folders](../show/full) have 48 full-size views per stage per car, including the original, an intermediate revision and the race model. Tested all eight reference switches, the wipe, the angle controls and phone width. The [Snot Rod comparison](../show/full/3) still shows a difference in the blower position, wheel finish and light under the side pipes. Inspect those in the actual race and in the studio before accepting the match.

### 11:48 UTC · Half-hour visual updates

The 22:44 project note requests one brief before-and-after image for each 30 minutes of active development. Each update will identify the interval in UTC and distinguish test images from the live build. The [11:16 to 11:46 sheet](../media/updates/2026-12-31-1146.jpg) shows the driver view in the 944 Turbo S and the BMW's revised front wheel.

Both the race and studio meshes passed the revolving brake tests after a pin on the high-detail calipers was moved. All seven models completed a lap in the instrumented test. The next task is to measure whether the tyres enter the liners and body under the recorded suspension movements. Driver camera position, moving instruments and the two modern central displays are in development. Checkpoint 04 remains live.

### 12:11 UTC · Suspension and the view from the driver’s seat

The follow-up project note at 22:53 asks each half-hour sheet to cover every changed topic. Keep one compact image per period, combining visual comparisons with measured results. Continue publishing full evidence in the repository and a complete Three.js ZIP in Drive at each actual checkpoint.

The seven road cars now share a Rust suspension model with the renderer. Steering angle, caster, camber gain, corner travel and track-width changes affect the tyre contact point. Camber thrust enters the combined-slip tyre calculation before saturation. The DB5 and 1977 Vantage rear wheels follow a common axle angle. The linked-wheel model constrains tilt only. Their vertical loads are still integrated per corner. The film cars retain their previous wheel kinematics.

Reworked the wheel tubs and undertrays, shortened the DB5 front bumper returns by 22 mm and allowed more space at the front of both the 930 and latest Vantage. Changed the pitch reference from ground level to mean hub height. A sample of maximum compression, droop and steering missed brief contact events, so the final test checks every simulated step. All 523,028 moving wheel poses on seven separate laps, 350 front-wheel steering positions and 28 neutral checks cleared in both test mesh resolutions. The closest measured gap was about 2.2 mm on the race mesh and 1.1 mm on the HD mesh. The envelope tolerance is 0.16 mm. The results apply to these laps and the named body parts. They cannot guarantee no contact at other settings or during accidents. [Measured poses and dial checks](Wheel-sweep.json)

The original cockpit positions hid 56 of 598 scale marks. Adjusted four columns, two pairs of dials and the 930 column shroud. At default eye height with the wheel centred, the revised road cars expose all 598 marks. The 2005 Vantage has a counter-rotating rev counter and the two newest interiors show gear, speed and position on a live circuit map. The seat, column and linkage dimensions are estimated from reference images and suspension layout.

The nine additional [multi-lap races](Suspension-races.json) covered 208 car-laps in production and mixed grids. Every car finished, with no stops reported or excessive lane departures flagged by that test. Separate tests cover reverse, stability and traction aids, braking, neutral steering on a curve and camera continuity. The 930 rear script is reversed in the inspection renders. Correct it during pass five. Checkpoint 04 remains live.

### 12:13 UTC · Fourth correction on all seven road cars

**28 of 35 road-car revisions have passed the stage checks.** The [fourth review](../media/road/05/04) has ten views of each car, two camera traces and measurements. It includes model-specific treads, castings, rotating discs, fixed calipers, side openings, handles, mirrors, cockpit assemblies and live instruments. The 49 exterior fitting marks project an average of 4.47 pixels away from the corresponding marks on the 800-pixel reference views. The BMW fuel door and the 2005 Vantage door handle are still over 10 pixels off in at least one view.

The 12 side vents have 1,612 checked boundary edges. Roof joins passed on all 4,984 standard and 6,064 HD edges. Brake clearances at every rotation were positive, with a minimum 0.82 mm between rotating discs and stationary brake parts on the HD mesh. The [HD instrument and travel tests](Wheel-sweep-HD.json) also passed. The first seven pre-release cockpit comparisons are available in the review folders. Checkpoint 04 is unchanged.

With opaque windows, the interior test still picked up 69 pixels across 238 views, including a group of five at the foot of the 1977 Aston windscreen. This is a high-priority fix for pass five, alongside badging, paint and lighting. The steering corrections above are independent of the remaining exterior work.

### 12:43 UTC · Body seams and metal badges

[Open the detail comparisons](../media/road/05/details) for 26 matched close-ups across all seven production cars. The fifth correction is in progress. Checkpoint 04 remains on Sites.

- The geometry check now identifies the actual triangle behind an exposed trim pixel. With the glass treated as opaque, 69 interior pixels were visible in the 238 original views. The revised model showed zero at 1,000 × 600 and 1,920 × 1,152. A high-resolution check found a small joint on the 2005 car before the fix.
- Fitted the 42 window seals to 14,762 edges. The 48 recesses now have 8,345 paired inner edges. Improved the triangulation of their liners and joined another 1,272 edge segments around the ends of the two modern Vantages and BMW.
- Reversed three Porsche graphics, moved the early V8 emblem to match the grey reference car and removed extra side graphics. Added solid badges with shaped edges. Checked the direction of 46 graphics. The Rust contact test measured 4,508 locations on 26 raised marks. The projected perimeter matches its chosen depth within 0.001 mm. That tolerance is internal to the mesh. Badge dimensions are estimates.
- The 930 wing naturally obscures the script when seen from high above. All 7,655 isolated face samples were visible from the rear at 22°. This assembly still needs a final material and lighting review.

### 12:44 UTC · Full-car views in interval comparisons

The owner’s 23:42 instruction adds full-car views from several angles to the existing half-hour comparisons. The [12:46 sheet](../media/updates/2026-12-31-1246.jpg) pairs three whole-car views per model with the changed details and test results. It covers all seven affected production cars. There was no circuit revision in this interval.

### 13:10 UTC · Lamps, paint and saved lighting

**In development for 05.** The [half-hour comparison](../media/updates/2026-12-31-1316.jpg) contains three full angles on both sides of the comparison for all seven cars. It includes the real settings panel and four in-game lighting conditions. The [lighting review](../media/road/05/lamps/README.md) links 39 studio pairs, seven game pairs and the test record. The site still runs 04.

The updated Race settings remember the selected time of day. **T** cycles through midday, sunset, night and dawn. **N** from the grid opens the sky viewer and returns to the previous time on exit. **L** and a button on the speed display cycle automatic, off, low and high beam. The 944, 930, 1977 Vantage and 730d can also use front fog lamps with low beam. Opponents keep automatic lighting independent of the player. In inspection, **Space** cycles idle, engine revs, braking and reverse on the road cars. Different beam lengths, spread and falloff affect the track surface as the car pitches and rolls.

Seven new paint settings separate the solid red Porsche finishes from the metallic greys, silver and green. The lamps now have individual optical parts and switched materials. The 930 centre panel no longer lights under braking. The green Vantage and BMW instrument displays now bypass a lighting shader intended for physical surfaces. The 944 passed electrical tests with a dark centre because a backing panel crossed the reflector bowl. Replacing both faces with open surrounds cleared the beam in the repeat studio capture.

All 1,372 switch tests passed, plus 90 frames of the 944's pop-up mechanism. The settings panel passed layout checks at nine viewport sizes and restored the chosen time, lamps and fog setting after reload. The 238-view bodywork test also passed at 3,840 × 2,304 on the preceding window-seal revision. No track geometry change in this interval. Further work includes the 1977 auxiliary bowls, BMW projector contrast, bypassing the legacy shared material in the lower detail versions and repeating the four-sky checks on the final meshes. Beam shape, output and paint values are visual estimates.

### 13:43 UTC · Lamp fit, body outlines and distance checks

[See all seven cars and the two night comparisons](../media/updates/2026-12-31-1346.jpg) · [Open the Vantage chart, close-ups and measurements](../media/road/05/lamps/fit/)

**The 2005 Vantage rear corner is closer in three of four checks.** I used three 2,592 × 1,944 photographs from Geneva and the camera's lens information to check the shape against the original wheels and silhouette. With the cameras fixed, I changed the hatch, tail lamps, reflector, exhaust surrounds, lower intake and rear edge of the roof. A close-up caught a triangular piece of the panel through one lamp. The shortened roof return now ends under the deck.

At 800 pixels across, the average gap to the near lamp fell from 20.28 to 8.66 pixels. The side return fell from 25.96 to 19.68 and the exhaust from 10.45 to 5.71. The far lamp went from 3.53 to 8.09. The separate four-point light check moved from 10.99 to 11.22. The photographic fit remains approximate. The rear reflection needs a softer spread.

**The front lights now show through their housings more clearly.** I corrected the 1977 spotlights, the 2005 dipped and full beams, the current Vantage's three running lights and two separate projectors, and the BMW's reversing lamps and front projectors. Verified 1,372 settings combinations and 90 additional pop-up frames. The 126 game frames span two revisions, seven cars and four time settings. I checked the further housing changes separately.

All seven models retain their 45 switched parts at both viewing distances. Dropping 84 replacement lists saved 49,572 bytes of index data on the new geometry. It increases the triangle count on distant cars. These figures only refer to that file. The final race and gallery models still need tests and complete package measurements. Checkpoint 04 remains the playable release.

### 14:12 UTC · One car per comparison and a new reference collection

**The playable version remains checkpoint 04.** This is a development review. Use Settings → Race → Time of day, or press T, to choose Day, Sunset, Night or Dawn. N opens the night telescope on the grid. The earlier build includes a high-resolution NASA star panorama, ESA catalogue data, lunar imagery and separate deep-sky photographs. The latest road-car work is still being tested.

**What changed in the last half hour.** On each road car two local light positions gave way to a set measured from the emitting triangles of the exported lamp assemblies. Colour and power now follow the actual material and switch. Red light still reaches nearby cars and asphalt. A shader check prevents the road light from creating an extra bright spot on the boot of the car that generated it. The 2005 Vantage was the clearest example. These are short-range reflection estimates. Lamp intensities have no calibrated photometric units.

| Vehicle | Local light sections per side including central sections | Earlier outline overlap, two angles | Largest fitting error at 800 px width |
|---|---:|---|---|
| [944 Turbo S](../media/updates/2026-12-31-1416-08.jpg) | 6 | 95.2%, 92.6% | Mirror 6.7 px |
| [911 Turbo S](../media/updates/2026-12-31-1416-09.jpg) | 5 | 94.1%, 92.1% | Mirror 6.7 px |
| [DB5](../media/updates/2026-12-31-1416-10.jpg) | 5 | 95.2%, 94.5% | Vent 6.5 px |
| [1977 Vantage](../media/updates/2026-12-31-1416-11.jpg) | 8 | 95.8%, 94.4% | Mirror 5.3 px |
| [2005 Vantage](../media/updates/2026-12-31-1416-12.jpg) | 13 | 94.3%, 91.7% | Handle 10.6 px |
| [Current Vantage](../media/updates/2026-12-31-1416-13.jpg) | 11 | 94.1%, 94.8% | Handle 8.6 px |
| [730d xDrive](../media/updates/2026-12-31-1416-14.jpg) | 10 | 95.4%, 94.8% | Fuel cap 11.8 px |

The table records older camera fits for context. None of these overlaps establishes millimetre accuracy. No body was traced from a rejected photograph. The lighting test exercised 126 combinations of distance and switch state, including 266 active light sections. The separate electrical test covered 1,372 states and 90 pop-up frames. The controlled bench rendered both versions of the local reflection calculation with the same cameras, paint, lamp power and exposure. All 84 files decoded at 850 × 510 with distinct before and after hashes. The rendering process returned a nonzero status at the end without a diagnostic. Completed game-camera pairs are identified separately in the sheets. The comparison interval made no circuit changes.

**Reference research.** The first intake of the [new library](ReferenceLibrary.json) indexes 195 different files. Of these, 104 exceed 1,920 × 1,080 in both directions and 50 reach 3,840 × 2,160. This includes unsuitable views. First inspection placed 26 outside the modelling set, 34 in related-model research, 69 in visual context, 13 in detail review and 53 in whole-car or camera review. The 1,500 px Pixar finals are useful for lighting, with a shortage of higher-resolution front, rear, roof and underside views. Concept sheets and toys are excluded. The 2025 Vantage has 4,500 px engine and trim images. A 15,362 px Volvo still shows the front corner. Current Holden candidates mix SS wagons and Redline sedans. An exact Redline Sportwagon is still required.

**New instructions, 00:43 and 01:00 local time on 1 January.** Give each changed car its own half-hour image including multiple whole views, details and checks. Give a changed circuit its own image. Prioritise a new reference collection with direct, high-resolution close-ups, resolve equipment and study the current meshes before further body edits. Use the new approved set exclusively for subsequent visual fitting. Older fits stay in historical reports. Add a very dark blue P2 Volvo V70 R and Red Hot Holden VF SS V Redline Sportwagon. Research each engine, moving engine bay, working opening panel, load and RPM sound, exhaust path and tyre noise. These are outstanding tasks. A faithful match requires independent images and recorded measurements. The active roster still has fifteen cars. Keep the complete Three.js archive with each numbered checkpoint.

### 14:42 UTC · New photo comparisons and the packaged 05 build

Seven new photographs were traced on an 800-pixel grid. Each pair uses one fitted camera across both revisions. [AngleReview.json](AngleReview.json) records the original files, equipment caveats, observed hub errors, body and glass comparisons, per-car findings, motion and braking. The 944 pods are folded in the matched profile. The generic studio views keep the lamps raised.

| Mean across seven angles | 04 | 05 |
| --- | ---: | ---: |
| Body area overlap | 92.78% | 93.82% |
| Side glass area overlap | 75.78% | 69.87% |
| Mean outline miss at 800 px | 4.87 px | 4.16 px |

Six of seven silhouettes improved. The 930 was essentially unchanged, slightly down. Four window fits got worse. The early Vantage dropped from 83.1% to 53.3% with the front point of the glass 40 px short. Check camera range and static side views before revising the pillars. A single perspective image cannot establish an engineering tolerance. The US 930 and early V8 specimen are family comparisons. All seven measurements use the new set only. The full revision history remains available.

At 120 Hz the seven road cars made 523,028 moving wheel checks per resolution. Neither version reported a crossing of the body in these test laps. The 17 engine tests passed. The straight-line tests included assisted and unassisted stops, reverse and traction control. The new full models contain 4,863,913 triangles in total. All 15 race and 15 optional detailed models in the staged build decoded byte-for-byte. A local browser opened all 15 detail models. Cold grid and race fetched 39,127,394 and 57,432,057 cumulative bytes. Selecting night and opening the telescope added zero in this test. The whole build takes 201,762,958 bytes. Offline takes 95,444,532 bytes. This is an 11.5% reduction on the 04 cold race and 10.9% on the 04 site, including heavier geometry. The lossless target of 10–20 times smaller remains unmet.

The 14:46 Drive set compares each car from three studio angles, the new photograph, a matched detail and the game at night. Two additional studies show reference improvements for the P2 V70 R and VF Sportwagon. Both wagons are in research. The open repository keeps original model renders, traced comparisons and source citations. The owner edition adds small photographic comparisons. No new mesh or circuit changes in this half hour. Review of new film frames, official stills, auction galleries and mechanical details continues. The live version remains 04 pending release checks.

### 15:06 UTC · Private checkpoint 05 and individual film checks

The owner-only site accepted version 6 on 31 December 2026. The deployed source is `27b2ecf12e6fa538e26f43c08cde6dc8500e8233`. The site rejected a 95.5 MiB Git upload. Four smaller batches carried the detailed car data and a final tree comparison verified the exact revision. The owner has not requested public access. The online date gate runs through 30 January 2027 in Amsterdam. It cannot guarantee a provider shutdown or uninterrupted hosting.

We recovered all 15 detailed models with readable names and checked all 345,324,572 bytes. The offline pair reached the grid over a local server. Direct file URLs are restricted in the test browser. The screen-bounds check found a cropped map on five phone and tablet sizes. Removing the conflicting rule fixed all five. The [side-by-side game captures](../media/updates/2026-12-31-1516-99.jpg) show portrait and landscape.

The [camera study](FilmAngles.json) uses the same view for each supplied and current car. Overlap improved for Boost, Wingo, Sally and Doc Hudson. DJ, Snot Rod, Lightning McQueen and The King lost area agreement. Doc went from 84.0% to 90.7%. The King went from 90.9% to 85.2%. Snot Rod repeats a frame seen in an earlier crop and is a control. Temporary expression, body roll, wheel pose, the camera fit and the small number of pixels on some cars all limit interpretation. These are diagnostic views. The bodies were unchanged this interval.

### 15:18 UTC · Complete release verified

**[Download checkpoint 05](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-05)** through Source code (zip). The [manifest](Checkpoint05.json) records 2,121 game files, 111 hosted or report files and two recovery files. The checkpoint contains the complete Three.js directory including dependencies, the offline pair, the online build, all 15 race meshes, the full-detail catalogue, the Rust code for this runtime and the compiled simulation. The authoring repository retains the source studies and additional assets.

GitHub returned a 496,831,410-byte ZIP. Every extracted file matched the corresponding original. All five standard ZIPs in Drive matched the locally verified SHA-256 values. Extract the A archive to play, or extract A, B and the three C files together in one empty folder to restore the whole project. The private site link is in the Drive edition. [Browser measurements](Transfer05.json) confirm 39,126,632 bytes to the grid and 57,431,295 through the race. Both Night and the telescope added zero requests.

The film-camera review flagged further work on engineering and appearance. The 05 bodies remain frozen during the fresh source review. The two additional estates, new engine assemblies, measurement-based audio, real-world vehicle calibration and track detail remain open.

### 15:40 UTC · New reference measurements for 06

**05 remains live.** This work measures discrepancies before any new body is released. The [photograph register](ReferenceLibrary.json) now covers 1,189 files, including 1,188 distinct byte sequences. 526 exceed 1,920 × 1,080 in both dimensions. 181 meet or exceed 3,840 × 2,160. These counts include rejected and related-trim images. Repeated angles can be different files. The [film notes](../refs/film-checks.psv) record 119 observations in 94 frames, including repeated views and warnings about lighting, damage and pose. A second gallery limit ended further requests to that host.

**Eight film details.** [Separate camera comparisons](FilmDetails.json) set 16 framing marks and tested 30 additional points. Inspect Boost’s exhaust to carbon-fibre transition, DJ’s four window speakers, Wingo’s lamp spacing, Snot Rod’s intake lip, McQueen’s clear tail lenses, Sally’s wheel and side marker, Doc Hudson’s grille braces and The King’s number 43. The three inner fasteners on McQueen’s rear wing land within three comparison pixels. The clear lenses sit 24–27 pixels below the photographed points. Doc’s grille feet span about 82 pixels against 107 in the still. Do not convert these screen measurements to millimetres. Two fixed points set in-plane scale and rotation after estimating perspective.

**Early V8 Vantage.** Four new photographs, each 4,800 pixels wide, independently show a better outer silhouette and worse side glazing in 05 than 04. The 2006 model-year vehicle is a related early 4.3. The 2005 target retains its own specification. [An isolated pane test](Glass06.json) fitted two views and tested two others plus a different press shot. In the three checks, overlap moved from 45.9%, 66.8% and 53.3% to 73.8%, 78.2% and 80.9%. The independent press result is still below 04’s 83.1%. Rebuild the openings, roof, trim and door panels before committing any correction.

**V70 R P2.** The [four-view drawing](../media/road/06/p2-guides.jpg) and [registered side profiles](P2Projections.json) use a dark-blue 2004 British five-speed automatic. The raw images are 1,733 × 1,153. We measured 375.2 and 375.0 pixels between the hubs in 777-pixel working views. The body lengths in the two photographs are around 1.6 times this distance. Perspective makes those ratios unsuitable as physical dimensions. The early six-speed manual specification of 220 kW and 400 Nm must stay separate from the photographed automatic. The estate models and operating engines have yet to be built.

### 16:12 UTC · Two estates, 3D reference points and engine timing

The [new engineering report](EstateEngineering.md) covers the 2004 P2 Magic Blue automatic and the MY16 VF II SS V Redline Sportwagon in Red Hot. These are studies for 06. The game stays at 05 with 15 selectable vehicles. No site update or release archive is due for a photo study.

The [Volvo estimates](P2Bundle.json) use 145 observations across seven photos. Another 37 observations in two views improved from 6.36 to 3.64 px median error. The rear glass and far lamp remain uncertain. The [Holden diagrams](../media/road/06/vf-guides.jpg) distinguish the wagon body from two sedans used only for part study. The [library](ReferenceLibrary.json) has 1,370 candidates. Comparing 35,785 pairs of Volvo and Holden photos identified 107 potential overlaps. Those counts do not certify viewing coverage.

The 2004 Volvo service table resolves the automatic's 350 Nm and 220 kW at 6,000 rpm. For the wagon LS3 use 570 Nm and 304 kW. Five Rust tests passed for crank timing, uneven collector pulses and slider-crank motion. There is no engine audio or running engine model for these two vehicles in 05. Exact masses, axle loads, bonnet motion and acoustic transfer still need verification.

### 16:41 UTC · Porsche optics, trim and engine timing

[Porsche study](PorscheStudy.md) · [944 comparison](../media/updates/2026-12-31-1646-08.jpg) · [930 comparison](../media/updates/2026-12-31-1646-09.jpg)

Six galleries supplied 318 additional photos. Across the new library, 1,688 files have decoded successfully and 394 are at least UHD in both axes. These totals include related trims, repeated views and exclusions. The two Drive review sheets each contain six matched full-car views, four detail views, two trace comparisons and scores. The left and right renders come from the real 04 and 05 bodies. The middle photos are confined to the owner edition.

Four withheld views per car reveal a regression in the side openings despite high overall overlap. The trial masks improve mean overlap from 68.1% to 76.7% on the 944 and from 66.7% to 74.6% on the 930. The 944 raised-lamp training image worsens. Both 930 test profiles still favour the earlier pane. Preserve the earlier contours and validate a separate pillar and surround rebuild. The camera test also covers headlamps, including focal-length uncertainty. The Rust timing bench now knows the M44.52 firing order and the opposed banks of the base 930/66. Seven tests passed. There is no new live car, engine sound or circuit change in this review.

### 17:13 UTC · DB5 and 1977 Vantage · Independent cameras and lamp tests

The [Aston comparison](AstonStudy.md) adds 392 candidates, 136 at UHD or larger, 20 fresh cameras, 18 end-view sensitivity checks and two glazing trials. Each owner sheet has ten complete views and six details. The public [DB5](../media/updates/2026-12-31-1716-10.jpg) and [V8](../media/updates/2026-12-31-1716-11.jpg) versions omit the photography. The images compare 04 and 05 while planning 06. No new body has shipped.

The measured 05 DB5 quarter opening matched 58.5% of the traced area on four held photographs. A separate shape test reached 76.2%. The 1977 front lamp offset shrank from 17–19 px to 4–6 px once a high camera fit was checked against the physical scene. The low red car also suggests a small offset. Preserve the scoop closure, separate spoiler, plate variants and transmission differences. The V8 backlight is too large. Both V8 side glass trials failed in two of four held views.

### 17:42 UTC · Vantage glazing, lights and camera checks

[Full study and sources](VantageStudy.md) · [4.3 comparison](../media/updates/2026-12-31-1746-12.jpg) · [Current comparison](../media/updates/2026-12-31-1746-13.jpg)

Measured 14 poses and six close-ups per car, using 247 additional candidates and checking 58,446 pairs for repeats. Fixed clipping in the comparison renderer, checked 20 alternative wheel constraints, retraced 18 side openings at higher magnification and tested the lights, outlets and screens in eight end views. The original early car had closer side glass than the current build. Moving the opening toward the front and reshaping the quarter improves the 05 proposal but still leaves the older shape ahead on seven held views. The current coupe has excess rear glass width in two different lenses. No mesh edits or game deployment in this study. Keep the complete Drive ZIP and checksums with each playable checkpoint.

### 18:10 UTC · G11 glass and the 17-car reference audit

[BMW study](BMWStudy.md) · [05 and 06 master comparison](../media/updates/2026-12-31-1816-14.jpg) · [Test body](../road/revision06/14.glb)

A second, fully exported G11 test body adds a separate fixed pane on both rear doors and a wider heated rear windscreen. Each pane meets its own cut and seal. All 3,012 tested edges meet correctly. Against the primary photographs, the seven profile views improve from 77.6% to 83.9% mean overlap and three rear views from 73.3% to 88.3%. Two close quarters get worse. The opposite front lamps, rear cluster span, fog strip, mirror and brightwork still need revisions. These numbers measure the marked glass only.

The BMW search adds 259 files and 21 matched cameras. The 17-car reference register now has 2,586 candidates, including repeats and related variants. This concludes the first dedicated research round on the requested cars. Keep the existing library for subsequent changes and record missing shots. The rolling comparison covers 21 full views, twelve detail views, trial outlines and six lighting checks. Checkpoint 05 remains the playable and archived build. The comparison and candidate are working files for 06.

### 18:41 UTC · DJ · speaker rebuild and controlled night inspection

The [DJ study](DJStudy.md) covers a new high-detail candidate and a race candidate, plus a [29-pair gallery](../media/film/06/dj/). The geometry includes 21 speaker faces, a moving diaphragm, surround and dust cap per driver, a revised rear arch, a swept cover and continuous guides along the hatch and wing. The two small side centres improved in three fixed views. The clearest mean dropped from 26.36 to 2.46 source pixels. The two rears improved only modestly. One of the small hubs is less accurate in the moving shot.

The geometry and basic electrical checks passed on both GLBs. The close-up on the night stage exposed a new problem. The centre mask has 25.3% near-white pixels under the lens effects, versus 1.2% before and none in the still. The game remains on 05 while this and the remaining fit issues are addressed. The [comparison sheet](../media/updates/2026-12-31-1846-01.jpg) separates the camera test from the neutral studio views.

### 19:12 UTC · Boost and DJ · light and mesh comparisons

[Boost](BoostStudy.md) has a revised double wing, end plates, separate lamp cartridges, a lighted plate, woven sleeves and shaped exhaust fairings. The mean distance between the rear lights and four marked points in each of two views fell from 21.07 to 2.54 and from 18.71 to 4.75 source pixels. The far tank graphic is still about 32 pixels out. These measures used the same film frames that guided the work.

[DJ](DJStudy.md) now has a second speaker revision. E follows 18 emission trials. The fraction of near-white centre pixels fell to zero in three views. Both colour scores improved in all three, including the moving view. Violet coverage is now low in the close image. The [eight detail comparisons](TunerDetail.json) show what changes on the race meshes. Both high-detail and both race GLBs passed validation. The 71 model revision pairs, eight master-to-race pairs and two owner sheets are inspection evidence. Checkpoint 05 is still live. The car changes are candidates for 06. No track, physics, sky or sound change is included in these two sheets.

### 19:43 UTC · Wingo · lighting, expression and wing geometry

The [Wingo study](WingoStudy.md) pairs 53 studio and 16 night views with the same cameras on the 05 master and the 06 test asset. The Drive edition shows the film sources between the paired renders. The [gallery](../media/film/06/wingo/) also compares race and master detail. The body keeps its 4K artwork. Thirty new front optics, a flatter blinking visor, fender graphics, roof and rim lights, the vent mesh, staggered brake lamps, plate wiring, exhaust mounting and all ten blade joints were revised.

The front lamp mean fell from 19.42 to 4.30 px and the angled view from 10.10 to 4.65. Direct image comparisons put the visible iris centres within 2.68 px on average. The cover now spreads the primary beams. At a threshold of 235 the bright area measures about 19,544 equivalent pixels against 19,234 in the source. Very bright highlights, the close wing camera and the side windows remain uncertain. Neither GLB had a validation error or warning.

The sheet for 19:16–19:46 covers Wingo alone. Three tuner candidates now exist for 06. The game, Drive ZIP and site remain at checkpoint 05. No track changes in this interval. The next complete checkpoint still requires the full Three.js project ZIP on Drive, the release and evidence on GitHub, and a verified update of the site link.

### 20:09 UTC · Snot Rod · blower and eight separate exhaust pulses

The fourth tuner now has a detailed and a race development model. See the [geometry and light study](SnotStudy.md), [80 before and after pairs](../media/film/06/snot/) and [one-image summary](../media/updates/2026-12-31-2016-03.jpg). The Drive edition includes the actual library images. The artist credits remain embedded.

I shortened the intake lip, built a shared three-bore seat and rotating amber butterfly faces, added a braided hose and reshaped the mouth. Eight oblique pipe exits now use their own pulses from a Rust model of a four-stroke V8. An assumed firing order and approximate plume shader drive the display. The existing body paint is unchanged. No new engine audio is included.

Rim error fell from 30.53 to 12.73 native pixels. Close pipe-centre errors fell from 91.40 to 27.89 and 117.92 to 40.54 px. The full side shot went from 13.46 to 21.74 px, worse in every camera sensitivity trial. The bright part of the burst reaches 178 of 202 pixels in the comparison crop. The new model still needs work on suspension pose, lamps, reflections, flame tips and wheels. Both exports passed glTF validation. The 922-step pulse test and all 19 Rust tests passed.

This is a development comparison. Checkpoint 05 remains live. Each numbered checkpoint still requires the complete Three.js folder as a verified Drive ZIP or a complete set of ZIP parts, the updated site and link, sources and reports.

### 20:13 UTC · Combined tuner race test

All 64 cars finished across four class and four mixed races in an isolated build with the four new tuners. None crossed the projected road edge. The minimum sampled clearance was 0.5403 m. Snot Rod recorded 133.1 and 133.0 seconds. The wheel and axle measurements stayed unchanged. These are simulation checks. [Dimensions, sizes and laps](TunerLaps06.json).

### 20:40 UTC · Lightning McQueen · five rear views closer, one farther away

[Matched sheet](../media/updates/2026-12-31-2046-04.jpg) · [115 pairs and trials](../media/film/06/mcqueen/) · [Detailed study](McQueenStudy.md)

Rebuilt the rear panel and stays, pan, printed graphics, wheel dish, lettering, side exits and facial expression. Both models passed glTF validation. Five rear views and both side ports measure closer to the marked frames. Promo 071 now averages 79.58 pixels against 22.16 before. The smaller drop trial helped three views but made three worse. I kept the candidate tested on track pending another joint review of the roof and tail.

All 16 entrants finished the two isolated lap tests. The candidate was closer on promo 071 in only 451 out of 31,827 measured chassis poses. The issue remains open. The [two-lap record](McQueenLaps06.json), [pose test](McQueenPose.json) and [height test](McQueenHeight.json) explain the decision. Checkpoint 05 remains online.

### 21:10 UTC · Sally · matching the stance and testing both front wheel wells

[Study](SallyStudy.md) · [Render pairs](../media/film/06/sally/README.md) · [Coverage](SallyCoverage.json)

The new 06 development model has five-spoke wheels, revised brakes, fitted amber cells and reflector bowls, new door pulls and locks, a revised face and more clearance under the front end. The wheel centres are on a common front axle. Steering in the game accounts for most of the apparent width difference in Studio 010. The measured height still falls short by 26 pixels with steering. The side frame 12733 has slightly worse height and marker errors. The programme still needs body, glass, lamp and expression work.

The first static test missed contact in bump travel. I reshaped the wheel wells and repeated both races. All 16 cars finished the two checks. The 66,824 front-wheel positions cleared the sampled body surfaces. The full replay includes 155 direct retests where a conservative Rust bound was inconclusive. Results apply to those two simulated laps. The film source is the owner’s uploaded asset and fixed study library. This is a development revision. The playable release remains 05.

### 21:43 UTC · Doc Hudson · measured grille, wheels and on-track clearance

Rebuilt the front grille, V supports, enamel, lamp optics, lower blade, hood ornament, mirror and Hornet plaque. The new chrome and whitewall wheel has four rolled steps and its own lettering. The red wheels, number 51 livery and radio remain available. Across five fixed front views, 58 of 69 marked features came closer to their targets. The centre of the inner arch still has a slightly worse median. The parked tyre fits the marked width at a fitted 26.3° wheel angle and remains about 15 pixels too tall. The upper side crease needs more work. No source shows the complete rear, roof or broadside.

The original wheel envelope reached 45.88 mm into the assembly. Both current front wheel sets clear the sampled surfaces at 41 steering settings and through two recorded 120 Hz Zandvoort laps, including 797 direct retests. Both GLBs passed validation and all 16 cars finished. See [Doc’s measurements](DocStudy.md) and [the 05 and 06 gallery](../media/film/06/doc/README.md). This remains a development model. The playable site and complete ZIP are still at 05.

### 22:11 UTC · The King and the first combined 06 film grid

[The King’s study](KingStudy.md) · [329 images](../media/film/06/king/README.md) · [Position checks](KingMeasurement.json) · [128 finishes](FilmLaps06.json) · [Contact audit](FilmContacts06.json)

Reworked the owner-supplied eighth model over seven trials. The new 43, pressed wheel dishes, nine-rivet door covers, filler, outlets, fender ducts, nose slit, moving expression, reflector and sponsor strips use 14 camera fits from the 19 selected references. Forty of 45 markings moved closer. Both front marks moved farther away in the elevated finish view. The plate and the old cut-off Piston Cup letters are visible in the progression. Both export levels passed validation. Checked 64,026 front wheel positions in motion, including 34 direct retests. The static minimum changed from −47.91 mm to +16.44 mm.

All eight film cars are now in the **development** directory. The test build finished all 128 car-laps in 16 single-class and mixed races inside the measured edges. A new counter found 33,067 car-pair correction steps, including repeated contact between the same two cars, and zero barrier corrections. Correct following and passing behaviour before the next release. The published game remains checkpoint 05. The owner comparison is a half-hour work report. The complete verified Three.js ZIP set, latest play link, source and reports remain required on each release.

### 23:12 UTC · BMW glass and lights, first compression results and additional wagon photographs

The [BMW race and master comparison](BMWOptics.md) includes 21 fixed angles and three successive lamp builds. Mean rear-light width error on the race car fell from 22.16 to 1.28 px at 800 px frame width. Both exports passed 34 checks for interior gaps. Seven BMW circuits passed 196 lighting states. Lower lamp position, rear lens height and two side views remain unresolved. [Comparison sheet](../media/updates/2026-12-31-2316-14.jpg)

The [three transfer trials](Transfer06First.md) cut model transfers from 175.16 to 168.26 MB against the prior encoding on the same meshes. This is a 3.94% saving, far from the 10–20× target. The website and ZIP still need full-build comparisons. The 23:03 UTC owner note requested further road-car evidence, especially the estates, front shapes, lighting and Porsche rear lettering. The [expanded reference work](EstateReferences06.md) adds 38 inspected files. Of these, 32 support specific features. The estate sheets distinguish photographs from the earlier marked guides. Neither estate is drivable yet. Checkpoint 05 is live.

### 23:41 UTC · Volvo V70 R · first model and four revisions

[Open the study and both GLBs](P2Body.md) · [See 26 comparisons](../media/updates/2026-12-31-2346-15.jpg)

The dark blue 2004 UK car now has race and inspection models. Both pass the glTF validator. They are outside the 05 selector. The first render exposed a left rear opening and a floating mirror. Both were corrected. Subsequent work covered raised lettering, the 4K material artwork, wheel hardware, head and tail lamps, glass positions, front wings and the rear bumper. Four body outlines, ten lamp contours and sixteen of seventeen glass outlines improved. Frame 059's right cargo pane got slightly worse, from 2.24 to 2.45 pixels. I retained the miss and the earlier photographs in the study.

The private comparison contains 15 exterior views and 11 details with source photographs between matching perspectives. The public version contains only renders and measurements. Next steps include cockpit, engine, clearances, gearbox, tyre and AI calibration, then full field tests. The Holden needs its own stock-wagon geometry. Every numbered release still requires the complete ThreeJS archive, tests, site link and reports. This review is a development update.

### 1 January 2027 · 00:12 UTC · Holden SS V Redline Sportwagon

The first [Red Hot Sportwagon](VFBody.md) uses a dedicated wagon profile and eight window openings. The [comparison](../media/updates/2027-01-01-0016-16.jpg) follows 28 views and details. Six raised badges, the bonnet vents, side gills, guide strips, five black spokes and four exhaust tips are now in the mesh. Both glTF exports passed validation. Three duplicates and one small view were excluded from nine further reference candidates.

Across ten fixed camera estimates, 25 of 36 window outlines and 7 of 10 lamp outlines improved. The two body outlines averaged 15.526 px initially and 15.806 px after revision. Fitting physical handle recesses restored tyre coverage at the rear. The [published measurements](VFContours.json) include all regressions, intermediate versions, tyre coverage and brake checks. Studio lighting and the estimated red paint differ from the photographs. The car still needs optical work, verified running specifications, the LS3, cabin controls, lighting and race testing.

The private Drive review pairs the photographs with actual renders. The public version shows meshes and outlines. The online game is still checkpoint 05. The complete ThreeJS ZIP and site update remain release tasks for each numbered checkpoint.

### 1 January 2027 · 00:39 UTC · Type 930 reflector, rear glass and lid

[Rear study](Type930.md) · [34 before and after views](../media/updates/2027-01-01-0046-09.jpg)

The upright WLS now has the late red-on-red reflector, independently wired corner lamps, revised rear quarter panels, a lower backlight, rear wiper, narrow rubber spoiler, cooling grille, impact strip, lamp fasteners, shorter outlets and fictional UK-style plate. The first draft covered the grille. The later turn of the bodywork folded near the corners. Both faults have been addressed and the final exports passed the local geometry and light checks.

With the cameras fixed, 30 of 34 master outlines and 31 of 34 race outlines improved. The master’s average edge distance fell from 14.56 to 4.13 pixels. All four remaining master regressions appear in one early oblique fit. The second fit remains separate. The [reference supplement](RoadReference06.json) adds 115 restricted-use Porsche views and records 26 exclusions. The front lamps and side trim still need work. Rear fog inserts remain passive. The site is still on 05.

### 1 January 2027 · 01:08 UTC · 930 bonnet, lamps, wheels and sides

[The front study](Type930Front.md) compares the rear-only 930 with new race and master models in 38 matched views, using 16 source photographs. Changes include reformed wings, inclined fluted lamps with painted rings and lower screws, two narrow oil cooler slots, amber and fog chambers, new mirrors and wiper supports, red wheels, sill trim and the side ducts. The British LE informs the styling. The driving target remains a left-hand-drive 330 PS four-speed WLS.

The master improves on 56 of 62 front outlines and the race export on 57. The averages fall from 7.020 to 1.976 pixels and from 7.023 to 1.977 respectively. Six master lamp outlines regress. The shared glass in two additional Richmonds cars improves slightly overall, with two of four lamps worse. Across the older oblique controls the mean worsens. The measured front wheel-liner breakthrough is resolved and the 34 rear and side outlines improve slightly overall. Both exports pass the structural, glTF and light-state checks. [Data and limitations](Type930FrontStudy.json) include earlier drafts and the revised rail width.

[The public comparison](../media/updates/2027-01-01-0116-09.jpg) uses studio renders. The private Drive review contains the photographic comparisons. The car remains a candidate. Further lighting and material checks, engine cover operation and running-cost checks are required before promotion. The 944 Turbo S is next. The live game and full checkpoint archive are still at 05.

### 1 January 2027 · 01:37 UTC · 944 Turbo S pop-up lights and front panels

The [944 front study](Type951.md) uses a pair of raised and closed views of the same related UK Turbo and checks shared components against the US 1988 Turbo S and three Australian examples. [Compare 38 views](../media/updates/2027-01-01-0146-08.jpg). The revised wings have real openings, with their covers, shrouds, H4 glass and reflectors now on the same hinge. New lower lamps, an intake bridge, twin slots, jets, front screen, side moulding and wheel details complete the current pass.

The detailed GLB improved 64 of 66 front outlines. Mean bidirectional edge distance fell from 8.527 to 1.472 pixels. At a low angle the far glass was worse, and the crest slipped slightly on one Australian view. Both mesh levels passed 121 sampled poses per lamp against the fixed shell. The [sequence](Type951.md#through-the-lift) includes the intermediate positions and the earlier disappearing cover. Lighting, wheel and glass checks passed. The rear still needs a dedicated comparison and the car has yet to run with these changes in the full 06 race. The engine bay is unfinished. The private site, Drive site link and checkpoint ZIP still refer to 05.

### 1 January 2027 · 02:05 UTC · 944 liftback, European lighting and apron

[44 comparisons](../media/updates/2027-01-01-0216-08.jpg) · [Rear study and source choices](Type951Tail.md) · [Traces, hashes and checks](Type951TailStudy.json)

The 1988 Porsche 944 Turbo S now has a wraparound hatch with the blade parked at the left, a tapered rubber lip with moulded lettering, a lock, metal Turbo script, six lenses on each side, outline lettering on the painted ledge, a black impact strip and a single oval exhaust. A related UK Turbo supplies the European trim. The 1988 US car and three more Australian cars check shared forms. The bumper and exhaust vary by market. There is no claim of factory dimensional accuracy.

With cameras fixed, mean error over 105 rear outlines fell from 14.13 to 2.66 px at a reference width of 1,072 px on the master. All 105 improved on both exports. The visible rear opening improved from 6.39 to 4.04 px across six photos. All 66 measured front outlines were unchanged. Both exports passed file, light, quarter, wheel, glazing, badge and 121-position hinge checks. The lighting harness checks the actual passive reflector layers. The diagram outputs now separate front and rear tests.

Workshop 06 remains under test. Checkpoint 05 stays online with the four time settings and the sky viewer. Next up are the DB5 and the other Aston Martins, then additional in-game comparisons, controls, drivetrain, sound, performance and circuit work. A half-hour comparison is a workshop update. A full checkpoint still requires a verified Three.js ZIP and the site link in Drive.

### 1 January 2027 · 02:30 UTC · DB5 front, sealed beams and trim

[48 comparisons](../media/updates/2027-01-01-0246-10.jpg) · [Workshop study](DB5.md) · [Trace results](DB5Study.json)

Rebuilt the front of the Silver Birch DB5 around a single formed surface and six cut apertures. The standard front trim now includes separately mounted sealed beams, sloping clear covers, concentric position lamps, a grille with eleven blades and seven uprights, chrome overriders, lower ducts, a bonnet scoop, coachbuilder scripts, a winged emblem, chrome spears and sill badges. The silver auction car guides the front trim. The model retains its existing twin mirrors and cabin. The front plate board is omitted to show the cooler.

On both exports 56 of 66 manual outlines improved. The detailed mesh averaged 9.34 px before and 2.43 px after at a working width of 1,070 px. Removing the emblem and windscreen leaves 55 outlines at 4.84 and 2.41 px. Six weaker fairing traces and four other small regressions remain visible in the results. The measured minimum gap between front and inner glass is 19.32 mm on the detailed model. This is a model measurement. Both exports passed the file, mounting, wheel, glazing and light checks. Neither the photographs nor the stored dimensions establish a perfect physical replica.

Next are the 1977 and later Vantages. Continue the track reference, controls, engines, sound and race tests. Workshop 06 is in review. Checkpoint 05 remains live. The verified full Three.js ZIP and Drive site link are required at each full release.

### 1 January 2027 · 02:58 UTC · 1977 V8 Vantage body, lighting and wheels

[62 comparisons](../media/updates/2027-01-01-0316-11.jpg) · [Vantage body study](V540.md) · [Results and exact files](V540Study.json)

Rebuilt both ends of the 1977 manual V8 Vantage. The production photographers show a closed radiator panel, a winged bonnet badge, separate projecting driving lamps, recessed main beams and open lower cooling ducts. The revised body has those features, paired indicators, rubber-faced guards, revised wing outlets, raised emblems, cast GKN wheels, a bolt-on rear spoiler, new rear lens assemblies and an exhaust through each side of the lower apron. The grey model combines period details from the blue and red cars. The silver automatic prototype supplies additional views of the exterior.

Both exported meshes improved 156 of 161 traces. The five windscreen controls remain essentially unchanged. Mean error on the detailed mesh fell from 13.72 to 2.00 px. Front lamp and indicator error alone fell from 9.65 to 1.80 px. The model and camera replay reproduced both sets of results. Both GLBs passed format, wheel, window, mounting and lighting checks. Physical accuracy and photorealism remain open. The figures measure selected outlines at 1,070 px wide.

Checkpoint 05 remains the deployed game while the candidate is reviewed. Continue both newer Vantages, all vehicles, controls, powertrain, sound, track and surroundings, transfer and browser tests. Every complete release must include a verified full Three.js ZIP in Drive, the live address and synchronized reports and GitHub source.

### 1 January 2027 · 03:27 UTC · V8 Vantage 4.3 manual, 2005

[72 comparisons](../media/updates/2027-01-01-0346-12.jpg) · [Body study](VH43.md) · [Measured results](VH43Study.json)

Rebuilt the twin projector modules, swept covers, stepped light strips, washer caps, eight-bar grille, lower opening and tow fitting, bonnet and side vents, side trim, fuel flap, wheels, hatch, reversing lenses, tail script, lower grille and exhausts of the grey 4.3 manual. The UK car defines the wheels and plates. The Australian 4.3 supplies additional angles. Both levels of detail and a new 4,096 px artwork atlas are in the workshop.

Fitted 375 marks on 15 photos, kept nine earlier cameras and made 48 detail comparisons. On both exports 122 of 124 outline measures improved, including all 40 front lighting checks. Two windscreen controls are unchanged. Master mean error fell from 8.145 to 1.543 pixels at 1,070 px width. Replaying the files reproduced all four sets of contour measurements. These fitted views cannot prove a one-to-one match. Check the far headlamp in three-quarter views, corner surfaces, glazing, cabin and finishes.

The live release stays at 05 while the new candidates are tested. Continue the current Vantage and the track study, engine and sound work, controls, physics, performance and release checks. Every complete release includes a verified full Three.js ZIP on Drive, refreshed site address, GitHub files, comparisons and reports.

### 1 January 2027 · 03:52 UTC · Current Vantage, 4.0 twin-turbo coupe

[80 comparisons](../media/updates/2027-01-01-0416-13.jpg) · [Vehicle study](AM6.md) · [Measured results](AM6Study.json)

The ninth production vehicle now has detailed and race workshop files. The current green Vantage uses 19 newly fitted views, 462 observed points or heights, 11 earlier control views and 50 close crops. I rebuilt the front lamp units, five-vane grille and stays, inlet edges, bonnet and wing joints, wheel tubs, vent blades, wings and lettering, glass and fuel flap, wheel finishes, rear light ribbon, reflector panels, tailpipes, outlet mesh and diffuser. I corrected a wheel-liner intersection, changed the contour scoring to use projector position, and added support for the badge on the lighter mesh after a mounting test failed.

Both meshes improve 133 of 134 traces. Mean error on the detailed car fell from 11.8175 to 2.4074 px. All 45 front lighting contours improved. The rear badge regressed from 0.807 to 1.711 px in view D. The closest angles of the tailpipe and rear name still need review. The exported files passed all 196 lighting states apiece, physical mounting, wheel clearance, window seam and static dimension tests. The 05 release is still live.

The circuit comparison now has priority. Four supplied YouTube URLs returned access errors again, so no frames have been claimed. Use primary circuit, race organiser and aerial photos, plus the existing height data. Continue the handling, camera, controls, performance, sound and engine work. Each numbered release includes the complete Three.js ZIP, reports, images, site address and GitHub updates.

### 1 January 2027 · 04:20 UTC · Grid, main grandstand and Tarzanbocht

[Circuit comparison](../media/updates/2027-01-01-0446-17.jpg) · [Study and game views](Straight06.md) · [Photographic selection](CircuitLibrary06.json) · [Geometry](Straight06Study.json) · [2025 cross-check](Straight06Transfer.json)

Studied 309 source files, including alternate encodings, and retained 123 selections covering all 14 turns and the surroundings. The first revision on the circuit includes the main grandstand, roof ribs and lettering, seat shells, handrails, flags, improved crowd variety, crew walkway, wheel and support frame, timing masts, signal display, low boards, verge and asphalt. A Rust tool builds a second race-wear pass between stations −248 m and +392 m. The lossless file is 137,208 bytes. The contact simulation remains separate from this visual change.

The revised wheel fits the first photograph to one pixel at 965 pixels wide. A separate 2025 photo check gives 9.97 pixels at 1,274 pixels wide. The ride passed 7,000 cabin-to-rim checks. Thirty side-by-side comparisons cover eight matched game cameras. The Dutch GP event is an interpretation. Haze, repeated people, flags, upper-deck shadows, the ground around the club, the remaining turns and night lighting require further review.

The workshop build has not replaced checkpoint 05. Continue checking Drive as work proceeds. Each numbered checkpoint gets a full Three.js ZIP, updated Drive report and images, GitHub source and the private site link.

### 1 January 2027 · 04:48 UTC · Lighting and all fourteen turns

[Thirty-three comparisons](../media/updates/2027-01-01-0516-17.jpg) · [Full before and after views](Skylight06.md) · [Sky access](Skylight06B.json) · [Image tests](Skylight06Readings.json)

Created a Rust ray tracer for the actual event structure and spectator positions. Its four-channel output covers 100,204 quads and 87,997 people, including hospitality and general admission. The table takes 245,049 bytes. It updates diffuse lighting, shade on the terraces and the response to morning and evening sunlight. Adjusted the haze, barriers, the base of the wheel, gravel, grass, worn road and paint response. The panorama now wraps correctly at due west.

The sky seam above the Arena fell from 14.326 to 0.532 and from 11.596 to 0.539 in two views. The reverse-straight wheel contrast increased from 11.58 to 34.44, still below 62.89 in the selected photo. These values are distances in 8-bit image brightness. The 46 game screenshots are distinct and checked at both working sizes. The 14 driver-height views were taken at corresponding positions. The separate field photographs include other lenses, weather and event dates.

Check the first infield corners and the trackside scenery next. The ground at the wheel, blocks on the skyline, temporary event hardware, vegetation and corner sequence need further passes. The website remains on checkpoint 05. Supply a full Three.js ZIP with each release.

### 1 January 2027 · 05:16 UTC · Gerlach, banking and grip surface

[Track review](../media/updates/2027-01-01-0546-17.jpg) · [18 camera pairs and notes](Bank06.md) · [Terrain and crossfall study](Bank06Study.json) · [Surface checks](Bank06Checks.json)

Measured paint spacing directly on the 8 cm orthophoto and recovered 18 of 29 intervals. At 362 accepted orange centres, the RMS position error fell from 0.290 to 0.040 of a full repeat on the fitting image. Rust now supplies the phase and a shared height profile for the right kerb at Gerlach. The same AHN6 crop provides 59,933 road points in the banking and a check on inside, centre and outside slope.

Updated signs, yellow and blue-green wall covers, the blue equipment canopy, vehicle marks, zinc, grass and bare shoulders. Restored ground station coordinates on 73,010 of 101,702 tile vertices. The screen and lift positions no longer obscure the main stand in the fitted camera. Rebuilt the lighting table, compared 36 original game images, checked 266,902 surface points, and ran eight mixed grids with no off-track steps. The upper sign location, foreground fence, shape of the kerb flanks, distant buildings and outer banking need another review.

The private site still serves 05. The next playable checkpoint needs its own tested, complete Three.js ZIP in Drive, release files, report and updated site link.

### 1 January 2027 · 05:43 UTC · Hugenholtz crossfall and Gerlach trackside equipment

[Comparison](../media/updates/2027-01-01-0616-17.jpg) · [21 matched views and tests](Bowl06.md) · [Surface study](Bowl06Study.json) · [Footprints](Bowl06Footprints.json)

Fitted 48,303 class 2 AHN6 points to improve the bank and made the Rust driving surface available to the renderer. In a second set of five-metre strip checks the height error dropped from 23.22 mm to 21.34 mm RMS. The mean absolute difference in 21 crossfall windows fell from 0.427° to 0.120°. These checks use the original survey. The two inner windows near 775 m and 785 m still need attention.

Densified two sectors and verified 680 paired edges with zero gap. Rebuilt the steel rail backs, adjusted paint and signs, added equipment, cable supports, marshals and horns, and moved a television lift clear of the bank. The new outer strip follows the asphalt. The near board now has a closer width but its measured centre is 6.68 px from the reference. Verified 42 game images, 264 lighting batches, 266,902 road queries and 64 finishes.

The private site stays on 05 until a tested playable checkpoint has its complete Three.js ZIP, release notes and site link in Drive.

### 1 January 2027 · 06:10 UTC · Slotemaker clubhouse and the uphill junction

[Before and after](../media/updates/2027-01-01-0646-17.jpg) · [19 paired cameras](Crest06.md) · [Camera traces](Crest06Survey.json) · [Details](Crest06Checks.json) · [Photo readings](Crest06Readings.json)

Rebuilt the terrace using 39 points from the 3DBAG city model. Added a red stretch roof, timber shutters, rails, seating and 47 people. Updated the marshal opening, 244 rows of wall artwork and the branch at the top of the climb. Retested 272 lighting groups and the road and barrier joins.

The four roof ties have an RMS error of 7.89 px. The road line, kerb and wall have median offsets of 1.54, 1.75 and 2.16 px in a 955 px view. The higher junction camera is approximate. The bank looks too pale and the opening is too narrow in projection. The view from the terrace also shows how much the close crowd still needs to improve.

The live private site is unchanged at 05. Include the complete Three.js ZIP, results and site link in Drive at each new playable checkpoint.

### 1 January 2027 · 06:44 UTC · All downloads before the garage and a new Turn 9 profile

[Comparison](../media/updates/2027-01-01-0716-17.jpg) · [Turn 9](TurnNine06.md) · [Surface test](TurnNine06Checks.json) · [Web startup](Startup06.md)

Rebuilt three shoulders, the gravel apron and access road, repainted the inside kerb, planted 14,238 clumps on the dune and clubhouse bank, and checked 17 matched cameras. The local height RMS on withheld strips fell from 52.05, 79.59 and 36.08 mm to 15.06, 16.60 and 21.51 mm. The photo comparison improved at the access road, gravel boundary and club slope. The dune is now too dark, and the distant skyline remains washed out.

The latest owner instruction requires every download up front. The launcher now requests the full asset list before opening the garage, including both versions of every car. The F test uses the existing 15 cars and 202.51 MB of files. A held 4K block kept the menu locked. All 90 payload hashes matched. [Offline test](Startup06Check.json) opened all 15 standard and detailed cars and all four skies. All eight cars finished a lap without any further web requests. Fixed an unrelated minification fault in the light table and replayed all 277 groups.

The live site is still 05. Test the integrated 17-car build before publishing. Include the complete Three.js folder ZIP, link and report in Drive for every numbered checkpoint.

### 1 January 2027 · 07:00 UTC · Five shoulder profiles, the coast and the site update request

[Review](../media/updates/2027-01-01-0746-17.jpg) · [Scheivlak and Masters](Scheivlak06.md) · [Camera residuals](Scheivlak06Survey.json) · [40 captures](Scheivlak06Images.json)

The new WebAssembly engine checks five local profiles against 11,266 ground returns. At the inside of Scheivlak the held-out strip error fell from 106.55 to 18.97 mm. The Masters inside dropped from 80.65 to 21.70 mm. Rebuilt the exit gravel, sand tongue, kerb markings and approach rubber. Corrected midday haze and missing coastal objects. The mean difference between 15 colour patches and the operator photo fell from 47.60 to 15.13. The nearer sea is now too dark, and the low pond, hotel and some grass areas need work.

The owner asked at 06:49 UTC if the existing ChatGPT Site contained the latest changes and requested that update. The checked live version is 05 from 31 December. Prioritize checkpoint 06 publication over additional new track work. All 17 vehicles are now packed in a separate integration tree with new wagon powertrains, suspension and grid rules. All 22 Rust tests pass there. The Volvo first acceleration result is 6.42 seconds against a published 7.7. Calibration and browser checks are in progress. Keep every asset up front, compare three compression passes, verify Drive copies of the entire Three.js ZIP and update GitHub, the private site and its link.

### 1 January 2027 · 07:24 UTC · Interim 06 G is live

The owner asked for the current game to go online before further development. I published the tested 17-car package to the existing private address and checked the result. Sites confirmed version 7 and active access. The site source revision is `95150a6d17fd4d5bc97a46505e8aa524646241f7`. For identity and transfer checks see [startup](Quick06.json), [race results](Laps06G.json) and [road benchmarks](Bench06.json). The 235.62 MB transferred is a cold packaged-browser measurement. It excludes the hosting service’s sign-in screens. The browser tests ran on the same packaged directory served locally.

### 1 January 2027 · 07:29 UTC · Owner requests a full vehicle-dynamics review

The next priority is a substantial driving revision. The request calls for research into established tyre, tarmac, suspension, aerodynamic and braking models, a comparison with this game and changes supported by test results. The current release is the control for that work. [Full browser test](Full06.json) passed all 17 models at both detail settings. In three byte-verified storage passes the same 34 GLBs occupied 197.81, 190.34 and 189.30 MB. The smallest choice per file would use 189.15 MB. These are vehicle bytes. The site released on request uses the first pass. A smaller release still requires a new build and browser comparison. The 26-page illustrated review and the latest wagon and launch comparisons are available in Drive.

### 1 January 2027 · 07:40 UTC · Downloads verified and collision test repeated

The [06 G release](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-06) restores 2,445 files, including 2,147 files in ThreeJS. The one-file archive downloaded from GitHub was 590,393,652 bytes and matched the master file by file. I read back each of the seven Drive ZIPs and checked the uploaded checksums. Part A is sufficient to run the offline game. The 26-page illustrated review is in Drive and GitHub.

**Correction on contact counts.** The original 34-race log measured track excursions. I repeated all 34 with separate car and rail counters, and checked that the 272 individual finish times still agreed to the original precision. Both counts were zero. The [actual contact test](Traffic06G.json) also recorded zero overlaps across 2,272,936 nearby envelope checks. Minimum clearance was 0.482 m and the smallest lateral track margin was 0.123 m. The original archive predates the counter clarification. Its game code is unchanged.

## Checkpoint 01 · Historical record

This is a playable development build. Eight film cars can be driven and inspected. All fourteen Zandvoort bends are connected. Daylight, sunset and a fictional night setup are available. Five stages still need work. They are matching character shape and materials across more views, adding the seven real vehicles, refining the circuit, validating vehicle dynamics, and profiling performance on real hardware.

### Car work

The supplied glTF files were separated into parts, oriented and rescaled. A studio camera was solved against individual reference silhouettes. The pipeline deforms the original shapes, adds new geometry, reworks paint and decals and names movable components. The game and inspection models share the same fundamentals. Full-resolution master assets use a 4096-pixel paint atlas. Smaller maps can remain appropriate for lamps, hardware or a face. No process can restore missing photographic detail just by resampling.

| Car | Revisions | Remaining checks |
|---|---|---|
| Boost | Projectors, bodywork, carbon weave, wheels, splitter, pressure bottles, twin rear wing and exhausts | Ground clearance and the partly occluded wing in the night frame |
| DJ | Side speakers, rear cabinet and cones, turntable, faders, illuminated equalizer, eyes and bumper | Cabinet depth, brighter rim highlights and windshield detail. The original GLB ends 2,348 bytes early in a JPEG. |
| Wingo | Five aerofoils, seals, hardware, nose intakes, projectors, mirrors, flares and exhaust | Wing thickness, translucent green trim and lower lip |
| Snot Rod | Blower, throttle plates, side pipes, slicks and graphics | Nose lift and rear tyre silhouette need separate neutral and moving checks |
| Lightning McQueen | 95 graphics, lightning flash, logos, hood pins, lamp graphics, grille, fasteners, expressions and outlets | Mouth corners, hood curvature and race-wear placement |
| Sally | Lamp bezels, wheel hubs, trim, crest, movable spoiler and pinstripe | Rear quarter glass, reflections and spoiler reveal |
| Doc Hudson | Hood ornament, grille, chrome, fins, whitewalls, alternate wheels, race graphics and headset | Dirt-wheel stance and highlights under outdoor light |
| The King | 43 markings, Dinoco art, contingency marks, chin, side exhausts and wing hardware | Sponsor microtype, nose rake, roof and wing alignment |

The stock-car lamp graphics stay printed. The tuners have coloured light spill. Headlamps, rear lights, braking, underglow and exhaust effects depend on vehicle equipment and operating state. The simulation feeds chassis motion and material wear back into the game.

### Measured silhouette overlap

The following figures are the intersection divided by the union of the reference mask and a rendering of each model, in percent. Each row measures one fitted film view. Both versions use the same solved camera. The chosen reference was also used to guide the fit. These scores cannot establish unseen shape, surface detail, absolute scale, colour accuracy or physical dimensions to the millimetre.

| Car | Supplied | Previous | Revised |
|---|---:|---:|---:|
| Boost | 86.6 | 86.4 | 88.7 |
| DJ | 82.2 | 90.8 | 96.5 |
| Wingo | 86.6 | 96.2 | 96.5 |
| Snot Rod | 82.3 | 91.1 | 89.2 |
| Lightning McQueen | 94.2 | 94.9 | 95.8 |
| Sally | 93.2 | 94.1 | 96.3 |
| Doc Hudson | 81.6 | 93.3 | 96.4 |
| The King | 90.9 | 93.9 | 95.8 |

All eight improve on their supplied outline. Snot Rod regresses from the intermediate revision in the neutral pose. His film shot shows acceleration and a lifted nose. A separate pose check gives about 92.4%. Boost has the most uncertainty in the supplied view. Review the contour overlays in [show/report](../show/report) alongside the pictures.

### Circuit and physics

- Fitted a closed 4,096-sample path, edge and crown profiles and local banking from the AHN6 point cloud, mapping and overhead photography. The fitted 3D path measures approximately 4,257.5 m against the published lap length of 4,259 m. The difference is about 1.5 m. The racing line and survey centre are different paths.
- Built a terrain mesh that joins the circuit boundary. Added the dune reserve, ponds, real building footprints, North Sea, town and a 6.4 km surrounding field. The wider terrain samples the AHN services every 2 m. The inner road uses the much denser classified points.
- Added period and race-weekend details from photographs and plans. The event is an interpretation with a pit building, control tower, pit consoles, hospitality suites, service vehicles, covered platforms, fencing, protection, stands, crowd, marshal posts, displays, signage, lighting towers and a Ferris wheel. Equipment, stand arrangements and sponsorship change with the event.
- Modelled tarmac, painted lines, warm-coloured kerbs, rubber, grass, gravel and sand. Implemented near-field shadows, distant sun attenuation, environment probes, ambient occlusion and bloom. The paddock layout and temporary vehicle placements need checks at ground level.
- Rust runs at 120 Hz and models combined tyre slip, load and temperature behaviour, wheel motion, suspension, roll, power delivery, braking, drag, downforce and tyre pickup. It also generates geometry for the road and protection. The current setup is an engineering approximation. Film-car masses and engine curves are game parameters.
- Built both a self-contained HTML game and a separate static web distribution. Three.js was upgraded from 0.170.0 to 0.188.0. The browser model switcher has also been exercised on all eight 4K masters. Hardware frame rates, thermal behaviour and touch controls need target-device testing.

### Review outputs

Each car has a front and rear matched-camera comparison. The completed studio set has 48 views per version, including a 15-degree orbit, close-ups around the body, the roof, details, and reference cameras. The three stages are the supplied model, the previous workshop pass and the current master. Separate path-traced portraits are in production for the film and press poses. Track screenshots are captured from the running engine. Staged images, calibration aids and renders from the game have separate purposes.

### Next work

1. Research dimensions, wheelbase, front and rear track, engine output, torque, kerb mass, gearbox and static axle weights for a Porsche 944 Turbo S, a 930 Turbo S, a DB5, three generations of Vantage and a BMW 730d xDrive M Sport. Record unresolved specification differences.
2. Construct each real car in stages, compare shapes and details, then integrate suspension anchors, powertrain and lighting. Match the chosen red, grey or green finishes under the same lighting.
3. Inspect remaining visual defects around the pit exit, exposed ends of fencing, flat sections of grandstand, crowd colour and abrupt detail transitions. Compare more views with the circuit operator's photos.
4. Extend simulation tests to the expanded grid. Check quick direction changes, braking distances, hot and cold grip, steering saturation, straight-line performance, collisions and sustained laps.
5. Review remaining film-car errors against independently sourced angles. Finish the native-resolution images and repeat the browser and packaging checks.

### Evidence limits

The four supplied YouTube references were inaccessible in the working environment. Their contents have not been reviewed. The project uses the operator and Dutch GP material, other linked public sources, the aerial surveys and the supplied models. Timing of the data captures varies. The circuit is unsuitable for engineering, safety, drainage or racing homologation work. No claim of complete film identity or full photorealism is made.
## Assignment history and hosting

The [active plan](Plan.md) gives the vehicle list, finishes, measurement requirements, review criteria, distribution channels and latest circuit brief. The [dated progress log](Progress.md) records additions and completed checks. The private game address is available from the start document in Drive. The intended last access day is 30 January 2027 in Amsterdam. During an active session the owner can supply instructions in Drive and a clear stop instruction halts development. Work does not continue unattended after a session ends.

[OpenAI's Sites documentation](https://help.openai.com/en/articles/20001339-creating-and-managing-chatgpt-sites) explains plan limits. Eligible paid plans include the Sites feature. Building and editing count towards Codex usage. Hosting traffic and storage are tracked separately. There is no assumption of unlimited free hosting.

## Checkpoint archives

The 04:54 UTC request adds a separate, complete Three.js project ZIP to Drive for each playable checkpoint. Every package includes the game folder, dependencies installed on Linux, source and data assets, the offline build, matching static web files, a version record and per-file SHA-256 hashes. Other platforms can recreate their own dependencies with npm ci. The plan and the progress log track archive verification. Source and metadata updates without a game change stay attached to the same playable checkpoint.

### Verification for the first release

The original archive has 2,101 files, including its index and instructions. Drive accepted the entire tree as three ordinary ZIPs because the connector caps a single upload at 100 MiB. Their file paths are disjoint. Extract A, B and C into one directory. A contains the offline game. B contains the Three.js project and its packages. C contains the matching website and editable car meshes. The original file hashes were compared with the extracted contents. Drive confirmed each ZIP with a matching SHA-256 hash and byte count.

## Lighting update requested at 05:04 UTC

The first checkpoint has Day, Sunset and Night. Press T or select the current time in the controls. The new assignment adds a separate dawn and a high-quality sky using actual ESA and NASA observations. The first version's darkened sky is being replaced. The [plan](Plan.md) tracks this alongside the existing vehicle, circuit and hosting requests.

## Checkpoint 02

The time control cycles through **Day**, **Sunset**, **Night** and **Dawn**. Press T on the grid, in the inspection view or during a race. Sunrise has a fresh cloud panorama, direct light, reflections and a separate terrain and building shadow map. Day and Sunset preserve their earlier solar directions.

Open **Sky** on the grid or press **N**. Drag to aim and use a wheel, pinch or the zoom controls. The arrow keys select a target. R recentres the camera, H hides the display and Escape brings back the prior time and car. The camera looks up from the circuit. The Moon and stars remain in the racing scene.

The winter view is based on the paddock at 52.38885° N and 4.5408° E on 18 December 2026 at 23:00 CET. The lunar centre is 32.46° high at azimuth 240.64°. Its apparent diameter is 0.529°, with 67.3% of the disc lit. Orbital data controls light direction, limb and phase. The 8K celestial background derives from catalogues of 1.7 billion stars. A separate draw pass adds 2,497 above-horizon points, including planets. The 4K lunar camera colour map has a lower-resolution relief layer. Magnified fields include the Orion and Crab nebulae, the centre of the Triangulum Galaxy and Andromeda in ultraviolet. The exposure brings faint objects into view even with the track lights on. These processed observations are intended for visual exploration, with approximate field sizes and display brightness.

Chromium tests covered the time cycle, the eight telescope targets, returning to the previous selection and phone layouts. A full race test and the remaining vehicle assignments are separate checks in [the plan](Plan.md). This revision includes the client-side web access cutoff. A hosted page can still display a closure message after 30 January. Only the hosting provider can determine the URL's continued availability.

### Restoring checkpoint 02

Use [one complete download](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-02) or fetch all three ordinary ZIPs under checkpoint 02 in the Drive archives. A contains the offline game (78,387,027 bytes compressed). B holds the project (93,004,336 bytes) and C holds the meshes and website (102,978,058 bytes). Extract all three into the same parent to restore 2,127 files. The release download was fetched again and compared against every file. The hosted time limit does not apply to this copy.

## Checkpoint 03 · Tarzan and the paddock

### What changed

The first two corners now have fixed cameras matched to photographs by the circuit and Dutch Grand Prix. When you enter Tarzan, look left along the wall at the extended hospitality balconies, the dining terrace, the upper roof and its bracing. The straight has an uninterrupted line of sight from Tarzan to the start gantry. The bridge over the pit lane, timing clock, bays, flags, trolleys, tyre stacks, crew, hoses, work lines and wall paint now follow the event references. From above Gerlach the rear of the pit building has a shorter top deck, a control office, tents and a more detailed service road. We corrected van details that the previous geometry had placed out over the racing line. A clearance test sampled the vertices, edges and centres of 170,852 scenery triangles. None intruded into the tested driving envelope.

Asphalt colour now varies according to a full lap of Dutch aerial imagery. At 32,512 stations the processor samples 160 positions across the paved width. It filters out road paint, vehicles and shadows and fills the gaps from their surroundings. About 88% of the samples passed. These are colour measurements and interpolations, not millions of independent height measurements. Tyre deposition, fine relief and the original survey profile work separately.

### Camera alignment

| Source frame | Reference size | Median offsets at fitted landmarks |
|---|---|---|
| Tarzan, looking down the start straight | 965 × 639 | 3.22 px left edge, 2.01 px right edge and 2.41 px at the outer shoulder |
| Gerlach, looking back over the pit roof | 927 × 626 | 6.45 px outer edge, 7.54 px inner edge |

The measurements use the same points that constrained the fit. They describe how well the chosen camera reproduces selected lines in a particular frame. They cannot certify absolute world position, millimetre measurements or an independent match to a second lens. The 1,448 × 968 game captures differ slightly in framing. The tower is still off by up to about 15 px in the aerial reference. The grandstands, atmospheric depth, terrain detail, spectator variety and race-day clutter visibly differ. The Ferris wheel follows the 2026 site plan. It appears elsewhere in the older photograph. The race grid, time, weather and event preparations also differ.

### Car review

There are 1,152 studio JPEGs across the eight cars. Each stage has 24 full-body views at 15° intervals, 12 close-ups at 30° intervals and 12 additional views. Each JPEG measures 3,840 × 2,304 pixels. These are purpose-made renders of the supplied and revised geometry. The separately credited film frames and publicity photographs have their original resolution. The 4K viewer can compare three modelling stages and their reference poses. Intermediate improvements to the outline do not establish final film accuracy.


### Restoring checkpoint 03

[Download the complete third checkpoint](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-03) using **Source code (zip)** or extract A, B and C from Drive into the same folder. Drive A (79,200,062 bytes) includes the offline game, B (93,790,215 bytes) the project and C (103,762,117 bytes) the editable models and static site. All 2,129 files passed local and public download checks. Each part also matched the corresponding checksum returned by Drive. Archive 03 supersedes 02 for driving and retains all four time presets, the Sky controls and the same hosted end date. The seven production cars are being built separately and are not in this release.


## Studio update and road-car prototype

The combined [Geometry viewer](https://raw.githubusercontent.com/Thor2709/Cars-Racing/main/apex/show/Geometry.html) compares the eight supplied cars with two subsequent stages. Save the HTML locally, open it in a browser, then choose the car, angle and stages. The file contains previews. The [full sets](../show/full) contain the 4K renders. Specially posed, path-traced portraits are delivered separately as they finish. The stills and photographs retain their source resolution.

The seven production-car models start with original surface geometry. The initial bodies are saved separately. Side photographs or elevations establish the roof, glass, wheel openings, window frames and cut lines. Each side view has a separate pixel-to-millimetre map. The second view uses a pinhole camera with a fitted pose, focal scale and centre. The same camera is used for the initial and detailed model. Some references show related variants with the same base sheet metal. The 740d M Sport photograph is a guide to the G11 body, for example. It provides no diesel performance figures.

The body audit separates the wheel centres, tyres, aerial and mirrors. The authoring system anchors length, width, roof height and wheelbase to the chosen specification. Agreement at those anchors shows that the exporter and model scale are consistent. It cannot establish millimetre fidelity elsewhere. In the first matched set several cars had slightly worse outline overlap after detailing. Protruding mirrors, lamps, spoilers, tyre sidewalls, variant differences and remaining contour errors all matter. These are fits to annotated pictures, with no independent laser scans of the cars. The new roster is in development outside the live checkpoint 03.

## Test build after checkpoint 03

A new selector brings together the eight supplied cars and seven road cars. The road-car simulation uses the same engine data as the specification panel. Power in metric PS, mechanical hp and kW is labelled separately. First tests run the compiled WebAssembly on a flat strip and on two configurations of the circuit grid. Full-load curves between published points and some front axle fractions are estimates. They are not measurements of individual cars.

The initial audit of player steering confirmed a road-curvature term was still included with Auto disabled. The next development priority is independent manual steering with a responsive chassis, followed by the chase camera, adjustable race length and useful settings. Detailed per-angle uploads to Drive have ended. Further Drive updates are restricted to necessary reports, each complete playable checkpoint and short before/after reviews. Existing images remain available. The repository retains the full technical material.

## Checkpoint 04 engineering review

### Driving

The original manual path mixed control input with the curvature of the road. There was also a camera target on the future centreline. Both could make the car seem to steer with the track. The new rack reads the driver’s steering, speed, wheelbase, grip and sensitivity settings. The road frame rotates under the car using the measured change of tangent. The direction of travel stays independent. Stability control can brake an individual tyre in a slide. Banking, impacts and unequal grip can still change the car’s path. Nothing centres the steering on the racing line in manual mode.

The Rust engine uses a fixed interval of 1/120 s. Each contact patch carries wheel speed, suspension movement, load, longitudinal and lateral slip and tyre temperature. The brush model shares available grip between acceleration, braking and cornering. Dampers, anti-roll stiffness, surface type, aerodynamic loading, drafting and individual brake or traction interventions feed back into motion. The front wheels use different angles during a turn. Individual suspension contact heights move the wheels and the sprung plane sets roll, pitch and heave. A separate contact impulse handles the human driver. The AI cars still use simpler pair separation with one another.

The player can select one to 72 laps and four levels of AI pace. The grid always contains eight entrants. Class and mixed grids are available, and Spectate hands the same car to the automatic driver. Timing interpolates across the beams and wraps lapped traffic across the circuit boundary. The pause screen lists the running order. The live display shows lap, splits and best time. Optional telemetry shows four wheel loads, temperatures, pedal inputs and intervention lamps.

### Vehicle data

| Road car | Rated power | Peak torque | Mass basis | Front / rear | Simulated 0–100 km/h | Simulated maximum |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 944 Turbo S | 250 PS | 350 Nm | 1,360 kg kerb | 50.7 / 49.3 est. | 5.98 s | 260.7 km/h |
| 911 Turbo S (930) | 330 PS | 432 Nm | 1,335 kg kerb | 40 / 60 est. | 5.12 s | 269.6 km/h |
| DB5 | 282 bhp | 380 Nm | 1,468 kg kerb | 52.5 / 47.5 est. | 6.64 s | 238.6 km/h |
| 1977 V8 Vantage | 375 bhp est. | 515 Nm est. | 1,727 kg kerb est. | 54 / 46 est. | 5.38 s | 273.1 km/h |
| 2005 V8 Vantage | 380 bhp | 409 Nm | 1,570 kg kerb | 49 / 51 | 5.04 s | 281.9 km/h |
| Current Vantage | 680 PS | 800 Nm | 1,745 kg EU | 50 / 50 | 3.56 s | 325.0 km/h |
| 2016 730d xDrive M Sport | 265 PS | 620 Nm | 1,825 kg DIN | 52 / 48 est. | 5.76 s | 249.9 km/h |

These are calibration results on a virtual level strip with the compiled game engine. They are not independent evidence that cornering, brake balance or road feel match each vehicle. See [sources and variant conflicts](Sources.md) and [the numerical record](Bench.json). The original eight retain fictional performance parameters. The current generated bodies are dimensioned reconstructions. They still need further body and material refinement from more angles.

### Tests before publication

- In the regression test a driver accelerated onto a perfectly level 100 m radius arc with no steering. All 15 cars held a zero rack angle, with under 6 mm of horizontal drift in the original world frame over approximately 13 m. Their position relative to the curved median changed by about 0.86 m, as expected. The test isolates the steering fault.
- Each of the 15 entries completed steering onset, reverse, handbrake, traction and braking checks. At 90 km/h the full digital command reached 0.02 rad of road wheel angle in about 0.10–0.13 seconds. That includes deliberate smoothing. It does not measure keyboard-to-screen latency. Compare [wheel tests](Handling.json).
- The test field completed 30 one-lap starts across the [class](Class-laps.json) and [mixed](Mixed-laps.json) grids. Ten [longer races](LongRuns.json) added 376 completed car-laps. The [72-lap test](GrandPrix.json) added 576, with eight finishers. The harness checks order and sector consistency. It exercises AI and timing without rendering.
- Six camera views follow the vehicle. The chase rig sampled 8,192 circuit positions, 360 vehicle/heading/view combinations and the same motion at 30 and 120 Hz. The test measured a 0.56 mm camera position difference at one-third of a second for the rate comparison. The test does not judge comfort.
- Browser checks exercised manual driving, automatic takeover, controller mapping, vehicle selection, settings, time-of-day switching and a 4,096-pixel map on every high-detail car. Only the opening car was fetched at launch. The local build started a BMW grid using just the two offline files. Controller tests used simulated inputs. Test screenshots made with a controlled clock are unsuitable for measuring real frame rate.
- The four-stroke pulse generator and filtered surface noise respond to RPM, load, slip, gear changes and neighbouring cars. An offline audio test covered all 15 profiles and checked finite stereo samples, levels and mute. These are synthesized effects.

### Restoring the 04 build

The offline A archive contains `ThreeJS/play.html` and `ThreeJS/vehicles.js`. Extract them together and open the HTML in a current WebGL 2 browser. The standard choices are the eight supplied cars plus both Porsches, all four Aston Martins and the BMW. The hosted version loads just one standard model at first. A 4K master is optional and takes extra memory.

For all source and dependency files, extract the complete series A, B and C into one empty folder, including every numbered part. The full release at [checkpoint 04](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-04) has the same tree under a wrapper folder. From its root, run `node ThreeJS/extract.cjs` to recover the unmodified high-resolution GLBs in Masters. In the offline build, choose **Load 4K** and select the matching GLB. `CHECKPOINT.json` indexes the file hashes and exact static source revision. Earlier archives are retained.

The original four lighting states and the astronomy viewer are available with T and N. For settings use O or the sliders button. Press Q for reverse, E for the handbrake, C to switch view, V to look behind, F to recover, Space for the automatic driver, Esc to pause or R to restart. On a touchscreen use the steering slider or switch to arrows. The layout and button interactions were checked in a browser with touch emulation at five sizes.

### Size and transport checks

The original uncompressed distribution directory occupied 283 MiB and exceeded the host's expanded 256 MiB limit. The revised static site is 226,524,851 bytes, approximately 216 MiB excluding archive framing. For the masters the encoder rearranges bytes of the numerical mesh fields and uses integer differences before gzip. Every decoded GLB matched both its original file and its stored SHA-256. Standard geometry, track buffers and the WebAssembly module also pass lossless download checks. Chromium loaded all 15 compressed high-detail cars with the expected textures. No texture was reduced for this transport change.

The first static transfer exceeded the source host’s per-push limit. Smaller asset commits retain the original launcher until the complete tree is ready. This only affects delivery. The project ZIP preserves the standard and high-detail editions and the code to recombine the latter.

### Verified distribution of checkpoint 04

The private deployment succeeded on 31 December. The offline edition remains playable after the hosted preview closes. The single [checkpoint 04 ZIP on GitHub](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-04) was downloaded again. It contains 2,207 files totalling 492,335,311 bytes in the GitHub archive. Every extracted file matched its local counterpart by path and SHA-256. The local source ZIP has 498,934,931 bytes. Its SHA-256 is `73ef14e1aa2c6406349ea486d1d4817c07ff730aea447fb6e7c303a92520cae8`. GitHub uses its own compression and enclosing directory.

The Drive transfer limit required five ordinary ZIPs. The hashes and sizes for all five were checked against the server. Extract the complete set into the same directory to recover the whole project. A alone is enough for offline driving. B contains the project. The three numbered C files contain models and web data. A readme accompanies the set.

The next build has two review requirements before release. Review the shapes and detailing of the seven real cars in five passes on each car. Compare three rounds of download and compression changes to 04, separating the data used to open the game, the race payload, the night sky, the optional 4K data and the full project. The aim is a tenfold to twentyfold reduction wherever possible with visual fidelity preserved. A compressed, demand-loaded file can become smaller on the network even if it still expands to the same original number of bytes in memory. Results will distinguish on-demand loading from compression.
