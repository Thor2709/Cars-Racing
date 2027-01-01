# How much slower should the automatic driver go?

## 12 A · Using the grip that remains

**1 January 2027 · 15.46 CET review · evidence as of 14.40 UTC**  
[Play the private game](https://apex-run-zandvoort.givingsun2048.chatgpt.site) · [Physics report](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving12.md) · [All 17 cars and the circuit in one PDF](https://drive.google.com/open?id=1eDstQinVo19uJ-QAKQvpB0i00stx9yFX) · [Fleet settings and braking](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Fleet12.md) · [Screenshots](https://github.com/Thor2709/Cars-Racing/tree/main/apex/media/race/12) · [Complete releases](https://github.com/Thor2709/Cars-Racing/releases)

**12 A is on Sites version 13.** In Settings → Driving, select Cold and 90% wear, then let Auto take the wheel. Press Y for tyre and brake readings. The starting setup applies to your car. All 17 choices are covered. The previous strategy ran off the track in six of 17 dry trials on these tyres. In the matched rerun there were no departures or recorded contacts. The median paired cost was 8.20 seconds over one lap. The automatic driver plans for lost grip. The eight fictional vehicles have individual mass, power scale and hardware data, but still share a 50/50 static load split and a simplified drive force law. Manual braking and setup results matched in all 748 comparisons.

The 12 A high-wear set covers 68 one-lap races with 544 finishers, 0 races with road departures and 0 contact episodes. In a separate 11 A experiment, 34 three-lap runs recorded heat, pressure, brake fade and roll on fresh cold tyres. Median end-of-third-lap tread reached 66.5 °C on the dry day and 40.5 °C in colder rain. These are simulated values. 75 Rust tests passed. Once the 101 site files had loaded, the browser ran both garage resolutions, all sky settings, sound and an entire eight-car race with no further requests.


![Doc Hudson at 72 seconds in the deployed 12 A build](https://github.com/Thor2709/Cars-Racing/raw/main/apex/media/race/12/q21-6-0-8640.jpg)

[All three 12 A in-game images](https://github.com/Thor2709/Cars-Racing/tree/main/apex/media/race/12) · [Five 11 A in-game images](https://github.com/Thor2709/Cars-Racing/tree/main/apex/media/race/11) · [Vehicle inputs and stopping distances](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Fleet12.md)

## What changed and what it costs

The tyre model already reduces peak force as the rubber wears. The old automatic driver kept a pace budget appropriate for fresher tyres. On the worst dry grid all cars finished but Doc's car crossed the road edge and made repeated barrier contact. A finish-only test would have passed it. On the new run the narrowest margin across those eight cars was 0.906 m.

The controller in build/tarmac.rs reads the greatest wear on the four wheels before it sets corner speed and braking demand. At a fixed turn radius the requested lateral acceleration scales with speed squared. The limiter therefore takes the square root of the estimated force fraction after allowing a little extra room for steering transients and surface water.

- The existing race compound loses up to 24.3% peak force, with loss beginning at 37% wear. The road compound loses up to 5.5% beginning at 51%. These were already part of the tyre model.
- The controller starts to add a reserve above 31% wear. At the wear limit the reserve is 9.9% for the race tyre and 2.6% for the road tyre, plus up to 4.8 percentage points in the wet. Both transitions use the smooth cubic 3x² − 2x³ after clipping x to the 0…1 range.
- At maximum wear, the speed factors before other traffic and geometry limits are 0.826 dry and 0.804 wet on the race tyre, and 0.959 dry and 0.935 wet on the touring tyre. At 30% and below this adjustment is exactly 1. The reserve values are engineering choices. The physical tyre forces, manual steering, brake input, collision geometry, vehicle position and recovery controls have no such correction.

In the dry, the selected car took a median of +8.20 seconds longer in matched grids. It was slower in 17 of 17 runs.

In the wet, the selected car took a median of +10.10 seconds longer in matched grids. It was slower in 17 of 17 runs.

The benefit was staying inside the road in the measured cases. The trade-off is lower speed, including some grids where the preceding policy already finished cleanly. This policy is conservative. It does not establish the fastest possible pace.

## Controlled one-lap comparison

Each row includes 17 runs. Every car takes the selected slot once, with seven opponents, mixed grid types and gusts. Only the selected car has the cold and worn starting setup. A full 100% in this control means 1.6 mm of nominal depth remains. The wet surface uses 15 °C road and 13 °C air. The dry surface uses 32 °C and 20 °C. The maximum-wear row also raises pace to 1.025. It deliberately combines two stresses and cannot isolate the effect of one.

| Build · road · wear · pace | Finishers | Races off road | Car contacts | Rail contacts | Overlap samples | Smallest edge, m | Selected median, s |
|---|---:|---:|---:|---:|---:|---:|---:|
| 10 A · Dry · 90% · 1.000 | 136 | 6 | 2 | 53 | 30 | -25.398 | 148.21 |
| 12 A · Dry · 90% · 1.000 | 136 | 0 | 0 | 0 | 0 | +0.724 | 160.72 |
| 10 A · Wet · 90% · 1.000 | 136 | 1 | 0 | 19 | 0 | -4.754 | 189.01 |
| 12 A · Wet · 90% · 1.000 | 136 | 0 | 0 | 0 | 0 | +1.114 | 199.35 |
| 12 A · Dry · 100% · 1.025 | 136 | 0 | 0 | 0 | 0 | +0.703 | 159.99 |
| 12 A · Wet · 100% · 1.025 | 136 | 0 | 0 | 0 | 0 | +1.107 | 200.99 |

**How to read the comparison.** Each contact marks a new episode and excludes subsequent ticks of that same contact. Overlap counts sampled intersections of projected vehicles. The smallest margin is the minimum over all cars and samples. Far outside the modelled road, the estimate loses accuracy. The negative 25.4 m figure signals a failure. It has no survey precision. Finish times below refer to the selected participant. The earlier and current grids use the same line-up within a pair. Click the car name for a comparison sheet.

| Selected car | 10 A edge, m | 12 A edge, m | Previous car hits | Previous rail hits | 10 A time, s | 12 A time, s |
|---|---:|---:|---:|---:|---:|---:|
| [Boost](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1546-00.jpg) | +0.102 | +1.251 | 0 | 0 | 140.21 | 152.90 |
| [DJ](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1546-01.jpg) | -5.024 | +1.056 | 0 | 25 | 143.35 | 161.46 |
| [Wingo](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1546-02.jpg) | -0.967 | +1.345 | 0 | 0 | 140.81 | 155.05 |
| [Snot Rod](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1546-03.jpg) | -0.330 | +0.976 | 1 | 0 | 141.73 | 164.03 |
| [Lightning McQueen](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1546-04.jpg) | -0.131 | +0.962 | 0 | 0 | 141.86 | 156.16 |
| [Sally](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1546-05.jpg) | -0.874 | +0.968 | 1 | 0 | 143.44 | 159.01 |
| [Doc Hudson](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1546-06.jpg) | -25.398 | +0.906 | 0 | 28 | 148.21 | 163.42 |
| [The King](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1546-07.jpg) | +0.597 | +0.903 | 0 | 0 | 141.01 | 154.81 |
| [Porsche 944 Turbo S](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1546-08.jpg) | +0.977 | +1.040 | 0 | 0 | 159.40 | 164.58 |
| [Porsche 911 Turbo S (930)](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1546-09.jpg) | +0.849 | +0.849 | 0 | 0 | 157.55 | 160.54 |
| [Aston Martin DB5](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1546-10.jpg) | +0.724 | +0.724 | 0 | 0 | 169.64 | 173.11 |
| [V8 Vantage (1977)](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1546-11.jpg) | +0.893 | +0.957 | 0 | 0 | 162.45 | 162.99 |
| [V8 Vantage (2005)](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1546-12.jpg) | +1.297 | +1.297 | 0 | 0 | 152.75 | 159.06 |
| [Aston Martin Vantage](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1546-13.jpg) | +0.785 | +0.785 | 0 | 0 | 147.79 | 155.99 |
| [BMW 730d xDrive M Sport](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1546-14.jpg) | +0.628 | +0.949 | 0 | 0 | 159.47 | 165.01 |
| [Volvo V70 R](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1546-15.jpg) | +0.883 | +0.883 | 0 | 0 | 164.50 | 166.89 |
| [Holden SS V Redline](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1546-16.jpg) | +0.562 | +0.914 | 0 | 0 | 158.82 | 160.72 |

## Three consecutive laps from cold

These measurements cover 17 dry and 17 wet races on fresh tyres using the unmodified 11 A release WebAssembly. They are a separate test of the thermal and chassis system. All 272 entrants finished. The logs include 102 selected-car laps and 16,077 recorded instants. End tread and gauge pressure are averages of all four wheels at the finish line. Each peak is the maximum in one lap. The table reports the median of those 17 observations. A brake factor of 1 means no modelled fade.

| Road | Lap | End tread °C | Pressure kPa | Peak disc °C | Peak pad °C | Peak roll ° | Peak pitch ° | Lowest brake factor |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Dry | 1 | 45.16 | 242.1 | 346.4 | 357.5 | 3.02 | 1.92 | 1.000 |
| Dry | 2 | 57.36 | 257.9 | 427.4 | 451.8 | 2.93 | 1.49 | 1.000 |
| Dry | 3 | 66.46 | 270.9 | 454.8 | 476.8 | 2.92 | 1.49 | 0.990 |
| Wet | 1 | 29.64 | 232.4 | 231.5 | 241.9 | 1.95 | 1.43 | 1.000 |
| Wet | 2 | 36.80 | 244.3 | 268.4 | 279.9 | 1.76 | 1.30 | 1.000 |
| Wet | 3 | 40.54 | 252.7 | 281.8 | 290.4 | 1.89 | 1.22 | 1.000 |

The highest dry disc reading in any single run was 593.7 °C. The lowest dry brake multiplier was 0.824. The wet equivalents were 360.8 °C and 1.000. Traffic, lower speed, temperature and water all differed. The difference between dry and wet runs is not a measurement of cooling by water alone. The hottest shoulder and four-wheel means are different quantities.

## Manual controls and site verification

75 Rust tests passed. The two added tests check that the speed budget falls monotonically as wear increases, stays bounded by the force budget, leaves fresh tyres alone and accounts for water and tyre class. We also compared complete result arrays at fixed driver inputs from 10 A and 12 A. They matched in 306 initial setup and recovery cases, 323 temperature and brake stops, 102 sudden grip change and split tests and 17 grip restoration cases. An unchanged result demonstrates regression stability. It cannot validate the underlying coefficients against real vehicles.

The private site was deployed from cc4ca373b6c51e52d424c8c25fc304ec86b05ce6. The hosted and offline builds each reproduced independently from the release source. With the final real model block withheld in a controlled Chromium test, the game kept its loading screen visible. When the block arrived it verified 98 payloads. All 17 standard and detailed cars, four skies, the night sky viewer, dashboard, sound mute and resume and one complete race worked after disconnection. All eight finish times were positive and the last was 173.623 s. The test measured 235,931,653 bytes over 101 local responses. The production server may apply transport compression. The browser test used the staged files identical to the published build. It did not measure a mobile GPU or the user's network.

## How to verify

Run these from the apex directory using Python 3, Node and an appropriate Rust WebAssembly toolchain. Use a fresh working copy. The summary uses archived output. The new race test creates an instrumented copy of the release solver with counters. The root of the development repository contains an apex directory. To run fresh simulation tests from the ZIP, copy ThreeJS to Engineering/build, point the test runner at local dependencies and install Rust with the wasm32-unknown-unknown target. The summary script can run directly inside Engineering. Use the 11 A checkout to repeat its stint tests and the 10 A checkout for the earlier controller. The tests are independent of the UI's rendering rate.

    python tests/inspect12.py
    python tests/worn_grid.py
    node tests/stint11.cjs dry.json dry
    node tests/stint11.cjs wet.json wet
    node tests/preparation.cjs setup.json
    node tests/adhesion.cjs abrupt.json
    node tests/temperature.cjs temperature.json
    node tests/reapply.cjs reapply.json

[Raw recordings](https://github.com/Thor2709/Cars-Racing/tree/main/apex/lab/grids12) · [11 A dry](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/StintDry11.json) · [11 A wet](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/StintWet11.json) · [Browser](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Startup12Check.json) · [Release hashes](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Site12.json) · [Rust tests](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Rust12.txt)

## Verification sources for 12 A

[Raw trials](https://github.com/Thor2709/Cars-Racing/tree/main/apex/lab/grids12) · [Summaries](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Evidence12.json) · [Three dry laps](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/StintDry11.json) · [Three wet laps](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/StintWet11.json) · [Manual controls](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Parity12.json)

12 A reuses the measured inputs and tyre equations recorded in [the tyre review](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Thermal10.md), [the brake protocol](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving10.md), [the original road and tyre comparisons](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Dynamics07.md) and [the broader physics review](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Dynamics08.md). The new measurements are from the game. Wear allowance and turn-in reserve are control parameters tested in simulation. None of these test results is a measured limit for a real vehicle or the real circuit.

The audio model and its references are in [Acoustics09](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Acoustics09.md) and [Driving09](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving09.md). The experiment records distinguish published curves, approximations and borrowed measurements. The road condition data does not supply measured wet surface friction at Zandvoort. The earlier and revised body views are labelled as archival. This update used the supplied models without further changes.


### Owner instruction and unresolved work

The owner stopped visual development and redirected work to dynamics, validation and procedural sound. The later owner instruction fixes the end of development at **14.55.23 UTC on 1 January 2027**. The only remaining actions after that time are the final Drive and GitHub transfers and their verification. This supersedes earlier rolling development and half-hour requests. No later work is scheduled.

The following limits are recorded for any future independent assessment. They do not represent scheduled changes.

- Compare with measured combined-slip sweeps, aligning moments, hot pressures and thermal images from the actual tyre sizes. Repeat with other pavement temperatures and a separate tyre. The previous cooler-shoulder error remains.
- A measured wet friction map, texture spectra at tyre scale, puddle depths, force and moment traces on each corner, suspension rig data, wind-tunnel maps and manufacturer control software are unavailable. The present estimates cannot establish factory handling.
- The worst 10 A departure exposed errors in the representation of distant terrain and recovery. Check unconstrained spins well outside the ribbon before using that case quantitatively. One fast automated lap does not establish safety over every race or manoeuvre.
- Audio is generated from a physical model. Real microphone and dyno traces, impulse responses and load sweeps would be needed for a matched engine. The linked demonstration was unavailable. Both nominated repositories were reviewed.
- The visual comparison archive predates this physics-only phase. Exact film geometry and a fully photorealistic circuit remain unfinished. Existing asset licences and character rights still apply. Private site availability and billing depend on the hosting service. The browser checks the requested 30 January end date in Amsterdam time.
