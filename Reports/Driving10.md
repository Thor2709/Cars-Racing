# What a tyre change costs in braking distance

**Apex Run · 10 A · 1 January 2027 · data cut 14.05 UTC**

## 10 A · Starting tyres and braking · 1 January 2027 · 15.16 CET review

[Play on the private site](https://apex-run-zandvoort.givingsun2048.chatgpt.site) · [Offline edition](https://drive.google.com/open?id=1z_3FetGgXSbA3ZkPbTVostBptVlZydEY) · [17 car tests and track sheet](https://drive.google.com/drive/folders/1P6ol8tbZIF8Mg9Peo0VvqMeRze8RaB80) · [Driving report](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving10.md) · [What changed in Rust](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Thermal10.md)

Sites confirmed version 11 for 10 A at 14.03 UTC. All 17 cars now support a warm, cold or overheated set and starting wear. Set these in **Settings → Driving** before the race. In the race, press **Y** to see tread, rim, gas and road temperatures. The initial download includes the entire grid, both detail levels and sound. The disconnected test finished a full race with zero later requests.

The 306 setup and recovery trials and 119 sudden or split-grip runs complement the original 323-stop comparison. The calibrated physics candidate completed 272 eight-car circuit races. The closest measured pair was 0.055 m apart. Reading the road temperature before the first contact step in 10 A can briefly show zero. An instrument correction and faster wheel calculation are being tested separately. The body and track art remain unchanged.

![Holden accelerating on the main straight with 10 A tread telemetry](../media/race/10/thermal-race.png)

*This in-game image shows the Holden on the front straight. The tyre display shows the central tread temperature and left and right shoulders at each wheel. By four seconds into the run, the rear tyres are about 3 °C warmer than the fronts.*

## Start on the same straight with a different set

On the generated wet surface at 100 km/h the 17-car median stop increased from **40.95 m** to **47.98 m** with cold tyres. Starting with 90% of the usable tread worn away increased the cold median to **61.93 m**. Each median pools cars with different brakes and tyre construction. Read the individual car results before applying a value to a car.

| Surface | Wear | Cold | Warm | Overheated |
|---|---:|---:|---:|---:|
| Dry | New | 36.27 m | 33.40 m | 35.36 m |
| Dry | 90% | 43.55 m | 37.06 m | 37.78 m |
| Damp | New | 41.21 m | 36.69 m | 38.62 m |
| Damp | 90% | 51.15 m | 42.56 m | 43.10 m |
| Wet | New | 47.98 m | 40.95 m | 42.34 m |
| Wet | 90% | 61.93 m | 49.93 m | 50.51 m |

The test uses the game’s generated straight on dry (32 °C road, 20 °C air), damp (21 and 16 °C) and wet (15 and 13 °C) settings. The actual water depth evolves. This differs from the uniform friction pad and fixed 1 mm water test in the earlier study. We set speed once after 104 stationary steps, apply the full brake command, suppress collisions with the other seven cars and stop measuring below 0.12 m/s. ABS, traction control and stability control are on. No reaction distance is included.

Warm starts with 69 °C tread, 58 °C carcass and gas, and 57 °C rim. Cold sets all six rubber, gas and rim values to ambient. Overheated uses 112 °C at the surface, 84 °C in the structure, 73 °C for gas and 65 °C at the rim. The disc and pad retain 74 and 64 °C in all cases. Public settings cover the full wear range. 100% leaves a modelled 1.6 mm groove. The pressure control refers to gauge pressure at 20 °C. Only the player changes tyres. Once the clock or step count advances the Rust engine refuses reset requests. All 306 cases checked the recovery and the next contact update. In 10 A a transient sensor buffer clears for a single frame on recovery. The underlying thermal state is preserved.

## Individual stops in metres

The wet worn column uses cold tyres at 90% wear. The last column measures the time to build deceleration again after a sudden increase in grip at about 50 km/h. Select a car for the illustrated results. Body references are historical.

| Vehicle | Dry, warm | Dry, cold | Wet, warm | Wet, cold | Wet, worn and cold | ABS at 50 km/h |
|---|---:|---:|---:|---:|---:|---:|
| [Boost](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1516-00.jpg) | 29.95 | 35.03 | 36.85 | 45.72 | 62.34 | 108 ms |
| [DJ](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1516-01.jpg) | 30.07 | 35.43 | 37.42 | 46.93 | 64.49 | 75 ms |
| [Wingo](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1516-02.jpg) | 29.74 | 34.76 | 36.42 | 45.31 | 62.01 | 100 ms |
| [Snot Rod](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1516-03.jpg) | 30.69 | 35.91 | 37.80 | 47.01 | 64.47 | 67 ms |
| [Lightning McQueen](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1516-04.jpg) | 29.74 | 35.10 | 36.08 | 45.01 | 61.93 | 125 ms |
| [Sally](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1516-05.jpg) | 30.59 | 35.81 | 37.95 | 47.41 | 65.63 | 117 ms |
| [Doc Hudson](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1516-06.jpg) | 30.27 | 35.80 | 38.00 | 48.05 | 67.03 | 108 ms |
| [The King](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1516-07.jpg) | 30.14 | 35.31 | 36.97 | 45.81 | 62.98 | 125 ms |
| [Porsche 944 Turbo S](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1516-08.jpg) | 37.11 | 40.76 | 47.39 | 54.18 | 61.20 | 183 ms |
| [Porsche 911 Turbo S (930)](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1516-09.jpg) | 35.14 | 37.94 | 44.46 | 50.54 | 57.02 | 208 ms |
| [Aston Martin DB5](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1516-10.jpg) | 41.42 | 45.38 | 56.22 | 64.48 | 73.69 | 225 ms |
| [V8 Vantage (1977)](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1516-11.jpg) | 35.33 | 38.21 | 46.39 | 52.72 | 59.74 | 158 ms |
| [V8 Vantage (2005)](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1516-12.jpg) | 34.89 | 39.46 | 42.81 | 50.60 | 56.42 | 150 ms |
| [Aston Martin Vantage](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1516-13.jpg) | 34.62 | 38.57 | 41.22 | 47.98 | 53.39 | 125 ms |
| [BMW 730d xDrive M Sport](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1516-14.jpg) | 33.40 | 36.27 | 40.95 | 46.28 | 51.61 | 125 ms |
| [Volvo V70 R](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1516-15.jpg) | 36.33 | 39.62 | 44.57 | 50.53 | 56.32 | 142 ms |
| [Holden SS V Redline](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/2027-01-01-1516-16.jpg) | 37.20 | 40.54 | 45.47 | 51.75 | 57.87 | 142 ms |

## How rapidly does ABS adapt?

We placed one transition on a virtual strip at the calculated front axle position. Over 0.15 m the prescribed grip adjustment changes between 1.00 and 0.27. The rear wheels encounter it after travelling one wheelbase. These are inputs to a tyre model, not measured coefficients of an actual test surface. The controller never receives the boundary or grip value. The test starts faster than the transition speed, giving the ABS time to cycle. All 85 longitudinal cases had active modulation before the change.

- Grip fell at 40 and 100 km/h. The largest sampled braking slip after the change was 68.0% and 36.3% respectively. The four-brake mean pressure fell below 60% of its prior value in a median of 33.3 and 33.3 ms.
- Grip returned at 40, 50 and 100 km/h. Median time to the first of four consecutive samples above 0.7 g was 125, 125 and 92 ms. The 50 km/h range was 67–225 ms. The fixed 0.7 g criterion is an engineering comparison chosen for this project. At 120 Hz, one sample is 8.33 ms.
- Unequal left and right grip at 50 km/h, repeated with the sides reversed, produced at most 0.199 m of lateral movement and 9.13°/s peak yaw rate. Inputs contained no steering correction. No wheel exceeded the 95% braking-slip threshold above 15 km/h across 119 runs. None of these checks certifies a road car.

![Volvo braking, pressure and wheel slip](../media/updates/2027-01-01-1516-15.jpg)

## Circuit and runtime checks

The original 08 A baseline finished 1,632 races and 13,056 entrants. There were 567 outside samples across 9 races, with a worst estimated excursion of 0.362 m. No car or barrier contacts were recorded. The 09 A steering study finished 544 selected races with 4,352 entrants and no outside samples. The 10 A heat candidate finished 272 selected races, 2,176 entrants and 5,099 order changes. There were 0 outside samples, 0 car contacts, 0 barrier contacts and 0 measured envelope overlaps. The minimum road margin was 0.597 m. These suites differ in coverage. The later suites have fewer combinations and cannot establish equivalent performance on every grid. A pass count records order changes, including changes back.

The calibrated test build preceded the menu and test-strip additions. All 323 reference stop results matched the packaged engine. The separate mixed-grid test of the packaged engine had 34 completed one-lap runs at the cutoff for this report. See [Grid10.json](Grid10.json) for exact coverage.

The first paired Node trial used batches of 60 steps, six wind, weather and car choices, two orders and eight simulated vehicles. Median CPU time per tick changed from 295.3 µs in 09 A to 333.5 µs in 10 A. The 95th percentile for the latter was 1027 µs. The median equates to roughly 4% of one CPU core at 120 Hz on this machine for simulation alone. No graphics, audio or browser task is included. All six repeated end-state hashes matched within each build. Measurements fluctuate with other work and say nothing about a particular phone.

All 71 Rust tests passed. The browser downloaded 235,930,397 bytes across 101 files. With one asset block held back the garage stayed locked, then all 98 payload digests verified. After network disconnection both detail levels for all 17 cars, four skies, the telescope, mute and resume and all eight race finishers worked. The local test used exactly the hosted directory submitted as source 7985686f35dcc172994cda305161fb1b960a2e1f. [Sites receipt](Site10.json) · [Browser record](Startup10Check.json) · [Rust test output](Rust10.txt)

## Reproduce the tests

From apex in the repository run each named program with Node and an output JSON path. **temperature.cjs** runs 323 stop cases, **preparation.cjs** runs 306 setup cases, **adhesion.cjs** runs 102 crossings and split stops and **reapply.cjs** adds 17 at 50 km/h. Files are in tests. [Brake10.json](Brake10.json) · [Preparation10.json](Preparation10.json) · [Adhesion10.json](Adhesion10.json) · [Reapply10.json](Reapply10.json) · [Timing10.json](Timing10.json) · [Profile10.json](Profile10.json)

### Tyre setup and ABS · 10 A

- [UN Regulation 13-H, Annex 6](https://eur-lex.europa.eu/eli/reg/2015/2364/oj/eng), sections 5.3.1–5.3.6. We selected the sudden grip loss, sudden recovery and split surface exercises. The connected driveline, virtual surface properties, load cases and controller in the game differ from those prescribed. The 50 km/h recovery test is closest to section 5.3.3. The 40 and 100 km/h variants are sensitivity checks.
- [Bosch on anti-lock braking](https://www.bosch-mobility.com/en/solutions/braking-systems/antilock-braking-system/) describes wheel-speed signals and reducing and restoring brake pressure. [MathWorks ABS example](https://www.mathworks.com/help/simulink/slref/modeling-an-anti-lock-braking-system.html) shows wheel slip, tyre force and hydraulic modulation for a single wheel. We record slip at each of four contacts, pressure in MPa, motion of the whole car and a sustained deceleration threshold. We have no manufacturer controller maps.
- [Numerical tests and limitations](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Driving10.md) · [Source data for tread behaviour](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/ThermalSources10.json) · [Tyre and brake model](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Thermal10.md) · [Reproducibility files](https://github.com/Thor2709/Cars-Racing/tree/main/apex/lab/solver11)

### Delivery plan and remaining issues

The development cutoff is **14.55.23 UTC on 1 January 2027**. Preserve the game, engineering reports, executable, test sources, comparison images and whole project on Drive and GitHub. After development ends, finish only file delivery and verification. No automatic development or monitoring is scheduled.

- Completed the staged heat study. Scoring the later 94 s of a single measured response gave 6.61 °C error after revision. The early response, compound differences and cooler shoulder still need independent data.
- Completed the grid, braking and disconnected tests. The time trial and full-lap state checks are separate from the hosted build. Retain the existing physics unless parity is demonstrated. Record any wheel-to-wheel incidents from extreme setups.
- On hold by direction of the owner are bodywork, engine-bay art, track scenery, lighting and route photography. Other gaps are production-specific tyre data, spring and damper measurements, vehicle sound measurements, frequency-dependent exhaust losses and mobile device tests. Open-source licensing of code does not transfer third-party asset rights.
