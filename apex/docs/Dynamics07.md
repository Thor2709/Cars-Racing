# How 07 A changes the drive

**The biggest difference is what happens when a driver asks a tyre to turn and brake at the same time.** In 06 G a single grip estimate set the limits of a combined brush curve and also told the brake controller how much force the tyre could produce. That gave the controller information a real brake system has to infer. In 07 A the wheel can slide, the driver can miss a corner on worn tyres, and the brake valve can release too much pressure. Those errors are measurable.

[Play on the private site](https://apex-run-zandvoort.givingsun2048.chatgpt.site) · [Test sources and use of each reference](DynamicsSources07.json) · [Source and build instructions](https://github.com/Thor2709/Cars-Racing) · [Illustrated findings](https://github.com/Thor2709/Cars-Racing/blob/main/apex/media/updates/Apex-Run-07-A.pdf)

## Try it at Zandvoort

1. Pick the V70 R in Wagons. Press **B** while on the grid or click the surface name to try Dry, Damp and Wet. The four lighting choices are independent. Each surface fixes moisture, road temperature and air temperature for the race.
2. Set front and rear cold pressures before the start. Each axle accepts an adjustment from −30 to +30 kPa at 20 °C. The four tyres heat and change pressure independently. The racing HUD displays hot pressure. A positive adjustment does not guarantee more grip.
3. Turn on wheel telemetry. Click the wheel panel heading to see Load, Pressure, Brakes, Grip, Travel, Tread and Water. Apply the brakes into Tarzan, compare load at the front and rear, then try the same entry while turning. Watch what the inside front tyre does over a kerb.
4. Repeat in the dry with the same grid. Switch aids deliberately. Off means the simulated valves and controller interventions can no longer recover the slide for you. The default assistance package on classic and fictional cars is a game option, irrespective of the systems available at the time.

| Selection | Road | Air | Moisture control |
| --- | ---: | ---: | ---: |
| Dry | 32 °C | 20 °C | 0 |
| Damp | 21 °C | 16 °C | 0.5 |
| Wet | 15 °C | 13 °C | 1 |

The last column is dimensionless. Depth varies across the track. The separate brake rig can hold the entire surface at a specified film depth and a common temperature for a controlled comparison. No weather downloads occur during driving.

## What was in 06 G

The earlier Rust build already had four wheels, rolling inertia, first-order lateral response, suspension, an effective aerodynamic map, surface classes, a power curve and eight interacting cars. A dry track could give convincing laps even though several simplifications were masking each other.

| Area | 06 G | 07 A | Why the difference matters |
| --- | --- | --- | --- |
| Tyre | A parabolic brush response, fixed optimal slip ratios and a common rolling mass within each of two groups | Load-dependent longitudinal and lateral curves, transient deformation in both directions, individual sizes, pressure, temperature, pickup, wear, trail and a coupled wheel solve | At turn-in, braking can use up lateral force before the nose points into the corner. After the driver lifts, the tyre needs rolling distance to recover. |
| Road | One dominant surface class per contact, road profile and grip variation | A finite footprint across paint, kerb, grass and gravel, short-wave roughness, aggregate proxy, rubber and water | The first few centimetres on a kerb affect only part of the footprint. A wet rubbered line can become less attractive. |
| Body | Four locally preloaded vertical responses with body motion reconstructed from the corners | Body heave, pitch and roll coupled to four unsprung masses, different compression and rebound, anti-roll forces and progressive stops | A raised inside wheel can unload while the opposite corner compresses. The body and unsprung mass no longer have to move together. |
| Braking | Direct torque and available-force clipping | Four hydraulic states, wheel-speed feedback, pedal rise, hold and dump, separate pad and disc heating, fade and yaw-dependent pressure control | A real increase in stopping distance appears when the controller gives up useful brake force to hold a line. |
| Propulsion | Axle allocation and torque demand | Per-wheel speed difference, passive coupling and overrun, traction feedback with recovery time, road-load fits for selected variants | Which wheel receives torque matters on exits, while engine drag and rolling resistance affect lift-off. |
| Air | Effective drag, axle loads, available tow and an active spoiler | Temperature-dependent air density, relative-flow yaw, lateral force and moment, ride height, roll, axle-specific wake effects and spoiler state | In a tow the driver can gain straight-line speed and lose front load. |

The main integrator steps at 120 Hz. The vertical system takes three 1/360 s substeps per tick. Vehicle and contact calculations run in Rust compiled to WebAssembly. Three.js 0.188.0 reads the same arrays for body, suspension, wheels, surfaces and the HUD. There is no second browser grip model.

## Evidence and its limits

The [reading list](DynamicsSources07.json) records the URL, title, purpose, byte count and digest of 97 distinct responses. Several entries are individual tyre test results or successive years of the same EPA data set. The count is a traceability aid. It is not a count of independent scientific validations. Tests distinguish reference equations, generic example data, road tests of related variants, sensitivity studies, numerical checks and estimates. None establishes a replica of a manufacturer's suspension or control software. The fictional vehicles have no measured production tyres.

### A tyre rig with two different answers

The starting points were [Project Chrono tyre models](https://api.projectchrono.org/wheeled_tire.html), [MathWorks Magic Formula](https://www.mathworks.com/help/vdynblks/ref/combinedslipwheel2dof.html), [MathWorks load dependence](https://www.mathworks.com/help/sdl/ref/tireroadinteractionmagicformula.html) and [TMeasy](https://api.projectchrono.org/classchrono_1_1vehicle_1_1_ch_t_measy_tire.html). A full Magic Formula 6.2 tyre needs fitted coefficients across load, pressure, camber and combined slip. A flexible tyre or finite-element contact model also needs structure and material data. None of the supplied meshes contains that information. The game uses a reduced model with a bounded combined force, two strain states and explicit heat and wear states. A generic reference file is a controlled curve comparison, never an identification of the tyre on a particular car.

The [Sensors paper](https://www.mdpi.com/1424-8220/22/17/6380) gives two useful checks on lateral transients. On the authors' 205/65 R15, the published fit at 4,000 N and 60 km/h yields 0.714 m lateral relaxation length, about 43 ms at that speed, and roughly 46.8 kN per radian of cornering stiffness. Their fits apply over a limited test matrix. The simulation bounds the length fit between 2 and 6 kN and 30–70 km/h and explicitly estimates size, tread and compound scaling outside that tyre. It does not assume an identical relaxation time for every axle.

With normal load Fz in newtons and speed V in metres per second, the reference equations used for this check are

- Lateral relaxation length in metres = −0.14 + 0.021 V + 0.00019 Fz − 0.000000016 Fz².
- Cornering stiffness in N/rad = 52,000 sin(2.7 atan(0.00011 Fz)).

Each wheel stores deformation in the longitudinal and lateral directions. A rolling-distance exponential integrates each state. At very low speeds it has a finite decay rate. The pure force curve has separate stiffness, peak, curvature and shape in each direction. The two directions share a normalized radius. Each force gain is bounded by the inverse radius, which bounds the sum of the squared longitudinal and lateral force fractions by one. A safeguarded scalar solver balances commanded torque, wheel inertia, caliper resistance and the new contact force, including a stationary wheel with sufficient brake torque. Dissipative heating currently uses positive slip power. Recoverable transient deformation energy still needs an explicit accounting.

**Curve experiment.** The steady rig centers horizontal and vertical offsets, holds camber at zero, sets nominal warm pressure and normalizes peaks to the comparison family. It samples six loads, from 2,000 to 6,752 N. Some samples extend beyond the original fit window for the transient reference. The table shows root-mean-square difference in force divided by normal load. Lower is better. P4 was an early 07 prototype. There is no comparable direct 06 G curve export.

| Example and sweep | P4 | 07 A |
| --- | ---: | ---: |
| 245/40, pure longitudinal | 0.04949 | 0.01025 |
| 245/40, pure lateral | 0.05599 | 0.02049 |
| 255/55, pure longitudinal | 0.04994 | 0.05312 |
| 255/55, pure lateral | 0.10929 | 0.11440 |
| 255/55, combined sweep A | 0.12635 | 0.13037 |
| 255/55, combined sweep B | 0.12516 | 0.14004 |

The 245/40 example [Project Chrono PAC02](https://raw.githubusercontent.com/projectchrono/chrono/main/data/vehicle/sedan/tire/Sedan_Pac02Tire.tir) supplies pure-slip parameters. Both pure shapes moved closer. The 255/55 example [Project Chrono MF 6.2](https://raw.githubusercontent.com/projectchrono/chrono/main/data/vehicle/generic/tire/MagicFormula62_Parameters.json) has a different load scale and combined-slip factors. All four comparisons worsened. At 4 kN its target lateral slope is 89.0 kN/rad while the reduced model predicts 55.6. The next experiment must distinguish carcass and construction family from section ratio and withhold a family for comparison. Applying one global stiffness multiplier would spoil the better fit on the first example.

## What the road supplies to each wheel

Survey points and aerial photographs establish long-scale position, height and visible boundaries. They cannot determine wet friction. [FHWA texture guidance](https://www.fhwa.dot.gov/pavement/t504036.cfm) distinguishes microtexture, roughly 1 μm to 0.5 mm, and macrotexture, roughly 0.5 to 50 mm. [FHWA friction guidance](https://www.fhwa.dot.gov/pavement/t504038.cfm) explains how aggregate and drainage contribute differently to skid resistance. [ISO 8608](https://www.iso.org/standard/71202.html) supplies a framework for describing longitudinal profiles. A terrain grid or orthophoto alone cannot resolve all those wavelengths. No instrumented friction survey or measured road power spectral density was available for Zandvoort.

The simulation samples the circuit at each wheel, blends five lateral portions of the contact patch, integrates crossings of paint and includes a longitudinal sample around raised features. Road texture and small unevenness are repeatable synthetic fields anchored to distance on the circuit. The front and rear axle see the same feature a wheelbase apart. The tyre receives separate estimates for road height, local roughness, grip, rolling cost, contamination and water. Its deformation and wheel spin continue through the transition. Grass and gravel create additional work and pickup which decays after the tyre returns to pavement.

The water model combines a spatial estimate of depth with a texture proxy, tread remaining, inflation, tyre width and speed. It accounts separately for friction loss, hydrodynamic relief of the contact and displacement resistance. Rubber laid on the line helps the dry case but can cost grip on a wet surface. It is a prescribed field. There is no time-dependent rain, evolving groove, measured drainage capacity or calculation of displaced droplets in 07 A. Bright road highlights still need reflections of nearby objects and wheel spray.

### Does the visible sheen agree with tyre contact?

The browser sends the 4,096 by 65 map generated by Rust to the road material. On a wet V70 R lap there were 94,800 wheel samples. The film covered 0.604–1.663 mm. Interpolating the texture differed from the direct wheel query by a mean absolute 0.0024 mm and a maximum 0.0495 mm. This compares two numerical paths through the same model. It does not measure the accuracy of predicted water at a real circuit. See [map test](WaterMap07.json).

### Dry and wet checks

For grip guidance, 18 selected ADAC results were paired by tyre. The comparison divides average deceleration in an 80 km/h wet stop by average deceleration in a 100 km/h dry stop. With distances in metres the result is 0.64 × dry distance / wet distance. The medians were about 0.644 for 205/55 R16, 0.736 for 215/55 R17 and 0.776 for 225/40 R18. These groups differ in vehicle, year, tread and surface. Their spread is useful for detecting an implausibly small wet penalty, but it cannot isolate section width. The [selected figures](WetReferences07.json) and entries [ADAC 2023](https://www.adac.de/rund-ums-fahrzeug/ausstattung-technik-zubehoer/reifen/reifentest/sommerreifen/205-55-r16/), [ADAC 2024](https://www.adac.de/rund-ums-fahrzeug/ausstattung-technik-zubehoer/reifen/reifentest/sommerreifen/215-55-r17/), [ADAC 2025](https://www.adac.de/rund-ums-fahrzeug/ausstattung-technik-zubehoer/reifen/reifentest/sommerreifen/225-40-r18/), [ADAC worn tyres](https://www.adac.de/rund-ums-fahrzeug/ausstattung-technik-zubehoer/reifen/sicherheit/abgefahrene-reifen/) and [ADAC tread depth](https://www.adac.de/rund-ums-fahrzeug/ausstattung-technik-zubehoer/reifen/sicherheit/reifenprofil/) explain the scope.

From 80 km/h the V70 R travelled 23.75 m on a dry test pad, 30.33 m on a prescribed 1 mm wet pad, 32.14 m on its rubbered strip and 34.91 m with 98% of the usable depth gone on the wet pad. Pressures, speed and road temperatures otherwise match. A deep pool is a **different experiment**. At 7 mm the simulated left front first lost half its effective contact at 86 km/h on fresh tread, 82 km/h with a 25 kPa reduction, and 68 km/h with 92.5% of usable tread gone. This threshold is a model diagnostic. It differs from a driven-wheel test of aquaplaning onset, and does not represent a recommended or safe speed.

## Wheel torque and brakes

[Bosch ABS](https://www.bosch-mobility.com/en/solutions/driving-safety/antilock-braking-system/), [Model an Anti-Lock Braking System](https://www.mathworks.com/help/simulink/slref/modeling-an-anti-lock-braking-system.html) and [Disc Brake](https://www.mathworks.com/help/sdl/ref/discbrake.html) informed the signal path. The controller can see wheel deceleration, rolling speed difference and an idealized hub speed. It has to release, hold and rebuild pressure. Modulation uses an estimate of slip including some preview from filtered wheel deceleration. A mechanical parking brake bypasses the valves. The traction side uses excess rolling speed, reduces drive torque and recovers progressively. At present a normalized full hydraulic line corresponds to an indicated 10.2 MPa. Thresholds, command limits, pad curves and hydraulic time constants are estimates. A realistic next step is to derive clamp load from bore area, pedal ratio and booster characteristic for each hardware family, then test pressure traces against a real stop.

### Heating and fade

A separate disc and pad state absorbs friction work, exchanges heat, cools at speed and reduces available torque. The pad families are informed by [Ferodo Racing DS2500 operating range](https://www.ferodoracing.com/products/car-racing/brake-pads/ds2500/), [RP-1™ Racing Brake Pads](https://ebcbrakes.com/products/rp-1-racing-brake-pads/) and [Racing Brake Pads](https://www.pagidracing.com/en/products/racing-brake-pads.html). No one data sheet describes the entire fleet. Two virtual rolling-road sequences were run for every car with feedback on the pedal, the vehicle constrained laterally and velocity reset between stops. The first draws on the heating sequence in [FMVSS 135](https://www.law.cornell.edu/cfr/text/49/571.135). A second, deliberately severe test is for sensitivity. Both omit a range of real test conditions including full loading, actual airflow and cooling laps.

| Sequence | Applications | Peak disc temperature across cars | Lowest retained torque fraction |
| --- | --- | --- | ---: |
| Ordinary heating | 15 stops, 120 to 60 km/h, 3 m/s², 45 s intervals | 127–247 °C | 1.00 |
| Stress | 12 stops, 180 to 30 km/h, 7 m/s², 16 s intervals | 424–735 °C | 0.629 |

The median minimum fraction for the stress case was 0.884. No sampled moving wheel locked during those two sequences. Some cars retained full torque. A hot stop can shorten if the tyres improve faster than brake torque falls. The [full thermal traces](Thermal07.json) include both temperatures, controller errors and the stops after heating.

### Why a car can stop shorter by leaving the lane

On the split surface the left wheels have 30% of the right-side grip. The old controller let the car rotate onto the higher-grip side, which shortened the measured path. A better test records heading, the outside edge of the car, wheel lock and remaining stopping distance together. The revised stability logic uses the difference in wheel speed and valve state plus yaw error, lateral motion and steering demand. It vents pressure on one side and gives more authority back when the driver countersteers. [Bosch ESP](https://www.bosch-mobility.com/en/solutions/driving-safety/electronic-stability-program/) and [UN R13-H](https://eur-lex.europa.eu/eli/reg/2015/2364/oj/eng) informed this comparison.

For the Volvo at 80 km/h the P6e prototype strayed 7.61 m and rotated 36.15° while stopping in 37.55 m. In 07 A the straight-wheel case stopped in 76.38 m with only about 7 cm of lateral movement. A simulated driver reacting after 233 ms cut the stop to 56.41 m while remaining in lane. The brake-only controller gives up too much braking. The records preserve this weakness.

All 17 cars stayed inside a 3.5 m lane at 50, 80 and 115 km/h in the tested left-low runs, with steering fixed and with the simulated driver. The narrowest estimated margin to a lane edge was 9 cm. At 50 km/h the experiment uses the larger of kL and 0.15 × (4 kL + kH) as a braking-rate proxy. kL and kH here are whole-vehicle mean decelerations on separate uniform surfaces. These are substitutes for an instrumented adhesion measurement. With no steering correction, all 17 failed that comparison. With countersteering, all 17 passed, the lowest result about 1.21 times the proxy. This is an engineering comparison inspired by Annex 6 of UN R13-H. It establishes no regulatory result. The steering reversal test similarly borrows a 0.7 Hz input and 0.5 s dwell from [FMVSS 126](https://www.law.cornell.edu/cfr/text/49/571.126) without claiming compliance.

## Vertical dynamics and balance

The body model has three shared coordinates and one unsprung coordinate per wheel. A substep evaluates four forces before changing the body, so the answer does not depend on which wheel is visited first. Tyre radial stiffness, wheel mass and pressure set the normal reaction. Separate bump and rebound curves flatten at higher damper speed. The suspension adds a roll contribution at each axle and soft progressive limits at the ends of the stroke. The Volvo's semi-active approximation increases damping only when the damper can oppose motion. Each substep accounts for the damper work. [Project Chrono: Suspension models](https://api.projectchrono.org/wheeled_suspension.html), [Independent Suspension](https://www.mathworks.com/help/vdynblks/ref/independentsuspensiondoublewishbone.html), [Independent Suspension](https://www.mathworks.com/help/vdynblks/ref/independentsuspensionmacpherson.html), [Shock Absorber](https://www.mathworks.com/help/sdl/ref/shockabsorber.html) and [Dampers the basics Part 1, The Damper](https://www.racecar-engineering.com/tech-explained/dampers/) explain the reference architectures.

The P2, classic Aston and modern Vantage have different load paths and rates, but the game uses a reduced vertical model. It does not solve measured suspension pickup points, steering compliance or bush loads. In the isolated bump test the Volvo's peak body heave changed from 10.52 to 8.28 mm and maximum estimated vertical acceleration from 4.15 to 3.74 m/s². Neither number proves the revised setting is correct on a real Four-C damper. It shows a change in response for a fixed input. The [baseline](Dynamics06Baseline.json) and [release](Dynamics07.json) include rebound, wheel travel, load and steering response.

## Propulsion, road load and air

Power passes through the existing engine and transmission maps. Rear clutches now redistribute torque in response to speed difference with a limit for preload, power and coast. A passive clutch can remove relative motion but cannot create shaft energy. The current Vantage has an estimated electronic clamp controller. The 930 is configured with an optional limited-slip rear. The DB5 retains an open axle. The V70 R and BMW use different all-wheel-drive allocations. The control laws are functional estimates. Proprietary maps, actual clutch temperature and differential dynamometer data were unavailable. Reference models include [Limited-Slip Differential](https://www.mathworks.com/help/sdl/ref/limitedslipdifferential.html), [Differential](https://www.mathworks.com/help/sdl/ref/differential.html), [Limited Slip Differential](https://www.mathworks.com/help/vdynblks/ref/limitedslipdifferential.html) and [Torque Converter](https://www.mathworks.com/help/sdl/ref/torqueconverter.html).

A coastdown gives total resisting force. Adding its entire force to a separate air model would count drag twice. The [neutral-load check](RoadLoad07.json) uses the target coefficients in [EPA MY2004](https://www.epa.gov/sites/default/files/2016-07/04tstcar.csv), [EPA MY2006](https://www.epa.gov/sites/default/files/2016-07/06tstcar.csv), [EPA MY2025](https://www.epa.gov/system/files/documents/2026-01/25-testcar-2026-01-21.xlsx) and [EPA MY2026](https://www.epa.gov/system/files/documents/2026-11/26-testcar-2026-11-24.xlsx). The three fitted proxies are the 2004 V70 R, an early 4.3 manual Vantage and a recent eight-speed Vantage. Each target uses lbf, mph and its own equivalent test weight class. The solver converts to SI, subtracts a reference drag term at 20 °C and 98.21 kPa, then assigns the residual as a speed-dependent contact loss. That term includes unidentified bearing and driveline losses. The test checks 15–115 km/h. At higher speed the fit fades into a separate continuation. The 740i xDrive and Chevrolet SS figures from [EPA MY2017](https://www.epa.gov/sites/default/files/2018-06/17tstcar-2018-05-30.xlsx) are comparison vehicles only. Applying their values directly to the 730d or VF wagon would substitute a different powertrain or body.

Air forces follow dynamic pressure, q = 0.5 ρ V², as in [NASA drag](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/drag-equation/), [NASA lift](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/lift-equation/), [Vehicle Body 6DOF](https://www.mathworks.com/help/vdynblks/ref/vehiclebody6dof.html) and [Slipstream and 'dirty air' explained](https://www.racecar-engineering.com/tech-explained/slipstream-and-dirty-air-explained/). The base calibration is 1.225 kg/m³ at the game reference temperature of 20 °C. The model scales inversely with absolute temperature. It estimates side force, yaw moment and front and rear lift or downforce at the current body attitude. The aerodynamic balance changes in the wake of a leading car. Reverse flow, pitch, roll, floor sensitivity and underbody separation use estimated factors. In 07 A the relative-flow angle is due to vehicle motion in otherwise still air. The simulation is missing wind gusts, measured ride-height maps, a full moving-ground tunnel data set and pressure taps. A residual 0.75 per second body yaw damping term is also still present. It needs an isolated sensitivity test before changing the calibration.

## Vehicle checks

[ADAC’s G11 test](https://assets.adac.de/image/upload/Autodatenbank/Autotest/AT5627_BMW_730d_Steptronic/BMW_730d_Steptronic.pdf) and [Car and Driver’s Vantage test](https://www.caranddriver.com/aston-martin/vantage-2025) are two useful, imperfect comparisons. The ADAC 730d test reports 33 m from 100 km/h. This simulation has xDrive and differs in specification. The 07 A dry level-pad estimate was 34.21 m. The current Vantage test used optional ceramic brakes while the game assumes iron. The instrumented 70 and 100 mph figures convert to 45.11 and 91.74 m, with 1.01 g on the skidpad. P6c produced 37.48 m, 74.26 m and 1.069 g. The new result is 44.27 m, 87.88 m and 1.002 g. These were used for calibration and cannot be presented as unseen validation.

The [skidpad sweep](Grip07.json) averages left and right sustained lateral acceleration on a 45.72 m radius, using the fastest three-second window within 0.85 m of the path. It does not reproduce the publication's driver or surface. Brake distances start at the simulated command and include pressure rise. The full-throttle [launch assessment](Bench07.json) uses another sequence. Different temperatures, road presets and prior tyre work mean its stops will differ from the separate constant-initial-speed test.

| Car | 0–100 km/h (s) | Dry 100–0 (m) | Sustained lateral (g) | Dry 80–0 (m) | Wet 80–0 (m) | Wet 80–0, worn (m) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Porsche 944 Turbo S | 5.74 | 38.21 | 0.956 | 24.72 | 33.31 | 38.74 |
| Porsche 911 Turbo S (930) | 5.23 | 35.78 | 0.979 | 23.17 | 31.32 | 36.35 |
| Aston Martin DB5 | 6.61 | 43.21 | 0.803 | 27.84 | 41.22 | 48.60 |
| V8 Vantage (1977) | 5.30 | 36.24 | 0.885 | 23.43 | 33.84 | 39.78 |
| V8 Vantage (2005) | 5.03 | 35.36 | 0.997 | 22.83 | 29.34 | 34.08 |
| Aston Martin Vantage | 3.74 | 35.07 | 1.002 | 22.72 | 28.76 | 33.16 |
| BMW 730d xDrive M Sport | 5.72 | 34.21 | 0.918 | 22.16 | 28.31 | 32.60 |
| Volvo V70 R | 7.61 | 36.86 | 0.942 | 23.75 | 30.33 | 34.91 |
| Holden SS V Redline | 5.24 | 37.73 | 0.927 | 24.36 | 31.37 | 36.21 |
| Boost | — | 30.61 | 1.181 | 20.01 | 25.98 | 37.25 |
| DJ | — | 31.94 | 1.092 | 20.81 | 26.80 | 38.18 |
| Wingo | — | 30.38 | 1.193 | 19.88 | 25.79 | 36.93 |
| Snot Rod | — | 31.51 | 1.124 | 20.47 | 26.78 | 38.28 |
| Lightning McQueen | — | 30.49 | 1.202 | 19.90 | 26.20 | 37.82 |
| Sally | — | 31.46 | 1.139 | 20.45 | 26.50 | 37.97 |
| Doc Hudson | — | 31.82 | 1.082 | 20.67 | 26.94 | 38.84 |
| The King | — | 30.70 | 1.183 | 20.12 | 26.31 | 38.06 |

The 100 km/h column uses the grip rig. The final three columns share the wet comparison rig, which holds road temperature at 22 °C and air at 18 °C. The worn case has 2% usable tread left. Dashes mean that the separate road-car powertrain benchmark excludes the fictional entries.

Classic cars use game aids for this comparison. Their historical road tests may have used cross-ply tyres, different pavement or a driver with no ABS. Matching a high-level target is not a measurement of the tyre. Setup details live in the car specifications and per-wheel fitment records.

## Zandvoort, cameras and download checks

The full test used 17 selected cars, two starting grids, four pace settings and three surface presets. All 408 eight-car races finished, with 3,264 completed laps, no off-track samples and no rail contacts. There was **one car-to-car contact**. In the dry Rookie mixed grid with Doc selected, Doc and Boost converged about 1,589 m from the start, 66.3 seconds into the run. The solver registered one event across four ticks. A separate oriented-rectangle test recorded 34 overlapping samples, with 0.209 m maximum estimated overlap. These samples are not 34 separate collisions. The 37,026,570 close-range body checks are a conservative approximation of the shapes. The 204 races reported on the earlier progress sheet were the subset complete at the time. See [scenario results](Grid07.json) and [replay around the incident](Merge07.json).

A 15-entry camera table outlived a 17-car garage. The two added wagons could drive with a blank 3D view while the HUD kept updating. Both camera modules now share a validated table. The rig covers 17 cars × seven driving views × 1,024 positions, plus 476 heading trials. In a browser the V70 R was driven on wet asphalt for 1,166 simulation ticks, at which point the scene drew 631,411 triangles and all seven telemetry channels had four finite corner readings.

Holding the final model packet left the garage locked at 96/97. After release the production build transferred 235,633,705 bytes across 100 files and verified all 97 payload hashes. The test recorded 13 early Chromium cancellation notices. The harness required all server writes, successful HTTP responses and payload checks before disconnecting. It then opened 17 standard and 17 detailed models, the sky and an eight-car race. All eight finished in 22,138 simulation ticks with no later HTTP requests. An earlier concurrent run exhausted shared memory. This successful rerun moved temporary art caches to disk. See [full transfer results](Startup07Check.json) and [wet HUD results](WetBrowser07.json). These browser checks are on the local production files. Sites confirmed deployment of that build to the private account. They do not benchmark a user's network or GPU.

## Reproduce the evidence

Run from the repository's apex directory with Node, Python 3, Rust and a wasm32-unknown-unknown toolchain. The browser checks use Chromium and Playwright. The independent comparison script compiles a temporary native rig. The final simulation has no network dependency on a research site.

```sh
mkdir -p dev/validation
(cd build && rustc -C opt-level=2 --test engine.rs -o ../dev/validation/unit && ../dev/validation/unit)
node tests/chase.cjs
for test in dynamics grip split water water-map roadload soak
do
  node "tests/$test.cjs" "dev/validation/$test.json"
done
node tests/launch.cjs dev/validation/launch.json 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16
python tests/scenario.py --state wet --level expert --ids 15,16
python tests/scenario.py
```

The matrix runner compiles a temporary probe, writes each scenario independently and exits with an error when it detects an unresolved case. For a web export at Hosted/, use `node tests/startup07.cjs Hosted` and `node tests/weather.cjs Hosted dev/validation 07`. For the curve comparison, download the files identified by gPac and gT0 in the source index, then run `python tests/rig.py build path/to/gPac.data path/to/gT0.data dev/validation/rig`. The Project Chrono notice is included in the build. The source manifest records public links and response digests. Source pages and magazine photographs are not part of the game asset set.

**Next checks.** Revisit the taller tyre and combined steering under brakes, compare against additional tyre families, improve the split-surface pressure strategy without steering the player's car, test the remaining yaw term and pursue measured brake and suspension inputs. Reflections and spray need a separate graphics pass. A track survey with calibrated friction, actual tyre-rig sweeps and synchronized vehicle telemetry would materially change the confidence of these estimates.
