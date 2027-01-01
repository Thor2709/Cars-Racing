# From a slide to a controlled stop

## Apex Run · Driving study 08 A

**One change you can feel.** Entering a slide used to force the car towards a standstill as soon as its *forward* velocity approached zero. Put the 930 on a flat pad at 72 km/h sideways with no steering, power or braking. In an early 08 test, it had only 0.14 m/s left a quarter of a second later. In the release build it has 17.61 m/s. The tyres now have to dissipate that energy. This fixes a numerical fault. It does not establish the real slide distance of a 930.

[Slide comparison](../media/updates/2027-01-01-1316-09.jpg) · [Track trial](../media/updates/2027-01-01-1316-17.jpg) · [Evidence index](DynamicsSources08.json) · [07 A baseline](Dynamics07.md) · [Vehicle tests](Fleet08.json) · [Circuit tests](Grid08.json) · [Browser](Startup08Check.json)

The study identifies three different questions. Does the code obey the intended equations? Does the numerical solution converge? Do instrumented cars on representative tyres and pavement behave the same way? The first two can be investigated here. The third needs more independent data. The 182-source index includes equations, specifications, measured examples, implementation comparisons and abstracts. Its count is a reading list, not a count of independent experiments.

## What changed at the wheels

| Question | In 07 A | In 08 A | What could still be wrong |
| --- | --- | --- | --- |
| How do the tyres share steering and braking? | A common force weighting and envelope, with two transient strains | Construction and inflation influence longitudinal and lateral gradients separately. Cross-axis weights now vary with section and aspect. Both forces and the derivative respect the friction limit. | A common smooth ellipse loses force on some measured shoulders. Tread compounds and aligning moments still need measurements. |
| Where does grip change? | Baseline material, water film and tyre history | The driven line now retains disturbed water, tread deposits, carried dirt and pavement skin heat. All 32 tyres sample before updating. | Missing local texture scans, rubber deposition maps, inlet locations and rainfall measurements. |
| What holds a tyre on the road? | Four unsprung motions and chassis heave, pitch and roll advanced at 360 Hz | Five vertical steps per 120 Hz race tick, midpoint forces, hydraulic memory, heat and a valve controller. | Motion ratios, force versus damper velocity, roll centres, bush compliance and body torsion remain incompletely identified. |
| What happens under braking? | Reduced pressure and brake heat, ABS, traction and stability control | The pedal, master cylinder, effective piston area, disc radius and friction link force to torque. The stability controller considers the car's path as well as body rotation. | Pressure traces, pad fade, control maps and tyre data are needed for real ABS calibration. |
| How does air move around the car? | Drag, load and yaw with a still-air assumption | Relative air velocity, front and delayed rear crosswind, yaw-dependent projected area and a moving gust field. | Yaw, pitch and ride-height coefficient surfaces, turbulent wake interaction and wind-tunnel forces remain estimates. |
| How does a car rotate when sliding? | A background yaw damping term masked some instabilities | Explicit tyre forces and moments carry yaw. The velocity vector is turned into the new body frame after the force impulse. A parking test now considers both velocity components. | Some unassisted cars break away aggressively. Compare measured steering and yaw before treating that as true behaviour. |

## Tyres and combined slip

The reference response for the 205/65 R15 uses the measured ranges in Alcázar Vargas et al. (Sensors, 2022), equations 6 and 7. The regression is bounded outside the rig range. The code blends casing families continuously, allowing a section, aspect and inflation change at either axle. A measured relaxation length and a fitted stiffness for one tyre cannot identify a different carcass. The tyre force iteration includes the slope of the nonlinear weighting so the wheel speed and force do not depend on a delayed grip correction alone.

In a matched development comparison using public tyre parameter examples, the normalised longitudinal and lateral errors on a 245/40 PAC2002 example changed from 0.01025 and 0.02049 to 0.00150 and 0.00284. On the MF6.2 example the corresponding pairs went from 0.05312 and 0.11440 to 0.01141 and 0.01295. These are calibration comparisons with the example equations. Do not interpret them as percentages of road accuracy.

A separate five-family study used 30,240 samples. The 185/80 combined error moved from 0.12473 to 0.01898. The 265/70 case improved from 0.17888 to 0.07905, still well outside the better fits. Even the nearest admissible vector on the current ellipse would leave 0.06569 for that case. Re-fitting the pure-slip peak alone cannot remove this discrepancy. A useful next test is a load- and angle-dependent shoulder shape that leaves pure-slip endpoints, gradients, combined force and energy checks intact.

## Pavement, rain and coupled heat

The working grid has 4,096 cross sections with 65 samples across the road at 0.3125 m. Its reference path is 4,256.51 m long. That is the measured length of the path in this game, not the homologated circuit distance. These samples do not provide centimetre-scale asphalt texture. At each tick wheels read the same prior state, then distribute changes over neighbouring cells. A skin heat capacity of 8,150 J/(m² K) represents a thin responsive layer. A dry rubber deposit and a water-filled, polished patch have different effects on friction. Recharge, cooling, carried grit and deposit rates are provisional.

The drainage solver routes contributing area downhill. Its sheet-flow closure uses the wide-channel Manning law with effective roughness 0.016 and a gradient floor of 0.004. Test slopes and mirrored profiles expose directional biases. The 42 mm/h scenario gives a mean depth of 0.878 mm and peak of 3.673 mm over 160,332 paved cells. The damp case gives 0.339 mm and 1.361 mm. Both use synthetic rainfall and estimated drainage lengths. The local water film can then change under a passing wheel. No claim of reproducing a specific storm at Zandvoort follows from this calculation.

A straight stop on the uniform test pad and one on generated circuit asphalt answer different questions. In particular the V70 R's approximately 37.45 m uniform result and 36.31 m generated dry result must not be subtracted to claim a braking improvement. Match the surface, initial temperatures, pressures, steering, load and assistance first.

## Suspension and load transfer

The vertical solve advances heave, pitch, roll and four unsprung masses together. Contact forces are evaluated at common sample times before state changes. The force path includes separate compression and extension response, bump travel limits, anti-roll coupling, front/rear load paths, hydraulic pressure relaxation and temperature. A semi-active damper changes its dissipation rather than adding propulsion. The V70 R modes use separate 100 and 500 Hz clocks. The factory valve curves were unavailable.

The four-post development test used 19 configurations including the three Volvo settings. Each ran 25 sinusoidal inputs between 0.5 and 20 Hz at 2 mm, plus bump, dive, roll and mixed inputs. The 475 sine comparisons used each model's own four-times-faster solution as a numerical reference. The mean discrepancy fell from about 2.59% on an early 360 Hz revision to 0.091% with the revised midpoint solve at 600 Hz. The worst discrepancy fell from about 16% to 0.66%. This checks the integrator and step size. The suspension parameters themselves still require a physical rig.

## Wind, yaw and area

The game stores east and south components of air velocity in the world frame. A westerly blows toward positive east. Aerodynamic demand uses the difference between air and vehicle velocity. The rear station has an approximate wheelbase-over-speed delay, allowing a gust to generate a moment before the entire car sees the same flow. The moving field is sampled in space, so nearby cars see related conditions. Projected area was estimated from the supplied geometry at eleven angles and checked at two raster densities. These silhouettes do not measure force coefficients.

The independent rig borrows the 120, 160 and 200 km/h speed levels and opposing 5 m/s disturbances from the Chalmers crosswind study, table 3.2. It runs 306 perturbations and 51 calm controls. Speeds and wind are matched test inputs. The research vehicle's driver feedback is not a measured yaw trace for this fleet.

## Brakes, stability and confidence

From the pedal to the wheel, track pedal force in N, pressure in Pa, caliper area in m², effective rotor radius in m and torque in N m. The test reconstructs torques from the actuator state to expose errors such as doubling an already paired piston area. It cannot prove real pedal leverage. The split-surface sweep contains 2,040 stops, including reversed sides, a fixed steering wheel and a controller allowed to correct after 28 ticks. Steering recovery and straight-line deceleration must be read together.

A second test uses the 0.7 Hz sine-with-dwell pattern, including a half-second hold and an 80 km/h approach. It borrows the yaw decay thresholds of 35% at one second and 20% at 1.75 seconds and the 1.83 m displacement check at 1.07 seconds for large inputs. A separate 30° sideslip flag catches cars that cease rotating while still travelling sideways. Assumed steering ratios, virtual loads and added criteria make this a development test. It is not an FMVSS 126 compliance result.

Of 408 assisted cases on an early 08 revision, 58 were flagged. The current controller checks the difference between body yaw and path rotation. When that difference grows under oversteer, the outside front tyre can use more brake slip before ABS reduces pressure. None of the 408 assisted cases triggered a flag on this build. With assistance switched off, 140 of 408 were flagged. The older model had only eight such flags and used additional artificial yaw damping. The present result is a reason to investigate breakaway and recovery with better tyre data. The separate numerical audit recomputed 114 time histories with a maximum lateral displacement disagreement of 0.517 mm.

The sliding tests include 20 inputs per car. Removing the parked-car shortcut near 90° and preventing unrequested braking during reverse travel eliminated a large, nonphysical loss of energy. The revised test recorded no unwanted parking requests. The largest speed-change spike in the earlier test exceeded 30 g. In this build the highest across all 340 tests was 1.353 g. The worst per-step specific energy residual was below 0.00077 J/kg. These comparisons measure numerical consistency in the isolated manoeuvre.

## Professional simulator comparison

The manufacturer's descriptions establish advertised scope. The open technical manuals supply equations and modelling assumptions. I did not run proprietary simulators. No lap time in this report was produced by CarMaker, VSM, VI-CarRealTime, CarSim or FTire.

| Comparison | Relevant practice | What to do in this game |
| --- | --- | --- |
| [AVL VSM](https://www.avl.com/en/simulation-solutions/software-offering/simulation-tools-a-z/avl-vsm), [CarMaker](https://www.ipg-automotive.com/en/products-solutions/software/carmaker/) and [CarSim](https://www.carsim.com/products/carsim/) | Real-time vehicle models, reproducible inputs and controller evaluation at different integration levels. | Keep pressure, corner forces, deflection, driver and control traces independent. Re-run the same prescribed manoeuvres against a pinned binary. Load measured geometry, damper and bush response when available. |
| [VI-CarRealTime](https://www.vi-grade.com/en/products/vi-carrealtime/) and [VI-Road](https://www.vi-grade.com/en/products/vi-road/) | A vehicle test uses a specified road and trajectory. The road can be measurement-derived and supplied in OpenCRG. | Compare the contact height, slope, camber and local roughness at each wheel. The current transverse interpolation and estimated surface physics leave unresolved texture. |
| [Siemens Simcenter Tire](https://plm.sw.siemens.com/en-US/simcenter/mechanical-simulation/tire-simulation/) and [temperature and velocity effects](https://blogs.sw.siemens.com/simcenter/mf-tyre-mf-swift/) | Load, slip, speed and thermal effects have different roles in a fitted response. | Reproduce pressure and velocity sweeps at fixed substrate temperature, then vary temperature independently. Compare aligning moment in addition to force. |
| [FTire technical manual](https://www.cosin.eu/wp-content/uploads/ftire_model.pdf) | A flexible belt and multiple contact elements resolve obstacle passage and shorter wavelengths. | Four lumped wheel states with a single effective footprint do not represent a flexible belt. Measure obstacle and split-contact response, then compare resolution and execution cost before increasing state count. |
| [GT-POWER](https://www.gtisoft.com/gt-power/) and [WAVE](https://www.realis-simulation.com/products/wave/) | Time-resolved gas exchange and engine-system dynamics. [Cantera](https://cantera.org/stable/examples/python/reactors/ic_engine.html) documents a separate example with moving boundaries and fuel injection. | Separate combustion pressure, indicated work, gas exchange and wave propagation. Test flow against [NASA Glenn's sonic mass-flow limit](https://www.grc.nasa.gov/www/k-12/airplane/mflchk.html) before relying on the sound. |

The professional comparison highlights the missing measurements. For a road car a model-specific engine code, axle loads and wheel size narrow the search, yet two dampers with the same nominal spring can give very different wheel forces. A rig must identify the compression and rebound laws, pressure, velocity, temperature, stroke and installation. For the fictional vehicles there is no production test car. Their dimensions and force targets are design assumptions, which must stay marked as such.

### Circuit exception under investigation

The first dry Expert group found an incident in the mixed grid starting with car 1. At 57.233 s, the bounding box of car 11 in slot 5 extended 0.205 m over the nominal width near 1,389 m. There were 91 outside samples in that group. The check counts each 120 Hz vehicle sample, so a single excursion can generate many observations. It is separate from the rail contact, car contact, overlap and finish counters. Reproduce this with `python tests/scenario.py --wind calm --state dry --level expert --ids 1`. Use the same road-width definition when comparing a new controller.


## Engine and tyre sound audit

This build still uses the earlier Web Audio implementation in [engine-sound.js](../build/engine-sound.js). Each car has a cylinder count, idle, limit and firing weights. Shaping a periodic cycle can produce the right frequency without predicting pressure. It has no crank-angle-resolved charge, cylinder temperature, exhaust port pressure or tyre stick-slip oscillator. The next release needs independent tests for the source physics and the audio.

I inspected the [open Engine Simulator](https://github.com/ange-yaghi/engine-sim/tree/85f7c3b959a908ed5232ede4f1a4ac7eafe6b630), including the following paths. [Community Edition](https://github.com/Engine-Simulator/engine-sim-community-edition) describes itself as a distribution repository. It supplies documentation and a tutorial. Its newer engine code is unavailable there. The author links [the requested demonstration](https://youtu.be/RKT-sKtR970) in the open project's README. The video was inaccessible in this environment and is excluded from the listening evidence.

| Stage | Open implementation | Design for Apex Run |
| --- | --- | --- |
| Filling | intake.cpp, gas_system.cpp and cylinder_head.cpp distribute pressure-driven flow and fuel between control volumes. The restriction law includes a choked branch. | Use signed compressible flow driven by upstream temperature and pressure. Constrain the mass transferred by the physical contents of each volume. Test reverse flow, equal pressure and the sonic limit. |
| Heat release | combustion_chamber.cpp computes swept volume, gas work, wall losses and a flame front with a changing burnt fraction. Cam and ignition logic set the event times. | Integrate a crank-angle heat-release law and separate gas exchange. Track charge, residuals, compression work and heat. Treat petrol, diesel and rotary profiles separately where applicable. |
| Header and tailpipe | piston_engine_simulator.cpp combines static and dynamic runner pressures, delays the pulse by path length and groups cylinders by exhaust. | Keep firing order and bank routing explicit. Use delayed travelling waves, reflection losses and differing intake and exhaust temperatures. Give pipe length a testable effect. |
| Audio path | synthesizer.cpp resamples the signal and mixes pressure and derivative with noise, convolution and gain control. | Use fixed memory on a dedicated audio thread. Smooth changes in engine state, suppress DC and aliasing, guard output levels and compare spectra before and after filtering. |
| Contact sound | The linked engine project does not provide a tyre validation target. | Separate the tangential work lost in sliding from recoverable tread deformation. Drive a damped tyre mode from frictional excitation. Silence it when unloaded or stationary. |

To verify event timing, a four-stroke engine with evenly spaced firings has a firing order of N/2, with frequency N × RPM / 120 Hz. At 3,000 rpm a four-cylinder should give 100 Hz and a V8 200 Hz. Cross-plane bank patterns introduce additional orders. A single dominant spectral line is not enough. Check individual pulse times, valve timing, mass balance, work over the cycle, overrun, load steps, clipping and processor cost at multiple browser sample rates. With no time-aligned field recordings and no measured transfer functions for the 17 exhaust systems, an exact acoustic match cannot be claimed.

## How to repeat the checks

From the repository's apex directory, use the build instructions in the repository README and compile the Rust simulation before a driving test. The shipped WebAssembly in this revision has SHA-256 `c7563762eb5fab09ac1db899a80705406239482798cbf62b7b3fdfc39f50f071`.

```sh
node tests/slide.cjs slide-check.json
node tests/entry.cjs entry-check.json
node tests/dwell.cjs dwell-check.json
node tests/gust.cjs gust-check.json
node tests/discs.cjs discs-check.json
node tests/drainage.cjs drainage-check.json
python tests/scenario.py --wind calm --state wet --level expert --ids 15,16
```

Run the complete circuit matrix by omitting the selectors in the final command. [Grid08](Grid08.json) records completed groups only. Each group contains two grids per vehicle, with eight cars per grid. A contact-free run cannot rule out every collision on every lap. The browser check holds one master file back, checks the locked garage, then disconnects for all cars, lighting modes, sky and a full race. It measures a local build with the same site files. It does not benchmark the reader's hardware.
