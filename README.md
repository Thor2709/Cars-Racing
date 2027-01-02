# Cars Racing · Apex Run

## 13 A · Zandvoort and the road fleet

**2 January 2027** · [Download the offline game](https://codeload.github.com/Thor2709/Cars-Racing/zip/refs/tags/13a-offline) · [Optional 4K garage models](https://codeload.github.com/Thor2709/Cars-Racing/zip/refs/tags/13a-masters) · [All three packages](https://codeload.github.com/Thor2709/Cars-Racing/zip/refs/heads/downloads-13a)

Extract the offline ZIP. Open **play.html** in Chrome or Edge and keep **vehicles.js** beside it. In the combined download, both files are in **ThreeJS**. Press Enter to race or Space for Auto. The offline game has no expiry.

All 17 driving models have been reduced, saving 44.2% of the near-model triangles across the fleet. The [workshop report](apex/docs/Workshop13.md) includes six views of each road car, camera and geometry findings, rendering measurements and known limitations. See the [photo workflow](apex/docs/PhotoMesh.md) for the next correction pass.

The [13 A web files](https://codeload.github.com/Thor2709/Cars-Racing/zip/refs/tags/13a-site) are verified for staging. The last documented private Sites deployment is **12 A**. See the [deployment handoff](apex/docs/Publish13.md) for the exact source tree and checks.

## Earlier checkpoints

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

[Study](apex/docs/Acoustics09.md) · [Source register](apex/docs/AcousticsSources09.json) · [Steering results](apex/docs/Candidate09.json) · [Audio samples](https://drive.google.com/open?id=1seye0vANyPhtOxNNutUy1WiNWtupXNHL) · [Illustrations](https://drive.google.com/drive/folders/1P6ol8tbZIF8Mg9Peo0VvqMeRze8RaB80)

[Reproduce the audio tests](apex/lab/audio09) · [Run the steering experiment](apex/lab/steering09)
<!-- /lab1346 -->

Drive a surveyed reconstruction of Circuit Zandvoort with 17 vehicles, seven opponents, four lighting choices and three pavement conditions. Three.js draws the scene. Rust/WebAssembly advances the race at 120 Hz and suspension at 600 Hz in 08 A.

![An earlier 08 A test session at Zandvoort](apex/media/race/08/q14b-9-0-1630.jpg)

## Play

**08 A is live on the private site**, Sites version 9. [Open 08 A on the private site](https://apex-run-zandvoort.givingsun2048.chatgpt.site) · [Download the 08 A offline ZIP](https://drive.google.com/open?id=1mnODGyoe7tOF_bBh0FkuBO1dTCF4rdVh)

Extract the ZIP and open ThreeJS/play.html with vehicles.js beside it. The web build fetches all assets up front, about 236 MB from a cold start. On the grid use **B** for the surface, **T** for the time of day and **N** for the sky. In 08 A select **Wind** under Settings, then compare the V70 R’s three damper settings. Click the wheel panel heading in a race to cycle telemetry.

[Engineering study](apex/docs/Dynamics08.md) · [Reference index](apex/docs/DynamicsSources08.json) · [All 17 car tests](apex/docs/Fleet08.json) · [Circuit trials](apex/docs/Grid08.json) · [Upfront check](apex/docs/Startup08Check.json) · [Development report](apex/docs/Development.md) · [Next steps](apex/docs/Plan.md)

The one-lap campaign has completed **748 of 1,632 races**. So far there are 5,984 finishes and 14,710 passes, 0 car contacts, 0 barrier contacts, 542 vehicle samples across the nominal edge and 0 overlaps. Counts include completed groups of 34 only. A single edge excursion can span multiple samples. This is a development simulation. Detailed model-specific calibration and combustion sound remain in progress.

[26-page illustrated driving study](apex/media/updates/Apex-Run-07-A.pdf) · [Complete 07 A download](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-07) · [Files and digests](apex/docs/Checkpoint07.json)

[Tyres, brakes and vehicle dynamics](apex/docs/Dynamics07.md) · [Reference index](apex/docs/DynamicsSources07.json) · [Wet and dry photos](apex/media/race/07) · [Offline test](apex/docs/Startup07Check.json) · [All 408 race tests](apex/docs/Grid07.json) · [Remaining work](apex/docs/Plan.md)

The previous 07 A release revised suspension, combined tyre response and brake controls. All 3,264 AI entries finished in testing. One dry Rookie grid produced a car contact. The wet surface, component temperatures and control laws use estimates. The body and circuit reference work continues.

[Illustrated review with 51 paired car views and nine circuit comparisons](apex/media/updates/Apex-Run-06-G.pdf) · [All 17 cars](apex/media/updates/Apex-Run-17-cars.jpg) · [Full browser test](apex/docs/Full06.json)

**Inside 06 G** · [Scheivlak and Masters](apex/docs/Scheivlak06.md) · [One download phase](apex/docs/Startup06.md) · [Turn 9 shoulders](apex/docs/TurnNine06.md) · [Slotemaker and the crest](apex/docs/Crest06.md) · [Banking and verge hardware](apex/docs/Bowl06.md) · [Gerlach and Hugenholtz](apex/docs/Bank06.md) · [Lighting around the lap](apex/docs/Skylight06.md) · [Starting straight and Tarzan](apex/docs/Straight06.md) · [Current Vantage](apex/docs/AM6.md) · [2005 V8 Vantage](apex/docs/VH43.md) · [1977 V8 Vantage](apex/docs/V540.md) · [DB5 body and lighting](apex/docs/DB5.md) · [944 rear and European lighting](apex/docs/Type951Tail.md) · [944 lamp motion and front panels](apex/docs/Type951.md) · [930 front, wheels and sides](apex/docs/Type930Front.md) · [930 rear and reflector](apex/docs/Type930.md) · [Holden SS V Redline wagon](apex/docs/VFBody.md) · [Volvo V70 R models](apex/docs/P2Body.md) · [BMW optics](apex/docs/BMWOptics.md) · [Traffic tests](apex/docs/Traffic.md) · [Earlier and revised drivers](apex/media/race/06/README.md) · [Film car studies](apex/docs/Development.md) · [Remaining work](apex/docs/Plan.md)

**[Download all of checkpoint 07 A](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-07)**. Choose **Source code (zip)** and open `ThreeJS/play.html` after extraction. Keep `vehicles.js` in the same folder. Use the repository's [main branch](https://github.com/Thor2709/Cars-Racing/tree/main) to review the working files, tests and car studies.

![BMW 730d xDrive at dawn during an eight-car race](apex/media/race/04/bmw-dawn.jpg)

Use a current browser with WebGL 2 and hardware acceleration. To build the working branch, install current Node.js LTS, Rust stable and the XZ command-line tools. In `apex/build` run the following.

```sh
npm ci
cargo build --manifest-path transport/Cargo.toml --locked --release
node bundle.cjs
```

Keep the generated `play.html` and `vehicles.js` together and open `play.html` in a local browser. The pair includes textures, 17 race models, track and WebAssembly module. No runtime CDN, account or server is required for this edition. Select a car, open **Inspect car** or start a race. Open **?** in the game for controls. For a sharper inspection use **Load 4K** with the files from `apex/cars/output` or `apex/road/output`. On the hosted version **Load 4K** decodes the selected car from the data fetched at startup.

To generate a static web directory, run `node site.cjs dist` from the same folder and serve `dist` over HTTP. To recompile the simulator, install Rust stable and run the following in `apex/build`.

```sh
rustup target add wasm32-unknown-unknown
sh build.sh
```

The build includes a precompiled lossless WebAssembly decoder. Rebuild that file with `cargo build --manifest-path transport/Cargo.toml --locked --release --lib --target wasm32-unknown-unknown`, then copy `transport/target/wasm32-unknown-unknown/release/trackpack.wasm` to `transport.wasm`. Run `node ../tests/hosted.cjs dist` to compare the transported copies with the original GLBs and environment data. See [the byte comparison](apex/docs/Compression.json).

## Driving and race setup

Pick from Tuners, Racers, Classics, Modern or Wagons. **Specs** shows the selected car, including estimated fields and an interactive torque curve for the nine production cars. Choose a class or mixed field, one to 72 laps and the opponent pace. Select **Start race** or **Spectate**. The race has one player slot and seven AI opponents. Taking manual control never changes the race format.

| Action | Keyboard | Standard controller |
| --- | --- | --- |
| Drive and steer | W, A, S, D or arrows | Right trigger, left stick, left trigger to brake |
| Reverse / handbrake | Hold Q / E | Hold LB / B |
| Nitrous, equipped tuners | Shift | A |
| Change view / look back | C / hold V | Y / hold RB, right stick to look |
| Automatic driver / recover | Space / F | View or Back / X |
| Pause, settings, restart | Esc or P, O, R | Start to pause |
| Time, lamps, sound | T, L, M | Also available on screen |

On touchscreens drag the steering slider or enable arrows in **Settings → Driving**. Tap the sliders icon on the grid or choose Settings while paused for steering response, brake balance, stability aids, camera position, motion, graphics, sound, units and telemetry. Settings persist on the device where browser storage is available. Sound starts muted. Use **Fast** for a lighter render, **Fine** for the higher detail or **Adaptive** to let race speed govern resolution and effects.

## Review

- [Development report and open work](apex/docs/Development.md)
- [Data, model credits and reproduction notes](apex/docs/Sources.md)
- [Matched-camera comparisons](apex/media/film)
- [Road-car comparisons](apex/media/road/Review) and [original 4K frames](apex/show/real)
- [Half-hour image reports and model comparisons](apex/media/updates)
- [Checkpoint 05 browser download test](apex/docs/Transfer05.json)
- [Race images and setup screens from 04](apex/media/race/04)
- [Driving tests](apex/tests) and [calibration data](apex/docs/Bench.json)
- [In-game circuit images](apex/media/track)
- [Silhouette measurements and outline overlays](apex/show/report)
- [Car construction and material scripts](apex/cars/src)
- [Rust simulation and Three.js runtime](apex/build)
- [Circuit authoring tools](apex/track)

![Direct studio comparison of the supplied DJ model with the new version](apex/media/film/02%20DJ%20-%20Before%20and%20after.jpg)

This is a fan prototype. The original model files, characters, trademarks and third-party material have separate rights. See [credits](apex/build/models/credits.json) and the source report before redistribution. No affiliation with the film studio, track operator, event promoter, sponsors or vehicle manufacturers is implied.

## Night sky and light controls

Use **T** or the time button to switch between Day, Sunset, Night and Dawn. On the grid, press **N** or select **Sky** to look through the virtual telescope. Select a target, drag to pan or scroll to zoom. Use **H** for a clean view and **Esc** to return to your car. See [observation credits](apex/build/Sky-LICENSE).

[Download a ready-to-play checkpoint](https://github.com/Thor2709/Cars-Racing/releases). Choose **Source code (zip)** under the desired release. Extract it, then open **ThreeJS/play.html**. Starting with checkpoint 04, keep **ThreeJS/vehicles.js** alongside it. For optional 4K models, run `node ThreeJS/extract.cjs` from the extracted folder. The repository's main branch contains the authoring work and source data. The individual release tags contain the runnable project snapshots.


## Visual review

![Turn one, photo and two development builds](apex/media/track/03/01-Tarzan-comparison.jpg)

Compare the [view above the garages](apex/media/track/03/02-Gerlach-comparison.jpg) and [individual game frames](apex/media/track/03). The [studio sets](apex/show/full) contain 1,152 4K views. Folders 0 to 7 hold Boost, DJ, Wingo, Snot Rod, Lightning McQueen, Sally, Doc Hudson and The King in that order. Open matching filenames in Original, Workshop and Current to compare the same angle across three stages. The [development report](apex/docs/Development.md) explains how the car outlines and camera fits were measured and where they still differ.


[Download all eight comparisons, including the posed portraits](https://raw.githubusercontent.com/Thor2709/Cars-Racing/main/apex/show/Compare.html) (93.4 MB). Open the file locally. Match the movie scene or publicity art against the lit model, then inspect the unposed shape from every direction. The portraits retain 3,840 pixels across. Orbit previews are 695 pixels across. Use the individual sets in [full](apex/show/full) for full-size orbits.

[Download the geometry-only comparison viewer](https://raw.githubusercontent.com/Thor2709/Cars-Racing/main/apex/show/Geometry.html) and open the saved HTML in your browser. Switch between the supplied mesh, the earlier revision and the current shape. The viewer uses smaller copies of the 4K renders for comparison on phones and desktops.

### Road-car studio

![Aston Martin DB5 in evening light](apex/media/race/04/db5-sunset.jpg)

The [road-car studio](apex/show/real) uses matched cameras for each early loft and its first playable model. The 672 stills include a full rotation in 15° steps, 12 close-ups at 30° intervals, front and rear, left and right sides, overhead views and the fitted photographic angle. The study includes 48 stills per model version, each 3,840 × 2,304.

| Car | Compare in 4K | In a race |
| --- | --- | --- |
| 1988 Porsche 944 Turbo S | [Studio](apex/show/real/8) | [Midday](apex/media/race/04/944-midday.jpg) |
| Porsche 911 Turbo S, 930 | [Studio](apex/show/real/9) | [Midday](apex/media/race/04/930-midday.jpg) |
| Aston Martin DB5 | [Studio](apex/show/real/10) | [Sunset](apex/media/race/04/db5-sunset.jpg) |
| 1977 Aston Martin V8 Vantage | [Studio](apex/show/real/11) | [Sunset](apex/media/race/04/v8-1977-sunset.jpg) |
| 2005 Aston Martin V8 Vantage | [Studio](apex/show/real/12) | [Dawn](apex/media/race/04/v8-2005-dawn.jpg) |
| Aston Martin Vantage | [Studio](apex/show/real/13) | [Night](apex/media/race/04/vantage-night.jpg) |
| BMW 730d xDrive M Sport | [Studio](apex/show/real/14) | [Dawn](apex/media/race/04/bmw-dawn.jpg) |

For an interactive, smaller comparison, [download Road-cars.html](https://raw.githubusercontent.com/Thor2709/Cars-Racing/main/apex/show/Road-cars.html) and open it locally. The portable viewer uses smaller previews. The original high-resolution JPEGs are in each studio folder.

![Night start with the tuners](apex/media/race/04/tuners-night.jpg)
