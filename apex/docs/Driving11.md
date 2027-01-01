# Running the same physics with less work

## 11 A · Faster tyre calculation and grid instruments

**1 January 2027 · 15.15 CET site update** · [Private game](https://apex-run-zandvoort.givingsun2048.chatgpt.site) · [Speed study](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving11.md) · [Earlier setup study](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving10.md)

The Rust solver used 18.3% less CPU time at the median of 384 matched blocks on this host. The earlier and revised solvers produced identical vehicle state at all 375,960 steps in 17 eight-car races. Four-wheel tyre and road readings now start at the correct temperature before the car moves. All 73 Rust tests passed. The browser race and both detail levels for every car worked offline after loading the 101 hosted files.

**Known issue in this version** — Auto can run wide on very worn tyres. We found 6 affected races in 17 cold starts at 90% wear on a dry surface, including 2 car contacts and 53 barrier contacts. Use fresh tyres with Auto while the planner revision is being verified. The experiment used a separate instrumented copy of the previous build. 11 A retains that driving policy.

## How the revised solver works

At every wheel the implicit solver balances tyre reaction, brake force and wheel inertia. During an iteration only spin changes. Previously every trial recomputed the lateral force shape, stiffness and width-dependent weighting curves. The revised solver prepares the lateral terms once per contact and still evaluates the combined-force limit and derivative at every trial. It skips the trial at zero speed only when the largest possible opposing impulse cannot bring the wheel to rest. Otherwise the full static friction test still runs.

The profile showed 13.6% of sampled self time inside a floating-point power implementation. That profile includes setup. The new code caches casing and brake dimensions in 34 entries, one per axle for each vehicle. It uses the same target’s original functions at full precision. A modified rig takes a fresh calculation when width, sidewall, diameter, compound or period changes. Dynamic pressure, vertical load, thermal response, wear, water and friction are still computed at each step.

The Rust grid instruments now read pressure from the mounted tyre, fill gas temperature and pressure setting. During recovery the display keeps the previous pressure, tread and brake sensor readings until the next wheel update. The physical state was already retained in 10 A. The corrected dry-road display read 32.0 °C before motion.

## Same movements, measured at every tick

The two builds ran 17 paired races. Each selected car starts on a mixed grid. The tests vary rain, wind, temperature and initial wear. There were 375,960 paired steps. Every 120 Hz step compared all 34 vehicle state values for all eight cars, including position, roll, suspension travel and wheel motion. Once a second, the test also compared engine, contact, brake, temperature, scoring and aerodynamic buffers. All matched. This establishes agreement in the sampled scenarios. It cannot establish that either engine matches real vehicle behaviour.

We separately compared 306 grid and recovery cases, 102 grip-change cases and 323 general brake runs. The recorded result objects matched in all 731 comparisons. The comparison excludes the binary identifier. [Replay program](https://github.com/Thor2709/Cars-Racing/blob/main/apex/tests/replay11.cjs) · [Raw results](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Replay11.json) · [Comparisons](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Parity11.json)

## CPU measurements

Node v24.22.3 on x64, AMD EPYC 9V74 80-Core Processor. Eight active vehicles. Each paired block contains 120 simulation ticks. Alternating order limits the advantage of the first or second run. The six vehicle and weather selections were repeated in reverse order. Both modules were warmed up. The measurements exclude graphics, audio, data transfer and the complete loading process. Clock times on a busy host are variable.

| Vehicle | 10 A µs/tick | 11 A µs/tick | Median paired saving | Faster samples |
|---|---:|---:|---:|---:|
| Volvo V70 R | 272 | 248 | 17.4% | 44 / 64 |
| Porsche 911 Turbo S (930) | 468 | 401 | 15.5% | 39 / 64 |
| Holden SS V Redline | 267 | 233 | 23.6% | 46 / 64 |
| Snot Rod | 258 | 216 | 21.7% | 42 / 64 |
| Sally | 255 | 226 | 11.6% | 43 / 64 |
| BMW 730d xDrive M Sport | 260 | 184 | 19.4% | 51 / 64 |

Across all cases, median CPU time per step was 290.1 µs and 247.7 µs respectively. The 95th percentile changed from 1028.2 to 715.1 µs. The candidate saved CPU time in 265 of 384 blocks. The median of the paired percentage changes was 18.3%, which is computed before aggregation and can differ from the percentage change in the overall medians. The corresponding wall-clock saving was 18.0% over the paired blocks. An earlier, less controlled batch had a higher wall-clock median in the new build. Both records remain available. These are simulation measurements on one host. No phone or full graphics benchmark was run.

## What the stress test exposed

The revised heat and wear equations change physical tyre grip. The Auto program in 10 A and 11 A still uses a braking profile planned for a new set. This makes a 90% worn, cold tyre test much more demanding than the default grid. The worst car lies outside the simplified road representation after leaving the track. Its extreme 25 m edge estimate is also evidence that the boundary system needs work. All 136 entrants eventually finished. That alone concealed serious incidents.

| Selected car | Minimum margin, m | Car contacts | Barrier contacts | Overlap samples |
|---|---:|---:|---:|---:|
| DJ | -5.024 | 0 | 25 | 0 |
| Wingo | -0.967 | 0 | 0 | 29 |
| Snot Rod | -0.330 | 1 | 0 | 0 |
| Lightning McQueen | -0.131 | 0 | 0 | 0 |
| Sally | -0.874 | 1 | 0 | 1 |
| Doc Hudson | -25.398 | 0 | 28 | 0 |

A negative margin means that at least one projected vehicle corner crossed the estimated road edge. Contacts count newly detected episodes. An overlap sample is an instant in the geometric approximation. These three measures are deliberately kept separate.

### Wheel computation · 11 A

[Matched time measurements](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Paired11.json) · [Full replays](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Replay11.json) · [Failure examples](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Worn11.json) · [A/B programs](https://github.com/Thor2709/Cars-Racing/tree/main/apex/lab/solver11)

The profiling data comes from this host. The road and tyre parameters, validation evidence and source attributions from [10 A](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Thermal10.md) apply. The comparison uses identical inputs at the current simulation rate. It adds no external measurements.

## Release checks

[Deployment inventory](Site11.json) · [Browser test](Startup11Check.json) · [Rust checks](Rust11.txt) · [Initial timing trial](Timing11.json). The private site version is 12. The gate withheld a real model block until the other requests had completed. The game then verified 98 payloads. Both garage detail levels and all four skies worked after disconnecting. The night sky inspection, mute and resume, tyre pages and all eight race finishers caused zero later requests. In the same eight-car grid the final finisher took 173.623 s, matching 10 A.

### Work still in progress

Validate a speed target based on remaining grip at the most worn tyre. Check the manual driving path, recovery, high wear in the wet and repeatability before advancing the live build. Compare three consecutive laps from a cold start on both surfaces. The owner has stopped visual development. Development ends at **14.55.23 UTC** on 1 January 2027, with final Drive and GitHub delivery and verification only after that point.
